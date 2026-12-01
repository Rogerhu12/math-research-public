'use strict';
// A true framed closed curve whenever the one computed scalar trace vanishes.
// Floating continuation and shape observations only.
const R=1.02,L=Math.PI/3,stepU=3**.5/6;
function mul(A,B){const c=Array(9).fill(0);for(let i=0;i<3;i++)for(let j=0;j<3;j++)for(let k=0;k<3;k++)c[3*i+j]+=A[3*i+k]*B[3*k+j];return c;}
const act=(A,x)=>[0,1,2].map(i=>A[3*i]*x[0]+A[3*i+1]*x[1]+A[3*i+2]*x[2]);
const plus=(a,b)=>a.map((v,i)=>v+b[i]);
const hypot=a=>Math.hypot(...a);
const eye=()=>[1,0,0,0,1,0,0,0,1];
function advance(F,p,d,w,k){
 const a=d*w,c=d*k,t=Math.hypot(a,c),t2=t*t;
 const sinc=1-t2/6+t2*t2/120-t2**3/5040,cosc=.5-t2/24+t2*t2/720-t2**3/40320;
 const third=1/6-t2/120+t2*t2/5040-t2**3/362880;
 const A=[1-cosc*c*c,-sinc*c,cosc*a*c,sinc*c,1-cosc*t2,-sinc*a,cosc*a*c,sinc*a,1-cosc*a*a];
 const b=[R*d*(1-third*c*c),R*d*cosc*c,R*d*third*a*c];
 return [mul(F,A),plus(p,act(F,b))];
}
function original(x,k,lambda){
 const l=Math.sin(3*x)/64,d=3*Math.cos(3*x)/64,dd=-9*l,ddd=-9*d;
 const h=Math.sin(l),c=Math.cos(l),w=Math.hypot(c,d);
 const U=(c*c+2*d*d)*h+c*dd;
 const Up=c*d*(c*c-2*h*h+2*d*d)+3*h*d*dd+c*ddd;
 const logw=d*(dd-c*h)/(w*w);
 return [-k*U/(lambda*w**3),-((k/w)**2)*(Up-3*U*logw)/(w*w*lambda),w];
}
function smoother(x){if(x<=0)return[0,0];if(x>=1)return[1,0];
 return[x**5*(126+x*(-420+x*(540+x*(-315+70*x)))),630*x**4*(1-x)**4];}
