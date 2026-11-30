'use strict';
// Reconstruct the selected twelve physical steps of R405, keeping the archived
// field separate from the floating-point optimizer used by the executing host.
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const file=name=>fs.readFileSync(path.join(__dirname,name));
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
function literal(v){const b=Buffer.alloc(8*v.length);v.forEach((q,i)=>b.writeDoubleLE(q,8*i));return hash(b);}
function engine(){
 const raw=file('3f95_r262_spatial_two_component_search.cjs');
 if(hash(raw)!=='3dd98dce46d8ef96b01cee934ef17aa0b27195780a338e889dd7b64dc7084b57')throw Error('R402 search source');
 let code=raw.toString('utf8').split('if(require.main')[0];
 for(const [a,b] of [
  ['N=351','M=12,L=2*M+1,N=27*L'],['h<13','h<L'],['h<=6?h:h-6','h<=M?h:h-M'],['(h>6?','(h>M?'],
  ['k0=g*117+13*j','k0=(9*g+j)*L'],['k<13','k<L'],['l<13','l<L'],['g*117+j*13+l','(9*g+j)*L+l']
 ]){if(code.split(a).length!==2)throw Error('unexpected original basis '+a);code=code.replace(a,b);}
 const m={exports:{}};Function('module',code)(m);return m.exports;
}
function input(){
 const raw=file('3f95_r262_two_shoulder_minimax_successor.py');
 if(hash(raw)!=='c3a1d25e4e66930d50a6593188385853fa9b0806d723329bbdbd6e10de7e6d34')throw Error('R403 parent');
 const vals=JSON.parse(raw.toString().split('CHILD=np.array(')[1].split(',dtype=')[0]).flat(2);
 if(vals.length!==351||literal(vals)!=='06e1b6b6807a25911046d50dcdbde8d1d3d64f8deb57fe78b9cf97c5058e95ea')throw Error('source positions');
 const x=[];for(let i=0;i<27;i++)x.push(...vals.slice(i*13,i*13+7),...Array(6).fill(0),...vals.slice(i*13+7,i*13+13),...Array(6).fill(0));return x;
}
function replay(){
 const M=engine(),a=M.grid(100,179),b=M.grid(88,156,.33,[.5,1]),tau=.0007,cap=3.58;
 let x=input();
 for(const scale of [.25,.125,.125,.125,...Array(8).fill(.0625)]){
  const p=M.all(a,x),q=M.all(b,x),rows=M.rows(a,x,p,cap).concat(M.rows(b,x,q,cap));
  const d=M.direction(rows,Math.max(p.gram,q.gram),tau);
  const y=x.map((v,k)=>v+scale*d[k]),v=M.all(a,y),w=M.all(b,y);
  if(Math.max(v.gram,w.gram)>=Math.max(p.gram,q.gram)||Math.max(v.K,w.K)>=cap)throw Error('unsuccessful actual step');
  x=y;console.log(JSON.stringify({scale,peak:Math.max(v.gram,w.gram),curvature:Math.max(v.K,w.K),field:literal(x)}));
 }
 const h=literal(x),expected='a78af7286864d27f07401aa25c1e22e492a236abdcaec1f11b3c0aaf4e4db041';
 console.log(JSON.stringify({field:h,registered_field:expected,identical:h===expected,controls:x.length}));
 return x;
}
if(require.main===module){const x=replay();if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(x)+'\n',{flag:'wx'});}
module.exports={engine,input,replay};
