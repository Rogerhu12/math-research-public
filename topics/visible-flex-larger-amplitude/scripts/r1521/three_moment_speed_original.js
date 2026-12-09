'use strict';
const pi=Math.PI;
function smooth(x){if(x<=0)return 0;if(x>=1)return 1;return x*x*x*(10+x*(-15+6*x));}
function rise(t,e=.07){
 if(t<=0)return [0,0];if(t>=1)return[1,0];
 if(t>1-e){const g=rise(1-t,e);return[1-g[0],g[1]];}
 if(t<e){let z=t/e;return[e*(z**3-z**4/2)/(1-e),(3*z*z-2*z*z*z)/(1-e)];}
 return[(t-e/2)/(1-e),1/(1-e)];
}
function theta(x,o){
 let v=Math.min(x,1-x),a=rise((v-.025)/o.ramp[0]),b=rise((v-.025-o.ramp[0]-.035)/o.ramp[1]);
 return[-o.T*(o.fraction*a[0]+(1-o.fraction)*b[0]),(x<.5?-1:1)*o.T*(o.fraction*a[1]/o.ramp[0]+(1-o.fraction)*b[1]/o.ramp[1])];
}
function warp(x,o){
 let z=Math.min(x,1-x),sig=x<.5?1:-1;
 let a=smooth((z-.032)/.040)*smooth((.5-z)/.035);
 let peak=o.pulse===0?1:o.pulse===1?1-.90*smooth((z-.22)/.12):o.pulse===2?.05+.95*smooth((z-.14)/.075):1-1.9*smooth((z-.22)/.07);
 return sig*a*peak;
}
function table(o,N){const Z=Array.from({length:N+1},()=>[0,0,0,0,0]);for(let i=0;i<N;i++){
 const x=(i+.5)/N,t=theta(x,o)[0],f=warp(x,o),u=[Math.cos(t),Math.sin(t),f,f*Math.cos(t),f*Math.sin(t)];
 Z[i+1]=Z[i].map((v,j)=>v+u[j]/N);
}
 const at=x=>{if(x<=0)return Z[0];if(x>=1)return Z[N];let i=Math.floor(x*N),d=x*N-i;return Z[i].map((v,j)=>v+(Z[i+1][j]-v)*d);};
 return {end:Z[N],at,inv(s,b){let l=0,h=1,x=s;for(let k=0;k<11;k++){
 let I=at(x)[2],diff=x+b*I-s;if(Math.abs(diff)<1e-13)break;if(diff>0)h=x;else l=x;
 let y=x-diff/(1+b*warp(x,o));x=y>l&&y<h?y:(l+h)/2;
 }return x;}};
}
function calc(o,S,Q,dense){
 const a=table(o,dense?1440:192),sideE=.05,V=1.1981402347355922,R=a.end[0]+o.extend,b=o.side*R,zrim=b*(1+sideE*V),H=zrim-a.end[1];
 let C=Math.max(1/R,1/(b*(1+sideE))),sup=zrim,D=2*Math.max(H,R+b*(1+2*sideE)),mark=0,G=0,areaG=0,minP=1,mn=1,Kneg=0,tag=null,hot=null,quad=0;
 const signals=Array.from({length:Q},(_,j)=>{const q=pi*j/Q,k=o.clock,cc=m=>Math.cos(m*q),ss=m=>Math.sin(m*q);
 return [o.amp*((1-k)*cc(2)+k*cc(6)),o.amp*(-2*(1-k)*ss(2)-6*k*ss(6)),o.amp*(-4*(1-k)*cc(2)-36*k*cc(6))];});
 for(let i=0;i<S;i++){
  const s=(i+.37)/S,ls=[];let As=0,Abar=0,gr=0;
  for(let j=0;j<Q;j++){
   const [b,bq,bqq]=signals[j],x=a.inv(s,b),[c0,z0,I,J0,J1]=a.at(x),[t,k]=theta(x,o),c=Math.cos(t),sn=Math.sin(t),p=c0+b*J0,z=H+z0+b*J1,f=warp(x,o),w=1+b*f;
   const aa=c*J0+sn*J1,nn=-sn*J0+c*J1,F=bq*(aa-I),A=Math.hypot(p,bq*nn),g=A*A+F*F;
   const n0=-p*sn/A,n1=-bq*nn/A,n2=p*c/A;
   // Metric and II on the very same raw (x,q) parameterization. Terms in f' are tangent.
   const er=w*w,fr=w*bq*aa,gg=p*p+bq*bq*(J0*J0+J1*J1),det=w*w*A*A,l=w*k*p/A,m=w*c*n1,
     n=n0*(bqq*J0-p)+2*n1*bq*J0+n2*bqq*J1;
   const h=(l*gg-2*m*fr+n*er)/(2*det),K=(l*n-m*m)/det,curv=Math.abs(h)+Math.sqrt(Math.max(0,h*h-K));
   if(curv>C){C=curv;hot=[s,pi*j/Q,x,curv];}if(K<0)Kneg++;sup=Math.min(sup,n0*p+n2*z);D=Math.max(D,2*Math.hypot(p,z));minP=Math.min(minP,p/s);mn=Math.min(mn,w);
   const ad=(p*c-bq*bq*nn*k*aa/w)/A;
   As+=ad/Q;Abar+=A/Q;gr+=g/Q;
   ls.push({F,A,g,ad,p,z,x});if(dense)quad+=Math.cos(2*pi*j/Q)*p*p*z*n2*A*2*pi/(S*Q);
  }
  let al=ls[0],ar=ls[Q/2],v=Math.hypot(al.p-ar.p,al.z-ar.z);if(v>mark){mark=v;tag=[s,al.p,al.z,ar.p,ar.z];}
  if(!dense)continue;
  const cs=ls.map(v=>(v.ad-v.A*As/Abar)/Abar),jprime=[0];for(let j=1;j<Q;j++)jprime[j]=jprime[j-1]+pi*(cs[j-1]+cs[j])/(2*Q);
  const GG=ls.map(v=>v.g*(Abar/v.A)**2),Gstar=Math.exp(GG.reduce((u,v)=>u+Math.log(v)/Q,0));
  for(let j=0;j<Q;j++){const x=ls[j].F/Math.sqrt(gr),y=ls[j].g/gr-1;G=Math.max(G,(Math.abs(y)+Math.hypot(y,2*x))/2);
   const v=ls[j],d=v.A/Abar,F0=(v.F-v.g*jprime[j]/d)/d/Abar,g=GG[j]/Gstar-1,e=(1+F0*F0)/(1+g)-1;
   areaG=Math.max(areaG,(Math.abs(e+g)+Math.hypot(e-g,2*F0))/2);}
 }
 return {o,C,Dcloud:D,CD:C*D,support:sup,supportRatio:10*sup/D,mark,ratio:mark/D,minRadialRatio:minP,minSpeedFactor:mn,tag,hot,neg:Kneg,threeMoments:a.end.slice(2),rawThree:dense?G:null,areaThree:dense?areaG:null,quad:dense?quad:null};
}
function run(){const pool=[],ramps=[[.12,.20],[.18,.21],[.22,.19],[.14,.30]];for(const T of [.5,.85,1.2,1.55,1.85,2.15])for(const ramp of ramps)for(const fraction of [.18,.38,.60])for(const pulse of [0,1,2,3])for(const amp of [.40,.66,.84,.94])for(const side of [.24,.34])pool.push(calc({T,ramp,fraction,pulse,amp,side,extend:.025,clock:0},24,10,false));
 const loss=x=>Math.max(1,x.CD/10)*Math.max(1,.2/Math.max(.005,x.ratio))*Math.max(1,1/Math.max(.15,x.supportRatio));
 pool.sort((a,b)=>loss(a)-loss(b));const pick=[];for(const x of pool)if(pick.length<12&&!pick.some(y=>y.o.T===x.o.T&&y.o.pulse===x.o.pulse&&y.o.fraction===x.o.fraction))pick.push(x);
 for(const x of pool.filter(x=>x.ratio>.2))if(pick.length<18&&!pick.includes(x))pick.push(x);
 const checked=pick.map(x=>calc(x.o,112,62,true));
 const p=pool.filter(x=>x.CD<=10&&x.supportRatio>=1);console.log(JSON.stringify({total:pool.length,macro:pool.filter(x=>x.ratio>=.2).length,thick:p.length,all:p.filter(x=>x.ratio>=.2).length,thickBest:Math.max(0,...p.map(x=>x.ratio)),maxAny:Math.max(...pool.map(x=>x.ratio)),checked}));}
module.exports={run,calc,table};if(require.main===module)run();