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
   try{applyData(candidate);if(accept()===false||!store(activeKey,candidate))return false;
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
    if(!same(data,pending)){if(!store(pendingKey,data))return false;pending=data}
    return canApply()&&!hasUnfinishedSave()?activatePending():false;
   }catch(_){return false}
   finally{clearTimeout(timer);busy=false}
  }
  return {restore,refresh,activatePending,hasUnfinishedSave,version:()=>active?.version||null,pendingVersion:()=>pending?.version||null};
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
  return html;
 }
 return {key,goal,valid,merge,isOlder,createRuntime,decorateHtml};
});
