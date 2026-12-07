'use strict';
/** Frozen overhanging radial metric and Cartesian audit of its regular positive spin-2 cap.
 * The north input is the independently produced JSON {R,p,K,m,n,frame}. Missing prescribed
 * nonconstant n cosine coefficients above the supplied bandwidth are exact zeros.
 * Run from the computations directory: node south_two_peak.js north.json
 * To screen the generating radial candidates again: node south_two_peak.js north.json --search
 */
const {makeSpin}=require('../reverse_6b811939/r389_inner_m_disk');
const {auditCase}=require('./south_cap_probe');
const {denseCartesian}=require('./south_cap_dense');

function capMetric(R,p,K,ctrl){
 const d=ctrl.weights.length,be=K*R*R/2,total=(d+1)*(1-p)-be,coeff=ctrl.weights.map(z=>z*total/ctrl.weights.reduce((a,b)=>a+b)).concat(be),zs=[],ds=[],integ=[0],nn=d+1;let s=0;for(let i=0;i<=d;i++){s+=coeff[i];zs.push(s/(i+1));integ.push(integ.at(-1)+zs[i]/nn);if(i)ds.push(d*(zs[i]-zs[i-1]));}
 function B(x,v){if(x===0)return v[0];if(x===1)return v.at(-1);let d=v.length-1,sum=0;if(x<.5){let p=(1-x)**d;for(let j=0;j<=d;j++){sum+=p*v[j];p*=((d-j)/(j+1))*x/(1-x)}}else{let p=x**d;for(let j=d;j>=0;j--){sum+=p*v[j];p*=((j)/(d-j+1))*(1-x)/x}}return sum}
 return t=>{let z=B(t,zs),dz=B(t,ds),s=B(t,integ),w=B(t,coeff),lam=R*Math.exp((integ[nn]-s)/2),p=1-t*z,kk=2*w/lam**2,Rt=Math.sqrt(z*(2-t*z));if(!(Rt>0&&kk>0))throw Error('density degenerate');let n=Rt/lam;return [lam,p,-z,kk,(kk/n+n)/2,(2*dz+z*z)/(2*lam*Rt)];};
}

function linearImpedance(metric,N=250){
 let ymin=-10,dy=-ymin/N,q=[1,1,0],C=0,kmin=Infinity,maxRadius=0,depth=0;
 function geometry(y){let x=Math.exp(y),[L,p,pm,K]=metric(x*x),r=x*L,n=Math.sqrt(-pm*(1+p))/L,h=K/(n*n);C=Math.max(C,n,K/n);kmin=Math.min(kmin,K);maxRadius=Math.max(maxRadius,r);return {x,L,p,K,n,h,r};}
 function rhs(z,g){let [a,b,e]=z,{h,p,n}=g;return [2*(h-a*a)+p*a*(h-1),4*(h-b*b)+p*b*(h-1),(-4*b-4*a+2*p*h)*e-(4+p*b)*(h-a*a)/(2*n)];}
 function plus(a,b,t){return a.map((v,j)=>v+t*b[j])}
 let A=geometry(ymin);
 for(let j=0;j<N;j++){let y=ymin+j*dy,B=geometry(y+.5*dy),D=geometry(y+dy),a=rhs(q,A),b=rhs(plus(q,a,dy/2),B),c=rhs(plus(q,b,dy/2),B),d=rhs(plus(q,c,dy),D);q=q.map((v,k)=>v+dy*(a[k]+2*b[k]+2*c[k]+d[k])/6);depth+=dy*(A.r*Math.sqrt(Math.max(0,1-A.p*A.p))+4*B.r*Math.sqrt(Math.max(0,1-B.p*B.p))+D.r*Math.sqrt(Math.max(0,1-D.p*D.p)))/6;A=D;}
 return {L2:q[0],L4:q[1],H:q[2],C,kmin,maxRadius,depth};
}

