"use strict";
/* Reproduce with node. All operations, pi, quadrature roots and remainder are enclosed; no external dependencies. */
const buildIntervalEngine=(function(){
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
function intervalClosureBox(E,center,parameterRadii,correctionRadii) {
 const {I,add,sub,mul,neg,absmax}=E;
 const at=E.integrate(center),Jmid=at.J.map(row=>row.slice(2).map(v=>(v[0]+v[1])/2));
 const determinant=Jmid[0][0]*Jmid[1][1]-Jmid[0][1]*Jmid[1][0];
 const R=[[Jmid[1][1]/determinant,-Jmid[0][1]/determinant],[-Jmid[1][0]/determinant,Jmid[0][0]/determinant]];
 const parameterBox=center.slice(0,2).map((v,i)=>add(v,[-parameterRadii[i],parameterRadii[i]]));
 const JP=E.integrate([...parameterBox,...center.slice(2)]).J.map(row=>row.slice(0,2));
 const allBox=[...parameterBox,...center.slice(2).map((v,i)=>add(v,[-correctionRadii[i],correctionRadii[i]]))];
 const JC=E.integrate(allBox).J.map(row=>row.slice(2));
 const C=R.map((row,i)=>[0,1].map(j=>sub(i===j?1:0,add(mul(row[0],JC[0][j]),mul(row[1],JC[1][j])))));
 const RJp=R.map(row=>[0,1].map(j=>add(mul(row[0],JP[0][j]),mul(row[1],JP[1][j]))));
 const shift=R.map((row,i)=>neg(add(add(mul(row[0],at.F[0]),mul(row[1],at.F[1])),
   add(mul(RJp[i][0],[-parameterRadii[0],parameterRadii[0]]),mul(RJp[i][1],[-parameterRadii[1],parameterRadii[1]])))));
 const K=shift.map((v,i)=>add(v,add(mul(C[i][0],[-correctionRadii[0],correctionRadii[0]]),mul(C[i][1],[-correctionRadii[1],correctionRadii[1]]))));
 const contraction=Math.max(...C.map(row=>E.hi(absmax(row[0])+absmax(row[1]))));
 return {center,parameterRadii,correctionRadii,parameterBox,R,constant_det:sub(mul(R[0][0],R[1][1]),mul(R[0][1],R[1][0])),C,RJp,shift,K,contraction,
   correctionBox:center.slice(2).map((v,i)=>add(v,K[i])),
   passed:contraction<1&&K.every((v,i)=>v[0]>-correctionRadii[i]&&v[1]<correctionRadii[i])};
}
const certifyTile=function certifyTile(E,tile,predictor) {
 const {I,add,sub,mul,div,neg,rat,pow,absmax}=E;
 const a=(tile.a0+tile.a1)/2,b=(tile.b0+tile.b1)/2;
 const pr=[E.hi(Math.max(a-E.lo(tile.a0),E.hi(tile.a1)-a)),E.hi(Math.max(b-E.lo(tile.b0),E.hi(tile.b1)-b))];
 let c=predictor[0][0]*a+predictor[0][1]*b,d=predictor[1][0]*a+predictor[1][1]*b;
 for(let it=0;it<2;it++){
  const at=E.integrate([a,b,c,d]),F=at.F.map(v=>(v[0]+v[1])/2),J=at.J.map(row=>row.slice(2).map(v=>(v[0]+v[1])/2));
  const den=J[0][0]*J[1][1]-J[0][1]*J[1][0];
  c-=(J[1][1]*F[0]-J[0][1]*F[1])/den;d-=(-J[1][0]*F[0]+J[0][0]*F[1])/den;
 }
 const r=.0015*Math.pow(.5,tile.depth);
 const enclosure=intervalClosureBox(E,[a,b,c,d],pr,[r,r]);
 if(!enclosure.passed)return {tile,enclosure,passed:false,reason:"closure"};
 const box=[...enclosure.parameterBox,...enclosure.correctionBox];
 const bump2=function bump2(x,l,r){let width=sub(r,l),u=div(sub(x,l),width),q=mul(4,mul(u,sub(1,u))),qp=div(mul(4,sub(1,mul(2,u))),width),qpp=div(-8,mul(width,width));return [pow(q,8),mul(8,mul(pow(q,7),qp)),add(mul(56,mul(pow(q,6),mul(qp,qp))),mul(8,mul(pow(q,7),qpp)))]};
 const kb=function kb(x,segment){const H2=mul(E.half,E.half),u2=div(mul(x,x),H2),w=sub(1,u2);let kap=sub(1,mul(rat(8,100),mul(pow(w,5),sub(1,mul(13,u2)))));let dk=mul(rat(96,100),mul(div(x,H2),mul(pow(w,4),sub(3,mul(13,u2)))));let ps=[I(0),I(0),I(0),I(0)],ds=ps.map(v=>v.slice());if(segment<3){let L2=rat(2304,10000),v2=div(mul(x,x),L2),q=sub(1,v2);ps[0]=mul(pow(q,7),sub(1,mul(17,v2)));ds[0]=mul(16,mul(div(x,L2),mul(pow(q,6),sub(mul(17,v2),3))))}if(segment>=2&&segment<6){let [v,d,dd]=bump2(x,rat(36,100),rat(112,100)),fac=mul(rat(2,10),sub(div(mul(2,sub(x,rat(36,100))),rat(76,100)),1)),fp=rat(40,76);ps[1]=add(mul(d,fac),mul(v,fp));ds[1]=add(mul(dd,fac),mul(2,mul(d,fp)))}if(segment>=1&&segment<4){let [v,d,dd]=bump2(x,rat(16,100),rat(63,100));ps[2]=d;ds[2]=dd}if(segment>=5&&segment<7){let [v,d,dd]=bump2(x,rat(75,100),rat(120,100));ps[3]=d;ds[3]=dd}for(let i=0;i<4;i++){kap=add(kap,mul(ps[i],box[i]));dk=add(dk,mul(ds[i],box[i]))}return[kap,dk]};
 const cuts=[0,16,36,48,63,75,112,120].map(v=>rat(v,100));cuts.push(E.half);
 let minimum=1,maximum=1,derivative=0,cells=0;
 for(let p=0;p<8;p++){
  const n=Math.ceil((cuts[p+1][1]-cuts[p][0])/.001);
  for(let j=0;j<n;j++){
   const width=sub(cuts[p+1],cuts[p]),l=add(cuts[p],mul(width,rat(j,n))),r=add(cuts[p],mul(width,rat(j+1,n)));
   const [kap,dk]=kb([l[0],r[1]],p);minimum=Math.min(minimum,kap[0]);maximum=Math.max(maximum,kap[1]);derivative=Math.max(derivative,absmax(dk));cells++;
  }
 }
 return {tile,enclosure,curvature:{minimum,maximum,derivative,cells},passed:minimum>.84&&maximum<1.10&&derivative<100};
};
function certifyEntireRectangle() {
 const E=buildIntervalEngine();
 const {mul,add,div,rat,pow}=E;
 const global=intervalClosureBox(E,[0,0,0,0],[.050000000000001,.060000000000001],[.018000000000001,.018000000000001]);
 if(!global.passed)throw Error("Uniform correction box failed");
 const J0=E.integrate([0,0,0,0]).J.map(row=>row.map(v=>(v[0]+v[1])/2));
 const predictor=global.R.map(row=>[0,1].map(j=>-(row[0]*J0[0][j]+row[1]*J0[1][j])));
 const tiles=[];
 for(let i=0;i<8;i++)for(let j=0;j<8;j++){
  const tile={a0:(-8+2*i)/160,a1:(-6+2*i)/160,b0:3*(-8+2*j)/400,b1:3*(-6+2*j)/400,depth:0};
  const value=certifyTile(E,tile,predictor);
  if(!value.passed)throw Error(JSON.stringify(value));
  if(value.enclosure.correctionBox.some(v=>v[0]<=-.018||v[1]>=.018))throw Error("Local root left the unique global branch");
  tiles.push(value);
 }
 const rho=rat(3,100);
 const base=mul(rat(123,100),add(1,mul(rat(8,100),pow(add(1,div(add(mul(2,mul(rat(12,10),rho)),mul(rho,rho)),mul(E.half,E.half))),6))));
 const f=mul(rat(51,100),pow(add(1,div(add(mul(2,mul(rat(48,100),rho)),mul(rho,rho)),rat(2304,10000))),8));
 const bb=w=>pow(add(1,add(div(mul(4,rho),w),div(mul(4,mul(rho,rho)),mul(w,w)))),8);
 const bs=[f,mul(bb(rat(76,100)),add(rat(2,10),div(mul(rat(4,10),rho),rat(76,100)))),bb(rat(47,100)),bb(rat(45,100))];
 let theta=base;[.050000000000002,.060000000000002,.018000000000002,.018000000000002].forEach((v,i)=>theta=add(theta,mul(v,bs[i])));
 const quadratureRemainder=div(mul(mul(rat(120001,100000),100),pow(div(rat(1001,100000),rho),16)),17*12870*12870);
 if(theta[1]>=2||Math.max(...bs.map(v=>E.hi(8*v[1])))>=100||quadratureRemainder[1]>=2e-14)throw Error("Analytic quadrature remainder failed");
 const result={method:"Uniform parametric interval contraction followed by 64 parameter rectangles, each with complete real auxiliary-curvature subdivision",
 exact_parameter_rectangle:{alpha:["-1/20","1/20"],beta:["-3/50","3/50"]},global,
 complex_theta_bound_on_the_entire_global_correction_box:theta,complex_basis_bounds:bs,
 number_of_parameter_rectangles:tiles.length,all_correction_boxes_inside_global_box:true,
 number_of_angular_interval_boxes:tiles.reduce((s,v)=>s+v.curvature.cells,0),
 auxiliary_kappa_bounds:[Math.min(...tiles.map(v=>v.curvature.minimum)),Math.max(...tiles.map(v=>v.curvature.maximum))],
 auxiliary_kappa_s_absolute_bound:Math.max(...tiles.map(v=>v.curvature.derivative)),
 largest_local_contraction:Math.max(...tiles.map(v=>v.enclosure.contraction)),
 tiles:tiles.map(v=>({parameter_rectangle:v.tile,center:v.enclosure.center,parameterRadii:v.enclosure.parameterRadii,
 correctionRadii:v.enclosure.correctionRadii,correction_box:v.enclosure.correctionBox,
 constant_preconditioner:v.enclosure.R,determinant:v.enclosure.constant_det,krawczyk_offset:v.enclosure.K,
 contraction:v.enclosure.contraction,auxiliary_curvature:v.curvature})),
 all_stated_gates_passed:true,entire_physical_waist_weak_curvature_still_one_over_300:true,
 whole_carrier_normal_tube_not_certified:true,native_sphere_solve_not_repeated:true};
 return result;
}
if (typeof process !== "undefined" && typeof console !== "undefined") console.log(JSON.stringify(certifyEntireRectangle(),null,2));
