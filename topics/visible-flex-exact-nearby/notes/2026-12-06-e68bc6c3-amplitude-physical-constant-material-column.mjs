/** A posteriori first physical-scalar-constant column on a single material cell.
 * C and M stay fixed, W becomes W+2c. The polynomial tangent may be much
 * coarser than the base flow, because its defect is multiplied by |c|.
 */
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,I,cd}=pairedFieldPrimitives(),p=(x,y)=>cd(x*y,ONE);
export function physicalConstantColumnCell(T,{base,tangent,op,G,g,S,V,basePrice,extent=I('0.00000001')[1],width}){
 const A=T.multiply,one=T.constant(1),D=T.add(one,T.derivative(base.U)),Dy=T.derivative(tangent.U),GG=A(G,g),
  B=A(G,T.subtract(A(g,S),op.M)),E=T.add(A(op.C,tangent.Us),T.add(A(B,Dy),A(A(GG,V),D))),
  sFee=p(basePrice.squareRootResidual,cd(ONE*ONE,I('1.49')[0])),vFee=p(I('1.34')[1],T.subtract(one,A(V,S)).total+p(V.total,sFee)),
  reciprocal=basePrice.reciprocalPrice,e1=p(reciprocal,E.total+p(GG.total,p(sFee,Dy.total)+p(vFee,D.total))),
  e2=p(p(reciprocal,GG.total),p(I('1.34')[1],Dy.total)+p(I('1.18')[1],D.total+p(extent,Dy.total)));
 if(extent>I('0.00000001')[0]+1n)throw Error('physical scalar-constant square-root Taylor domain');
 return{first:p(width,e1),second:p(width,e2),derivative:tangent.U.total,angularDerivative:Dy.total,firstIntegrand:e1,secondIntegrand:e2};
}
