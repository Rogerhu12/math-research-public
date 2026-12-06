import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {I,as,one,two,ONE,add,sub,mul,div,sq,max,upper}=pairedFieldPrimitives();
const point=x=>[x,x],hi=x=>upper(x[1]),lo=x=>Number(x[0])/2**128*(1-2e-14)-1e-16;
function isqrt(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const rt=x=>[isqrt(x[0]*ONE),isqrt(x[1]*ONE)+1n],larger=(...x)=>point(max(...x.map(y=>y[1]))),norm=(x,y)=>rt(add(sq(x),sq(y)));
export function normalizedPhysicalBridge(){
 const c=I('.00000001'),z=I('.38823342'),w=I('.63157590'),wu=I('7.00036202'),k=I('9.543'),K=I('9.582'),H=I('1.722'),h2=I('2.966'),P=I('1.510108'),
  f=div(one,mul(w,rt(w))),g=div(f,w),res=add(I('.000000001885'),mul(mul(two,K),c)),C=I('7.524385'),M=I('1.140087'),A=I('8.151067'),
  d=mul(I(3),mul(C,g)),s=mul(I(3),mul(M,g)),a=add(mul(I(3),mul(add(A,div(res,z)),g)),div(mul(two,mul(K,f)),z)),
  v=add(mul(I(12),mul(k,g)),mul(I(15),div(mul(h2,mul(res,g)),w))),J=larger(add(d,s),add(a,s),v),
  phi=div(mul(res,f),z),b=div(one,I(12000)),lambda=I('.00000000000004362'),
  kw=mul(lambda,norm(mul(I('19.127'),h2),mul(I('12.780'),H))),
  l=div(one,rt(add(one,sq(div(I('3.14159265358979'),I('1.95')))))),
  dt0=I('.000002451'),dr0=I('.000000009683'),dt=add(dt0,mul(I(14890),c)),dr=add(dr0,mul(I('98.447'),c)),
  c0=sub(sub(sub(sub(div(z,mul(wu,rt(wu))),mul(mul(two,b),mul(M,f))),mul(sq(b),add(mul(add(A,div(res,z)),f),mul(add(mul(two,k),div(mul(I(3),mul(h2,res)),w)),f)))),add(mul(sq(b),dt),mul(b,dr))),mul(mul(kw,b),rt(add(one,mul(two,sq(b)))))),
  colFactor=mul(mul(two,h2),sub(div(one,z),one)),slope=div(mul(H,P),z),N=I('.000000002565'),
  eta=mul(N,add(mul(colFactor,I('1.235')),mul(slope,I('13.261')))),control=mul(N,add(colFactor,mul(slope,I(5)))),
  cstar=I('15.163843'),zInv=I('48.587'),feed=add(one,mul(cstar,mul(zInv,b))),baseDrift=mul(l,add(norm(dt0,dr0),kw));
 return {state:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',constantRadius:hi(c),FAlongPath:hi(res),baseKWConformal:hi(kw),centralL2TraceFactor:hi(l),baseCentralWeakPerturbation:hi(baseDrift),
 commonWeakPrincipalDerivative:hi(J),phiAlongPath:hi(phi),allModesMeridianCoercivity:lo(c0),allModesMeridianInverse:hi(div(one,c0)),physicalMetricNormalizedCorrections:{eta:hi(eta),compact:hi(control),projectedFunctionalEta:hi(mul(eta,feed)),projectedFunctionalCompact:hi(mul(control,feed))},
 central:[[3,'578.589'],[7,'13815.628']].map(([m,U])=>{const t=I(U),angularFactor=add(one,mul(l,add(I(3*m),I('1.001')))),basePhi=div(mul(I('.000000001885'),f),z),
   baseFinite=add(mul(basePhi,angularFactor),kw),unboundedMouth=add(mul(basePhi,add(I(3*m+1),I('1.001'))),kw),
   angle=mul(phi,angularFactor),E=add(mul(c,J),add(angle,kw));
  return {m,baseFiniteWeakPerturbation:hi(baseFinite),baseInverse:hi(div(t,sub(one,mul(t,baseFinite)))),fullAnnulusPortSpaceWeakPerturbation:hi(unboundedMouth),physicalPathWeakPerturbation:hi(E),physicalPathInverse:hi(div(t,sub(one,mul(t,E))))};
 })};
}
if(process.argv[1]?.endsWith('R487-low-schur-normalized-physical-bridge.mjs'))console.log(JSON.stringify(normalizedPhysicalBridge(),null,2));
