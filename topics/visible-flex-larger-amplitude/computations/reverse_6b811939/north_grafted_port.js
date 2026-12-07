'use strict';
// A shortened receiving port on the same northern donor, with one smooth radial K transition.
const {A}=require('./r389_two_cap_tail_cold');
const {design}=require('./north_all_shift_case');
function prepare(J=27,nr=19){
 const w=design, donor=A.polarDonor(w.northA0,w.northCut,w.northC,3500);
 const source=A.controlledShoulder(A,donor,w.baseline,{j:7,q:80,steps:720,keep:true}).rows,n=source.length-1;
 function original(s){const x=s/w.collarLength,i=Math.min(n-1,Math.floor(x*n)),t=x*n-i,a=source[i].K,b=source[i+1].K,l=(b-source[Math.max(0,i-1)].K)/(i?2:1),h=(source[Math.min(n,i+2)].K-a)/(i+1<n?2:1);
   const base=(1-t)*a+t*b+t*(1-t)*((1-t)*(l-b+a)+t*(b-a-h));
   const bump=w.bumpCos.reduce((v,c,k)=>v+c*Math.cos(k*Math.PI*x),0);
   return base+Math.sin(Math.PI*x)**2*bump+x**3*(10-15*x+6*x*x)*(w.endK-source[n].K);}
 const d=A.northPolarFamily(A,donor,J,nr,'C').fit(w.northF);
 function radial(c,s){let v=original(s),t=Math.max(0,Math.min(1,(s-(c.E-c.L))/c.L));return v+(c.K-v)*t**3*(10+t*(-15+6*t));}
 function integrate(c,o={}){const j=o.j||25,q=o.q||192,ns=o.steps||420,b={...w.baseline,E:c.E},targetK=x=>radial(c,c.E*x);
   return A.controlledShoulder(A,d,b,{j,q,steps:ns,keep:true,targetK});}
 function world(c,o={}){const b={...w.baseline,E:c.E},api={...A,controlledShoulder:(a,d,b,opt)=>A.controlledShoulder(a,d,b,{...opt,targetK:x=>radial(c,c.E*x)})};return A.outwardWorld(api,d,b,{j:35,q:256,gcq:256,steps:320,capSteps:320,pose:true,...o});}
 return {original,radial,integrate,world,d};}
function word(y,j,K){let R=y[2*j+1];return {R,p:-y[2*j+2],K,n:y.slice(0,j+1).map(v=>v/R),m:y.slice(j+1,2*j+1).map(v=>-v/R)};}
function shifted(n,m,N=768,Nh=192){const d=n.length-1,P=Math.PI,q=[];for(let i=0;i<2*N;i++){const t=P*i/N;let a=n[0],b=0;for(let k=1;k<=d;k++){a+=n[k]*Math.cos(2*k*t);b+=m[k-1]*Math.sin(2*k*t);}q.push([a,b]);}let min=Infinity,wmin=999,wmax=-99,bad=0,badH=0;for(let h=1;h<=Nh;h++){let k=Math.max(1,Math.round(h*N/(2*Nh))),w=0,prev=null;for(let t=0;t<=N;t++){let i=t%N,dx=q[i+k][0]-q[i][0],dy=q[i+k][1]-q[i][1];min=Math.min(min,Math.hypot(dx,dy)/(2*Math.sin(k*P/N)));if(prev)w+=Math.atan2(prev[0]*dy-prev[1]*dx,prev[0]*dx+prev[1]*dy);prev=[dx,dy];}let full=Math.round(w/Math.PI);wmin=Math.min(wmin,full);wmax=Math.max(wmax,full);if(full<2){bad++;badH=k*P/N;}}return {bad,badH,wmin,wmax,min};}
function sampledGate(result,j){const y=result.rows.at(-1).y,k=2*j+1,r=word(y,j,result.rows.at(-1).K),Y=y[k+5],u=Math.cos(y[k+3]),C=result.C,normal=Math.sqrt(Math.max(0,1-u*u));
 return {s:result.rows.at(-1).s,p:r.p,K:r.K,R:r.R,Y,u,formC:C,axisDMin:2*Y/(.8+.2*normal),axisCMax:(4+normal)/Y,axisPrice:2*(C*Y+1-normal),rot:shifted(r.n,r.m,512,128),n:r.n,m:r.m};}
function rotationOrder(n,m,N=1024,H=256){const d=n.length-1,r=Array.from({length:N},(_,i)=>{let q=2*Math.PI*i/N,Q=0,S=n[0];for(let j=1;j<=d;j++){let c=Math.cos(2*j*q);Q+=m[j-1]*c/(2*j);S+=n[j]*c;} return [Q,S];});let min=Infinity,bad=0,worst=null;for(let v=1;v<=H;v++){let h=Math.max(1,Math.round(v*N/(4*H))),max=-Infinity,lo=Infinity,delta=Infinity,nlo=0;for(let i=0;i<N/2;i++){let k=(i+h)%N,z=r[k][0]-r[i][0],u=r[k][1]-r[i][1];if(z>max+1e-13){max=z;delta=u;}else if(z>=max-1e-13)delta=Math.min(delta,u);if(z<lo-1e-13){lo=z;nlo=-u;}else if(z<=lo+1e-13)nlo=Math.min(nlo,-u);}let dd=Math.min(delta,nlo)/(2*Math.sin(2*Math.PI*h/N));if(dd<0)bad++;if(dd<min){min=dd;worst={h,delta,nlo};}}return {min,bad,worst};}
function actual(c,o={}){
 const j=o.j||35,nr=o.nr||21,capJ=o.capJ||17,Q=o.q||256,steps=o.steps||320,gcq=o.gcq||256;
 if(!Number.isSafeInteger(Q)||Q<64||(Q&(Q-1)))throw Error('physical q must be a power of two >=64');
 const p=prepare(capJ,nr),z=p.world(c,{j,q:Q,gcq,steps,capSteps:o.capSteps||steps}),w=word(z.port.y,j,z.port.K),u=z.rim[Q/4],C=Math.max(z.C,z.capC),N=u[10];
 return {def:c,...w,j,jc:capJ,nr,Q,steps,C,G:Math.max(z.G,z.capG),shoulderG:z.G,capG:z.capG,formC:z.formC,price:2*(C*u[1]+1+N),Dmin:2*u[1]/(.8-.2*N),Cmax:(4-N)/u[1],peak:z.peakCurvAt,northFrameQ:z.rim.filter((_,i)=>i<=Q/4&&i%(Q/64)===0).map(x=>Array.from(x)),shift:shifted(w.n,w.m,1024,512),order:rotationOrder(w.n,w.m,2048,512)};
}
if(require.main===module){
 const c=JSON.parse(process.argv[2]||'{"E":0.675,"L":0.012,"K":0.28}'),o=JSON.parse(process.argv[3]||'{}');
 if(!(c.E>c.L&&c.L>0&&c.K>0&&c.E<=design.collarLength))throw Error('invalid shoulder cut');
 console.log(JSON.stringify(actual(c,o)));
}
module.exports={prepare,word,sampledGate,shifted,rotationOrder,actual};
