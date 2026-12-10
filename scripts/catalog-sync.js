/* Catalog data only. Never executes code received from the server. */
(function(root,factory){
 const api=factory();
 if(typeof module==='object'&&module.exports)module.exports=api;
 else root.GolesCatalogSync=api;
})(typeof globalThis!=='undefined'?globalThis:this,function(){
 'use strict';
 const key=s=>String(s||'').toLocaleLowerCase('es').replace(/[łŁ]/g,'l').replace(/[øØ]/g,'o').replace(/[đĐ]/g,'d').replace(/ß/g,'ss').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]/g,'');
 const goal=n=>Number.isSafeInteger(n)&&n>=0&&n<=10000;
 const str=(s,max=500)=>typeof s==='string'&&s.length>0&&s.length<=max;
 function valid(data,minClubs=70,minPlayers=3000){
  if(!data||!str(data.version,100)||!Array.isArray(data.clubs)||data.clubs.length<minClubs||data.clubs.length>300)return false;
  const clubs=new Set();let count=0;
  for(const c of data.clubs){
   if(!c||!str(c.id,120)||!str(c.name,120)||clubs.has(c.id)||!Array.isArray(c.players)||c.players.length>10000)return false;
   clubs.add(c.id);const ids=new Set(),names=new Set();
   for(const p of c.players){
    if(!p||!str(p.id,150)||!str(p.name,150)||!key(p.name)||ids.has(p.id)||!(p.clubGoals===null||goal(p.clubGoals))||!(p.careerGoals===null||goal(p.careerGoals)))return false;
    ids.add(p.id);names.add(key(p.name));count++;
   }
  }
  return count>=minPlayers&&count<=100000;
 }
 const safeUrl=s=>str(s,2000)&&/^https?:\/\//i.test(s);
 function verification(p){
  const source=p.clubGoalVerification;
  if(!source||typeof source!=='object')return null;
  const out={};
  for(const f of ['status','scope','checkedAt','timeBasis','sourceTitle','note','method'])if(str(source[f],2000))out[f]=source[f];
  if(safeUrl(source.sourceUrl))out.sourceUrl=source.sourceUrl;
  if(Array.isArray(source.additionalSourceUrls))out.additionalSourceUrls=source.additionalSourceUrls.filter(safeUrl).slice(0,8);
  return out.status?out:null;
 }
 function merge(local,data){
  if(!Array.isArray(local)||!data||!Array.isArray(data.clubs))throw Error('Invalid catalogue');
  const remote=new Map(data.clubs.map(c=>[c.id,c]));
  return local.map(c=>{
   const incoming=remote.get(c.id);
   if(!incoming)return c;
   const byName=new Map(),byAlias=new Map(),ids=new Set(c.players.map(p=>String(p.id)));
   const players=c.players.map(p=>({...p}));
   for(const p of players){const k=key(p.name),a=byName.get(k)||[];a.push(p);byName.set(k,a);for(const alias of Array.isArray(p.searchAliases)?p.searchAliases:[]){const ak=key(alias);if(!ak)continue;const list=byAlias.get(ak)||[];if(!list.includes(p))list.push(p);byAlias.set(ak,list)}}
   const nameCounts=new Map();for(const p of incoming.players){const k=key(p.name);nameCounts.set(k,(nameCounts.get(k)||0)+1)}
   for(const p of incoming.players){
    if(nameCounts.get(key(p.name))!==1)continue; // Ambiguous source identity.
    const matches=byName.get(key(p.name))||byAlias.get(key(p.name))||[];
    if(matches.length>1)continue; // Ambiguous identity: do not overwrite.
    let old=matches[0];
    if(!old){
     // An ID collision with a different name must not create a duplicate identifier.
     let id=String(p.id);if(ids.has(id)){id='remote-'+key(p.name)+'-'+id;while(ids.has(id))id='r-'+id;}
     old={id,name:p.name,pos:'—',era:'Catálogo online',clubGoals:null,careerGoals:null};
     players.push(old);ids.add(id);byName.set(key(p.name),[old]);
    }
    if(Array.isArray(p.searchAliases))old.searchAliases=[...new Set([...(old.searchAliases||[]),...p.searchAliases.filter(x=>str(x,150))])];
    if(str(p.currentSquadName,150))old.currentSquadName=p.currentSquadName;
    if(goal(p.clubGoals)){
     const same=old.clubGoals===p.clubGoals,remoteVerification=verification(p);
     old.clubGoals=p.clubGoals;old.catalogSynced=true;
     if(remoteVerification&&(!same||remoteVerification.status==='source_checked'||old.clubGoalVerification?.status!=='source_checked'))old.clubGoalVerification=remoteVerification;
     else if(!same||!old.clubGoalVerification)old.clubGoalVerification={status:'provisional_source',scope:'reported_club_total',sourceTitle:'Catálogo central del juego',note:'Dato publicado; comprobación definitiva pendiente.'};
     if(str(p.catalogStatus,500))old.catalogStatus=p.catalogStatus;
     else if(!same)old.catalogStatus='Goles de club actualizados desde el catálogo central';
     old.verified=old.clubGoalVerification?.status==='source_checked';
    }
    if(goal(p.careerGoals)){old.careerGoals=p.careerGoals;old.careerCatalogSynced=true}
   }
   return {...c,players};
  });
 }
 function revision(version){const m=/^rev(\d+)(?:-|$)/.exec(String(version||''));return m?Number(m[1]):null}
 function isOlder(candidate,current){const a=revision(candidate),b=revision(current);return a!==null&&b!==null&&a<b}

 function createRuntime(options){
  const base=options.base,apply=options.apply;
  let storage;try{storage=options.storage||globalThis.localStorage}catch(_){}
  const prefix='goles-catalog-central-v1:',activeKey=prefix+'active',pendingKey=prefix+'pending';
  let active=null,pending=null,busy=false,lastCheck=0;
  function read(k){try{const d=JSON.parse(storage.getItem(k)||'null');return valid(d)?d:null}catch(_){return null}}
  function store(k,d){try{storage.setItem(k,JSON.stringify(d));return true}catch(_){return false}}
  function remove(k){try{storage.removeItem(k)}catch(_){}}
  function hasUnfinishedSave(){try{const g=JSON.parse(storage.getItem(options.saveKey)||'null');return !!(g&&!g.finished&&Array.isArray(g.clubs)&&Array.isArray(g.picks))}catch(_){return false}}
  function applyData(d){apply(d?merge(base,d):base)}
  function same(a,b){return !!(a&&b&&a.version===b.version&&JSON.stringify(a)===JSON.stringify(b))}
  function activatePending(accept=()=>true){
   if(!pending||isOlder(pending.version,active?.version)||same(pending,active)){pending=null;remove(pendingKey);return false}
   const candidate=pending,previous=active;let committed=false;
   try{applyData(candidate);if(accept()===false)return false;
    store(activeKey,candidate); // A storage quota must not block a live catalogue update.
    active=candidate;pending=null;remove(pendingKey);committed=true;return true;
   }catch(_){return false}
   finally{if(!committed)applyData(previous)}
  }
  function restore(){active=read(activeKey);pending=read(pendingKey);if(active)applyData(active);if(!hasUnfinishedSave())activatePending()}
  async function refresh(canApply=()=>false){
   if(busy||Date.now()-lastCheck<60000)return false;
   busy=true;lastCheck=Date.now();let timer;
   try{
    const controller=new AbortController();timer=setTimeout(()=>controller.abort(),65000);
    const fetcher=options.fetcher||globalThis.fetch.bind(globalThis);
    const response=await fetcher(options.url,{cache:'no-cache',credentials:'omit',signal:controller.signal});
    if(!response.ok)return false;
    const raw=await response.text();if(raw.length>8000000)return false;const data=JSON.parse(raw);
    if(!valid(data)||base.some(c=>!data.clubs.some(r=>r.id===c.id))||isOlder(data.version,active?.version)||isOlder(data.version,pending?.version))return false;
    if(same(data,active)){pending=null;remove(pendingKey);return false}
    if(!same(data,pending)){store(pendingKey,data);pending=data}
    return canApply()&&!hasUnfinishedSave()?activatePending():false;
   }catch(_){return false}
   finally{clearTimeout(timer);busy=false}
  }
  return {restore,refresh,activatePending,hasUnfinishedSave,version:()=>active?.version||null,pendingVersion:()=>pending?.version||null};
 }
 function unifyHtml(html,once){
 const change=(a,b)=>{html=once(html,a,()=>b)};
 change('<div class="field"><label class="check-label"><input id="verified-only" type="checkbox"/> <b>Solo goles verificados</b></label><p class="tiny" id="verification-help"></p></div>','');
 change(" const strict=scoring==='club'&&el('verified-only').checked;\n const pending=!strict&&"," const pending=");
 change("canUseClub(c,scoring,playersInSetup(),pending,strict)","canUseClub(c,scoring,playersInSetup(),pending)");
 change("if(g.version<6){g.verifiedOnly=false;}","g.verifiedOnly=false;");
 change("function allCatalogPlayers(club,verifiedOnly=!!game?.verifiedOnly){","function allCatalogPlayers(club){");
 change("return [...byName.values()].filter(p=>!verifiedOnly||verifiedClubGoals(p));","return [...byName.values()];");
 change("function canUseClub(club,scoring,required,includePending,verifiedOnly=false){","function canUseClub(club,scoring,required,includePending){");
 change("const catalog=allCatalogPlayers(club,verifiedOnly);","const catalog=allCatalogPlayers(club);");
 change("(!verifiedOnly&&includePending&&catalog.length>=required)","(includePending&&catalog.length>=required)");
 const a=html.indexOf("function syncVerificationSetting(){"),b=html.indexOf("\nfunction clubById",a);if(a<0||b<0)throw Error("sync setting missing");
 html=html.slice(0,a)+"function syncVerificationSetting(){\n el('include-pending-clubs').disabled=selected('mode')==='bot';\n syncClubLevel();\n}"+html.slice(b);
 change("verifiedOnly=scoring==='club'&&el('verified-only').checked,includePending=!verifiedOnly&&","verifiedOnly=false,includePending=");
 change("||game.verifiedOnly&&!verifiedClubGoals(p)","");
 change("+(game.verifiedOnly?' · Solo contrastados':' · Catálogo sin auditar por completo')","");
 change("el('var-btn').classList.toggle('hidden',!!game.verifiedOnly);","el('var-btn').classList.remove('hidden');");
 change("game.verifiedOnly?'<div class=\"note\">No hay coincidencias con goles contrastados para este club en esta edición. Prueba otro futbolista.</div>':","");
 change(" if(game.verifiedOnly){setToast('El VAR manual está desactivado en partidas con datos contrastados.');return}\n","");
 change("||game.verifiedOnly||game.mode","||game.mode");
 change("el('verified-only').checked=!!old.verifiedOnly;","");
 change(" el('verified-only').addEventListener('change',syncVerificationSetting);\n","");
 change(/^function matchScore\(query,p\).*$/m,"function matchScore(query,p){const q=plain(query),name=plain(p.name),alias=plain([ALIASES[p.name],p.currentSquadName,...(p.searchAliases||[])].filter(Boolean).join(' '));if(!q||q.length<3)return 0;const words=name.split(' '),aliases=alias.split(' ').filter(Boolean),cq=compact(q);if(q===name||words.includes(q))return 100;if(aliases.includes(q)||cq===compact(name))return 99;if(name.startsWith(q))return 95;if(words.some(w=>w.startsWith(q)))return 93;if(aliases.some(w=>w.startsWith(q)))return 91;if(name.includes(q)||alias.includes(q)||compact(name).includes(cq)||(alias&&compact(alias).includes(cq)))return 86;if(q.length>=4){let distances=[...words,...aliases,compact(name)].map(w=>lev(cq,compact(w)));let d=Math.min(...distances);if(d<=1)return 78;if(q.length>=6&&d<=2)return 73}return 0}");
 change("b.score-a.score||a.p.name.localeCompare(b.p.name,'es')","b.score-a.score||Number(Number.isFinite(b.p[field]))-Number(Number.isFinite(a.p[field]))||a.p.name.localeCompare(b.p.name,'es')");
 return html;
}
 function timedHtml(html,once){
 const change=(a,b)=>{html=once(html,a,()=>b)};
 const css=`
.turn-clock{
 --clock-color:#5ceeff;
 position:relative;isolation:isolate;display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;gap:6px 12px;
 margin:9px 0 12px;padding:8px 14px 10px;border-left:4px solid var(--clock-color);
 background:linear-gradient(105deg,#0b1524 42%,#1a2c46);color:var(--clock-color);
 clip-path:polygon(0 0,calc(100% - 12px) 0,100% 12px,100% 100%,0 100%);
}
.turn-clock::before{
 content:"";position:absolute;inset:0 0 0 auto;width:42%;z-index:-1;pointer-events:none;opacity:.14;
 background:repeating-linear-gradient(133deg,transparent 0 12px,var(--clock-color) 12px 15px);
 mask-image:linear-gradient(90deg,transparent,#000);
}
.clock-label{font-size:.875rem;font-weight:900;font-style:italic;letter-spacing:.085em;text-transform:uppercase}
.clock-value{font-size:clamp(1.75rem,7vw,2.25rem);font-weight:950;font-style:italic;line-height:1;font-variant-numeric:tabular-nums;white-space:nowrap;text-shadow:0 0 12px var(--clock-color)}
.clock-track{grid-column:1/-1;height:4px;background:#324760;overflow:hidden}
.clock-fill{height:100%;width:100%;background:var(--clock-color);transition:width .1s linear}
.turn-clock.clock-warning{--clock-color:#ffab52}
.turn-clock.clock-urgent{--clock-color:#ff647f;background:linear-gradient(105deg,#241225 42%,#42162e)}
@keyframes turn-clock-pulse{50%{transform:scale(1.1);text-shadow:0 0 19px var(--clock-color)}}
@media (prefers-reduced-motion:no-preference){.clock-urgent .clock-value{animation:turn-clock-pulse .7s ease-in-out infinite}}
.turn-clock.hidden{display:none!important}
`;
 change('</style>',css+'\n</style>');
 const clockMarkup=prefix=>`<div class="turn-clock hidden" id="${prefix}-turn-clock" role="timer" aria-label="Tiempo del turno"><span class="clock-label" aria-hidden="true">A contrarreloj</span><strong class="clock-value" id="${prefix}-clock-seconds">20 s</strong><div class="clock-track" aria-hidden="true"><div class="clock-fill" id="${prefix}-clock-bar"></div></div></div>`;
 html=once(html,/<input\b[^>]*\bid="search"[^>]*>/,input=>input+clockMarkup('local'));
 html=once(html,/<input\b[^>]*\bid="online-search"[^>]*>/,input=>input+clockMarkup('online'));
 change('let game=null, botTimer=null, session=0, sound=true;','let game=null, botTimer=null, session=0, sound=true;\nlet localClockTimer=null;');
 const clockCode=`
function stopLocalClock(){clearInterval(localClockTimer);localClockTimer=null;}
function paintTurnClock(box,secondsId,barId,left){
 const seconds=Math.ceil(left/1000);
 display(secondsId,seconds+' s');
 el(barId).style.width=Math.min(100,left/200)+'%';
 box.classList.toggle('clock-warning',seconds<=10&&seconds>5);
 box.classList.toggle('clock-urgent',seconds<=5);
}
function localClockActive(){return !!game&&!game.finished&&!game.pending&&!!currentTurn()&&!el('game').classList.contains('hidden')&&el('online-screen').classList.contains('hidden');}
function expireLocalTurn(at=Date.now()){
 if(!localClockActive()||game.clockCursor!==game.cursor||!Number.isFinite(game.turnDeadline)||at<game.turnDeadline)return false;
 const t=currentTurn(),club=activeClub(),total=score(t.player),name=game.players[t.player].name;
 const rec={player:t.player,round:t.round,clubId:t.clubId,club:club.name,name:'Tiempo agotado (+0)',goals:0,type:'timeout',pos:'—',verification:null};
 if(isExact())rec.after=total;
 game.picks.push(rec);game.turnDeadline=null;game.clockCursor=null;game.cursor++;hide('var-modal');stopLocalClock();advancePastBusted();save();render();setToast('⏱️ '+name+': tiempo agotado, +0 goles');return true;
}
function syncLocalClock(){
 stopLocalClock();const box=el('local-turn-clock');const active=localClockActive();box.classList.toggle('hidden',!active);if(!active)return;
 if(game.clockCursor!==game.cursor||!Number.isFinite(game.turnDeadline)){game.clockCursor=game.cursor;game.turnDeadline=Date.now()+20000;save();}
 const tick=()=>{
  if(!localClockActive()){stopLocalClock();return;}
  const at=Date.now();
  if(expireLocalTurn(at))return;
  paintTurnClock(box,'local-clock-seconds','local-clock-bar',Math.max(0,game.turnDeadline-at));
 };
 localClockTimer=setInterval(tick,100);tick();
}
document.addEventListener('visibilitychange',()=>{
 if(document.visibilityState==='visible')expireLocalTurn();
});
`;
 change('function currentTurn(){return game?.order?.[game.cursor]}', 'function currentTurn(){return game?.order?.[game.cursor]}\n'+clockCode);
 change("x.type!=='stand'&&(!isExact()", "x.type!=='stand'&&x.type!=='timeout'&&(!isExact()");
 change("if(pick.type==='stand')return 'Decisión táctica: este turno suma 0 goles.';","if(pick.type==='stand')return 'Decisión táctica: este turno suma 0 goles.';\n if(pick.type==='timeout')return 'Tiempo agotado: este turno suma 0 goles.';");
 change('function commitPick(p,opts={}){\n if(!game||game.finished||game.pending)return;','function commitPick(p,opts={}){\n if(!game||game.finished||game.pending||expireLocalTurn())return;');
 change('  game.pending={...rec,before,rawTotal,bounced,total,secondary:', '  game.turnDeadline=null;game.clockCursor=null;\n  game.pending={...rec,before,rawTotal,bounced,total,secondary:');
 change('function reroll(){\n if(!canReroll())return;','function reroll(){\n if(expireLocalTurn()||!canReroll())return;');
 change("function render(){stopBot();","function render(){stopLocalClock();stopBot();");
 change("hide('bot-wait')}}\n}\nfunction lev", "hide('bot-wait')}}\n syncLocalClock();\n}\nfunction lev");
 change('function submitVar(){\n if(!game||game.pending||game.finished||game.mode', 'function submitVar(){\n if(expireLocalTurn()||!game||game.pending||game.finished||game.mode');
 change("Reduce las rondas, elige un nivel con más clubes o desactiva «Solo goles de club contrastados».","Reduce las rondas o elige un nivel con más clubes.");
 return html;
}
 function decorateHtml(html,scriptUrl,apiUrl){
  if(html.includes('const catalogSync='))throw Error('Catalogue synchronization already installed');
  const once=(source,pattern,replacement)=>{
   const count=typeof pattern==='string'?source.split(pattern).length-1:Array.from(source.matchAll(new RegExp(pattern.source,pattern.flags.replace('g','')+'g'))).length;
   if(count!==1)throw Error('Expected one catalogue marker, found '+count+': '+String(pattern).slice(0,100));
   return source.replace(pattern,replacement);
  };
  const db=html.indexOf('const CLUBS_DB='),script=html.lastIndexOf('<script',db);
  if(db<0||script<0)throw Error('Local catalogue script not found');
  html=html.slice(0,script)+'<script src="'+scriptUrl+'"></script>\n'+html.slice(script);
  html=once(html,/const CATALOG_LENGTH=(\d+);/,'let CATALOG_LENGTH=$1;');
  html=once(html,/const SAVE_KEY=['"][^'"]+['"];/,m=>m+'\nconst catalogSync=globalThis.GolesCatalogSync?.createRuntime({base:CLUBS_DB.slice(),saveKey:SAVE_KEY,url:'+JSON.stringify(apiUrl)+',apply:updated=>{CLUBS_DB.splice(0,CLUBS_DB.length,...updated);CATALOG_LENGTH=CLUBS_DB.reduce((n,c)=>n+c.players.length,0);}});\ncatalogSync?.restore();');
  html=once(html,/!\[\d+(?:,\d+)*,CATALOG_LENGTH\]\.includes\(g\.catalogLength\)/,'!Number.isSafeInteger(g.catalogLength)||g.catalogLength<=0||g.catalogLength>100000');
  html=once(html,'stopBot();const next=createGame();','stopBot();let next;const applied=catalogSync?.activatePending(()=>{next=createGame();return next.clubs.length>=(next.ruleset===\'exact500\'?1:Number(el(\'count\').value))});if(!applied)next=createGame();');
  html=once(html,'if(base&&verifiedClubGoals(base)){','if(base&&(verifiedClubGoals(base)||(base.catalogSynced&&Number.isFinite(base.clubGoals)))){');
  html=once(html,"if(Number.isFinite(custom.careerGoals))merged.careerGoalVerification={status:'manual'};","if(base?.careerCatalogSynced&&Number.isFinite(base.careerGoals)){merged.careerGoals=base.careerGoals;merged.careerGoalVerification=base.careerGoalVerification;}else if(Number.isFinite(custom.careerGoals))merged.careerGoalVerification={status:'manual'};");
  const first=html.indexOf('</script>',html.indexOf('const CLUBS_DB='));if(first<0)throw Error('Cannot locate local game script end');
  const hook="\nfunction refreshCentralCatalogue(){if(!catalogSync)return;catalogSync.refresh(()=>!game&&!catalogSync.hasUnfinishedSave()).then(changed=>{if(changed){updateWdCounters();syncVerificationSetting();if(typeof displayRoster==='function')displayRoster();}const status=document.getElementById('catalog-sync-status');if(status)status.textContent=catalogSync.pendingVersion()?'Catálogo nuevo guardado para la siguiente partida':catalogSync.version()?'Catálogo sincronizado · '+CLUBS_DB.reduce((n,c)=>n+c.players.length,0)+' fichas':'Catálogo local disponible sin conexión';}).catch(()=>{});}\nrefreshCentralCatalogue();document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible')refreshCentralCatalogue()});\n";
  html=html.slice(0,first)+hook+html.slice(first);
  // Some releases hide the counter; place status in the home screen rather than depending on its exact markup.
  html=once(html,'<div id="home">','<div id="home"><p class="tiny" id="catalog-sync-status" role="status">Catálogo local disponible sin conexión</p>');
  return timedHtml(unifyHtml(html,once),once);
 }
 return {key,goal,valid,merge,isOlder,createRuntime,decorateHtml};
});
