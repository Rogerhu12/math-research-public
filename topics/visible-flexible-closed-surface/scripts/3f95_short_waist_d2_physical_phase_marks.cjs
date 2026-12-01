'use strict';
const TAU=2*Math.PI,R0=1.01,W=.003;
const upper=[0,TAU/3,2*TAU/3],lower=[0];
function marker(radius,theta,upperSide,gradientOnly=false){
 const out=Array(6).fill(0);if(radius<=R0-W||radius>=R0+W)return out;
 const list=upperSide?upper:lower;
 for(let k=0;k<list.length;k++){
  const d=theta-list[k],c=Math.cos(d),s=Math.sin(d),x=radius-R0*c,y=R0*s,
   b=(x*x+y*y)/(W*W);if(b>=1||b===0)continue;
  const power=1+(upperSide?k+1:4)/12,v=1-b,am=1e-7;
  const H=am*b**power*v**6,H1=am*(power*b**(power-1)*v**6-6*b**power*v**5);
  const rq=2*x/W**2,uq=2*radius*R0*s/W**2;
  out[0]+=H;out[1]+=H1*rq;out[2]+=H1*uq;
  if(!gradientOnly){
   const H2=am*(power*(power-1)*b**(power-2)*v**6-12*power*b**(power-1)*v**5+30*b**power*v**4);
   out[3]+=H2*rq*rq+2*H1/W**2;
   out[4]+=H2*rq*uq+2*H1*R0*s/W**2;
   out[5]+=H2*uq*uq+2*H1*radius*R0*c/W**2;
  }
 }
 return out;
}
function angles(n,offset,h){
 const regular=Array.from({length:n},(_,i)=>TAU*(i+offset)/n);
 for(const side of [false,true])for(const center of (side?upper:lower))
  for(const d of [-.0023,-.0009,0,.0009,.0023])
   regular.push(((center-h+(side?Math.PI:0)+d)%TAU+TAU)%TAU);
 return [...new Set(regular)].sort((a,b)=>a-b);
}
function radial(base){
 const add=[-.0023,-.0012,-.00045,0,.00045,.0012,.0023].map(x=>(.01+x)/.12);
 return {...base,4:[...new Set([...(base[4]??[]),...add])]};
}
function copies(site,x,h,materialQ,materialU,flatQ,f){
 const r=1+.12*site.t,rm=1+materialQ-flatQ,all=[];
 for(const up of [false,true]){
  const arg=h-(up?Math.PI:0);
  const B=site.j===4?marker(r,site.u+arg,up):Array(6).fill(0);
  const T=marker(rm,materialU+arg,up,true),active=B.some(v=>v!==0)||T[1]!==0||T[2]!==0;
  if(!active){if(!all.some(z=>!z.active))all.push({site,x,active:false});continue;}
  const y=x.slice(),sg=up?-1:1;
  for(let a=0;a<6;a++)y[3*a+2]+=sg*B[a];
  // Multiply the two existing whitened columns on the right by the
  // inverse square root of I + w w^T on the marked target tangent plane.
  const a=T[1],b=T[2]/f,N=Math.hypot(1,a,b),z=1/(N*(N+1)),
   A=1-z*a*a,C=1-z*b*b,F=-z*a*b,[i0,i1,i2,i3]=site.iv;
  all.push({site:{...site,side:up?'upper':'lower',iv:[i0*A+i1*F,i0*F+i1*C,i2*A+i3*F,i2*F+i3*C]},x:y,active:true});
 }
 return all;
}
function blend(rows,h){
 if(h<0||h>Math.PI/2||rows.length<2)throw Error('invalid temporal interpolation');
 const t=h*(2/Math.PI)*(rows.length-1),i=Math.min(rows.length-2,Math.floor(t)),x=t-i,
   z=x*x*x*(10+x*(-15+6*x));return rows[i].map((a,k)=>a+z*(rows[i+1][k]-a));
}
module.exports={angles,radial,copies,marker,blend};
