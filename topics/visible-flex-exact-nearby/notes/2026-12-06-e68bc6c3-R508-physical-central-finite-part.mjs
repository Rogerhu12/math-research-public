import {readFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {packBalancedJets} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
import {makeR487TimeJets} from './2026-12-06-e68bc6c3-R487-metric-time-jets.mjs';
import {createFrozenMetric} from './2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric.mjs';
import {logBump,logBumpJet} from './2026-12-06-e68bc6c3-R487-physical-log-bump-time-jets.mjs';

function compactCoefficients(packet){
 const {e,times,powers,start,end}=packet,n=times.length-1;
 const value=new Float64Array(e*(n+1)),slope=new Float64Array(value.length);
 let cv=new Float64Array(e),cp=new Float64Array(e);
 value.set(start.slice(0,e));slope.set(start.slice(e));
 for(let i=0;i<n;i++){
  const h=times[i+1]-times[i];
  for(let j=0;j<e;j++){
   const z=i*e+j,w=6*z;let dv=h*slope[z],dp=0;
   for(let k=0;k<6;k++){dp+=h*powers[w+k]/(k+1);dv+=h*h*powers[w+k]/((k+1)*(k+2));}
   let d=dv-cv[j],v=value[z]+d;cv[j]=(v-value[z])-d;value[z+e]=v;
   d=dp-cp[j];v=slope[z]+d;cp[j]=(v-slope[z])-d;slope[z+e]=v;
  }
 }
 const a=5.05,b=6,L=b-a,T=times[n],ca=new Float64Array(e),cb=new Float64Array(e);
 for(let j=0;j<e;j++){
  const dp=slope[n*e+j]-end[e+j],dv=value[n*e+j]-end[j];
  ca[j]=-140*dp/L;cb[j]=2520*(dv-(T-(a+b)/2)*dp)/(L*L);
 }
 function bubble(t,arr){
  if(t<=a)return [0,0,0];
  if(t>=b)return arr.length===7?[L*L/280+(t-b)*L/140,L/140,0]:[-L*L/2520,0,0];
  const x=(t-a)/L;let q=0,p=0,v=0;
  for(let k=0;k<arr.length;k++){q+=arr[k]*x**k;p+=arr[k]*x**(k+1)/(k+1);v+=arr[k]*x**(k+2)/((k+1)*(k+2));}
  return [L*L*v,L*p,q];
 }
 return function coefficients(i,t) {
  const h=times[i+1]-times[i],x=(t-times[i])/h,B=bubble(t,[0,0,0,1,-3,3,-1]),C=bubble(t,[0,0,0,-1,5,-9,7,-2]),v=new Float64Array(e),p=new Float64Array(e),q=new Float64Array(e);
  for(let j=0;j<e;j++){
   const z=i*e+j,w=6*z;let q0=0,p0=0,v0=0;
   for(let k=5;k>=0;k--){q0=q0*x+powers[w+k];p0=p0*x+powers[w+k]/(k+1);v0=v0*x+powers[w+k]/((k+1)*(k+2));}
   const dx=t-times[i];v[j]=value[z]+dx*slope[z]+dx*dx*v0+ca[j]*B[0]+cb[j]*C[0];
   p[j]=slope[z]+dx*p0+ca[j]*B[1]+cb[j]*C[1];q[j]=q0+ca[j]*B[2]+cb[j]*C[2];
  }
  return [v,p,q];
 };
}
function grids(N,e,a){
 const A=(1+a*a)/(1-a*a),B=2*a/(1-a*a),out=[];
 for(let h=0;h<=N;h++){
  const x=Math.PI*h/N,y=Math.atan2((1-a*a)*Math.sin(x),(1+a*a)*Math.cos(x)-2*a),J=3*(A+B*Math.cos(y)),Jy=-3*B*Math.sin(y)*J;
  const C=new Float64Array(e),T=new Float64Array(e),TT=new Float64Array(e);
  for(let j=0;j<e;j++){C[j]=Math.cos(j*y);T[j]=-j*J*Math.sin(j*y);TT[j]=-j*j*J*J*C[j]-j*Jy*Math.sin(j*y);}
  out.push([C,T,TT]);
 }
 return out;
}
const rule={2:[[-.5773502691896258,1],[.5773502691896258,1]],3:[[-.7745966692414834,5/9],[0,8/9],[.7745966692414834,5/9]],4:[[-.8611363115940526,.34785484513745385],[-.3399810435848563,.6521451548625461],[.3399810435848563,.6521451548625461],[.8611363115940526,.34785484513745385]]};
export function observePhysicalFinitePart(cache,options={}){
 const N=options.angles??256,order=options.gauss??3,rt=cache.makeRuntime(),packet=packBalancedJets(rt),cf=compactCoefficients(packet),
 e=packet.e,times=packet.times,g=grids(N,e,rt.state.warp),mopt={eta:rt.state.gamma,lambda:rt.state.lambda_metric},
 metric=createFrozenMetric(cache.metricData,{...mopt,logBump}),jet=makeR487TimeJets(cache.metricData,{...mopt,logBumpJet}),
 root=[4.671418214845623592,6.230920331077978197],center=(root[0]+root[1])/2,L=root[1]-root[0];
 function locate(t){let l=0,r=times.length-1;while(r>l+1){const z=(l+r)>>1;if(times[z]<=t)l=z;else r=z;}return l;}
 function geometry(t,side,rootMode=false){
  const tdist=Math.abs(t-root[side]),r=metric.at(t),jetRow=jet.at(t),w=r.w,u=r.u,k=rootMode?0:jetRow.k,wi=1/(w*w),kp=jetRow.kp,kpp=jetRow.kpp,
   [V,P,acc]=cf(locate(t),t),means=[0,0,0,0,0,0];
  for(let i=0;i<=N;i++){const [co,th,tth]=g[i];let v=0,p=0,q=0,a=0,aa=0,b=0;
   for(let j=0;j<e;j++){v+=V[j]*co[j];p+=P[j]*co[j];q+=acc[j]*co[j];a+=V[j]*th[j];aa+=V[j]*tth[j];b+=P[j]*th[j];}
   const W=2*v-(p*p+a*a)*wi,S=(q-u*p)*wi-1,M=(b-u*a)*wi,C=(aa+u*p)*wi-1,
    det=S*C-M*M,F=det-k*W*wi,Q=-w*C/Math.sqrt(W),G=-u+2*p*det/(W*C),
    Hth=-2*(p*M+a*C)/W,physicalV=2*k*wi/W**1.5+3*F/W**2.5,
    weight=(i===0||i===N?.5:1)/N;
   if(!(Q>0&&W>0))throw Error('invalid physical field');
   means[0]+=weight*Q;means[1]+=weight*Q*G;means[2]+=weight*Q*G*G;
   means[3]+=weight*Hth*Hth/Q;means[4]+=weight*W*physicalV;
   means[5]+=weight*(-u*w*S/Math.sqrt(W)-w*p*F/W**1.5);
  }
  if(rootMode){const sgn=side?-1:1,kap=-sgn*kp,k2=-kpp/2;
   return {q:means[0],qTau:means[5],gq:means[1],kappa:kap,kappaPrimeInward:k2,
    a0:means[0]/(32*Math.sqrt(kap)),a1:(sgn*(means[5]+4*means[1])+1.5*means[0]*k2/kap)/(32*Math.sqrt(kap))};}
  const z=Math.sqrt(-k),l=kp/(2*k);
  if(!(z>0))throw Error('outside the open negative strip');
  return (means[0]*l*l+2*means[1]*l+means[2])/(8*z)-z*means[3]/8-w**3*means[4]/(2*z);
 }
 const eps=[.004,.002,.001,.0005,.00025,.000125,.0000625,.00003125],sides=[];
 for(let side=0;side<2;side++){
  const sgn=side?-1:1,tip=root[side],R=geometry(tip,side,true),far=L/2,sub=metric.pieceBreaks.map(x=>x+metric.southJoin);
  const clock=[...new Set([...times,...sub].map(t=>sgn*(t-tip)).filter(t=>t>eps.at(-1)&&t<far).concat(eps,far))].sort((a,b)=>a-b);
  let sum=0,singular=0,amount=0,receipt=[];
  for(let k=clock.length-2;k>=0;k--){
   const lo=clock[k],hi=clock[k+1],h=(hi-lo)/2,m=(hi+lo)/2;let v=0;
   for(const [j,s] of rule[order]){ const x=m+h*j; v+=s*geometry(tip+sgn*x,side); singular+=h*s*(R.a0/x**2.5+R.a1/x**1.5); }
   sum+=h*v;amount+=Math.abs(h*v);
   if(eps.includes(lo))receipt.push({eps:lo,fp:sum-singular-2*R.a0/(3*far**1.5)-2*R.a1/Math.sqrt(far),absIntegral:amount});
  }
  sides.push({root:R,remaining:receipt,cells:clock.length-1});
 }
 const total=eps.map((x,i)=>{const S=sides[0].remaining[i].fp,N=sides[1].remaining[i].fp;return {eps:x,south:S,north:N,sum:S+N,scaled:(S+N)/(3*Math.PI)};});
 const extrapolate=(vals,p)=>vals.slice(1).map((z,j)=>(2**p*z-vals[j])/(2**p-1));
 const first=extrapolate(total.map(x=>x.scaled),.5),second=extrapolate(first,1.5);
 return {first,second,status:'Floating finite part of the material angular average of the R488 slow transport coefficient on the actual physical scalar. Endpoint and full scattering matching remain independent.',state:cache.stateSha256,clock:cache.timesSha256,N,order,sides,total};
}
const file=process.argv[2];
if(file && import.meta.url===pathToFileURL(process.argv[1]).href){
 const meta=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-R487-final-physical-cache-artifact.json',import.meta.url),'utf8'));
 const C=readVerifiedPhysicalCache(file,meta.fileSha256),result=observePhysicalFinitePart(C,{angles:Number(process.argv[3]||128),gauss:Number(process.argv[4]||3)});
 console.log(JSON.stringify(result,null,2));
}
