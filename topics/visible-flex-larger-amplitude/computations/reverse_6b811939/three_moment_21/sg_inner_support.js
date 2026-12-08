'use strict';
const C=require('./d2_sg_closed'),D=require('./ellipse_closed_xyz'),S=require('./d2_sg_lightcone');
function normals(cfg,x,N,Q,provider=null){
 const p=D.plan(provider?provider({...cfg,N,Q}):C.makeProvider({...cfg,N,Q},S.ellipseControls())),z=[],count=[p.N,Q];let R=0,minArea=Infinity;
 for(let i=0;i<p.N;i++)for(let k=0;k<=Q;k++){
  const X=p.rows[i][k][0].slice(),V=p.rows[i][k][1].slice(),U=p.rows[i][k][2].slice();
  for(const e of p.dirs[i]){const a=e.ax,b=p.ang[k][a][e.j],u=x[e.id];X[a]+=u*e.d[0]*b[0];V[a]+=u*e.d[1]*b[0];U[a]+=u*e.d[0]*b[1];}
  const b=[U[1]*V[2]-U[2]*V[1],U[2]*V[0]-U[0]*V[2],U[0]*V[1]-U[1]*V[0]],v=Math.hypot(...b);if(!(v>0))throw Error('nonimmersed');
  minArea=Math.min(minArea,v);R=Math.max(R,Math.hypot(...X));z.push([X,b.map(t=>t/v)]);
 }return {z,R,count,minArea};
}
function weights(cloud,tau){
 const z=cloud.map(([x,n])=>x.map((x,i)=>n[i]*(x-tau*n[i])));
 function clip(poly,a,b,c){const out=[];if(!poly.length)return out;let p=poly.at(-1),e=a*p[0]+b*p[1]+c;
  for(const q of poly){let f=a*q[0]+b*q[1]+c;if((e>0)!==(f>0)){const t=e/(e-f);out.push(p.map((v,i)=>v+t*(q[i]-v)));}if(f>=0)out.push(q);p=q;e=f;}return out;}
 let last,lo=-2,hi=2;
 for(let st=0;st<38;st++){let mid=(lo+hi)/2,poly=[[.001,.001],[2.998,.001],[.001,2.998]];
  for(const [a,b,c] of z){poly=clip(poly,a-c,b-c,3*c-mid);if(!poly.length)break;}
  if(poly.length){lo=mid;last=poly[0];}else hi=mid;}
 const A=[...last,3-last[0]-last[1]];let normalized=Infinity,margin=Infinity;
 for(const [x,n] of cloud){let v=0,d=0;for(let j=0;j<3;j++){v+=A[j]*x[j]*n[j];d+=A[j]*n[j]**2;}normalized=Math.min(normalized,v/d);margin=Math.min(margin,v-tau*d);}
 return {A,margin,normalized};
}
module.exports={normals,weights};if(require.main===module){const fs=require('fs'),w=JSON.parse(fs.readFileSync(process.argv[2])),cfg={...w.cfg,sgN:8192,sgStep:.0009},r=normals(cfg,w.x,420,124,require('./sg_three_world').provider);console.log(JSON.stringify({D:2*r.R,stations:r.count,tau:.2803,...weights(r.z,.2803)}));}