const parameters=[18,1.517559256637469,.2724740160442889,5.27081043983344,.1701293927198276,.8521610462001991,1.4072403632570056,.023604594640899448,.6738545300904661];
function density(p){
 const [D,e0,c1,A1,w1,c2,A2,w2,slope]=p;
 return Array.from({length:D},(_,i)=>{let t=i/D;
   return Math.exp(e0*(1-t)**3+slope*t+A1*Math.exp(-.5*((t-c1)/w1)**2)+A2*Math.exp(-.5*((t-c2)/w2)**2));});
}
function search(w,count=6800){
 let seed=0xeba12340;function random(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)/4294967296;}
 let list=[];
 for(let i=0;i<count;i++){
   let p=[i%2?18:28,-6+9*random(),.27+.4*random(),1+5.5*random(),.055+.23*random(),.77+.205*random(),1.4+5.8*random(),.018+.11*random(),-1.5+3*random()];
   let g=capMetric(w.R,w.p,w.K,{weights:density(p)}),s=linearImpedance(g,130);
   if(s.C<3.50&&s.maxRadius<1.49&&s.depth<1.40){let score=s.L4*w.n[2]+s.H*w.n[1]**2;if(Number.isFinite(score))list.push({i,p,score,s});}
 }
 list.sort((a,b)=>a.score-b.score);return {count,admitted:list.length,best:list.slice(0,8)};
}
function liftSpin(metric,makeSpin,a,J,N,J2,N2) {
 const old=makeSpin(metric,J,N,'m'),now=makeSpin(metric,J2,N2,'m'),y=now.seed.slice();
 const weights=old.t.map((_,i)=>(i%2?-1:1)*(i===0||i===N-1?.5:1));
 function row(r,z){let k=old.t.findIndex(t=>Math.abs(t-z)<3e-15);if(k>=0)return a.y[r*N+k]-old.seed[r*N+k];let sum=0,den=0;for(let i=0;i<N;i++){let v=weights[i]/(z-old.t[i]);sum+=v*(a.y[r*N+i]-old.seed[r*N+i]);den+=v;}return sum/den;}
 for(let k=-J;k<=J;k++)for(let j=0;j<N2;j++)y[(k+J2)*N2+j]+=row(k+J,now.t[j]);
 for(let k=0;k<=J;k++)for(let j=0;j<N2;j++)y[(2*J2+1+k)*N2+j]+=row(2*J+1+k,now.t[j]);return y;
}
function fit(disk,data,initial){
 if(initial){try{return disk.fit(data,initial)}catch(e){}}
 let u=0,h=.15,cap=null;
 while(u<1){let v=Math.min(1,u+h);try{cap=disk.fit(data.map(z=>z*v),cap&&cap.y);u=v;h=Math.min(.35,1.4*h);}
 catch(e){h*=.5;if(h<.0001)throw e;}}
 return cap;
}
function run(w,p=parameters,levels=[[7,19,128,150],[9,21,256,220],[11,23,256,260],[13,25,256,280],[15,27,512,330]],emit=console.log){
 let metric=capMetric(w.R,w.p,w.K,{weights:density(p)}),prev=null;
 for(let [J,nr,Q,N] of levels){
   let delta=Array.from({length:J},(_,j)=>w.n[j+1]||0),disk=makeSpin(metric,J,nr,'n');
   let guess=prev?liftSpin(metric,makeSpin,prev.cap,prev.J,prev.nr,J,nr):null,cap=fit(disk,delta,guess);
   let dense=denseCartesian(cap,Q,N),a=auditCase(cap,w.frame,Math.min(Q,256),N);
   emit({J,nr,p,output:cap.boundary(),registeredSinglePose:a.singlePose,poleZ:a.poleZ,twiceHorizontal:a.twiceHorizontal,centerSample:a.southSampleCenterFeasibility,dense});
   prev={cap,J,nr};
 }
 return prev;
}
if(require.main===module){let w=JSON.parse(require('fs').readFileSync(process.argv[2],'utf8'));
 if(process.argv.includes('--search'))console.log(JSON.stringify(search(w)));
 else run(w,parameters,undefined,x=>console.log(JSON.stringify(x)));}
module.exports={parameters,density,capMetric,linearImpedance,search,run,liftSpin,fit};
