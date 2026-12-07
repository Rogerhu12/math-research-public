'use strict';
// Shoulder advances from the exact disk outwards in physical unit arclength.
// Q=r*n, P=r*II(d_s,d_q/r). The scalar K is selected once per whole circle.
function controlledShoulder(A,d,b,o={}){
 const j=o.j||5,N=o.q||Math.max(48,8*j),ns=o.steps||88,E=b.E,dq=2*Math.PI/N;
 const C=Array.from({length:j+1},(_,k)=>Float64Array.from({length:N},(_,a)=>Math.cos(2*k*a*dq))),S=C.map((_,k)=>Float64Array.from({length:N},(_,a)=>Math.sin(2*k*a*dq)));
 const n=2*j+1,L0=n+8,cc=b.ctrl,limit=b.bound||3.48,ell=d.k/(d.r*d.r),h=E/ns,margin=o.margin||.008;
 const rays=b.rays||(()=>{let y=[0,0,0,0,0,0],cap=d.cap(),h=1/256;for(let i=0;i<256;i++){const k=t=>{let a=cap.coeff(t),s=cap.metric(t);return [s*a.reduce((v,t)=>v+t[0],0),s*a.reduce((v,t,i)=>v+(i%2?-1:1)*t[0],0),s];},a=k(i*h),c=k((i+.5)*h),f=k((i+1)*h);for(let g=0;g<2;g++){const th=y[g],m=th+h*(5*a[g]+8*c[g]-f[g])/24,T=th+h*(a[g]+4*c[g]+f[g])/6;y[2+g]+=h*(a[2]*Math.cos(th)+4*c[2]*Math.cos(m)+f[2]*Math.cos(T))/6;y[4+g]+=h*(a[2]*Math.sin(th)+4*c[2]*Math.sin(m)+f[2]*Math.sin(T))/6;y[g]=T;}}return y;})();
 const y=new Float64Array(L0);y[0]=d.n[0];for(let m=1;m<=j;m++){y[m]=d.n[m]||0;y[j+m]=d.m[m-1]||0;}y[n]=d.r;y[n+1]=d.p;y.set(rays,n+2);
 if(o.initial)y.set(o.initial);const rows=[],sample={C:0,minQ:20,minSpan:20};function F(x,y,check=false){
 const r=y[n],p=y[n+1];if(!(r>.10&&Number.isFinite(p)))throw Error('shoulder profile');let lo=-100,hi=100;const Q=new Float64Array(N),P=Q.slice(),ss=Q.slice(),qq=Q.slice(),qa=Q.slice();let qmin=20;
 for(let a=0;a<N;a++){let q=y[0],v=0;for(let k=1;k<=j;k++){q+=y[k]*C[k][a];v+=y[j+k]*S[k][a];}qmin=Math.min(qmin,q);if(!(q>.009))throw Error('hoop zero');Q[a]=q;P[a]=v;const nc=q/r,m=v/r;if(!o.targetK&&nc>=limit-.00001)throw Error('hoop curvature bound');lo=Math.max(lo,-limit*nc-limit*m*m/(limit+nc));hi=Math.min(hi,limit*nc-limit*m*m/(limit-nc));}
 if(!o.targetK&&!(hi>=lo+.00001))throw Error('empty curvature interval');let v=0;for(let k=0;k<cc.length;k++)v+=cc[k]*Math.cos(k*Math.PI*x);let u=.5+(.5-margin)*Math.tanh(v),K=lo+(hi-lo)*u,Kb=K,join=Math.min(1,x/(b.ramp||.10)),smooth=join**3*(10+join*(-15+6*join));K=o.targetK?o.targetK(x):(1-smooth)*(o.initialK??ell)+smooth*K;if(!o.targetK&&b.endK!==undefined){const z=Math.max(0,Math.min(1,(x-1+(b.endFraction||.15))/(b.endFraction||.15))),v=z**3*(10+z*(-15+6*z));K=(1-v)*K+v*Math.max(lo+1e-6,Math.min(hi-1e-6,b.endK));}const kk=K*r*r,a0=new Float64Array(L0),L=new Float64Array(j+1);
 for(let a=0;a<N;a++){const l=(kk+P[a]*P[a])/Q[a];for(let k=0;k<=j;k++)L[k]+=(k?2:1)*l*C[k][a]/N;if(check)sample.C=Math.max(sample.C,(Math.abs((l+Q[a])/2)+Math.hypot((l-Q[a])/2,P[a]))/r);}
 for(let k=0;k<=j;k++){a0[k]=((k?2*k*y[j+k]:0)+p*L[k])/r;if(k)a0[j+k]=(-2*k*L[k]-p*y[j+k])/r;}a0[n]=p;a0[n+1]=-r*K;
 for(let k=0;k<2;k++){const th=y[n+2+k];a0[n+2+k]=kk/(r*Q[k*N/4]);a0[n+4+k]=Math.cos(th);a0[n+6+k]=Math.sin(th);}
 if(check){sample.minQ=Math.min(sample.minQ,qmin);sample.minSpan=Math.min(sample.minSpan,hi-lo);if(o.keep)rows.push({s:x*E,K,lo,hi,y:Array.from(y)});}
 return a0;
 }
 let z=y;for(let i=0;i<ns;i++){const x=i/ns,m=(i+.5)/ns,e=(i+1)/ns,a=F(x,z,true),bb=F(m,z.map((v,k)=>v+h*a[k]/2)),c=F(m,z.map((v,k)=>v+h*bb[k]/2)),dd=F(e,z.map((v,k)=>v+h*c[k]));z=z.map((v,k)=>v+h*(a[k]+2*bb[k]+2*c[k]+dd[k])/6);}F(1,z,true);
 const p=z[n+1],m=Array.from(z.slice(j+1,n)),v=[p,...m,z[n+2]-Math.PI/2,z[n+3]-Math.PI/2,z[n+6]-z[n+7]],lambda=d.n[0]/(d.r*d.gamma);return {v,m,mean:z[0]-1,p,C:sample.C,minQ:sample.minQ,minSpan:sample.minSpan,tip:Array.from(z.slice(n)),initial:rays,rows};}
module.exports={controlledShoulder};
