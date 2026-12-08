'use strict';
const P=require('./c3_polar_pair_redesign'),C=require('./c3_local_shape_curvature');
const idx=[0,1,2,59,60,61,62,63,3,4,5,6,7,8,9,10,17,18,20,31,32,35];
const scales=[.13,.05,.14,.08,.045,.06,.05,.35,.075,.075,.075,.075,.075,.075,.075,.075,.06,.06,.06,.06,.06,.06];
function configure(x,y,c,m,r,read,o){
 const A=C.prep(x,read,{Q:64,rad:42,steps:75,dirs:y.dirs}),vectors=[c.z,m.z,r.z].map(z=>z.map((v,i)=>v-y.z[i]));
 for(const [from,to,mode] of [[0,5,0],[3,9,1],[7,13,2],[5,11,0],[9,13,1],[0,8,3]]){
  const v=Array(78).fill(0);for(let i=from;i<to;i++)v[i*6+mode]=.6*Math.sin(Math.PI*(i-from+.5)/(to-from));vectors.push(v);
 }
 let move=null;const key='if(o.capture)o.capture(r.s,L,world);',read2=name=>{
  let src=read(name);if(name!=='c3_finite_pair_rich')return src;if(!src.includes(key)||!src.includes('data.push(k,Math.SQRT2*m)'))throw Error('parent signature');
  return src.replace(key,'if(o.local)o.local(r.s,L,angles,world);'+key)
   .replace('data.push(k,Math.SQRT2*m)','data.push(.40*k,.56*m,3.0*Math.max(0,l-.045))');
 };
 const ev=P.setup({q:o.Q,rad:o.rad,steps:o.steps,N:120,wave:true,local:(s,L,q,w)=>move(s,L,q,w)},read2);
 const decode=a=>{let xs=x.slice();idx.forEach((j,i)=>xs[j]+=scales[i]*a[i]);const zs=y.z.map((v,i)=>v+vectors.reduce((k,z,j)=>k+z[i]*a[idx.length+j],0));return {x:xs,z:zs,dirs:y.dirs};};
 return {decode,n:idx.length+vectors.length,ev:a=>{const p=decode(a);move=A.local(p.z);const v=ev(p.x),w=v.w,r=v.r;r.push(75*Math.max(0,.2038-w.ratio),1.6*Math.max(0,w.CD-9.85),1.4*w.arc,1.6*Math.max(0,w.arc-.055));
 return {r,info:{gram:w.arc,C:w.C,D:w.D,CD:w.CD,mark:w.mark,ratio:w.ratio,hingeGap:v.rel,range:v.waves.map(k=>k.range/k.m)}};}};
}
const dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0);
function fit(x,y,c,m,r,read,o={Q:128,rad:60,steps:130,iters:6}){
 const S=configure(x,y,c,m,r,read,o);let a=Array(S.n).fill(0),v=S.ev(a),cost=dot(v.r,v.r),initial=v.info,logs=[],damp=.025;
 for(let it=0;it<o.iters;it++){let J=[];
  for(let j=0;j<S.n;j++){const b=a.slice(),h=.000015;b[j]+=h;const t=S.ev(b).r;J.push(t.map((u,i)=>(u-v.r[i])/h));}
  const H=J.map(u=>J.map(w=>dot(u,w))),gg=J.map(u=>-dot(u,v.r));let hit=false;
  for(let k=0;k<5&&!hit;k++){const dd=C.solve(H.map((row,i)=>row.map((u,j)=>u+(i===j?damp*(.025+u):0))),gg.slice());for(let f of [1,.5,.25,.125,.0625]){
   const b=a.map((u,i)=>u+f*dd[i]);if(Math.max(...b.map(Math.abs))>2.5)continue;try{const nv=S.ev(b),cost1=dot(nv.r,nv.r);
    if(cost1<cost*(1-1e-10)&&nv.info.ratio>.2013&&nv.info.CD<10.04){a=b;v=nv;cost=cost1;logs.push({it,cost,...nv.info});damp=Math.max(.00012,damp*.58);hit=true;break;}
   }catch(e){if(!/hoop|chart|positive/.test(String(e)))throw e;}
  }if(!hit)damp*=4;}if(!hit)break;
 }return {a,...S.decode(a),initial,logs};
}
module.exports={configure,fit};