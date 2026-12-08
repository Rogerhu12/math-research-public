'use strict';
const P=require('./threefold_receiver_north'),C=require('./c3_cap_height_band'),D=require('./c3_active_cold');
function setup(M,scut,ncut,o){
 const Q=M.rows[0].e.length,d=M.model.d,n=M.model.n,coords=[],pairs=[];
 const angles=Array.from({length:Q},(_,j)=>2*Math.PI*j/Q),a=angles.map(q=>M.model.angular(q)),cos=angles.map(Math.cos),sin=angles.map(Math.sin);
 const every=Math.max(1,Math.floor(Q/(o.contactAngles||32))),stride=Math.max(1,Math.floor(M.rows.length/(o.contactRings||65))),ring=r=>{for(let j=0;j<Q;j+=every){const p=r.y[j][0];coords.push({x:p,r,j});}};
 M.rows.forEach((r,i)=>{if(i%stride===0||i===M.rows.length-1)ring(r);});
 for(const [p,cut,l,s,H] of [[C.input.N,ncut,1,1,0],[C.input.S,scut,C.input.lambda,-1,C.input.H]]){
 const cap=P.run({C:p[0],b0:p[1],S:cut,Q,steps:o.steps,cloud:true,meshRings:20});
 for(const rr of cap.cloud)for(let j=0;j<Q;j+=every){const x=rr[j];coords.push({x:[l*x[0],l*x[1],H+s*l*x[2]],j});}}
 function feature(ob,i,v){const j=ob.j,b=a[j][i];return [v*(cos[j]*b[0]-sin[j]*b[1]),v*(sin[j]*b[0]+cos[j]*b[1]),v*b[2]];}
 function state(z,ob){const u=ob.x.slice();if(ob.r)for(const [st,f] of ob.r.rad)for(let i=0;i<d-2;i++){const t=feature(ob,i,f*z[st+i]);for(let k=0;k<3;k++)u[k]+=t[k];}return u;}
 function evaluate(z,jac=false){
 const pts=coords.map(p=>state(z,p)),max=D.diameter(pts),id=max.witness.map(x=>pts.indexOf(x)),[a,b]=id.map(i=>coords[i]),u=max.witness[0].map((x,k)=>(x-max.witness[1][k])/max.D);
 const residual=Math.max(0,max.D-o.dTarget),v=jac?new Float64Array(n):null;
 if(jac&&residual>0)for(const [ob,sign] of [[a,1],[b,-1]])if(ob.r)for(const [st,f] of ob.r.rad)for(let i=0;i<d-2;i++){const t=feature(ob,i,f);v[st+i]+=sign*(u[0]*t[0]+u[1]*t[1]+u[2]*t[2]);}
 return {D:max.D,sites:id.map(i=>[coords[i].r?.s??null,coords[i].j]),terms:[{value:residual,scale:1,a:v}],sq:residual**2,max:residual};
 }return {evaluate};
}module.exports={setup};