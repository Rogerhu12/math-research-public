/** Galerkin transport on the phase-corrected scalar; numeric design in a cubic turning clock.
 * Every accepted element continues the integral of the same nodal derivative polynomial. */
import {transportBasis} from './2026-12-06-e68bc6c3-amplitude-reverse-material-feet-eulerian-transport.mjs';
const {cardinal,turnPair}=transportBasis();
const PI=Math.PI,TAU=2*PI;
function angularGrid(N){
 if((N&(N-1))||N<16)throw Error('Fourier grid');
 const cos=Float64Array.from({length:N},(_,j)=>Math.cos(TAU*j/N)),sin=Float64Array.from({length:N},(_,j)=>Math.sin(TAU*j/N));
 const reverse=new Int32Array(N);for(let j=1;j<N;j++)reverse[j]=(reverse[j>>1]>>1)+(j%2)*N/2;
 function fft(re,im,inv){
  for(let i=0;i<N;i++){const j=reverse[i];if(j>i){[re[i],re[j]]=[re[j],re[i]];[im[i],im[j]]=[im[j],im[i]];}}
  for(let m=2;m<=N;m*=2){const h=m>>1,stride=N/m;for(let a=0;a<N;a+=m)for(let k=0;k<h;k++){
   const j=a+k,l=j+h,c=cos[k*stride],s=(inv?1:-1)*sin[k*stride],x=c*re[l]-s*im[l],y=s*re[l]+c*im[l],A=re[j],B=im[j];
   re[j]=A+x;im[j]=B+y;re[l]=A-x;im[l]=B-y;}}
 }
 function vals(z,d=0){const re=new Float64Array(N),im=new Float64Array(N);re[0]=d?0:z[0];
  for(let j=1;j<z.length/2;j++){let a=z[2*j],b=z[2*j+1];if(d===1){[a,b]=[-j*b,j*a];}else if(d===2){a*=-j*j;b*=-j*j;}
   re[N-j]=re[j]=a;im[j]=b;im[N-j]=-b;}
  fft(re,im,true);return re;
 }
 function coeffs(f,n){const re=Float64Array.from(f),im=new Float64Array(N),z=new Float64Array(2*(n+1));fft(re,im,false);
  for(let j=0;j<=n;j++){z[2*j]=re[j]/N;z[2*j+1]=im[j]/N;}return z;}
 return {cos,sin,vals,coeffs};
}
const linear=(a,b,k)=>Float64Array.from(a,(v,i)=>v+k*b[i]);
function combo(sample,weights,base,scale){const A=Float64Array.from(base);for(let i=0;i<A.length;i++){
 let sum=0,f=0;for(let j=0;j<sample.length;j++){const z=weights[j]*sample[j][i]-f,e=sum+z;f=(e-sum)-z;sum=e;}A[i]+=scale*sum;}return A;}
