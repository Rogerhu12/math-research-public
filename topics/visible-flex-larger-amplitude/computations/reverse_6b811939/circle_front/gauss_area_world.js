'use strict';
const tau=2*Math.PI;
function solveAngle(model,x,q,p,b,init){
 const lim=Math.PI/2;let lo=lim*Math.floor(q/lim),hi=lo+lim,t=Math.max(lo,Math.min(hi,init===undefined?q:init)),v;
 for(let j=0;j<30;j++){v=model.coord(x,t,p,b);let f=v.q-q;if(Math.abs(f)<2e-13)break;
 if(f>0)hi=t;else lo=t;let t1=t-f/v.w;t=t1>lo&&t1<hi?t1:(lo+hi)/2;}
 return [t,v];}
function develop(m,p,pre,N=148,Q=128){
 const L=m.bd.span,ub=m.bd.ub,rb=m.bd.rimR,r0=rb/Math.sqrt(1-ub*ub),g=new Float64Array(2*N+1);
 function yn(j){if(j===0)return 0;if(j===N)return 1;const v=1-j/N;return 1-.985*v*v*v-.015*v;}
 function yy(k){return k%2?.5*(yn((k-1)/2)+yn((k+1)/2)):yn(k/2);}
 function rate(y){if(y<2e-8)return 0;const u=1-L*y*y;return 2*L*y*u*(m.lambda(u,p)-1/(1-u*u));}
 for(let k=2*N;k>0;k--){let y=yy(k),h=y-yy(k-1);g[k-1]=g[k]-h*(rate(y)+4*rate(y-h/2)+rate(y-h))/6;}
 const X=Array.from({length:Q},()=>[0,0,0]),E=Array.from({length:Q},()=>[0,0,0]),phi=Array.from({length:Q},(_,j)=>tau*j/Q);
 let seamT=0,seamU=0,seamN=0,seamX=0,shift=0,angular=0,mixed=0,compat=0,support=Infinity,clock=0;let Cworld=0,where=[],minJac=1e6;const cloud=[];
 const field=k=>{const y=yy(k),x=y*y,u=1-L*x,b=m.bands(x,p),scale=r0*Math.exp(g[k]),sr=Math.sqrt(Math.max(0,1-u*u)),r=scale*sr,du=-2*L*y,dy=y===0?Math.sqrt(2*L)*scale:-du*m.lambda(u,p)*r;let F=[],D=[],Us=[],Ts=[],Ns=[],normalRates=[];
 for(let j=0;j<Q;j++){const q=tau*j/Q;let t,v;if(!k){const d=.76*Math.tanh(p[0]);t=Math.atan2((1-d)*Math.sin(q),(1+d)*Math.cos(q));v={z:1,alpha:q-t,w:1,S:0,P:0};}else [t,v]=solveAngle(m,x,q,p,b,phi[j]);phi[j]=t;
 const sn=Math.sqrt(Math.max(0,v.S)),cs=Math.cos(t),ss=Math.sin(t),a=Math.cos(v.alpha),d=Math.sin(v.alpha),n=[sn*cs,sn*ss,v.z],
  U=[a*v.z*cs-d*ss,a*v.z*ss+d*cs,-a*sn],T=[-d*v.z*cs-a*ss,-d*v.z*ss+a*cs,d*sn];
 Us.push(U);Ts.push(T);Ns.push(n);normalRates.push(k&&v.buu!==undefined?[(a*(v.w-v.bpp*v.buu/v.w)/sn-d*sn*v.buu/v.w)/(m.lambda(u,p)*r),(a*v.bpp/sn+d*sn)/v.w]:[0,0]);F.push(U.map(v=>dy*v));D.push(n.map(vv=>k?du*r*v.P*vv/(sn*v.w):0));}
 return {F,D,Us,Ts,Ns,r,normalRates,u};};
 let a=field(0),b,cc;for(let k=1;k<=N;k++){b=field(2*k-1);cc=field(2*k);
 for(let j=0;j<Q;j++)for(let d=0;d<3;d++){X[j][d]+=(a.F[j][d]+4*b.F[j][d]+cc.F[j][d])*(yn(k)-yn(k-1))/6;E[j][d]+=(a.D[j][d]+4*b.D[j][d]+cc.D[j][d])*(yn(k)-yn(k-1))/6;}
 if(k%4===0||k===N){const d1=[];for(let j=0;j<Q;j++){
 const dq=[0,0,0];for(let l=0;l<Q;l++){if(l===j)continue;const diff=j-l,wt=.5*(diff%2?-1:1)/Math.tan(Math.PI*diff/Q);
 for(let d=0;d<3;d++)dq[d]+=wt*X[l][d];}
 d1.push(dq);const r=cc.r,T=cc.Ts[j],U=cc.Us[j];angular=Math.max(angular,Math.abs(dq.reduce((s,x)=>s+x*x,0)/(r*r)-1));
 mixed=Math.max(mixed,Math.abs(dq.reduce((s,x,i)=>s+x*U[i],0)/r));compat=Math.max(compat,Math.hypot(...dq.map((x,i)=>x-r*T[i]-E[j][i]))/r);}
 for(let j=0;j<Q;j++){const dq=d1[j],dd=[0,0,0],r=cc.r,U=cc.Us[j],T=cc.Ts[j],N0=cc.Ns[j];for(let l=0;l<Q;l++){if(l===j)continue;const diff=j-l,wt=.5*(diff%2?-1:1)/Math.tan(Math.PI*diff/Q);for(let d=0;d<3;d++)dd[d]+=wt*d1[l][d];}
 const nn=U.map((_,i)=>U[(i+1)%3]*dq[(i+2)%3]-U[(i+2)%3]*dq[(i+1)%3]),jac=Math.hypot(...nn),n=nn.map(v=>v/jac),dot=(a,b)=>a.reduce((v,x,i)=>v+x*b[i],0),f=dot(U,dq),g=dot(dq,dq),den=g-f*f,L=cc.normalRates[j][0]*dot(N0,n),M=cc.normalRates[j][1]*dot(N0,n)-cc.u*dot(T,n),Kq=-dot(dd,n),mean=(g*L-2*f*M+Kq)/(2*den),kk=(L*Kq-M*M)/den,C=Math.abs(mean)+Math.sqrt(Math.max(0,mean*mean-kk));
 minJac=Math.min(minJac,jac/r);if(C>Cworld){Cworld=C;where=[k,j,k/N,tau*j/Q,mean,kk];}cloud.push([X[j][0]*X[j][0]+X[j][1]*X[j][1],X[j][2],dot(X[j],n),n[2]]);}}
 a=cc;}
 if(pre){const qn=pre.field.n.length,first=pre.field.V;if(qn%Q)throw Error('incompatible rim grids');for(let j=0;j<Q;j++)shift+=(first[12*(j*qn/Q)+2]-X[j][2])/Q;
 for(let j=0;j<Q;j++){const id=12*j*qn/Q,U=cc.Us[j],T=cc.Ts[j],n=cc.Ns[j];let er=0;
 seamX=Math.max(seamX,Math.hypot(...X[j].map((v,i)=>v+(i===2?shift:0)-first[id+i])));
 seamU=Math.max(seamU,Math.hypot(...U.map((v,i)=>v+first[id+3+i])));seamT=Math.max(seamT,Math.hypot(...T.map((v,i)=>v-first[id+6+i])));const ntrue=U.map((_,i)=>{const a=(i+1)%3,b=(i+2)%3;return -first[id+3+a]*first[id+6+b]+first[id+3+b]*first[id+6+a];});seamN=Math.max(seamN,Math.hypot(...n.map((v,i)=>v-ntrue[i])));}}
 let twiceR=2*Math.abs(shift),signedSupport=Infinity;for(const [xy,z,h,n] of cloud){twiceR=Math.max(twiceR,2*Math.sqrt(xy+(z+shift)**2));signedSupport=Math.min(signedSupport,h+shift*n);}return {N,Q,angular,mixed,compat,shift,seamX,seamU,seamT,seamN,Cworld,where,minJac,twiceR,signedSupport};
}
module.exports={solveAngle,develop};