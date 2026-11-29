'use strict';
// Continue the complete R365 geometric predicates for a single immutable fitted field.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const K=require('./3f95_short_toroidal_arch_bounds.cjs'),P=require('./3f95_short_toroidal_incoming_bounds.cjs'),
 F=require('./3f95_short_toroidal_fitted_bounds.cjs'),C=require('./3f95_short_toroidal_curvature_residual.cjs');
const [manifest,packet,work,prior='-',levelText='5',capText='16384']=process.argv.slice(2);
if(!work)throw Error('Usage: manifest.json fitted-packet.json workdir old-cover.json|- [levels [max-angular]]');
const read=p=>fs.readFileSync(p),hash=b=>crypto.createHash('sha256').update(b).digest('hex'),sha=p=>hash(read(p));
const rec=JSON.parse(read(manifest)),data=JSON.parse(read(packet)),bytes=read(path.join(path.dirname(manifest),rec.payload_file));
const levels=Number(levelText),cap=Number(capText);if(!Number.isInteger(levels)||levels<1||levels>9||!Number.isInteger(cap)||cap<512||cap>32768||(cap&(cap-1)))throw Error('Invalid refinements');
const Kfiles=['arch_bounds','incoming_bounds','fitted_bounds','curvature_residual'].map(q=>sha(require.resolve('./3f95_short_toroidal_'+q+'.cjs')));
if(sha(manifest)!=='7953a3b79fa2f372e34bb7fca033b4b7aaebe7fb72b235f1c3cd17861673531e'||
 hash(bytes)!=='5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90'||data.donor!==rec.payload_sha256||data.donor!==hash(bytes)||
 data.schema!=='real-torus-fit-and-frozen-reference-bernstein-v1'||data.phys.cut!==.7292||data.phys.length!==1.4679531693636219||
 data.phys.fraction!==.44||data.phys.threshold!==12||data.phys.rate!==.6||data.phys.width!==.0001||data.phys.reference_coefficients!==data.reference_coefficient)throw Error('Original physical source changed');
const j=rec.s.findIndex((v,i)=>v<=data.phys.cut&&rec.s[i+1]>data.phys.cut),raw=rec.s.slice(j,j+2);
for(const i of [j,j+1])raw.push(Array.from({length:8649},(_,k)=>bytes.readDoubleLE((8649*i+k)*8)));
const names=['area','rho','z','W','norm','mixed','sylvester','offset'];
const init=()=>[Infinity,Infinity,Infinity,Infinity,0,0,Infinity,0],outer=(a,b)=>a.map((x,k)=>(k===4||k===5||k===7?Math.max:Math.min)(x,b[k]));
const passes=v=>v.every(Number.isFinite)&&v[0]>.015&&v[1]>.115&&v[2]>.348&&v[3]>.115&&v[4]<1.879&&v[5]<3.759&&v[6]>0&&v[7]<1;
const identity={packet:sha(packet),donor:data.donor,target:data.target,actual:data.fitted_archive,coefficient:data.fitted_coefficient,
 reference:data.reference_archive,kind:data.kind,source:sha(__filename),kernels:Kfiles,prior:prior==='-'?null:sha(prior),cap};
