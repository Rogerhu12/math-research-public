'use strict';
// Recompute the second strict metric decrease on the literal R368 lineage.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const K=require('./3f95_short_toroidal_arch_bounds.cjs');
const P=require('./3f95_short_toroidal_incoming_bounds.cjs');
const F=require('./3f95_short_toroidal_fitted_bounds.cjs');
const C=require('./3f95_short_toroidal_correlated_gram.cjs');
const [manifest,packet,work]=process.argv.slice(2);
if(!work)throw Error('Expected R358 manifest, exact 96-span fitted packet, new output directory');
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const mb=fs.readFileSync(manifest),pb=fs.readFileSync(packet),m=JSON.parse(mb),d=JSON.parse(pb);
const donor=fs.readFileSync(path.join(path.dirname(manifest),m.payload_file));
if(hash(mb)!=='7953a3b79fa2f372e34bb7fca033b4b7aaebe7fb72b235f1c3cd17861673531e'||
 hash(pb)!=='b9841f9550467665df4d3f0a946d84224707c78818acdb0281ac601147633498'||
 hash(donor)!=='5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90'||
 d.donor!==hash(donor)||m.payload_sha256!==d.donor||
 d.target!=='a3da69d008d0f6f31853d2bfd80c97c4ae172b3c807f377be13211c364ff0275'||
 d.fitted_archive!=='8ec5e27e9e40e5d7459933f91324b238561410b75c52821f774e4183f71d8a76'||
 d.parent_archive!=='53b95da477c840f5e9a4538b11c4e8d9c918e2a38d2b2c038d0f62a6387b52ce')throw Error('Different literal mathematical input');
const j=m.s.findIndex((s,i)=>s<=d.phys.cut&&m.s[i+1]>d.phys.cut);
if(j<0||m.s[j]!==.7270937500000001||m.s[j+1]!==.732)throw Error('Different inlet span');
const native=donor.subarray(8649*j*8,8649*(j+2)*8),raw=[m.s[j],m.s[j+1]];
for(const a of [0,1])raw.push(Array.from({length:8649},(_,k)=>native.readDoubleLE(8*(8649*a+k))));
const numeric={};
for(const id of ['actual','reference','parent']){
 const vals=d[id].bernstein.flat(3),buf=Buffer.alloc(8*vals.length);
 vals.forEach((x,k)=>buf.writeDoubleLE(x,8*k));numeric[id]=hash(buf);
}
numeric.native=hash(native);
if(JSON.stringify(Object.values(numeric))!==JSON.stringify([
 'cd0dbefab6d449d28a57ba20f6e7aa40c8c4b1b7bb64ed50eb6aba395159b727','a864af779fbde9de8f0cb56090296268837b2b2ffb800adf34deb1ad61e6d9cc',
 'a4b07c674ccc7ec09f268ba5ed8fd48bd7dcde43b130a611ac575e3d96b206f6','4c628c5662c24c0d6c04eb5996d8e81012db7469300b71fc040eef8bf702e01b']))throw Error('Different interval controls or donor two-jet rows');
fs.mkdirSync(work);
const parentLower=.0015030032625606396,goal=.999*parentLower,finest=5120;
let pending=Array.from({length:320},(_,i)=>i),upper=0,lower=0,upperCell=null,lowerCell=null,units=0,cells=0,history=[];
for(let n=320;n<=finest&&pending.length;n*=2){
 const nu=8*n/5,cache=new Map(),prepared=C.bindings(K,P,F,d,raw,d.actual)(n,nu),wrapped=Object.create(K);
 wrapped.prove=(nt,na,kind,inner)=>{inner.domainCache=cache;return K.prove(nt,na,kind,inner)};
 const ledger=path.join(work,'rows-'+n+'.jsonl'),rows=[];
 for(const i of pending){
  const row=C.correlatedLevel(wrapped,()=>prepared,d,n,nu,new Set([i]),goal,1);
  const q={i,upper:row.upper,cell:row.upper_cell,lower:row.lower,witness:row.lower_cell};
  rows.push(q);fs.appendFileSync(ledger,JSON.stringify(q)+'\n');
  if(q.lower>lower){lower=q.lower;lowerCell=[n,nu,...q.witness]}
  if(q.upper<goal&&q.upper>upper){upper=q.upper;upperCell=[n,nu,...q.cell]}
 }
 const paid=rows.filter(v=>v.upper<goal),failed=rows.filter(v=>v.upper>=goal);
 units+=paid.length*finest/n;cells+=paid.length*nu;
 history.push({n,nu,checked:rows.length,paid:paid.length,unpaid:failed.length,paid_max:paid.length?Math.max(...paid.map(q=>q.upper)):null,
  full_max:Math.max(...rows.map(q=>q.upper)),bounds_sha256:hash(fs.readFileSync(ledger))});
 console.log(JSON.stringify(history.at(-1)));pending=failed.flatMap(v=>[2*v.i,2*v.i+1]);
}
if(units!==finest||pending.length||!(upper<parentLower&&lower>0))throw Error('Whole material domain is not paid');
const receipt={schema:'full-torus-fitted-96-same-g-second-directed-decrease-1',packet:hash(pb),target:d.target,parent:d.parent_archive,
 parent_coeff:d.parent_coefficient,parent_lower:parentLower,field:d.fitted_archive,coefficient:d.fitted_coefficient,reference:d.reference_archive,
 reference_coeff:d.reference_coefficient,donor:d.donor,raw_numeric_bytes:numeric,upper,upper_cell:upperCell,lower,lower_cell:lowerCell,
 threshold:goal,units,cells,history};
const out=JSON.stringify(receipt)+'\n';fs.writeFileSync(path.join(work,'final.json'),out);console.log(out.trim(),hash(out));
