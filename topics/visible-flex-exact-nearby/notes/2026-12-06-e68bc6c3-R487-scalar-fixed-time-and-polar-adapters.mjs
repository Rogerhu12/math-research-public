/* Floating scalar-solver adapters for the exact metric definition R487.
 * The material times are fixed dyadic input; eta changes the metric at those
 * times, and never re-labels old gamma nodes. The polar leading operator is
 * evaluated in Mobius coordinates before finite projection, avoiding a
 * physically truncated change-of-basis Jacobian. Nonlinear polar corrections
 * remain numerical; R484 supplies their separate whole-space price. */
export function makeFixedTimeMetricMesh(createFrozenMetric,metricData,times,options={}){
 const cache=new Map();
 function mesh(eta){
  if(cache.has(eta))return cache.get(eta);
  const metric=createFrozenMetric(metricData,{eta,lambda:options.lambdaMetric??0,logBump:options.logBump??(()=>[0,0,0])});
  const R=times.slice(0,-1).map((t,i)=>{const dt=times[i+1]-t,at=f=>({...metric.at(t+f*dt),dt,tau:t+f*dt,eta});return {...at(.5),at};});
  const z={R,metric};cache.set(eta,z);if(cache.size>12)cache.delete(cache.keys().next().value);return z;
 }
 return {mesh,times};
}
export function makeCachedMobiusScalarBoundary(scalarPolarPort,mobiusCosineMatrix,opts={}){
 const degree=opts.degree??46,warp=opts.warp??.43,physicalDegree=opts.physicalDegree??128,pad=opts.pad??5,
 e=degree+1,p=physicalDegree+1,P=mobiusCosineMatrix(degree,physicalDegree,warp),
 U=mobiusCosineMatrix(physicalDegree+pad,degree,-warp),K=opts.jacobianLowBlock??8,
 AA=(1+warp*warp)/(1-warp*warp),BB=2*warp/(1-warp*warp),
 principal=Array.from({length:e},()=>new Float64Array(e)),
 physicalMean=Float64Array.from({length:e},(_,j)=>(-warp)**j),cache=new Map(),
 stats={fullCalls:0,cacheHits:0,lowJacCalls:0};
 for(let j=1;j<e;j++){principal[j][j]=3*AA*j;principal[j-1][j]+=3*BB*j/2;if(j+1<e)principal[j+1][j]+=3*BB*j/2;}
 function boundary(row,Y,sign,jac=false){
  const key=sign+"|"+row.w+"|"+Array.from(Y.slice(0,e)).join(",");
  let entry=cache.get(key);
  if(!entry){
   const input=Array.from({length:p},(_,n)=>{let s=0;for(let j=0;j<e;j++)s+=P[n][j]*Y[j];return s;});
   const cap=scalarPolarPort(input,{w:row.w,north:sign<0,pad,volterraSteps:opts.volterraSteps??120});
   const delta=cap.pFull.map((x,n)=>x-(n<p&&n?sign*3*n*input[n]:0)),values=new Float64Array(e);
   for(let i=0;i<e;i++){for(let j=0;j<e;j++)values[i]+=sign*principal[i][j]*Y[j];for(let n=0;n<delta.length;n++)values[i]+=U[i][n]*delta[n];}
   entry={input,cap,values,J:null};cache.set(key,entry);stats.fullCalls++;if(cache.size>8)cache.delete(cache.keys().next().value);
  }else stats.cacheHits++;
  if(jac&&!entry.J){
   const low=scalarPolarPort(entry.input.slice(0,K+1),{w:row.w,north:sign<0,pad:opts.lowPad??5,volterraSteps:opts.volterraSteps??120,jacobian:true}),cap=entry.cap,
    diag0=sign*row.w*cap.rho/(cap.u*cap.d0),low0=sign*row.w*low.rho/(low.u*low.d0),
    J=principal.map(r=>Float64Array.from(r,x=>sign*x));
   for(let j=0;j<e;j++)J[0][j]+=diag0*physicalMean[j];
   for(let i=0;i<e;i++)for(let n=0;n<=K;n++)for(let k=0;k<=K;k++){
    const d=low.J[n][k]-(n===k?(n?sign*3*n:low0):0);if(!d)continue;
    for(let j=0;j<e;j++)J[i][j]+=U[i][n]*d*P[k][j];
   }
   entry.J=J;stats.lowJacCalls++;
  }
  return {values:entry.values,J:jac?entry.J:null,cap:entry.cap};
 }
 function boundaryParameter(row,Y,sign,port){
  const mass=row.dEta?.[0]??0,z=new Float64Array(e);if(mass===0)return z;
  if(!port?.J)port=boundary(row,Y,sign,true);
  for(let i=0;i<e;i++){let d=port.values[i];for(let j=0;j<e;j++)d-=port.J[i][j]*Y[j];z[i]=2*mass*d;}
  return z;
 }
 return {boundary,boundaryParameter,principal,P,U,stats};
}
