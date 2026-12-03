"use strict";
/* Reflection-axis positions and their denormalized derivatives on a straight-generator spatial cone. */
function coneAxes(raw,columns,r,hex,nang=1024){
 const R=hex(raw.R_hex),W=hex(raw.W_hex),z0=hex(raw.z_mean_hex),sqrtE=Math.hypot(1,W);
 const xc=raw.x_odd_cos_hex.map(hex),yc=raw.y_odd_sin_hex.map(hex),zc=raw.z_even_cos_hex.map(hex);
 const dmu=new Float64Array(columns.length);let mu=0;
 for(let j=0;j<nang;j++){
  const t=2*Math.PI*j/nang,co=Math.cos(t),si=Math.sin(t);let vx=0,vy=0,vz=0;
  raw.odd.forEach((k,i)=>{vx-=k*xc[i]*Math.sin(k*t);vy+=k*yc[i]*Math.cos(k*t);});
  raw.even.forEach((k,i)=>{vz-=k*zc[i]*Math.sin(k*t);});
  const h=Math.hypot(vx,vy,vz);mu+=h/nang;
  columns.forEach(([type,m],i)=>{
   const q=type==='z'?-m*Math.sin(m*t)*vz:
      Math.cos(m*t)*(-si*vx+co*vy)-m*Math.sin(m*t)*(co*vx+si*vy);
   dmu[i]+=q/(h*nang);
  });
 }
 const cs=k=>[1,0,-1,0][((k%4)+4)%4],sn=k=>[0,1,0,-1][((k%4)+4)%4];
 return [0,1].map(axis=>{
  let G=0,P=0,Xrr=0,Z=0,Zrr=0;
  raw.odd.forEach((k,i)=>{
   const f=axis?sn(k):1,c=axis?yc[i]:xc[i];
   G+=c*f;Xrr-=k*k*c*f;P+=k*(axis?xc[i]*sn(k):yc[i]);
  });
  raw.even.forEach((k,i)=>{const f=cs(axis*k);Z+=f*zc[i];Zrr-=k*k*f*zc[i];});
  const acc=Math.hypot(Xrr,Zrr),F=Xrr/acc,H=Zrr/acc,a=-P*P/(mu*acc),b=-Math.sqrt(sqrtE*sqrtE-a*a);
  if(!(P>0&&b<0))throw Error("Invalid original axis Frenet branch");
  const Vr=a*F+b*H,Vz=a*H-b*F,rho=R*G/mu+(r-R)*Vr,z=z0+R*Z/mu+(r-R)*Vz;
  const As=-Vr/sqrtE,Az=-Vz/sqrtE;
  const gradients=columns.map(([type,k],i)=>{
    const f=cs(k*axis),dg=type==='p'?f:0,dp=dg,ddx=type==='p'?-(1+k*k)*f:0;
    const dz=type==='z'?f:0,ddz=-k*k*dz,dh=dmu[i],dc=F*ddx+H*ddz;
    const da=a*(2*dp/P-dh/mu-dc/acc),db=-a*da/b,dF=(ddx-F*dc)/acc,dH=(ddz-H*dc)/acc;
    const dVr=da*F+a*dF+db*H+b*dH,dVz=da*H+a*dH-db*F-b*dF;
    return [R/mu*(dg-G*dh/mu)+(r-R)*dVr,
      R/mu*(dz-Z*dh/mu)+(r-R)*dVz,(-Az*dVr+As*dVz)/sqrtE];
  });
  return {rho,z,beta:Math.atan2(As,Az),gradients};
 });
}
module.exports={coneAxes};