function cubicField(state,times,runtime,grid){
 const metric=runtime.K.mesh(state.gamma).metric,trial=runtime.makeTrial(state),roots=turnPair(metric),L=roots[1]-roots[0],a=state.warp,
  J=Float64Array.from(grid.cos,x=>3*(1+a*a+2*a*x)/(1-a*a)),Jy=Float64Array.from(grid.sin,x=>-6*a*x/(1-a*a));
 const tau=s=>roots[0]+L*s*s*(3-2*s),at=t=>{let l=0,h=1;for(let i=0;i<60;i++){const c=(l+h)/2;if(tau(c)<t)l=c;else h=c;}return(l+h)/2;};
 function stage(s){
  const t=tau(s),dt=6*L*s*(1-s),r=metric.at(t),g=s===0||s===1?0:Math.sqrt(Math.max(-r.k,0));
  let lo=0,hi=times.length-1;while(hi-lo>1){const n=(lo+hi)>>1;if(t>=times[n])lo=n;else hi=n;}
  const cf=trial.coefficients(lo,(t-times[lo])/(times[lo+1]-times[lo])),v=new Float64Array(2*cf.length),p=new Float64Array(v.length);
  for(let j=0;j<cf.length;j++){v[2*j]=cf[j][0]/(j?2:1);p[2*j]=cf[j][1]/(j?2:1);}
  const V=grid.vals(v),P=grid.vals(p),V1=grid.vals(v,1),V2=grid.vals(v,2),P1=grid.vals(p,1),N=V.length,w2=r.w*r.w,
   C=new Float64Array(N),M=new Float64Array(N),D=new Float64Array(N),b=new Float64Array(N);
  for(let i=0;i<N;i++){const va=J[i]*V1[i];C[i]=J[i]*J[i]*V2[i]+J[i]*Jy[i]*V1[i]+r.u*P[i]-w2;
   M[i]=J[i]*P1[i]-r.u*va;D[i]=2*w2*V[i]-P[i]**2-va**2;if(!(C[i]<0&&D[i]>0))throw Error('lost optical chart');
   b[i]=dt*J[i]*(g*Math.sqrt(D[i])-M[i])/C[i];}
  return {C,M,D,J,b,dt,g,t};
 }
 const breaks=[...times,...metric.pieceBreaks.map(t=>t+metric.southJoin),...trial.balance.interval].filter(t=>roots[0]<t&&t<roots[1]);
 return {trial,metric,roots,L,at,tau,stage,breaks};
}
export function galerkTransport(state,times,runtime,{modes=128,gridPoints=512,radialOrder=8,stride=4,substeps=2,extrapolate=true,
 widths=[0,.004,.035],checks=[.173,.389,.625,.812],sqrtModes=96,onPanel,onProgress}={}){
 const K=modes,grid=angularGrid(gridPoints),f=cubicField(state,times,runtime,grid),G=gridPoints,a=state.warp,
  high=Array.from(new Set([0,1,...f.breaks.map(f.at)])).sort((x,y)=>x-y),branch=f.metric.pieceBreaks.map(t=>t+f.metric.southJoin).concat(f.trial.balance.interval),
  proposed=[0,1,...high.filter((_,i)=>i%stride===0),...branch.filter(t=>f.roots[0]<t&&t<f.roots[1]).map(f.at)].sort((x,y)=>y-x).filter((v,i,A)=>!i||A[i-1]-v>1e-13);
 const coarse=[proposed[0]];for(let i=0;i+1<proposed.length;i++){const hi=proposed[i],lo=proposed[i+1],temp=f.stage((hi+lo)/2),b=temp.b.reduce((v,z)=>Math.max(v,Math.abs(z)),0),pieces=Math.max(1,Math.ceil((hi-lo)*K*b/(radialOrder/2)));for(let j=1;j<=pieces;j++)coarse.push(j===pieces?lo:hi+(lo-hi)*j/pieces);}
 if(coarse.at(-1)!==0)coarse.push(0);if(2*Math.max(K+state.degree+2,K+sqrtModes+1,2*sqrtModes,2*state.degree+2)>=G)throw Error('inadequate full spectrum grid');
 const data=cardinal(radialOrder),zero=new Float64Array(2*(K+1));let U=Float64Array.from(zero),steps=0,localDifference=0,loY=1e100;
 for(let j=1;j<=K;j++)U[2*j+1]=(-1)**(j+1)*a**j/j;
 const maxR=widths.map(()=>0),intR=widths.map(()=>0),sqrtR=widths.map(()=>0);let real=0,realIntegral=0,peak=null,ii=high.length-1;
 const rhs=(s,U)=>{const d=grid.vals(U,1);return grid.coeffs(Float64Array.from(s.b,(b,i)=>-b*(1+d[i])),K);};
 function baseStep(z0,s,t){const h=t-s,cache=new Map();const stage=x=>{if(!cache.has(x))cache.set(x,f.stage(s+h*x));return cache.get(x);};
  function level(m){const H=h/m;let d=Float64Array.from(zero);for(let j=0;j<m;j++){const z=linear(z0,d,1),a=stage(j/m),b=stage((j+.5)/m),c=stage((j+1)/m),
   k1=rhs(a,z),k2=rhs(b,linear(z,k1,H/2)),k3=rhs(b,linear(z,k2,H/2)),k4=rhs(c,linear(z,k3,H));
   for(let i=0;i<d.length;i++)d[i]+=H*((k1[i]+k4[i])+2*(k2[i]+k3[i]))/6;}return d;}
  const d1=level(1);steps++;if(!extrapolate)return linear(z0,d1,1);const d2=level(2),d3=level(3);
  return Float64Array.from(z0,(v,i)=>v+(d3[i]+(63*(d3[i]-d2[i])+(d1[i]-d2[i]))/180));}
 function step(z,s,t){const h=t-s,mid=f.stage((s+t)/2),speed=mid.b.reduce((m,x)=>Math.max(m,Math.abs(x)),0),pieces=Math.max(1,Math.ceil(Math.abs(h)*K*speed/1.5));for(let j=0;j<pieces;j++)z=baseStep(z,s+h*j/pieces,j+1===pieces?t:s+h*(j+1)/pieces);return z;}
 const norm=(f,n)=>{const z=grid.coeffs(f,n);return widths.map(d=>{let q=0;for(let j=0;j<=n;j++)q+=(j?2:1)*Math.hypot(z[2*j],z[2*j+1])*Math.exp(d*j);return q;});};
 for(let i=0;i+1<coarse.length;i++){const hi=coarse[i],lo=coarse[i+1],h=lo-hi,marks=data.x.map(z=>hi+h*z);marks[0]=hi;marks[radialOrder]=lo;
  const edges=[...marks];while(ii>0&&high[ii]>hi+1e-13)ii--;for(let j=Math.min(ii+1,high.length-1);j>0&&high[j]>lo;j--){
   for(let sub=0;sub<substeps;sub++){const x=high[j]+(high[j-1]-high[j])*sub/substeps;if(x<hi&&x>lo)edges.push(x);}}
  const cuts=Array.from(new Set(edges)).sort((x,y)=>y-x),S=Array(marks.length);let z=U,prev=hi;
  for(const x of cuts){if(x!==prev)z=step(z,prev,x);prev=x;const k=marks.indexOf(x);if(k>=0)S[k]=rhs(f.stage(x),z);}
  const pr=widths.map(()=>0);let panelReal=0;
  for(const x of checks){const s=hi+h*x,q=f.stage(s),w=data.weights(x),u=combo(S,w.integral,U,h),us=combo(S,w.interp,zero,1),dy=grid.vals(u,1),dt=grid.vals(us),
   Rt=grid.vals(grid.coeffs(Float64Array.from(q.D,Math.sqrt),sqrtModes)),E=new Float64Array(G),R=new Float64Array(G);
   for(let j=0;j<G;j++){const y=1+dy[j];loY=Math.min(loY,y);panelReal=Math.max(panelReal,Math.abs(dt[j]+q.b[j]*y));E[j]=q.C[j]*dt[j]+q.dt*q.J[j]*(q.g*Rt[j]-q.M[j])*y;R[j]=Rt[j]**2-q.D[j];}
   const b=norm(E,Math.max(K+state.degree+2,K+sqrtModes+1)),b2=norm(R,Math.max(2*sqrtModes,2*state.degree+2));
   for(let j=0;j<widths.length;j++){pr[j]=Math.max(pr[j],b[j]);maxR[j]=Math.max(maxR[j],b[j]);sqrtR[j]=Math.max(sqrtR[j],b2[j]);}}
  if(panelReal>real){real=panelReal;peak={i,t:f.tau((hi+lo)/2),hi,lo};}realIntegral-=h*panelReal;
  for(let j=0;j<widths.length;j++)intR[j]-=h*pr[j];
  const end=combo(S,data.weights(1).integral,U,h);for(let j=0;j<end.length;j++)localDifference=Math.max(localDifference,Math.abs(z[j]-end[j]));
  if(onPanel)onPanel({hi,lo,start:U,derivativeSamples:S,end,radialOrder});U=end;if(onProgress&&i%80===0)onProgress({i,total:coarse.length-1,real,localDifference});
 }
 return {basis:'cubic time and directly transported Eulerian Fourier coefficients',modes,gridPoints,radialOrder,stride,substeps,extrapolate,widths,checks,
  elements:coarse.length-1,steps,roots:f.roots,realDefect:real,realDefectIntegral:realIntegral,peak,
  weightedFinitePolynomialDefects:maxR,weightedFinitePolynomialIntegrals:intR,squareRootSurrogateDefect:sqrtR,minimumYDerivative:loY,localEndDifference:localDifference,
  materialReturnCoefficients:Array.from(U)};
}
