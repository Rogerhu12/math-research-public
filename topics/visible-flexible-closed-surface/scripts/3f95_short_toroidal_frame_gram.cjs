'use strict';
// Restartable whole-domain metric cover for a frame-integrated successor of R369.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const K=require('./3f95_short_toroidal_arch_bounds.cjs');
const F=require('./3f95_short_toroidal_fitted_bounds.cjs'),P=require('./3f95_short_toroidal_incoming_bounds.cjs');
const C=require('./3f95_short_toroidal_correlated_gram.cjs');
const [manifest,file,work]=process.argv.slice(2);
const bytes=p=>fs.readFileSync(p),sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const m=JSON.parse(bytes(manifest)),data=JSON.parse(bytes(file)),native=bytes(path.join(path.dirname(manifest),m.payload_file));
const baseline='8ec5e27e9e40e5d7459933f91324b238561410b75c52821f774e4183f71d8a76';
if(sha(bytes(manifest))!=='7953a3b79fa2f372e34bb7fca033b4b7aaebe7fb72b235f1c3cd17861673531e'||
   sha(native)!=='5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90'||
   data.donor!==sha(native)||data.target!=='a3da69d008d0f6f31853d2bfd80c97c4ae172b3c807f377be13211c364ff0275'||
   data.reference_archive!=='ea9ab70077db87f0fec4ad2b83ca194adde3abf8fd40f7ef3a0f34f7ca86c1bd'||
   data.tensor_sum.parent_packet!=='b9841f9550467665df4d3f0a946d84224707c78818acdb0281ac601147633498'||
   data.parent_archive!==baseline||data.tensor_sum.parent!==baseline||
   data.phys.cut!==.7292||data.phys.length!==1.4679531693636219||data.phys.fraction!==.44||
   data.phys.threshold!==12||data.phys.rate!==.6||data.phys.width!==.0001||
   data.phys.reference_coefficients!==data.reference_coefficient||data.kind!=='pairs'||
   data.tensor_sum.increment!==data.fitted_coefficient||data.tensor_sum.update!==data.fitted_archive)throw Error('Different actual parent or metric');
const i0=m.s.findIndex((s,i)=>s<=data.phys.cut&&m.s[i+1]>data.phys.cut);
if(i0<0)throw Error('Missing actual two native rows');
const raw=m.s.slice(i0,i0+2);
for(const a of [i0,i0+1])raw.push(Array.from({length:8649},(_,k)=>native.readDoubleLE(8*(a*8649+k))));
const identity={packet:sha(bytes(file)),field:data.fitted_archive,coefficient:data.fitted_coefficient,parent:baseline,target:data.target,
 reference:data.reference_archive,directional:process.env.ASTRA_TORUS_DIRECTIONAL_GRAM||'0',
 sources:[__filename,...['arch_bounds','incoming_bounds','fitted_bounds','correlated_gram'].map(n=>require.resolve('./3f95_short_toroidal_'+n+'.cjs'))].map(p=>sha(bytes(p)))};
fs.mkdirSync(work,{recursive:true});const id=path.join(work,'identity.json'),line=JSON.stringify(identity);
if(fs.existsSync(id)){if(bytes(id).toString().trim()!==line)throw Error('Different proof configuration')}else fs.writeFileSync(id,line+'\n');
const lower=.0010736036632193208,goal=.001072,den=40960;
let good=0,cells=0,upper=0,point=0,where=null,pending=Array.from({length:320},(_,i)=>i);const history=[];
for(let nt=320;nt<=den&&pending.length;nt*=2){
 const nu=Math.min(32768,nt*8/5),bank=F.fittedAngles(K,nu),fc=Object.create(F);
 fc.fittedSpline=(k,f,l,n,c=false)=>F.fittedSpline(k,f,l,n,c,bank);
 const prep=C.bindings(K,P,fc,data,raw,data.actual)(nt,nu),kc=Object.create(K),cache=new Map();
 kc.prove=(n,a,kind,c)=>{c.domainCache=cache;return K.prove(n,a,kind,c)};
 const ledger=path.join(work,'rows-'+nt+'-'+nu+'.jsonl'),known=new Map();
 if(fs.existsSync(ledger))for(const line of bytes(ledger).toString().trim().split('\n').filter(Boolean)){
  const z=JSON.parse(line);if(known.has(z.i))throw Error('Duplicate row');known.set(z.i,z)
 }
 if([...known.keys()].some(i=>!pending.includes(i)))throw Error('Row outside unpaid partition');
 const failed=[];let paid=0,max=0;
 for(const i of pending){
  let z=known.get(i);
  if(!z){const q=C.correlatedLevel(kc,()=>prep,data,nt,nu,new Set([i]),goal,1);
    if(q.rows!==1||q.paid.length+q.failed.length!==1)throw Error('Row count');
    z={i,u:q.upper,p:q.lower,c:q.lower_cell};fs.appendFileSync(ledger,JSON.stringify(z)+'\n');}
  if(!Number.isFinite(z.u)||!Number.isFinite(z.p)||z.u<z.p||z.p<0)throw Error('Invalid closed row');
  max=Math.max(max,z.u);if(z.p>point){point=z.p;where=[nt,nu,...z.c]}
  if(z.u<goal){paid++;good+=den/nt;cells+=nu;upper=Math.max(upper,z.u)}else failed.push(i)
 }
 const row={nt,nu,rows:pending.length,paid,remaining:failed.length,largest:max,paid_upper:upper};
 history.push(row);console.log(JSON.stringify(row));
 pending=failed.flatMap(i=>[2*i,2*i+1])
}
const complete=good===den;if(complete!==!pending.length)throw Error('Invalid complete cover');
const result={identity,lower,goal,den,good,cells,history,remaining_next_rows:pending,point,where,paid_upper:upper,
 certified_direct_decrease:complete&&upper<lower};
const out=path.join(work,'final.json');fs.writeFileSync(out,JSON.stringify(result)+'\n');
console.log(JSON.stringify({stage:'true_clamped_frame_whole_gram',field:data.fitted_archive,complete,good,den,
 upper:complete?upper:null,point,cells,receipt:sha(bytes(out))}));
if(!complete)process.exitCode=1;
