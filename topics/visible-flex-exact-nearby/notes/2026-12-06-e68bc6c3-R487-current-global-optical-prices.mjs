import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {resolve} from 'node:path';
import {current,currentTimes,makeCurrentRuntime} from './2026-12-06-e68bc6c3-R487-scalar-adaptive-refinement-and-step.mjs';
import {physicalBalancedTrial} from './2026-12-06-e68bc6c3-R487-balanced-scalar-Airy-sideband-prices.mjs';
import {scalarOptics,phaseFromScalarOptics} from './2026-12-06-e68bc6c3-centered-scalar-two-turn-optical-observer.mjs';
import {collectWeakCoefficients} from './2026-12-06-e68bc6c3-R487-scalar-Airy-sideband-prices.mjs';
import {evenReturnPhase} from './2026-12-06-e68bc6c3-R487-46-scalar-one-odd-label.mjs';
export function shootMobius(replay,scalar,N=512,subdivisions=4){
 const {K,state,times}=replay,R=K.mesh(state.gamma,state.cfg).R,root=[],a=state.warp,A=(1+a*a)/(1-a*a),B=2*a/(1-a*a),L=2*Math.PI/3;
 for(let i=0;i<R.length;i++){const r=R[i],l=r.at(0).k,h=r.at(1).k;
  if(l===0)root.push(times[i]);
  if(l*h<0){let x=0,y=1;for(let it=0;it<52;it++){const z=(x+y)/2;if(r.at(z).k*l>0)x=z;else y=z;}root.push(times[i]+r.dt*(x+y)/2);}
 }
 if(root.length!==2)throw Error('expected two turns');
 const [ta,tb]=root,mid=(ta+tb)/2,span=(tb-ta)/2,breaks=[0,...times.filter(t=>t>ta&&t<tb).map(t=>Math.acos(Math.max(-1,Math.min(1,(mid-t)/span)))),Math.PI];
 const pos=Array.from({length:N},(_,i)=>i*L/N);
 function stage(y){const t=mid-span*Math.cos(y);let i=0,b=R.length;while(i+1<b){const k=(i+b)>>1;if(times[k]<=t)i=k;else b=k;}
  const s=Math.max(0,Math.min(1,(t-times[i])/R[i].dt)),r=R[i].at(s),c=scalar.coefficients(i,s);
  return {w2:r.w*r.w,u:r.u,k:r.k,c,jac:span*Math.sin(y)};
 }
 function speed(r,x){
  const SX=Math.sin(3*x),CX=Math.cos(3*x),den=1+a*a-2*a*CX,cy=((1+a*a)*CX-2*a)/den,sy=(1-a*a)*SX/den,J=3*(A+B*cy),JJ=-3*B*sy*J;
  let cn=1,sn=0,v=r.c[0][0],p=r.c[0][1],vy=0,vyy=0,py=0;
  for(let j=1;j<r.c.length;j++){const c=cn*cy-sn*sy;sn=sn*cy+cn*sy;cn=c;
   v+=cn*r.c[j][0];p+=cn*r.c[j][1];vy-=j*sn*r.c[j][0];vyy-=j*j*cn*r.c[j][0];py-=j*sn*r.c[j][1];}
  const vt=J*vy,C=J*J*vyy+JJ*vy+r.u*p-r.w2,M=J*py-r.u*vt,W=2*r.w2*v-p*p-vt*vt;
  if(C>=0||W<=0||r.k>2e-9)throw Error('undefined material ray');
  return r.jac*(-M+Math.sqrt(Math.max(0,-r.k*W)))/C;
 }
 let prev=stage(0);
 for(let i=1;i<breaks.length;i++){const h=(breaks[i]-breaks[i-1])/subdivisions;
  for(let k=0;k<subdivisions;k++){const y=breaks[i-1]+k*h,m=stage(y+h/2),e=stage(y+h);
   for(let j=0;j<N;j++){const x=pos[j],k1=speed(prev,x),k2=speed(m,x+h*k1/2),k3=speed(m,x+h*k2/2),k4=speed(e,x+h*k3);pos[j]+=h*(k1+2*k2+2*k3+k4)/6;}prev=e;
  }
 }
 return {root,turns:pos.map(x=>x/L)};
}

