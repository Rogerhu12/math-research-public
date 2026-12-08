'use strict';
const {step}=require('../three_moment_polar_metric');
function create(input,N=2048){const {alpha,length,w}=input,r0=.88;if(alpha.length!==length.length||alpha.length!==w.length)throw Error('independent layer dimensions');
 let end=0;const joins=length.map((l,j)=>{end+=l;return[end-w[j]/2,end+w[j]/2,(j+1<alpha.length?alpha[j+1]:-1)-alpha[j]];});
 const T=joins.at(-1)[1],dt=T/N;for(let i=0;i<joins.length;i++)if(joins[i][1]<=joins[i][0]||joins[i][0]<(i?joins[i-1][1]:0))throw Error('overlapping transitions');
 function field(t){let a=alpha[0],b=0;for(const [s,e,d] of joins){const [f,g]=step((t-s)/(e-s));a+=d*f;b+=d*g/(e-s);}return [a,b];}
 const rhs=(t,y)=>{const a=field(t)[0],p=Math.tanh(y[0]),r=Math.exp(y[1]);return [a,p,r,r/Math.cosh(y[0])];};
 function adv(t,y,h){if(h===0)return y;const add=(k,u)=>y.map((v,i)=>v+u*k[i]),a=rhs(t,y),b=rhs(t+h/2,add(a,h/2)),c=rhs(t+h/2,add(b,h/2)),d=rhs(t+h,add(c,h));return y.map((v,i)=>v+h*(a[i]+2*b[i]+2*c[i]+d[i])/6);}
 const table=[[0,Math.log(r0),0,0]];for(let i=0;i<N;i++)table.push(adv(dt*i,table[i],dt));
 const [yc,lr,ss,zz]=table[N],rad=Math.exp(lr)*Math.cosh(yc),ca=T+yc,A=Math.exp(-ca)/(2*rad),B=Math.exp(ca)/(2*rad),KT=1/rad**2,rs=Math.tanh(yc),pole=zz+rad*(1+rs),sPole=ss+rad*(Math.PI/2+Math.asin(rs));
 function at(t){if(!(t>=0))throw Error('conformal time');if(t>=T){const b=B*Math.exp(-2*t),p=(b-A)/(b+A),r=Math.exp(-t)/(b+A);return {tau:t,r,p,K:KT,E:0,s:sPole-rad*(Math.PI/2+Math.asin(p)),z:pole-rad*(1+p),K_s:0};}
  const i=Math.min(N-1,Math.floor(t/dt)),[y,l,s,z]=adv(i*dt,table[i],t-i*dt),r=Math.exp(l),p=Math.tanh(y),[a,b]=field(t),inv=(1-p*p)/(r*r),K=-a*inv;
  return {tau:t,r,p,K,E:(1+a)*(1-p*p),s,z,K_s:inv*(-b+2*a*p*(1+a))/r};}
 const last=alpha.findLastIndex(a=>a>0);if(last<0)throw Error('no final saddle');let lo=joins[last][0],hi=joins[last][1];for(let i=0;i<54;i++){let m=(lo+hi)/2;if(field(m)[0]>0)lo=m;else hi=m;}const turn=(lo+hi)/2;
 function disk(t,cut){const tau=t?cut-Math.log(t)/2:Infinity,v=at(tau);let lam,d;if(tau>=T){const b=B*Math.exp(-cut);lam=1/(A*Math.exp(cut)+b*t);d=-b*lam*lam;}else{lam=v.r/Math.sqrt(t);d=lam*(-v.p-1)/(2*t);}return {t,tau,r:v.r,K:v.K,pout:-v.p,lambda:lam,lambda_t:d};}
 return{at,disk,A,B,T,KT,r0,sPole,summary:()=>({zeroK:at(turn),roundStart:at(T),referencePoleZ:pole})};}
module.exports={create};