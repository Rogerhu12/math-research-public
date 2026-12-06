import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const {I,U,Z,add,sub,mul,div,scale,sq,exp,fromFloat:F,min,max,toFloat}=A;
const mag=x=>[max(-x[0],x[1]),max(-x[0],x[1])],bot=x=>toFloat(x)[0],top=x=>toFloat(x)[1];
export function materialLabelStrips(o,ext){
 if(!o.complete||!ext.priced||!ext.analyticLabels.admissible)throw Error('true analytic angular map required');
 const q=o.phase,t=o.transport,b=I(q.finiteMaterialStrip),r=F(ext.analyticLabels.best.admittedLabelStrip),
 M=add(F(t.derivativeUpper),mul(F(ext.absoluteC),F(t.physicalConstant.angularDerivative))),inner=scale(div(sub(mul(F(ext.materialSlopeLower),b),F(ext.integratedDefect)),[max(U[0],M[0]),max(U[1],M[1])]),999,1000),
 D=add(mul(M,F(ext.outputLabelDerivativeUpper)),scale(div(F(ext.clockChangeInNormalizedU),inner),2)),
 cap=I('.002'),a=F(.43),jm=div(sub(U,sq(a)),sq(sub(U,mul(a,exp(cap))))),
 H=q.physicalOutputLabel.reduce((s,v,j)=>add(s,mul(scale(mag(F(v)),3*(j+1)),exp(scale(cap,j+1)))),U),
 north=[min(cap[0],div(r,H)[0]),min(cap[0],div(r,H)[0])],ss=min(scale(inner,1,2)[0],div(r,D)[0]),south=[min(cap[0],div([ss,ss],jm)[0]),min(cap[0],div([ss,ss],jm)[0])];
 return {coordinate:'normalized physical material x=3theta',certifiedOutputCoordinateWidth:bot(r),southYPreKAMInner:bot(inner),southTrueT0ComplexDerivativeAtHalfInner:top(D),physicalWarpComplexDerivative:top(jm),northH0ComplexDerivative:top(H),northMaterialHalfStrip:bot(north),southMaterialHalfStrip:bot(south),northThetaHalfStrip:bot(scale(north,1,3)),southThetaHalfStrip:bot(scale(south,1,3))};
}
