import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {completeOpticalSquareRootSeed,opticalReciprocalSeed,opticalInverseSquareRootSeed} from './2026-12-06-e68bc6c3-amplitude-optical-polynomial-square-root.mjs';
import {prepareShapeColumns,materialAngularBasis,scalarTimeRange} from './2026-12-07-e68bc6c3-R487-phase-density-metric-shapes.mjs';
const {ONE,I,cd,fd,div,sub,add,mul,neg,as,qr,zero,one,absTop,upper,lower}=pairedFieldPrimitives();
const abs=x=>x<0n?-x:x,cp=(x,y)=>cd(x*y,ONE),sym=x=>[-x,x],mid=x=>(x[0]+x[1])>>1n;
function radialBall(T,q){const c=mid(q);return T.model([[c]],[[0n]],q[1]-c);}
function withError(T,P,fee){return T.model(P.re,P.im,P.error+fee,P.support);}
function angularMeanProduct(T,P,H){
 if(H.re.length!==1)throw Error('static angular weight required');
 const m=Math.min(P.K,H.K),coeff=[],err=cp(P.error,H.total)+cp(P.norm,H.error);
 for(let t=0;t<P.re.length;t++){let s=0n;for(let j=-m;j<=m;j++){const i=P.K+j,k=H.K+j;s+=P.re[t][i]*H.re[0][k]+P.im[t][i]*H.im[0][k];}
  coeff.push([fd(s,ONE),cd(s,ONE)]);}
 return T.fromIntervals(coeff.map(q=>[q]),coeff.map(()=>[zero]),err);
}
function integrateScalar(P){
 if(P.K!==0)throw Error('mean polynomial expected');let x=sym(P.error);
 for(let i=0;i<P.re.length;i+=2)x=add(x,qr(P.re[i][0],ONE*BigInt(i+1)));
 return x;
}
export function signedPhaseObservation(runtime,data,{takeResponse=null}={}){
 const col=prepareShapeColumns(runtime,data),names=['constant','eta','lambda',...(takeResponse?['lambda3','lambda7']:[])],
  sums=names.map(()=>zero),cost=names.map(()=>0n),terms=names.map(()=>0n);
 let basis=null,accepted=0,coverage=0n,minN=ONE*1000n,peakClock=0n;
 function onCell(o){
  const {T,ph,op,speed,lo,hi,parent,q,J,r}=o,A=T.multiply,plus=T.add,minus=T.subtract,k=T.constant,oneT=k(1),two=k(2);
  if(!basis)basis=materialAngularBasis(T,runtime.state.warp,7);
  const opts={modes:64,grid:512,timeDegree:3},Si=completeOpticalSquareRootSeed(T,op.W,opts),
   sq=minus(A(Si,Si),op.W).total,S=withError(T,Si,cd(sq*ONE,I('1.49')[0])),
   vi=opticalInverseSquareRootSeed(T,op.W,Si,opts),ri=minus(A(S,vi),oneT).total,V=withError(T,vi,cd(ri*ONE,I('.794')[0])),
   IV=A(V,V),CI=opticalReciprocalSeed(T,op.C,opts),cinv=withError(T,CI,cd(minus(A(op.C,CI),oneT).total*ONE,I('.388')[0])),
   w2=radialBall(T,div(one,scalarTimeRange(ph.invW2))),C=op.C,C2=A(C,C),N=minus(A(speed,S),op.M),va=A(J,T.derivative(ph.v)),
   X=withError(T,A(minus(A(op.M,op.M),A(A(speed,speed),op.W)),cinv),cd(I('.00000000234')[1]*ONE,I('.388')[0])),
   nV=A(speed,V),dt=ph.clockDerivative,gamma=minus(k(0),A(two,IV)),dtn=col.timeOverRoot(T,o),
   top=radialBall(T,dtn),G0=A(dt,A(C,minus(k(0),A(A(w2,nV),k(1))))),
   Gp=A(dt,plus(A(ph.u,N),A(C,A(nV,ph.vt)))),
   Ga=A(dt,plus(A(ph.u,X),A(nV,A(N,ph.vt)))),
   Gh=A(two,A(dt,minus(A(k(-1),A(A(w2,nV),A(C,ph.v))),A(w2,N)))),
   Gu=A(dt,minus(A(N,ph.vt),A(C,va))),Gk=A(T.constant(.5),A(top,A(C,S))),
   inputs=col.shapes(T,parent,q.clock),r2=A(r,r);
  if(sq>=I('.01')[0]||Si.re[0].reduce((a,b)=>a+b,0n)<=Si.error)throw Error('positive square-root sign on phase observation');
  peakClock=peakClock>dtn[1]?peakClock:dtn[1];
  const P=v=>A(gamma,v),Y0=P(G0),YP=P(Gp),YA=P(Ga),metric=inputs.map(v=>P(plus(plus(A(Gh,v.g),A(Gu,v.du)),A(Gk,v.dk))));
  const fields=[Y0,...metric];
  // Here r^2 varies in time. Multiply before projecting against the fixed material measure.
  function take(i,raw){
   const scaled=A(r2,raw),projection=angularMeanProduct(T,scaled,basis.jac),
    value=mul([hi-lo,hi-lo],integrateScalar(projection));
   sums[i]=add(sums[i],value);terms[i]+=cp(hi-lo,raw.total);
  }
  for(let j=0;j<3;j++)take(j,fields[j]);
  if(takeResponse){
   const trials=takeResponse(T,o,basis);
   for(let n=0;n<trials.length;n++){
    const t=trials[n],raw=plus(metric[1],plus(A(radialBall(T,t.eta),metric[0]),plus(A(Y0,t.z),plus(A(YP,t.p),A(YA,t.a)))));
    take(3+n,raw);
   }
  }
  accepted++;coverage+=hi-lo;
 }
 function finish(info,fullState){
  if(ONE-coverage!==col.gapWidth)throw Error('inconsistent material cover');
  const errs=I(info.fittedDensityError)[1]+I('.0000424')[1],rmax=I(info.maxTrialL1)[1];
  // Quoted physical real A' lies in [0.99997286935,1.00002713069]. Q_N>.7416.
  const rr=cp(errs,2n*rmax+errs),gapSize=cp(col.gapWidth,(ONE+col.gapClock)*1000000n);
  const prices=sums.map((x,j)=>{
   const gapFee=j<3?gapSize:cp(gapSize,takeResponse.globalSize(j-3)),werr=cp(rr,terms[j]),all=add(x,sym(werr+gapFee));
   return {name:names[j],modelIntegral:x.map(v=>v.toString()),weightChange:upper(werr),gapFee:upper(gapFee),
    integral:[-upper(-all[0]),upper(all[1])],unweightedAbsolute:upper(terms[j])};
  });
  return {accepted,coverageQ128:coverage.toString(),uncoveredClockQ128:(ONE-coverage).toString(),curveErrorQ128:errs.toString(),rhoSquareErrorQ128:rr.toString(),
   peakDividedClockQ128:peakClock.toString(),prices,state:fullState,clockLeafCount:col.leaves};
 }
 return {onCell,finish};
}