'use strict';
/* Patch the real Play Store project after the existing player and WhatsApp patches. */
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict');
const sync=require('./catalog-sync.js');
const root=process.argv[2];if(!root)throw Error('Usage: node scripts/patch_catalog_sync.js temporal/android');
const htmlPath=path.join(root,'app/src/main/assets/index.html'),gradlePath=path.join(root,'app/build.gradle');
const snapshot=JSON.parse(fs.readFileSync(path.join(__dirname,'../catalogo/catalogo-central.json'),'utf8'));
assert.ok(sync.valid(snapshot),'Invalid bundled central snapshot');
let html=fs.readFileSync(htmlPath,'utf8'),build=fs.readFileSync(gradlePath,'utf8');
const marker='const CLUBS_DB=',a=html.indexOf(marker)+marker.length,b=html.indexOf(';\n// Funciones del juego',a);
assert.ok(a>=marker.length&&b>a,'Missing embedded catalogue');
const base=JSON.parse(html.slice(a,b));
assert.ok(base.length===70&&base.every(c=>snapshot.clubs.some(r=>r.id===c.id)),'Unexpected club list');
const merged=sync.merge(base,snapshot),size=merged.reduce((n,c)=>n+c.players.length,0);
for(const c of base){const after=merged.find(x=>x.id===c.id);assert.ok(after.players.length>=c.players.length);assert.ok(c.players.every(p=>after.players.some(q=>q.id===p.id&&q.name===p.name)));}
html=html.slice(0,a)+JSON.stringify(merged).replace(/</g,'\\u003c')+html.slice(b);
assert.equal((html.match(/const CATALOG_LENGTH=\d+;/g)||[]).length,1);
html=html.replace(/const CATALOG_LENGTH=\d+;/,'const CATALOG_LENGTH='+size+';');
html=sync.decorateHtml(html,'catalog-sync.js','https://one000-goles-online.onrender.com/catalog.json');
assert.ok(!html.includes('id="verified-only"'),'El filtro local de verificación no debe existir');
const gameStart=html.indexOf(marker),scriptStart=html.lastIndexOf('<script',gameStart),scriptEnd=html.indexOf('</script>',gameStart);
new vm.Script(html.slice(html.indexOf('>',scriptStart)+1,scriptEnd),{filename:'index.html-local.js'});
assert.equal((build.match(/versionCode 43\b/g)||[]).length,1);
assert.equal((build.match(/versionName '1\.0\.23'/g)||[]).length,1);
build=build.replace(/versionCode 43\b/,'versionCode 45').replace("versionName '1.0.23'","versionName '1.0.25'");
assert.ok(build.includes("applicationId 'com.erjuandy.goles1000.global'"));
fs.copyFileSync(path.join(__dirname,'catalog-sync.js'),path.join(root,'app/src/main/assets/catalog-sync.js'));
fs.writeFileSync(htmlPath,html,'utf8');fs.writeFileSync(gradlePath,build,'utf8');
console.log('OK catálogo dinámico: '+size+' fichas locales, copia central '+snapshot.version+', versión 1.0.25 (45)');
