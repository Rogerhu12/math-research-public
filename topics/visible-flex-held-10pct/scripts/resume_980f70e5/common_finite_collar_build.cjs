"use strict";
const {solve}=require("./common_cap_cartesian_cauchy.cjs");
const {hex}=require("./raw100_inward_height.cjs");
function radii(R,spans){const anchors=[R,.285,.280,.270,.265,.260,.2566],grid=[R];for(let i=1;i<anchors.length;i++){const hi=anchors[i-1],lo=anchors[i],count=Math.ceil((hi-lo)/spans);for(let j=1;j<=count;j++)grid.push(j===count?lo:hi+(lo-hi)*j/count);}return grid;}
function materialProject(x,speed,mu,phase,fft,ks){
 const n=x.length,out=Array.from({length:ks.length},()=>[0,0]),powers=new Float64Array(n).fill(1);
 const factors=ks.map(()=>[1,0]);for(let p=0;p<=8;p++){
  const a=x.map((v,j)=>v*speed[j]/mu*powers[j]),b=new Float64Array(n);fft(a,b,false);
  for(let m=0;m<ks.length;m++){const k=ks[m],[u,v]=factors[m];out[m][0]+=(a[k]*u-b[k]*v)/n;out[m][1]+=(a[k]*v+b[k]*u)/n;factors[m]=[v*k/(p+1),-u*k/(p+1)];}
  for(let j=0;j<n;j++)powers[j]*=phase[j];
 }return out;
}
function collect(raw,geo,opts={}){
 const R=hex(raw.R_hex),knots=radii(R,opts.width||.00045),orders=opts.orders||256,modes=opts.modes||224,nodes=opts.nodes||1024,step=opts.step||.000035;
 function sample({r,N,axis,y,theta,qangle,speed,mu,lat,physical}){
  if(opts.innerOnly && r!==knots.at(-1) && r!==knots.at(-2))return null;
  const [E,q,d]=physical,se=Math.sqrt(E),parity=axis===2?0:1,ks=Array.from({length:1+Math.floor((orders-parity)/2)},(_,k)=>2*k+parity),F=Array.from({length:4},()=>new Float64Array(N));
  for(let j=0;j<N;j++){
   const s=axis<2?theta[j]:0,f=y[j],v=y[N+j],n=-Math.exp(f)/16,L=((n*v)**2+q)/(n*se),t=y[4*N+j],sr=y[3*N+j],w=sr*se;
   F[0][j]=axis===2?y[2*N+j]:0;
   F[1][j]=r*(t-(axis===0?-Math.sin(s):axis===1?Math.cos(s):0));
   F[2][j]=w-(axis===0?Math.cos(s):axis===1?Math.sin(s):0);
   F[3][j]=d/E*w+se*L*y[5*N+j]/r;
  }
  const proj=F.map(data=>materialProject(data,speed,mu,qangle,lat.fft,ks)),J=Array.from({length:3},()=>Array(ks.length).fill(0));
  for(let k=0;k<ks.length;k++){
   const h=ks[k],sig=axis===1?-2:(h?2:1),which=axis===1?1:0;
   J[0][k]=h?(axis===1?2*proj[1][k][0]/h:2*proj[1][k][1]/h):proj[0][k][0];
   J[1][k]=sig*proj[2][k][which];J[2][k]=sig*proj[3][k][which];
  }return J;
 }
 const axes=[0,1,2].map(axis=>solve(raw,geo,{axis,nodes,modes,step,stop:.2566,orders,knots,sample}).records.reverse());
 return {knots:knots.reverse(),axes,orders,modes,nodes,step,field:"Add the material identity horizontal map and add the raw z mean; entries are three physical radial jets of the residual Cartesian map."};
}
module.exports={collect,radii,materialProject};