/** Algebraic reduction of the entire angular transport error on one cubic-clock cell.
 * All arguments use the same real panel coordinate and the same complex angular strip. */
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,cd,I,upper}=pairedFieldPrimitives(),p=(a,b)=>cd(a*b,ONE);
export function priceTransportResidualCell(T,{v,vt,u,invW2,clockDerivative,rootCurvatureOverW,J,U,Us,S,timeWidth}){
 const one=T.constant(1),two=T.constant(2),A=T.multiply,D=T.derivative,add=T.add,sub=T.subtract;
 const va=A(J,D(v)),vaa=A(J,D(va)),pa=A(J,D(vt)),
 C=sub(A(add(vaa,A(u,vt)),invW2),one),M=A(sub(pa,A(u,va)),invW2),
 W=sub(A(two,v),A(invW2,add(A(vt,vt),A(va,va)))),Dy=add(one,D(U)),
 G=A(clockDerivative,J),SQ=sub(A(S,S),W);
 let seed=0n;for(const x of S.re[0])seed+=x;
 if(seed<=S.error||SQ.total>=I('.01')[0])throw Error('positive square-root branch was not certified on this cell');
 const E=add(A(C,Us),A(A(G,sub(A(rootCurvatureOverW,S),M)),Dy)),
 reciprocal=cd(ONE*ONE,I('.14232')[0]),invBoth=cd(ONE*ONE,I('1.49')[0]);
 const basic=p(E.total,reciprocal),sqrtCost=p(p(p(p(p(G.total,rootCurvatureOverW.total),Dy.total),SQ.total),invBoth),reciprocal);
 return {strictNumerator:E.total,squareRootResidual:SQ.total,integrandBound:basic+sqrtCost,integralUpper:p(timeWidth,basic+sqrtCost),
  print:{strictNumerator:upper(E.total),squareRootResidual:upper(SQ.total),integrandBound:upper(basic+sqrtCost),integralUpper:upper(p(timeWidth,basic+sqrtCost))}};
}
