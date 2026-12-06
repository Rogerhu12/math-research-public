/**
 * Numerical characteristic transport on the supplied scalar itself.
 * All times below are the caller's physical conformal times. A scalar callback
 * returns v, p=v_tau, va=v_theta, vaa=v_thetatheta, pa=v_tautheta and,
 * optionally, vaaa and paa. No time interpolant or angular series is formed.
 */
export function materialRaysFromScalar({times,metric,scalarAt,prepareStage,brackets,extraColumn=()=>[0,0,0],extraLambda=0,angles=256,substeps=6,frequency=3,derivativeStep=1e-5}){
 const N=angles,L=2*Math.PI/frequency;
 if(!brackets||brackets.length!==2||times.length<2||times.some((t,i)=>!Number.isFinite(t)||(i&&t<=times[i-1]))||N<8||N%2||!Number.isInteger(substeps)||substeps<1||(!scalarAt&&!prepareStage))throw Error('inconsistent physical scalar callback, times or turning brackets');
 const at=t=>{const r=metric(t),[b,bp,bpp]=extraColumn(t);return {w2:r.w*r.w*Math.exp(2*extraLambda*b),u:r.u+extraLambda*bp,k:r.k-extraLambda*bpp,b,bp,bpp};};
 function bisect(a,b){const ka=at(a).k;if(ka*at(b).k>=0)throw Error('turning bracket');for(let j=0;j<53;j++){const t=(a+b)/2;if(ka*at(t).k>0)a=t;else b=t;}return (a+b)/2;}
 const root=brackets.map(v=>bisect(v[0],v[1])),mid=(root[0]+root[1])/2,span=root[1]-root[0];
 if(span<=0||root[0]<times[0]||root[1]>times.at(-1))throw Error('turning times outside domain');
 const clock=t=>Math.acos(Math.max(-1,Math.min(1,2*(mid-t)/span))),mesh=[0,...times.filter(t=>root[0]<t&&t<root[1]).map(clock),Math.PI];
 let exactDerivative=true,speedCalls=0;
 function stage(y){const time=mid-span*Math.cos(y)/2,dtau=span*Math.sin(y)/2,r=at(time);let lo=0,hi=times.length-1;while(hi-lo>1){const j=(lo+hi)>>1;if(times[j]<=time)lo=j;else hi=j;}
 const context={time,panel:lo,fraction:Math.min(1,Math.max(0,(time-times[lo])/(times[lo+1]-times[lo]))),metric:r};
 const field=prepareStage?prepareStage(context):theta=>scalarAt(time,theta,context);
 function values(theta){const s=field(theta),C=s.vaa+r.u*s.p-r.w2,M=s.pa-r.u*s.va,D=2*r.w2*s.v-s.p*s.p-s.va*s.va;
  if(!(C<0&&D>0&&r.k<1e-8))throw Error('optical chart loss in direct scalar evaluation');
  const R=Math.sqrt(D),g=Math.sqrt(Math.max(0,-r.k)),c=(-M+g*R)/C;speedCalls++;
  return {s,C,D,R,g,c};}
 return (theta,J,V)=>{const {s,C,D,R,g,c}=values(theta);let ca;
  if(Number.isFinite(s.vaaa)&&Number.isFinite(s.paa)){const C1=s.vaaa+r.u*s.pa,M1=s.paa-r.u*s.vaa,D1=2*(r.w2*s.va-s.p*s.pa-s.va*s.vaa);ca=(-M1+g*D1/(2*R)-c*C1)/C;}
  else if(derivativeStep>0){exactDerivative=false;const h=derivativeStep;ca=(values(theta-2*h).c-8*values(theta-h).c+8*values(theta+h).c-values(theta+2*h).c)/(12*h);}
  else {exactDerivative=false;ca=0;}
  if(!g&&r.bpp)throw Error('the independent fixed-scalar column touches a turning circle');
  const cp=(r.bp*s.va+(r.bpp?r.bpp*R/(2*g):0)+2*g*r.b*r.w2*s.v/R-c*(r.bp*s.p-2*r.b*r.w2))/C;
  return [dtau*c,dtau*ca*J,dtau*(ca*V+cp)];};
 }
 const x=Array.from({length:N},(_,j)=>L*j/N),jac=Array(N).fill(1),sens=Array(N).fill(0);let f0=stage(0);
 for(let i=0;i+1<mesh.length;i++)for(let j=0;j<substeps;j++){const h=(mesh[i+1]-mesh[i])/substeps,y=mesh[i]+j*h,fm=stage(y+h/2),f1=stage(y+h);
  for(let k=0;k<N;k++){const a=x[k],b=jac[k],c=sens[k],q=f0(a,b,c),s=fm(a+h*q[0]/2,b+h*q[1]/2,c+h*q[2]/2),v=fm(a+h*s[0]/2,b+h*s[1]/2,c+h*s[2]/2),t=f1(a+h*v[0],b+h*v[1],c+h*v[2]);x[k]+=h*(q[0]+2*s[0]+2*v[0]+t[0])/6;jac[k]+=h*(q[1]+2*s[1]+2*v[1]+t[1])/6;sens[k]+=h*(q[2]+2*s[2]+2*v[2]+t[2])/6;}f0=f1;}
 return {roots:root,frequency,footRadians:x,materialDerivative:exactDerivative||derivativeStep>0?jac:undefined,extraMetricDerivativeAtFixedScalar:exactDerivative||derivativeStep>0?sens:undefined,speedCalls,angularTangent:exactDerivative?'supplied physical angular derivatives':derivativeStep>0?'centered four-point angular derivative on the same scalar':'omitted'};
}
/** trial.atY must supply physical angular derivatives at the transformed argument. */
export function mobiusScalarCallback(trial,warp=.43,frequency=3){
 if(!(Math.abs(warp)<1))throw Error('Möbius parameter outside the unit disk');
 return (time,theta,{panel,fraction})=>{const x=frequency*theta,y=Math.atan2((1-warp*warp)*Math.sin(x),(1+warp*warp)*Math.cos(x)-2*warp);return trial.atY(panel,fraction,y);};}
