/** Full Taylor--Laurent optical residual on one common material-time subcell. */
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,cd,I,upper}=pairedFieldPrimitives(),p=(a,b)=>cd(a*b,ONE);
export function fullOpticalPolynomials(T,{v,vt,u,invW2,J,vY,vYY,pY}){
 const one=T.constant(1),two=T.constant(2),A=T.multiply,D=T.derivative,add=T.add,sub=T.subtract,
  va=A(J,vY??D(v)),vaa=vYY?A(J,add(A(D(J),vY),A(J,vYY))):A(J,D(va)),pa=A(J,pY??D(vt)),
  C=sub(A(add(vaa,A(u,vt)),invW2),one),M=A(sub(pa,A(u,va)),invW2),
  W=sub(A(two,v),A(invW2,add(A(vt,vt),A(va,va))));return{C,M,W};
}
export function priceTransportResidualCell(T,data){
 const {clockDerivative,rootCurvatureOverW,J,U,Us,S,timeWidth}=data,
  {C,M,W}=data.optical??fullOpticalPolynomials(T,data),one=T.constant(1),A=T.multiply,D=T.derivative,add=T.add,sub=T.subtract,
  G=A(clockDerivative,J),SQ=sub(A(S,S),W);
 let seed=0n;for(const x of S.re[0])seed+=x;
 if(seed<=S.error||SQ.total>=I('.01')[0])throw Error('positive square-root branch was not certified on this cell');
 const B=A(G,sub(A(rootCurvatureOverW,S),M));let Dy=add(one,D(U)),E=add(A(C,Us),A(B,Dy)),orientationChange=0n;
 if(data.correction){const fix=data.correction(T,{E,C,B,Dy});E=fix.E;Dy=fix.Dy;orientationChange=fix.orientationChange;}
 let reciprocal=cd(ONE*ONE,I('.24325')[0]);const invBoth=cd(ONE*ONE,I('1.49')[0]);
 if(data.inverseC){const e=sub(A(C,data.inverseC),one).total;
  if(e<ONE){const local=cd(ONE*data.inverseC.total,ONE-e);if(local<reciprocal)reciprocal=local;}}
 const basic=p(E.total,reciprocal),sqrtCost=p(p(p(p(p(G.total,rootCurvatureOverW.total),Dy.total),SQ.total),invBoth),reciprocal);
 return {orientationChange,reciprocalPrice:reciprocal,strictNumerator:E.total,squareRootResidual:SQ.total,integrandBound:basic+sqrtCost,integralUpper:p(timeWidth,basic+sqrtCost),
  print:{strictNumerator:upper(E.total),squareRootResidual:upper(SQ.total),integrandBound:upper(basic+sqrtCost),integralUpper:upper(p(timeWidth,basic+sqrtCost))}};
}
