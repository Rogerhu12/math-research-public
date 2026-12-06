/* Floating design of a true two-pole Green-coordinate certificate.
 * Every angular coefficient here is sampled; no continuous norm is claimed.
 * The diagnostic uses the single balanced C4 scalar and the physical angle.
 */
export function conductivityDiagnostic(runtime,{angles=1024,radialSamples=768,maxMode=256}={}){
 const trial=runtime.makeTrial(),R=runtime.K.mesh(runtime.state.gamma,runtime.state.cfg).R,
  times=runtime.times,N=R.length,e=runtime.state.degree+1,a=runtime.state.warp,
  aa=(1+a*a)/(1-a*a),bb=2*a/(1-a*a),
  samples=Array.from({length:angles},(_,k)=>{
   const phi=2*Math.PI*k/angles,y=2*Math.atan2((1+a)*Math.sin(phi/2),(1-a)*Math.cos(phi/2)),
    c=new Float64Array(e),s=new Float64Array(e);
   for(let j=0;j<e;j++){c[j]=Math.cos(j*y);s[j]=Math.sin(j*y);}
   return{c,s,J:3*(aa+bb*Math.cos(y))};});
 if(angles&(angles-1))throw Error('FFT power of two');
 function fft(x){
  const re=Float64Array.from(x),im=new Float64Array(angles);
  for(let i=1,j=0;i<angles;i++){let bit=angles>>1;for(;j&bit;bit>>=1)j^=bit;j^=bit;if(i<j)[re[i],re[j]]=[re[j],re[i]];}
  for(let len=2;len<=angles;len*=2){const arg=-2*Math.PI/len,cr=Math.cos(arg),ci=Math.sin(arg);for(let i=0;i<angles;i+=len){let wr=1,wi=0;for(let j=0;j<len/2;j++){const k=i+j,h=k+len/2,tr=wr*re[h]-wi*im[h],ti=wr*im[h]+wi*re[h];re[h]=re[k]-tr;im[h]=im[k]-ti;re[k]+=tr;im[k]+=ti;const t=wr*cr-wi*ci;wi=wr*ci+wi*cr;wr=t;}}}
  return Array.from({length:maxMode+1},(_,j)=>(j?2:1)*Math.hypot(re[j],im[j])/angles);
 }
 const pointSet=new Set([0,times.at(-1)]);
 for(let j=0;j<=radialSamples;j++)pointSet.add(times.at(-1)*j/radialSamples);
 for(const x of runtime.K.mesh(runtime.state.gamma).metric.pieceBreaks??[])pointSet.add(x+runtime.K.mesh(runtime.state.gamma).metric.southJoin);
 const bounds=Array.from({length:3},()=>new Float64Array(maxMode+1)),peaks=[],range={v:[Infinity,-Infinity],W:[Infinity,-Infinity],a:[Infinity,-Infinity]},tail={omittedAfterMode:maxMode,notBounded:true};
 for(const t of Array.from(pointSet).filter(t=>t>=0&&t<=times.at(-1)).sort((a,b)=>a-b)){
  let lo=0,hi=N;while(hi-lo>1){const m=(lo+hi)>>1;if(times[m]<=t)lo=m;else hi=m;}const z=Math.min(1,Math.max(0,(t-times[lo])/(times[lo+1]-times[lo]))),cf=trial.coefficients(lo,z),m=R[lo].at(z),w2=m.w*m.w,
   A11=new Float64Array(angles),A12=new Float64Array(angles),A22=new Float64Array(angles);let mean11=0,mean22=0;
  for(let k=0;k<angles;k++){const s=samples[k];let v=0,p=0,vy=0;for(let j=0;j<e;j++){v+=cf[j][0]*s.c[j];p+=cf[j][1]*s.c[j];vy-=j*cf[j][0]*s.s[j];}const va=s.J*vy,W=2*v-(p*p+va*va)/w2,d=Math.sqrt(2*v*W);if(!(d>0))throw Error('sample conductivity lost positivity');
   A11[k]=(2*v-va*va/w2)/d;A12[k]=p*va/w2/d;A22[k]=(2*v-p*p/w2)/d;mean11+=A11[k]/angles;mean22+=A22[k]/angles;range.v[0]=Math.min(range.v[0],v);range.v[1]=Math.max(range.v[1],v);range.W[0]=Math.min(range.W[0],W);range.W[1]=Math.max(range.W[1],W);
  }
  const radialScale=Math.sqrt(mean11/mean22);range.a[0]=Math.min(range.a[0],radialScale);range.a[1]=Math.max(range.a[1],radialScale);
  const b=[fft(A11.map(x=>x/radialScale-1)),fft(A12),fft(A22.map(x=>x*radialScale-1))],l=b.map(x=>x.reduce((s,y)=>s+y,0));
  for(let q=0;q<3;q++)for(let j=0;j<=maxMode;j++)bounds[q][j]=Math.max(bounds[q][j],b[q][j]);
  const C=[2*l[0]+l[1],2*l[1]+l[2],l[0]+l[1],l[1]+l[2]],rho=(C[0]+C[3]+Math.sqrt((C[0]-C[3])**2+4*C[1]*C[2]))/2;
  if(peaks.length<8||rho>peaks.at(-1).rho){peaks.push({tau:t,rho,l1:l,radialScale});peaks.sort((a,b)=>b.rho-a.rho);peaks.length=Math.min(peaks.length,8);}
 }
 const l1=bounds.map(x=>x.reduce((s,y)=>s+y,0)),C=[2*l1[0]+l1[1],2*l1[1]+l1[2],l1[0]+l1[1],l1[1]+l1[2]],
  rho=(C[0]+C[3]+Math.sqrt((C[0]-C[3])**2+4*C[1]*C[2]))/2,det=(1-C[0])*(1-C[3])-C[1]*C[2],
  forcing=[2*l1[0]+l1[1],l1[0]+l1[1]],estimatedGradient=rho<1?[( (1-C[3])*forcing[0]+C[1]*forcing[1])/det,(C[2]*forcing[0]+(1-C[0])*forcing[1])/det]:null;
 return {status:'floating physical-angle conductivity design; radial continuity and all angular tails NOT certified',
  radialSamples:pointSet.size,angles,maxMode,range,coefficientwiseSampledSupremumL1:l1,positiveMatrix:C,estimatedSpectralRadius:rho,estimatedGradient,peaks,tail,
  first24:bounds.map(x=>Array.from(x.slice(0,24)))};
}
