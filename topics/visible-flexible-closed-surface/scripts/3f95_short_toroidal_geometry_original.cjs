'use strict';
// Restartable interval certificate for the complete geometric gates, with the
// authoritative predicates shared by the original fitted-field consumer.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const K=require('./scripts/3f95_short_toroidal_arch_bounds.cjs'),P=require('./scripts/3f95_short_toroidal_incoming_bounds.cjs'),
 F=require('./scripts/3f95_short_toroidal_fitted_bounds.cjs'),curv=require('./scripts/3f95_short_toroidal_curvature_residual.cjs');
const [manifest,packet,work]=process.argv.slice(2);fs.mkdirSync(work,{recursive:true});
const h=x=>crypto.createHash('sha256').update(x).digest('hex'),rec=JSON.parse(fs.readFileSync(manifest)),pa=fs.readFileSync(packet),
 data=JSON.parse(pa),bytes=fs.readFileSync(path.join(path.dirname(manifest),rec.payload_file));
if(h(bytes)!==data.donor||data.donor!=='5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90'||
 h(fs.readFileSync(manifest))!=='7953a3b79fa2f372e34bb7fca033b4b7aaebe7fb72b235f1c3cd17861673531e')throw Error('native bytes');
const j=rec.s.findIndex((v,i)=>v<=data.phys.cut&&rec.s[i+1]>data.phys.cut),raw=[rec.s[j],rec.s[j+1]];
for(const i of [j,j+1])raw.push(Array.from({length:9*961},(_,k)=>bytes.readDoubleLE((9*961*i+k)*8)));
const identity={packet:h(pa),target:data.target,actual:data.fitted_archive,source:h(fs.readFileSync(__filename)),
 kernels:['arch_bounds','incoming_bounds','fitted_bounds','curvature_residual'].map(s=>h(fs.readFileSync(require.resolve('./scripts/3f95_short_toroidal_'+s+'.cjs'))))};
const idfile=path.join(work,'identity.json'),line=JSON.stringify(identity);
if(fs.existsSync(idfile)){if(fs.readFileSync(idfile,'utf8').trim()!==line)throw Error('partial proof changed')}else fs.writeFileSync(idfile,line+'\n');
const family=f=>data.kind==='pairs'?{p:f.shape[0],q:f.shape[1]}:f.shape[0];
const init=()=>[Infinity,Infinity,Infinity,Infinity,0,0,Infinity,0],outer=(a,b)=>a.map((x,k)=>(k===4||k===5||k===7?Math.max:Math.min)(x,b[k]));
let pending=Array.from({length:320},(_,j)=>j),good=[],history=[];
for(let level=0;level<6&&pending.length;level++){
 const nt=320*2**level,nu=512*2**level,cache=new Map(),native=P.prefixProvider(K,raw,data.phys.cut,{...data.phys,nu},data.kind);
 function combine(field){const bs=F.fittedSpline(K,field,data.phys.length,nu);return function(i,n){
   const d=native(i,n,nu),q=bs(i,n);return d?q.map((v,a)=>v.map((row,k)=>row.map((z,j)=>K.add(z,d[a][k][j])))):q;
 }}
 const ref=combine(data.reference),act=combine(data.actual);ref.metricOnly=true;ref.domainCache=cache;act.domainCache=cache;
 const file=path.join(work,'rows-'+nt+'.jsonl'),known=new Map();
 if(fs.existsSync(file))for(const l of fs.readFileSync(file,'utf8').trim().split('\n').filter(Boolean)){const v=JSON.parse(l);known.set(v.i,v)}
 let counter=0;
 for(const i of pending){
  if(known.has(i))continue;
  const ids=new Set([i]);ref.onlyRows=ids;act.onlyRows=ids;let target,box=init(),pass=true,gram=0,cells=0;
  ref.capture=(r,e,g)=>{if(r!==i)throw Error('radial selection');target=[e,g]};
  K.prove(nt,nu,family(data.reference),ref);
  act.frozen=()=>target;act.gramCell=(r,g)=>{gram=Math.max(gram,g)};
  let lastJ;act.jetCell=(r,j,J)=>{lastJ=J};act.inspect=(r,j,v)=>{if(r!==i)throw Error('radial selection');cells++;
   if(!v){pass=false;return}if(!(v[6]>0))v[6]=Math.max(v[6],curv.sylvester(K,lastJ));box=outer(box,v);
   pass=pass&&v[0]>.015&&v[1]>.115&&v[2]>.348&&v[3]>.115&&v[4]<1.879&&v[5]<3.759&&v[6]>0&&v[7]<1;
  };
  K.prove(nt,nu,family(data.actual),act);if(cells!==nu)throw Error('incomplete material angle cover');
  const row={i,pass,box,gram};known.set(i,row);fs.appendFileSync(file,JSON.stringify(row)+'\n');counter++;
 }
 const rows=pending.map(i=>known.get(i)),bad=rows.filter(x=>!x.pass);
 good.push(...rows.filter(x=>x.pass).map(x=>({...x,nt,nu})));
 history.push({nt,nu,rows:rows.length,paid:rows.length-bad.length,remaining:bad.length});
 console.log(JSON.stringify(history.at(-1)),counter);pending=bad.flatMap(v=>[2*v.i,2*v.i+1]);
}
const finest=history.at(-1).nt,units=good.reduce((n,v)=>n+finest/v.nt,0),bounds=good.reduce((v,r)=>outer(v,r.box),init());
const result={identity,history,units,finest,covered:units===finest,remaining:pending,paid_bounds:bounds,
 gram:Math.max(...good.map(r=>r.gram)),cells:good.reduce((n,r)=>n+r.nu,0)};
if((!pending.length)!==result.covered)throw Error('partition');fs.writeFileSync(path.join(work,'final.json'),JSON.stringify(result)+'\n');
console.log(JSON.stringify(result));if(pending.length)process.exitCode=1;