fs.mkdirSync(work,{recursive:true});const idfile=path.join(work,'identity.json'),line=JSON.stringify(identity);
if(fs.existsSync(idfile)){if(read(idfile).toString().trim()!==line)throw Error('Partial computation changed')}else fs.writeFileSync(idfile,line+'\n');
let nt=320,nu=512,pending=Array.from({length:nt},(_,i)=>i),priorUnits=0,priorDen=nt,priorBounds=null,priorCells=0;
if(prior!=='-'){
 const r=JSON.parse(read(prior)),historic=['0bc01c45f1adbcfa5e77ac2564812d2e773e09717c4d22c01811709c4c51f074','26b6c4401750d26c75b16eae1c8980c971df2c650a2e44cbd11fcb315746019d'].includes(identity.prior);
 if(!historic&&(r.arch!==Kfiles[0]||r.incoming!==Kfiles[1]||r.source!==Kfiles[2]))throw Error('Unrecognized prior consumer');
 if(r.schema!=='physical-torus-fixed-g-fitted-directed-cover-v1'||r.donor!==data.donor||r.packet!==identity.packet||r.target!==data.target||r.field!==data.fitted_archive||
 r.coefficient!==data.fitted_coefficient||r.reference!==data.reference_archive||r.kind!==data.kind||!r.history.length)throw Error('Prior receipt on another physical surface');
 priorBounds=names.map(k=>r.paid_bounds[k]);if(!passes(priorBounds))throw Error('Prior paid cells fail geometric gates');
 priorDen=r.total_finest_units;priorUnits=r.covered_finest_units;priorCells=r.paid_cells;
 let expected=null,units=0;
 for(const [k,h] of r.history.entries()){
  if(k&&(h.nt!==2*r.history[k-1].nt||h.nu!==2*r.history[k-1].nu))throw Error('Prior dyadic refinement gap');
  if(!expected)expected=Array.from({length:h.nt},(_,i)=>i);
  const failed=new Set(h.unresolved);if(failed.size!==h.unresolved.length||h.checked_rows!==expected.length||h.paid_rows+h.unresolved.length!==h.checked_rows||h.unresolved.some(i=>!Number.isInteger(i)||!expected.includes(i)))throw Error('Prior partition mismatch');
  units+=h.paid_rows*priorDen/h.nt;expected=h.unresolved.flatMap(i=>[2*i,2*i+1]);
 }
 const last=r.history.at(-1);if(units!==priorUnits||JSON.stringify(r.unresolved_next_rows)!==JSON.stringify(expected)||priorDen!==last.nt||units+last.unresolved.length!==priorDen)throw Error('Prior coverage mismatch');
 nt=2*last.nt;nu=Math.min(cap,2*last.nu);pending=expected;
}
let good=[],history=[];
for(let level=0;level<levels&&pending.length;level++,nt*=2,nu=Math.min(cap,2*nu)){
 const cache=new Map(),native=P.prefixProvider(K,raw,data.phys.cut,{...data.phys,nu},data.kind),bs=F.fittedSpline(K,data.actual,data.phys.length,nu);
 function act(i,n){const d=native(i,n,nu),q=bs(i,n);return d?q.map((v,k)=>v.map((a,b)=>a.map((z,j)=>K.add(z,d[k][b][j])))):q}
 const kind=data.kind==='pairs'?{p:data.actual.shape[0],q:data.actual.shape[1]}:data.actual.shape[0];
 const file=path.join(work,'rows-'+nt+'-'+nu+'.jsonl'),known=new Map();
 if(fs.existsSync(file))for(const l of read(file).toString().trim().split('\n').filter(Boolean)){const v=JSON.parse(l);if(known.has(v.i))throw Error('duplicate row');known.set(v.i,v)}
 for(const i of pending){if(known.has(i))continue;
  const ids=new Set([i]);act.onlyRows=ids;act.domainCache=cache;
  let box=init(),pass=true,cells=0,lastJ;act.jetCell=(r,j,J)=>{lastJ=J};
  act.inspect=(r,j,v)=>{if(r!==i)throw Error('radial row');cells++;if(!v){pass=false;return}
   if(!(v[6]>0))v[6]=Math.max(v[6],C.sylvester(K,lastJ));box=outer(box,v);pass=pass&&passes(v)};
  K.prove(nt,nu,kind,act);if(cells!==nu)throw Error('angular coverage');
  const row={i,pass,box};known.set(i,row);fs.appendFileSync(file,JSON.stringify(row)+'\n');
 }
 const rows=pending.map(i=>known.get(i)),bad=rows.filter(q=>!q.pass),paid=rows.filter(q=>q.pass);
 if(paid.some(q=>!passes(q.box))||rows.some(q=>!pending.includes(q.i)))throw Error('bad partial row');
 good.push(...paid.map(q=>({...q,nt,nu})));history.push({nt,nu,rows:rows.length,paid:paid.length,remaining:bad.length});
 console.log(JSON.stringify(history.at(-1)));pending=bad.flatMap(v=>[2*v.i,2*v.i+1]);
}
const finest=history.at(-1)?.nt||priorDen,units=good.reduce((n,v)=>n+finest/v.nt,priorUnits*finest/priorDen);
const bounds=good.reduce((v,r)=>outer(v,r.box),priorBounds||init()),complete=units===finest;
if((!pending.length)!==complete)throw Error('final partition');
const out={identity,priorUnits,priorDen,history,units,finest,geometry_complete:complete,paid_bounds:Object.fromEntries(names.map((k,i)=>[k,bounds[i]])),
 paid_cells:good.reduce((n,r)=>n+r.nu,priorCells),unresolved_next_rows:pending};
const output=path.join(work,'final.json');fs.writeFileSync(output,JSON.stringify(out)+'\n');
console.log(JSON.stringify({stage:'fitted_torus_complete_geometry_successor',...out,unresolved_next_rows:pending.length,receipt:sha(output)}));
if(!complete)process.exitCode=1;
