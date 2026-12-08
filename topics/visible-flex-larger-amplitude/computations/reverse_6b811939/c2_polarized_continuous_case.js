'use strict';
const W=require('./c2_polarized_cubic_fit'),M=require('./c2_polarized_guard_movie'),Q=require('./c2_polarized_trust_exchange'),P=require('./c2_polarized_poles'),R=require('./c2_polarized_cubic_radial'),T=require('./c2_polarized_fulltime_envelope');
function run(emit=()=>{},pre=null){
 const original=pre||M.run(emit,true),a=original.each.map(([u,x])=>[u,x.slice()]),D=original.ret.D0,w=W.word,n=36,j=4,tag=z=>[z.k,z.m,z.l].join('/'),keys=R.modes(n,j,false).map(tag),record=[];
 for(const k of [2,3,4,1,0,5]){const [u,full]=a[k],sub=R.modes(n,j,u===0),ids=sub.map(z=>keys.indexOf(tag(z)));let x=ids.map(i=>full[i]);
 function test(z){const b=W.audit(w,n,j,120,54,u,z,D),p=P.pole(w,n,j,u,z,D,true);return {G:Math.max(b.G,...p.map(t=>t.G)),CD:Math.max(b.CD,...p.map(t=>t.CD)),det:b.minDet,at:b.at,curv:b.curvAt};}
 let best=test(x),rows=[];for(let i=0;i<3;i++){let y=Q.fit(w,n,j,u,x,2,60,26),found=false;for(let f of [1,.5,.25,.125]){const z=x.map((v,h)=>v+f*(y.x[h]-v)),c=test(z);
 if(c.det>0&&c.CD<=Math.max(9.91,best.CD-.01)&&c.G<=best.G*1.002&&(c.G+Math.max(0,c.CD-9.91)<best.G+Math.max(0,best.CD-9.91)-1e-7)){x=z;best=c;found=true;rows.push({f,steps:y.hist.length,...c});break;}}
 if(!found)break;}ids.forEach((id,l)=>a[k][1][id]=x[l]);emit({node:k,rows,best});record.push({node:k,rows,best});}
 let out=T.audit(w,n,j,a,120,54,12);emit(out);return {out,record,each:a};
}
module.exports={run};if(require.main===module)run(z=>console.log(JSON.stringify(z)));