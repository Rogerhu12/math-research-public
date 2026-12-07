"use strict";
/* Reproduce with node; no external library, network, random sampling or input file. */
const buildIntervalEngine = (function(){
const raw=new ArrayBuffer(8),dv=new DataView(raw);
function next(x,up){if(Number.isNaN(x))return x;if(x===Infinity)return up?x:Number.MAX_VALUE;if(x===-Infinity)return up?-Number.MAX_VALUE:x;if(x===0)return up?Number.MIN_VALUE:-Number.MIN_VALUE;dv.setFloat64(0,x,false);let q=dv.getBigUint64(0,false);q+=(x>0)===up?1n:-1n;dv.setBigUint64(0,q,false);return dv.getFloat64(0,false)}
const lo=x=>next(x,false),hi=x=>next(x,true),I=x=>Array.isArray(x)?x:[x,x],add=(a,b)=>{a=I(a);b=I(b);return[lo(a[0]+b[0]),hi(a[1]+b[1])]},neg=a=>{a=I(a);return[-a[1],-a[0]]},sub=(a,b)=>add(a,neg(b)),mul=(a,b)=>{a=I(a);b=I(b);let x=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return[lo(Math.min(...x)),hi(Math.max(...x))]},div=(a,b)=>{b=I(b);if(b[0]<=0&&b[1]>=0)throw Error("zero divisor");return mul(a,[lo(1/b[1]),hi(1/b[0])])},rat=(a,b)=>div(a,b),pow=(a,n)=>{let o=I(1);for(let j=0;j<n;j++)o=mul(o,a);return o},absmax=a=>Math.max(Math.abs(a[0]),Math.abs(a[1]));
function sin(a){let x=I(a),xx=mul(x,x),term=x,s=term;for(let k=1;k<=16;k++){term=div(neg(mul(term,xx)),(2*k)*(2*k+1));s=add(s,term)}let r=absmax(x);let rem=1;for(let j=1;j<=35;j++)rem=hi(rem*r/j);return add(s,[-rem,rem])}
function cos(a){let x=I(a),xx=mul(x,x),term=I(1),s=term;for(let k=1;k<=16;k++){term=div(neg(mul(term,xx)),(2*k-1)*(2*k));s=add(s,term)}let r=absmax(x);let rem=1;for(let j=1;j<=34;j++)rem=hi(rem*r/j);return add(s,[-rem,rem])}
function leg8(x){let y=mul(x,x);return div(add(mul(y,add(mul(y,add(mul(y,sub(mul(6435,y),12012)),6930)),-1260)),35),128)}
function leg8p(x){let y=mul(x,x);return div(mul(x,add(mul(y,add(mul(y,sub(mul(51480,y),72072)),27720)),-2520)),128)}
const roots=[.1834346424956498,.5255324099163290,.7966664774136267,.9602898564975363].map(x=>[lo(x-1e-12),hi(x+1e-12)]);
let nodes=[],weights=[],proof=[];
for(const r of roots){const p=leg8([r[0],r[0]]),q=leg8([r[1],r[1]]);if(!(p[1]<0&&q[0]>0||p[0]>0&&q[1]<0))throw Error("unproved Gauss root");const dp=leg8p(r),w=div(2,mul(sub(1,mul(r,r)),mul(dp,dp)));nodes.push(neg(r),r);weights.push(w,w);proof.push({root:r,left:p,right:q,weight:w})}
function atanSmall(x){const xx=mul(x,x);let term=x,out=x;for(let j=1;j<32;j++){term=mul(term,xx);out=add(out,mul(j%2?-1:1,div(term,2*j+1)))}const rem=div(mul(term,xx),65);return add(out,[-absmax(rem),absmax(rem)])}
const pi=sub(mul(16,atanSmall(rat(1,5))),mul(4,atanSmall(rat(1,239))));
const period=add(mul(2,pi),mul(rat(1264,100),rat(299,300)));
const half=sub(div(period,4),rat(322,100));
const cutNumerators=[0,16,36,48,63,75,112,120],cuts=cutNumerators.map(v=>rat(v,100));
function bump(x,l,r){let u=div(sub(x,l),sub(r,l));return pow(mul(4,mul(u,sub(1,u))),8)}
function angle(x,segment){const t=mul(x,sub(1,mul(rat(8,100),pow(sub(1,div(mul(x,x),mul(half,half))),6))));
const f=segment<3?mul(x,pow(sub(1,div(mul(x,x),rat(2304,10000))),8)):I(0);
const b=segment>=2&&segment<6?mul(bump(x,rat(36,100),rat(112,100)),mul(rat(2,10),sub(div(mul(2,sub(x,rat(36,100))),rat(76,100)),1))):I(0);
const c=segment>=1&&segment<4?bump(x,rat(16,100),rat(63,100)):I(0);
const d=segment>=5?bump(x,rat(75,100),rat(120,100)):I(0);
return {t,B:[f,b,c,d]}}
let samples=[];
for(let k=0;k<cuts.length-1;k++){const n=cutNumerators[k+1]-cutNumerators[k];for(let j=0;j<n;j++){const left=add(cuts[k],mul(sub(cuts[k+1],cuts[k]),rat(j,n))),right=add(cuts[k],mul(sub(cuts[k+1],cuts[k]),rat(j+1,n)));const center=div(add(left,right),2),radius=div(sub(right,left),2);for(let p=0;p<8;p++){let x=add(center,mul(radius,nodes[p]));samples.push({...angle(x,k),weight:mul(radius,weights[p])})}}}
function integrate(coef){let F=[I(0),I(0)],J=Array.from({length:2},()=>Array.from({length:4},()=>I(0)));
for(const p of samples){let dt=I(0);for(let k=0;k<4;k++)dt=add(dt,mul(p.B[k],coef[k]));let theta=add(p.t,dt),mid=add(p.t,div(dt,2));F[0]=add(F[0],mul(p.weight,mul(2,mul(cos(mid),sin(div(dt,2))))));F[1]=sub(F[1],mul(p.weight,mul(2,mul(sin(mid),sin(div(dt,2))))));let c=cos(theta),s=sin(theta);for(let k=0;k<4;k++){J[0][k]=add(J[0][k],mul(p.weight,mul(c,p.B[k])));J[1][k]=sub(J[1][k],mul(p.weight,mul(s,p.B[k])))}}const e=2e-14;return{F:F.map(f=>add(f,[-e,e])),J:J.map(r=>r.map(f=>add(f,[-e,e])))}}
return {next,lo,hi,I,add,neg,sub,mul,div,rat,pow,absmax,sin,cos,pi,period,half,roots:proof,samples,integrate};
});
function certify() {
  const E=buildIntervalEngine();
  const {I,add,sub,mul,div,neg,rat,pow,absmax}=E;
  const coef=[rat(15,1000),rat(-2,100),-.0020427146268996916,.000852570489868923];
  const radius=1e-8,at=E.integrate(coef),box=coef.map((v,i)=>i<2?I(v):add(v,[-radius,radius]));
  const J=E.integrate(box).J.map(row=>row.slice(2));
  const jm=at.J.map(row=>row.slice(2).map(v=>(v[0]+v[1])/2));
  const det=jm[0][0]*jm[1][1]-jm[0][1]*jm[1][0];
  const R=[[jm[1][1]/det,-jm[0][1]/det],[-jm[1][0]/det,jm[0][0]/det]];
  const detR=sub(mul(R[0][0],R[1][1]),mul(R[0][1],R[1][0]));
  const C=R.map((row,i)=>[0,1].map(j=>sub(i===j?1:0,add(mul(row[0],J[0][j]),mul(row[1],J[1][j])))));
  const shift=R.map(row=>neg(add(mul(row[0],at.F[0]),mul(row[1],at.F[1]))));
  const K=shift.map((v,i)=>add(v,add(mul(C[i][0],[-radius,radius]),mul(C[i][1],[-radius,radius]))));
  const contraction=Math.max(...C.map(row=>E.hi(absmax(row[0])+absmax(row[1]))));
  function bump2(x,l,r){let width=sub(r,l),u=div(sub(x,l),width),q=mul(4,mul(u,sub(1,u))),qp=div(mul(4,sub(1,mul(2,u))),width),qpp=div(-8,mul(width,width));return [pow(q,8),mul(8,mul(pow(q,7),qp)),add(mul(56,mul(pow(q,6),mul(qp,qp))),mul(8,mul(pow(q,7),qpp)))]}
  function kb(x,segment){const H2=mul(E.half,E.half),u2=div(mul(x,x),H2),w=sub(1,u2);let kap=sub(1,mul(rat(8,100),mul(pow(w,5),sub(1,mul(13,u2)))));let dk=mul(rat(96,100),mul(div(x,H2),mul(pow(w,4),sub(3,mul(13,u2)))));let ps=[I(0),I(0),I(0),I(0)],ds=ps.map(v=>v.slice());if(segment<3){let L2=rat(2304,10000),v2=div(mul(x,x),L2),q=sub(1,v2);ps[0]=mul(pow(q,7),sub(1,mul(17,v2)));ds[0]=mul(16,mul(div(x,L2),mul(pow(q,6),sub(mul(17,v2),3))))}if(segment>=2&&segment<6){let [v,d,dd]=bump2(x,rat(36,100),rat(112,100)),fac=mul(rat(2,10),sub(div(mul(2,sub(x,rat(36,100))),rat(76,100)),1)),fp=rat(40,76);ps[1]=add(mul(d,fac),mul(v,fp));ds[1]=add(mul(dd,fac),mul(2,mul(d,fp)))}if(segment>=1&&segment<4){let [v,d,dd]=bump2(x,rat(16,100),rat(63,100));ps[2]=d;ds[2]=dd}if(segment>=5&&segment<7){let [v,d,dd]=bump2(x,rat(75,100),rat(120,100));ps[3]=d;ds[3]=dd}for(let i=0;i<4;i++){kap=add(kap,mul(ps[i],box[i]));dk=add(dk,mul(ds[i],box[i]))}return[kap,dk]}
  const cuts=[0,16,36,48,63,75,112,120].map(v=>rat(v,100));cuts.push(E.half);
  let minimum=1,maximum=1,derivativeMaximum=0,cells=0;
  for(let piece=0;piece<cuts.length-1;piece++){
    const n=Math.ceil((cuts[piece+1][1]-cuts[piece][0])/.0005);
    for(let j=0;j<n;j++){
      const width=sub(cuts[piece+1],cuts[piece]);
      const left=add(cuts[piece],mul(width,rat(j,n))),right=add(cuts[piece],mul(width,rat(j+1,n)));
      const [k,dk]=kb([left[0],right[1]],piece);
      minimum=Math.min(minimum,k[0]);maximum=Math.max(maximum,k[1]);derivativeMaximum=Math.max(derivativeMaximum,absmax(dk));cells++;
    }
  }
  // Every subinterval has length <=.01001. On a complex disk of radius .03
  // around every point of its real piece, the polynomial continuations of
  // all closure and Jacobian integration functions have modulus <100. Cauchy's estimate
  // and the exact Gauss8 remainder constant give the following bound.
  const rho=rat(3,100);
  const base=mul(rat(123,100),add(1,mul(rat(8,100),pow(add(1,div(add(mul(2,mul(rat(12,10),rho)),mul(rho,rho)),mul(E.half,E.half))),6))));
  const f=mul(rat(51,100),pow(add(1,div(add(mul(2,mul(rat(48,100),rho)),mul(rho,rho)),rat(2304,10000))),8));
  const bumpBound=w=>pow(add(1,add(div(mul(4,rho),w),div(mul(4,mul(rho,rho)),mul(w,w)))),8);
  const b=mul(bumpBound(rat(76,100)),add(rat(2,10),div(mul(rat(4,10),rho),rat(76,100))));
  const c=bumpBound(rat(47,100)),d=bumpBound(rat(45,100));
  let theta=base;
  for(const [v,B] of [[rat(15,1000),f],[rat(2,100),b],[add(.0020427146268996916,radius),c],[add(.000852570489868923,radius),d]])theta=add(theta,mul(v,B));
  const basisBound=Math.max(f[1],b[1],c[1],d[1]);
  // exp(2)<8; hence the sine/cosine products are bounded by16 and the
  // Jacobian integrands by8*basisBound<100.
  const analyticBoundPassed=theta[1]<2&&E.hi(8*basisBound)<100;
  const gaussRemainder=div(mul(mul(rat(120001,100000),100),pow(div(rat(1001,100000),rho),16)),17*12870*12870);
  const remainderPassed=gaussRemainder[1]<2e-14;
  const passed=analyticBoundPassed&&remainderPassed&&!(detR[0]<=0&&detR[1]>=0)&&contraction<1&&
    K.every(v=>v[0]>-radius&&v[1]<radius)&&minimum>.84&&maximum<1.10&&derivativeMaximum<100;
  const report={method:"Outward binary64 intervals, Machin arctangent pi enclosure, enclosed Gauss8 roots and analytic quadrature remainder, interval contraction, full real curvature subdivision",
    exact_angle_parameters:["3/200","-1/50"],period_definition:"2*pi+(316/25)*(299/300)",pi:E.pi,period:E.period,half:E.half,
    gauss8_roots:E.roots,gauss_samples:E.samples.length,complex_angle_modulus_bound:theta,complex_basis_modulus_bound:basisBound,
    rigorous_gauss_remainder:gaussRemainder,included_in_each_integral_error:2e-14,
    center_corrections:coef.slice(2),closure_residual:at.F,closure_jacobian_box:J,constant_preconditioner:R,
    preconditioner_determinant:detR,krawczyk_offset:K,box_radius:radius,contraction_norm:contraction,
    auxiliary_periodic_curvature:{cells,minimum,maximum,derivativeMaximum,auxiliary_curvature_outside_the_strong_arc:1},
    all_stated_gates_passed:passed,continuous_shoulder_PDE_not_numerically_solved:true,original_native_audit_not_repeated:true};
  if(!passed)throw Error(JSON.stringify(report));return report;
}
if (typeof process !== "undefined" && typeof console !== "undefined") console.log(JSON.stringify(certify(),null,2));
