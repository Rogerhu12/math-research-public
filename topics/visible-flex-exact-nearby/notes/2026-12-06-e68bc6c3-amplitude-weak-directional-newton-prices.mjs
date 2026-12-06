import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,scale,fromFloat,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {supportMetricLadder} from './2026-12-06-e68bc6c3-amplitude-scalar-witness-global-metric-enclosures.mjs';
export function physicalWeakStepPrices(metric){
 const S=supportMetricLadder(metric),view=new DataView(new ArrayBuffer(8));view.setBigUint64(0,BigInt('0x'+metric.knots.at(-1)[0]),false);
 const l=-4.632,r=view.getFloat64(0,false)+5.20001,N=1536;let a=Z,b=Z;
 for(let j=0;j<N;j++){const x=l+(r-l)*j/N,y=l+(r-l)*(j+1)/N,h=sub(fromFloat(y),fromFloat(x)),w=mul(I('1.0000201'),fromFloat(S(x,y)[1])),z=mul(h,sq(w));a=add(a,z);b=add(b,mul(z,sq(w)));}
 const j1=sqrt(a),j2=sqrt(b),e=I('.00001'),g=I('1.722'),P=I('1.512'),A=I('.513'),K=I('2.477'),Wa=I('.63154'),v=I('2.21212'),vmin=I('.58740'),C=I('.38821'),upperC=I('7.525'),M=I('1.141'),U2=add(sq(A),sq(P)),G=sqrt(U2),vH=I('10.294'),H=sqrt(I(2)),pw=mul(Wa,sqrt(Wa)),ew=exp(scale(e,2)),delta=I('2.00003'),re=I('2.0001'),
  W1=scale(add(U,add(P,A)),2),W2=I(2),Fcoef=div(scale(add(U,add(P,A)),3),mul(pw,Wa)),fl=div(U,mul(C,pw)),norm=(p,q)=>sqrt(add(sq(p),sq(q))),
  dc=add(scale(add(U,div(U,C)),2),div(P,C)),jointF=add(Fcoef,div(add(I(2),add(div(scale(U2,3),Wa),dc)),pw)),
  diag=add(add(P,I(3)),mul(add(U,re),e)),off=add(add(U,A),e),
  coft=add(mul(I('15.677'),add(re,U)),scale(M,2)),
  kj=add(W2,add(mul(scale(v,2),re),scale(delta,2))),
  q2=add(W1,add(mul(W2,e),mul(scale(add(v,e),2),delta))),
  nonlin=add(coft,add(sq(diag),add(sq(off),add(mul(K,kj),q2)))),
  dW=add(I(2),add(mul(delta,U2),add(mul(scale(ew,2),mul(G,H)),mul(scale(ew,2),e)))),
  newW=sub(Wa,mul(e,dW)),rho=exp(mul(e,add(I(2),div(scale(dW,3,2),newW)))),
  oldDW=mul(scale(G,2),add(U,vH)),dDW=add(scale(H,2),add(mul(scale(delta,2),mul(vH,G)),add(mul(scale(ew,2),mul(vH,H)),add(mul(scale(ew,4),add(G,mul(H,e))),mul(scale(ew,2),sq(add(G,mul(H,e)))))))),
  gl=add(I(2),scale(add(div(dDW,newW),div(mul(oldDW,dW),mul(Wa,newW))),3,2)),
  mr=mul(rho,add(U,mul(e,mul(g,gl)))),
  // A'=(l*/l')(-b'/w'^2), with l*=l on the anchor.
  phi=add(I(6),add(div(scale(dW,2),newW),add(div(I(2),sub(vmin,e)),div(diag,sub(C,mul(e,diag)))))),
  qkw=div(mul(sqrt(I('4.42428')),I('1.99948')),scale(sq(vmin),4)),kprice=mul(j2,mul(qkw,mul(phi,exp(mul(e,phi))))),
  fixed=div(mul(j2,add(I(2),scale(K,2))),pw),joint=div(mul(j2,nonlin),pw),
  oldFixed=norm(mul(j2,Fcoef),mul(j1,fl)),oldJoint=norm(mul(j2,jointF),mul(j1,fl));
 return Object.fromEntries(Object.entries({radiusL2:j1,radiusSquaredL2:j2,rawQuadraticFixed:add(I(2),scale(K,2)),rawQuadraticJoint:nonlin,
 fixedWeakQuadratic:fixed,jointWeakQuadratic:joint,oldResidualCoefficientFixed:oldFixed,oldResidualCoefficientJoint:oldJoint,
 mixedAuxiliarySource:kprice,maxMultiplicationOnH1At1eMinus5:mr,logRatioGradientOverStep:mul(g,gl),logRatioSupOverStep:add(I(2),div(scale(dW,3,2),newW))}).map(([k,t])=>[k,toFloat(t)[1]]));
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('amplitude-weak-directional-newton-prices.mjs')){
 const {readFileSync}=await import('node:fs'),m=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url),'utf8'));console.log(JSON.stringify(physicalWeakStepPrices(m),null,2));
}