function airy(y){
 const S=2*y**1.5/3;
 if(S<10){
  const c=[.35502805388781723926,.258819403792806798405,0];
  for(let j=3;j<100;j++)c[j]=-c[j-3]/(j*(j-1));
  let f=0,df=0;
  for(let j=c.length-1;j>=0;j--){df=df*y+f;f=f*y+c[j];}
  return [f,df];
 }
 let u=1,e=1,o=0,ep=0,op=0;
 for(let j=1;j<=14;j++){u*=(6*j-5)*(6*j-1)/(72*j*S);
  const signed=(Math.floor(j/2)%2?-1:1)*u;
  if(j%2){o+=signed;op-=j*signed/S;}else{e+=signed;ep-=j*signed/S;}
 }
 const sn=Math.sin(S+Math.PI/4),cs=Math.cos(S+Math.PI/4),f=sn*e-cs*o,ds=cs*e+sn*ep+sn*o-cs*op,g=1/(Math.sqrt(Math.PI)*y**.25);
 return [g*f,g*(Math.sqrt(y)*ds-f/(4*y))];
}

function meanPhasePrice(data,jmax=900,stride=1){
 const out=[],edge=data.edge,x=[],rows=[],sd=data.side;
 for(let i=0;i<data.x.length;i++)if(i<=1||i%stride===0||i===data.x.length-1){x.push(data.x[i]);rows.push(data.rows[i]);}
 for(let j=1;j<=jmax;j++){const n=3*j,n23=n**(2/3),[A,B]=airy(0);let v=A,p=n23*B-rows[0][0]*A,f=A,q=n23*B;
  for(let i=1;i<x.length;i++){const dx=x[i]-x[i-1],mid=(x[i]+x[i-1])/2,L=(rows[i][0]+rows[i-1][0])/2,
    u=n*n*mid,k=u+(rows[i][1]+rows[i-1][1])/2,wt=Math.sqrt(Math.abs(k)),arg=wt*dx,
    c=k>=0?Math.cos(arg):Math.cosh(arg),s=wt?(k>=0?Math.sin(arg):Math.sinh(arg))/wt:dx,old=v;
   v=c*v+s*(L*v+p);p=c*p+s*(-(k+L*L)*old-L*p);
   const wf=Math.sqrt(u),cf=Math.cos(wf*dx),sf=Math.sin(wf*dx)/wf,oldf=f;f=cf*f+sf*q;q=cf*q-sf*u*oldf;
  }
  const z=x.at(-1),angle=(fv,pv)=>Math.atan2(fv*z**.25,pv/(n*z**.25)+fv/(4*n*z**1.25)),delta=angle(v,p+rows.at(-1)[0]*v)-angle(f,q);
  const [ae,ape]=airy(n23*edge),t0=Math.atan2(ae*edge**.25,n23*ape/(n*edge**.25)+ae/(4*n*edge**1.25))-(2*n*edge**1.5/3+Math.PI/4);
  const wrap=s=>s-2*Math.PI*Math.round(s/(2*Math.PI));out.push(wrap(delta)+wrap(t0));
 }return out;
}
function component(state,j){
 const {x,field,trace,angles}=state,N=angles.length,C=angles.map(t=>Math.cos(3*j*t)/N),S=angles.map(t=>Math.sin(3*j*t)/N);
 const root=trace.l1.reduce((s,v,i)=>s+v*C[i],0);
 return field.map((h,k)=>{let a=-root,b=0;for(let i=0;i<N;i++){
  const l=h[0][i],p=h[1][i];a+=l*C[i];b+=(-l*l+x[k]*p*p+h[2][i])*C[i]+x[k]*3*j*p*S[i];}return [a,b];});
}
function taper(v,l,h){
 if(v<=l)return [0,0];if(v>=h)return [1,0];const x=(v-l)/(h-l),p=x*x*(3-2*x),d=6*x*(1-x)/(h-l);
 return [p,d];
}
function cutMatrix(state,F,j,k){
 const {x,edge}=state,n=j*3,m=k*3,an=n**(2/3),am=m**(2/3),pn=Math.sqrt(Math.PI)*n**(1/6),pm=Math.sqrt(Math.PI)*m**(1/6),out=[];
 for(const cut of [[.008,.022,.085,.20],[.015,.03,.07,.13],[.002,.015,.90,.995]]){
  let sum=0,last=0;
  for(let i=0;i<x.length;i++){const z=x[i],s=2*z**1.5/3,f=z/edge,[a,ap]=taper(f,cut[0],cut[1]),[b,bp]=taper(f,cut[2],cut[3]),chi=a*(1-b),der=(ap*(1-b)-a*bp)/edge;
   let h=0;if(chi||der){const C=Math.cos((m-n)*s),sn=Math.sin((m-n)*s),[A,Ap]=airy(z*an),[B,Bp]=airy(z*am),G=pn*pm*A*B-C/(2*Math.sqrt(z)),Gp=pn*pm*(an*Ap*B+am*A*Bp)+C/(4*z**1.5)+(m-n)*sn/2;
    h=F[i][0]*(chi*Gp+der*G)+F[i][1]*chi*G;}
   if(i)sum+=(z-x[i-1])*(h+last)/2;last=h;
  }out.push(sum/Math.sqrt(n*m));
 }return out;
}
const output=resolve(process.argv[2]),sha=createHash('sha256').update(readFileSync(resolve(output,'temporary-state.bin'))).digest('hex');
if(sha!=='2da6e6e1f5c0fffd5bea07a13ac1ede9d738eed407da6aae7dd6b19bf3cdff2f')throw Error('different scalar state '+sha);
const run=makeCurrentRuntime(),T=physicalBalancedTrial(run),shot=shootMobius(run,T.base,512,4),fit=evenReturnPhase(shot.turns,64),L=2*Math.PI/3,H=x=>fit.coefficients.reduce((s,v,j)=>s+v*Math.sin(3*(j+1)*x),x);
const N=256,o=scalarOptics(run.K,T,{angles:N,parts:3,harmonics:48,timeWindow:[4.665,6.24],tableOnly:true});
o.summary={T:-fit.rho*L/2,omega:fit.rho};o.h1=o.angle.map(H);o.h0=o.angle.map((_,j)=>{const i=j*2;return (H(shot.turns[i]*L)-H((i?shot.turns[512-i]-1:shot.turns[0])*L))/2;});
const slices=[];const ph=phaseFromScalarOptics(o,[.002,.0008,.00025],{radialSamples:3072,firstFraction:.001,lastFraction:.998,onAirySlices:s=>slices.push(s)});
const data=slices.map(s=>collectWeakCoefficients(s,0)),mps=data.map(d=>meanPhasePrice(d,900,1)),coarse=data.map(d=>meanPhasePrice(d,900,2)),wrap=x=>x-Math.round(x-.5)-.5;
const rs=mps[0].map((a,i)=>({j:i+1,radial:wrap((i+1)*fit.rho-(a+mps[1][i])/Math.PI),coarse:wrap((i+1)*fit.rho-(coarse[0][i]+coarse[1][i])/Math.PI),arithmetic:wrap((i+1)*fit.rho+ph.phase.at(-1).b/(i+1))})).filter(x=>x.j>=32);
const near=rs.filter(x=>Math.abs(x.radial)<.003),pairs=new Map(),add=(a,b)=>pairs.set(a+','+b,[a,b]);
for(const j of [8,16,32,64,128,256,...near.map(t=>t.j)]){add(j,j);add(j,j+1);}
for(const a of near)for(const b of near)if(a.j<b.j&&b.j-a.j<=112)add(a.j,b.j);
const observations=slices.map(s=>{const cache=new Map();return [...pairs.values()].map(([j,k])=>{const d=k-j;if(!cache.has(d))cache.set(d,component(s,d));return {j,k,raw:cutMatrix(s,cache.get(d),j,k)};});});
const rec={status:'Floating first interactions of the single complete N64 C4 trial. Smooth cutoffs are supported inside each open negative half. Finite price and radial-mean candidates omit the actual positive-cap impedance and the off-diagonal Schur feedback.',run:process.env.GITHUB_RUN_ID,stateSha256:sha,nodeCount:currentTimes.length,eta:current.gamma,kw:current.lambda,degree:current.degree,shooting:{N:512,subdivisions:4,root:shot.root,rho:fit.rho,bounds:fit.sampledBounds,derivative:fit.labelDerivative},b:ph.phase,near,cutoffs:[[.008,.022,.085,.20],[.015,.03,.07,.13],[.002,.015,.90,.995]],halfObservations:observations};
writeFileSync(resolve(output,'2026-12-06-e68bc6c3-R487-current-global-optical-receipt.json'),JSON.stringify(rec,null,2)+'\n');
console.log(JSON.stringify({root:shot.root,rho:fit.rho,b:ph.phase.at(-1),near:near.map(x=>x.j),pairs:pairs.size}));
