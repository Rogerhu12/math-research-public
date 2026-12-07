'use strict';
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
const sub=(a,b,f)=>[a[0]-f*b[0],a[1]-f*b[1],a[2]-f*b[2]];
const scale=(a,k)=>[a[0]*k,a[1]*k,a[2]*k];
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const add=(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]];
function ringRows(points,build){
 const q=points.length,n=build?points[0].basis.length:0, rows=[],mean=new Float64Array(5),grad=Array.from({length:n},()=>new Float64Array(5));
 for(const y of points){
  const [,S,V,A,B,D]=y.P,v=Math.sqrt(dot(V,V)),iv=1/v,T=scale(V,iv),vs=dot(T,B),vq=dot(T,D);
  const Ts=scale(sub(B,T,vs),iv),Tq=scale(sub(D,T,vq),iv),c=dot(S,T),cs=dot(A,T)+dot(S,Ts),H=dot(S,S)-c*c,Hs=2*(dot(S,A)-c*cs);
  const W=cross(S,V),jac=Math.sqrt(dot(W,W)),N=scale(W,1/jac),l=dot(N,A),m=dot(N,B),u=dot(N,D),K=(l*u-m*m)/(jac*jac);
  const rs2=dot(Ts,Ts)*v-dot(Tq,A),mvals=[v,vs,rs2,H*v,Hs*v+H*vs],dK=[];
  for(let i=0;i<5;i++)mean[i]+=mvals[i]/q;
  for(let j=0;j<n;j++){
   const [,s,t,a,b,d]=y.basis[j],dv=dot(T,t),dt=scale(sub(t,T,dv),iv),dvs=dot(dt,B)+dot(T,b),dvq=dot(dt,D)+dot(T,d);
   const dts=scale(sub(sub(sub(b,dt,vs),T,dvs),Ts,dv),iv),dtq=scale(sub(sub(sub(d,dt,vq),T,dvq),Tq,dv),iv);
   const dc=dot(s,T)+dot(S,dt),dcs=dot(a,T)+dot(A,dt)+dot(s,Ts)+dot(S,dts),dH=2*(dot(S,s)-c*dc),dHs=2*(dot(s,A)+dot(S,a)-dc*cs-c*dcs);
   const dw=add(cross(s,V),cross(S,t)),dj=dot(N,dw),dn=scale(sub(dw,N,dj),1/jac);
   const dl=dot(dn,A)+dot(N,a),dm=dot(dn,B)+dot(N,b),du=dot(dn,D)+dot(N,d);
   dK.push((dl*u+l*du-2*m*dm)/(jac*jac)-2*K*dj/jac);
   const ds2=2*v*dot(Ts,dts)+dv*dot(Ts,Ts)-dot(dtq,A)-dot(Tq,a);
   const vals=[dv,dvs,ds2,dH*v+H*dv,dHs*v+Hs*dv+dH*vs+H*dvs];for(let i=0;i<5;i++)grad[j][i]+=vals[i]/q;
  }
  rows.push({K,dK});
 }
 const [r,rp,rpp,V,Vs]=mean,A=V/r,As=(Vs-A*rp)/r,k0=-rpp/(A*r)+rp*As/(2*A*A*r);
 const dk0=grad.map(([dr,dp,dpp,dV,dVs])=>{const da=(dV-A*dr)/r,das=(dVs-da*rp-A*dp-As*dr)/r;
  return -dpp/(A*r)+rpp/(A*r)*(da/A+dr/r)+(dp*As+rp*das)/(2*A*A*r)-rp*As/(2*A*A*r)*(2*da/A+dr/r);});
 return {r,k0,rows:rows.map(z=>({physical:z.K,err:z.K-k0,d:z.dK.map((v,i)=>v-dk0[i])}))};
}
module.exports={ringRows};
