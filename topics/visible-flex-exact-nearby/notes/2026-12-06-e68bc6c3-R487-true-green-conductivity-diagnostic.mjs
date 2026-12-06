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
   return{c,s,phi,theta:phi/3,J:3*(aa+bb*Math.cos(y))};});
 if(angles&(angles-1))throw Error('FFT power of two');
 function fftSigned(x){
  const re=Float64Array.from(x),im=new Float64Array(angles);
  for(let i=1,j=0;i<angles;i++){let bit=angles>>1;for(;j&bit;bit>>=1)j^=bit;j^=bit;if(i<j)[re[i],re[j]]=[re[j],re[i]];}
  for(let len=2;len<=angles;len*=2){const arg=-2*Math.PI/len,cr=Math.cos(arg),ci=Math.sin(arg);for(let i=0;i<angles;i+=len){let wr=1,wi=0;for(let j=0;j<len/2;j++){const k=i+j,h=k+len/2,tr=wr*re[h]-wi*im[h],ti=wr*im[h]+wi*re[h];re[h]=re[k]-tr;im[h]=im[k]-ti;re[k]+=tr;im[k]+=ti;const t=wr*cr-wi*ci;wi=wr*ci+wi*cr;wr=t;}}}
  return Array.from({length:maxMode+1},(_,j)=>[(j?2:1)*re[j]/angles,-(j?2:1)*im[j]/angles]);
 }
 const fft=x=>fftSigned(x).map(z=>Math.hypot(...z));
 const pointSet=new Set([0,times.at(-1)]);
 for(let j=0;j<=radialSamples;j++)pointSet.add(times.at(-1)*j/radialSamples);
 for(const x of runtime.K.mesh(runtime.state.gamma).metric.pieceBreaks??[])pointSet.add(x+runtime.K.mesh(runtime.state.gamma).metric.southJoin);
 const bounds=Array.from({length:3},()=>new Float64Array(maxMode+1)),defectSup=new Float64Array(maxMode+1),defectPeaks=[],peaks=[],range={v:[Infinity,-Infinity],W:[Infinity,-Infinity],a:[Infinity,-Infinity]},tail={omittedAfterMode:maxMode,notBounded:true};
 const scalarIntegrals=Array(5).fill(0);let previousScalars=null;
 let fluxMeanDefect=0,pairing=0,pairingLipschitzIntegral=0,previousPair=null,minTrialGradient=Infinity,minTrialEnergy=Infinity,maxA=0;
 for(const t of Array.from(pointSet).filter(t=>t>=0&&t<=times.at(-1)).sort((a,b)=>a-b)){
  let lo=0,hi=N;while(hi-lo>1){const m=(lo+hi)>>1;if(times[m]<=t)lo=m;else hi=m;}const z=Math.min(1,Math.max(0,(t-times[lo])/(times[lo+1]-times[lo]))),cf=trial.coefficients(lo,z),m=R[lo].at(z),w2=m.w*m.w,
   A11=new Float64Array(angles),A12=new Float64Array(angles),A22=new Float64Array(angles),PsTau=new Float64Array(angles),Pt=new Float64Array(angles),Hs=new Float64Array(angles),Ht=new Float64Array(angles),eTau=new Float64Array(angles),eAng=new Float64Array(angles),density=new Float64Array(angles);let mean11=0,mean22=0,meanPs=0,localPair=0;const localScalars=Array(5).fill(0);
  for(let k=0;k<angles;k++){const s=samples[k];let v=0,p=0,q=0,vy=0,py=0;for(let j=0;j<e;j++){v+=cf[j][0]*s.c[j];p+=cf[j][1]*s.c[j];q+=cf[j][2]*s.c[j];vy-=j*cf[j][0]*s.s[j];py-=j*cf[j][1]*s.s[j];}const va=s.J*vy,pa=s.J*py,W=2*v-(p*p+va*va)/w2,d=Math.sqrt(2*v*W);if(!(d>0))throw Error('sample conductivity lost positivity');
   A11[k]=(2*v-va*va/w2)/d;A12[k]=p*va/w2/d;A22[k]=(2*v-p*p/w2)/d;mean11+=A11[k]/angles;mean22+=A22[k]/angles;range.v[0]=Math.min(range.v[0],v);range.v[1]=Math.max(range.v[1],v);range.W[0]=Math.min(range.W[0],W);range.W[1]=Math.max(range.W[1],W);
   const hh=runtime.kw.evaluate(t,s.theta),hcf=runtime.kw.coefficients(t),cc=runtime.kw.cutoff(t);let hta=0;for(let j=1;j<hcf.d.length;j++)hta-=3*j*hcf.d[j]*Math.sin(j*s.phi);
   const Wt=2*p-(2*(p*q+va*pa)-2*m.u*(p*p+va*va))/w2,dl=.5*(p/v+Wt/W),
    At11=(2*p-2*(va*pa-m.u*va*va)/w2)/d-A11[k]*dl,
    At12=(q*va+p*pa-2*m.u*p*va)/w2/d-A12[k]*dl,
    ps=A11[k]*hh.ht+A12[k]*hh.ha,pt=A12[k]*hh.ht+A22[k]*hh.ha,
    d0=hh.ht*ps+hh.ha*pt,fac=-2*runtime.kw.A/runtime.kw.reference,z0=Math.tanh(hh.h-runtime.kw.center);
   if(!(d0>0))throw Error('frozen harmonic trial gradient vanished');
   PsTau[k]=At11*hh.ht+A11[k]*hh.htt+At12*hh.ha+A12[k]*hta;Pt[k]=pt;meanPs+=ps/angles;Hs[k]=hh.ht;Ht[k]=hh.ha;
   eTau[k]=fac*(cc.der*z0+cc.chi*(1-z0*z0)*hh.ht);eAng[k]=fac*cc.chi*(1-z0*z0)*hh.ha;
   density[k]=w2*Math.sqrt(W)/(2*v)**1.5;const angularMeasure=2*Math.PI/angles;localScalars[0]+=density[k]*angularMeasure;localScalars[1]+=z0*density[k]*angularMeasure;localScalars[2]+=z0*z0*density[k]*angularMeasure;localScalars[3]+=(1-z0*z0)**2*d0*angularMeasure;localScalars[4]+=(1-cc.chi)**2*z0*z0*density[k]*angularMeasure;localPair-=(eTau[k]*ps+eAng[k]*pt)/d0*density[k]*2*Math.PI/angles;

  }
  const radialScale=Math.sqrt(mean11/mean22);range.a[0]=Math.min(range.a[0],radialScale);range.a[1]=Math.max(range.a[1],radialScale);
  const sd=fftSigned(PsTau),pt=fftSigned(Pt),rd=sd.map((x,j)=>j?Math.hypot(radialScale*(pt[j][0]-x[1]/(3*j)),radialScale*(pt[j][1]+x[0]/(3*j))):Math.hypot(radialScale*pt[0][0],radialScale*pt[0][1]));
  fluxMeanDefect=Math.max(fluxMeanDefect,Math.abs(meanPs-1));for(let j=0;j<=maxMode;j++)defectSup[j]=Math.max(defectSup[j],rd[j]);
  const localDefect=rd.reduce((a,b)=>a+b,0);if(defectPeaks.length<8||localDefect>defectPeaks.at(-1).bound){defectPeaks.push({tau:t,bound:localDefect,meanPs});defectPeaks.sort((a,b)=>b.bound-a.bound);defectPeaks.length=Math.min(defectPeaks.length,8);}
  let lip=0;for(let k=0;k<angles;k++){minTrialGradient=Math.min(minTrialGradient,Math.hypot(radialScale*Hs[k],Ht[k]));minTrialEnergy=Math.min(minTrialEnergy,radialScale*(A11[k]*Hs[k]*Hs[k]+2*A12[k]*Hs[k]*Ht[k]+A22[k]*Ht[k]*Ht[k]));maxA=Math.max(maxA,Math.abs(A11[k]/radialScale)+Math.abs(A12[k]),Math.abs(radialScale*A22[k])+Math.abs(A12[k]));lip+=Math.hypot(radialScale*eTau[k],eAng[k])*density[k]*2*Math.PI/angles;}
  if(previousPair){pairing+=(t-previousPair.t)*(localPair+previousPair.pair)/2;pairingLipschitzIntegral+=(t-previousPair.t)*(lip+previousPair.lip)/2;}previousPair={t,pair:localPair,lip};
  if(previousScalars)for(let j=0;j<5;j++)scalarIntegrals[j]+=(t-previousScalars.t)*(localScalars[j]+previousScalars.values[j])/2;previousScalars={t,values:localScalars};
  const b=[fft(A11.map(x=>x/radialScale-1)),fft(A12),fft(A22.map(x=>x*radialScale-1))],l=b.map(x=>x.reduce((s,y)=>s+y,0));
  for(let q=0;q<3;q++)for(let j=0;j<=maxMode;j++)bounds[q][j]=Math.max(bounds[q][j],b[q][j]);
  const C=[2*l[0]+l[1],2*l[1]+l[2],l[0]+l[1],l[1]+l[2]],rho=(C[0]+C[3]+Math.sqrt((C[0]-C[3])**2+4*C[1]*C[2]))/2;
  if(peaks.length<8||rho>peaks.at(-1).rho){peaks.push({tau:t,rho,l1:l,radialScale});peaks.sort((a,b)=>b.rho-a.rho);peaks.length=Math.min(peaks.length,8);}
 }
 const l1=bounds.map(x=>x.reduce((s,y)=>s+y,0)),C=[2*l1[0]+l1[1],2*l1[1]+l1[2],l1[0]+l1[1],l1[1]+l1[2]],
  rho=(C[0]+C[3]+Math.sqrt((C[0]-C[3])**2+4*C[1]*C[2]))/2,det=(1-C[0])*(1-C[3])-C[1]*C[2],
  forcing=[2*l1[0]+l1[1],l1[0]+l1[1]],estimatedGradient=rho<1?[( (1-C[3])*forcing[0]+C[1]*forcing[1])/det,(C[2]*forcing[0]+(1-C[0])*forcing[1])/det]:null;
 const [area,meanIntegral,squareIntegral,energy,cutoffTailSquared]=scalarIntegrals,variance=squareIntegral-meanIntegral*meanIntegral/area;
 const defect=[fluxMeanDefect,defectSup.reduce((a,b)=>a+b,0)],dr=[2*defect[0]+defect[1],defect[0]+defect[1]],posterior=rho<1?[((1-C[3])*dr[0]+C[1]*dr[1])/det,(C[2]*dr[0]+(1-C[0])*dr[1])/det]:null;
 const gradientError=posterior?Math.hypot(...posterior):Infinity,denom=Math.sqrt(minTrialEnergy)-Math.sqrt(maxA)*gradientError,estimatedPairingError=denom>0?maxA*gradientError/(Math.sqrt(minTrialEnergy)*denom)*pairingLipschitzIntegral:null;
 return {status:'floating physical-angle conductivity design; radial continuity and all angular tails NOT certified',
  radialSamples:pointSet.size,angles,maxMode,range,coefficientwiseSampledSupremumL1:l1,positiveMatrix:C,estimatedSpectralRadius:rho,estimatedGradient,peaks,tail,
  first24:bounds.map(x=>Array.from(x.slice(0,24))),greenTrial:{sampledFluxDefect:fluxMeanDefect,sampledDefectL1:defect,estimatedPosteriorGradient:posterior,sampledTrialGradientLower:minTrialGradient,sampledTrialEnergyLower:minTrialEnergy,estimatedPairingError,sampledConductivityNorm:maxA,quadraturePairing:pairing,quadraturePairingLipschitzIntegral:pairingLipschitzIntegral,defectPeaks,roundTestDiagnostic:{scope:'annular quadrature only; caps and a uniform round-solution metric ball remain unpaid',area,meanIntegral,squareIntegral,energy,cutoffTailSquared,variance,gap:(6*variance-energy)/4-cutoffTailSquared}}};
}