function profile(u,b,bp,a,mu,kind,wid){
 const sg=u<=L/2?1:-1,dist=Math.min(u,L-u);
 const [v,dv]=smoother((dist-.09)/wid),gatep=dv*sg/wid;
 const phase=3*u,z=kind===0?4*Math.sin(2*phase):kind===1?4*Math.cos(phase):kind===2?b*Math.cos(phase)*1.8:4*Math.sin(3*phase);
 const dz=kind===0?24*Math.cos(2*phase):kind===1?-12*Math.sin(phase):kind===2?1.8*(bp*Math.cos(phase)-3*b*Math.sin(phase)):36*Math.cos(3*phase);
 const add=mu*(Math.cos(a)*b+Math.sin(a)*z)-b;
 return [b+v*add,bp+gatep*add+v*(mu*(Math.cos(a)*bp+Math.sin(a)*dz)-bp)];
}
function make(count){
 const basew=x=>Math.hypot(Math.cos(Math.sin(3*x)/64),3*Math.cos(3*x)/64);
 let k=0;
 for(let j=0;j<=4096;j++)k+=(j===0||j===4096?1:j%2?4:2)*basew(2*Math.PI*j/4096)/(3*4096);
 const lam=Math.sqrt((k-1)*(k+1)),h=L/count;
 const rk=(x,t)=>{const f=y=>k/basew(y),a=f(x),b=f(x+t*a/2),c=f(x+t*b/2);return x+t*(a+2*b+2*c+f(x+t*c))/6;};
 const data=[],ends=[];
 let x=0;
 for(let j=0;j<count;j++){
  const us=j*h;ends.push([us,...original(x,k,lam).slice(0,2)]);
  const sites=[.5-stepU,.5+stepU].map(t=>[us+t*h,...original(rk(x,h*t),k,lam).slice(0,2)]);
  data.push(sites);x=rk(x,h);
 }
 ends.push([L,...original(x,k,lam).slice(0,2)]);
 function model(a,mu,kind,wid,full=false){
   let F=eye(),p=[0,0,0];
   for(const pair of data){
     const o=pair.map(([u,b,bp])=>-lam*profile(u,b,bp,a,mu,kind,wid)[0]);
     const d=Math.sqrt(3)/3,first=(.5+d)*o[0]+(.5-d)*o[1],second=(.5-d)*o[0]+(.5+d)*o[1];
     [F,p]=advance(F,p,h/2,first,k);[F,p]=advance(F,p,h/2,second,k);
   }
   // Improper Q follows from half-period reversal of spherical torsion.
   const Q=F.map((z,i)=>i%3===2?-z:z),trace=Q[0]+Q[4]+Q[8];
   if(!full)return trace;
   const Q2=mul(Q,Q),e0=[0,-1/k,lam/k],e2=act(Q2,e0),p2=plus(p,act(Q,p));
   const chord=hypot(p2.map((y,j)=>y-.01*(e2[j]-e0[j])));
   let minD=Infinity,minJ=Infinity,maxK=0,maxB=0;
   for(const [u,b,bp] of ends){
     const [B,P]=profile(u,b,bp,a,mu,kind,wid);maxB=Math.max(maxB,Math.abs(B));
     const d=R*R+(1+B*B)*(1-R*R);minD=Math.min(minD,d);
     if(d<=0){maxK=Infinity;continue;}
     const v=(1-R*R)/(R+Math.sqrt(d));
     for(const s of [-1,1]){const j=R+v*(1-s*P+B*B);minJ=Math.min(minJ,j);
       maxK=j<=0?Infinity:Math.max(maxK,lam*(1+B*B)/j,lam*(1+B*B)/R);}
   }
   const Q6=mul(Q2,mul(Q2,Q2));
   let sum=[0,0,0],A=eye();for(let j=0;j<6;j++){sum=plus(sum,act(A,p));A=mul(A,Q);}
   return {trace,chord,maxB,minD,minJ,maxK,closure:hypot(sum),monodromy:Math.max(...Q6.map((v,i)=>Math.abs(v-eye()[i])))};
 }
 function root(a,kind,wid,prior){
   if(a===0)return {mu:1,...model(a,1,kind,wid,true)};
   let x=prior??1;for(let j=0;j<12;j++){
     const d=1e-5*Math.max(1,Math.abs(x)),f=model(a,x,kind,wid);
     if(Math.abs(f)<2e-14&&x>0)return {mu:x,...model(a,x,kind,wid,true)};
     const deriv=(model(a,x+d,kind,wid)-model(a,x-d,kind,wid))/(2*d);
     if(Math.abs(deriv)<2e-7)break;
     x-=Math.max(-.26,Math.min(.26,f/deriv));if(x<=.04||x>5)break;
   }
   return null;
 }
 return {k,lam,model,root};
}
function run(count=384){
 const field=make(count),base=field.root(0,0,.24),all=[];
 for(const kind of [0,1,2,3])for(const width of [.18,.23,.28]){
  for(const direction of [-1,1]){
   let prior=1;
   for(const magnitude of [.02,.04,.08,.12,.20,.30,.45,.65,.85,1.10,1.45,1.8,2.2,2.6,3.14]){
    const angle=direction*magnitude,row=field.root(angle,kind,width,prior);
    if(!row)break;
    prior=row.mu;
    all.push({...row,angle,kind,width,chord_change:row.chord-base.chord});
    if(row.minD<0||row.minJ<0)break;
   }
  }
 }
 const feasible=all.filter(v=>v.maxK<2.55&&v.minD>.08&&v.minJ>.10&&v.monodromy<1e-10);
 feasible.sort((a,b)=>Math.abs(b.chord_change)-Math.abs(a.chord_change));
 return {count,k:field.k,lambda:field.lam,initial:base,successful_roots:all.length,
         locally_regular_observations:feasible.length,best:feasible.slice(0,8)};
}
module.exports={make,run};
if(require.main===module)console.log(JSON.stringify(run(Number(process.argv[2]||384))));
