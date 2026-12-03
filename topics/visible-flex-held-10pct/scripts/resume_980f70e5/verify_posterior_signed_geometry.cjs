'use strict';
// R286 independent exact ambient-normal and polynomial-integration checks.
const {transportAngularUpper,physicalResidualDerivativeUpper,bodySecondForm}=require('./posterior_signed_geometry.cjs');
const p=require('./certified_signed_polynomial.cjs');
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a;}
class Q{
 constructor(n,d=1n){n=BigInt(n);d=BigInt(d);if(!d)throw Error('zero denominator');if(d<0n){n=-n;d=-d;}const g=gcd(n,d);this.n=n/g;this.d=d/g;}
 add(b){return new Q(this.n*b.d+b.n*this.d,this.d*b.d);}
 neg(){return new Q(-this.n,this.d);}
 sub(b){return this.add(b.neg());}
 mul(b){return new Q(this.n*b.n,this.d*b.d);}
 div(b){return new Q(this.n*b.d,this.d*b.n);}
 cmp(b){const x=this.n*b.d-b.n*this.d;return x<0n?-1:x>0n?1:0;}
}
const q=(n,d=1)=>new Q(n,d),zero=q(0),one=q(1),S=p.SCALE;
const add=(a,b)=>a.add(b),sub=(a,b)=>a.sub(b),mul=(a,b)=>a.mul(b),div=(a,b)=>a.div(b);
const plus=(a,b)=>a.map((v,j)=>v.add(b[j])),scale=(v,a)=>v.map(x=>x.mul(a));
const dot=(a,b)=>a.reduce((s,x,j)=>s.add(x.mul(b[j])),zero);
const cross=(a,b)=>[a[1].mul(b[2]).sub(a[2].mul(b[1])),a[2].mul(b[0]).sub(a[0].mul(b[2])),a[0].mul(b[1]).sub(a[1].mul(b[0]))];
const addPoly=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,j)=>(a[j]||zero).add(b[j]||zero));
const intPoly=(a,initial)=>[initial,...a.map((v,j)=>v.div(q(j+1)))];
const at=(a,h)=>a.reduceRight((s,v)=>s.mul(h).add(v),zero);
let equalities=0,upperChecks=0;
function equal(a,b){if(a.cmp(b))throw Error('Exact identity differs');equalities++;}
function upper(a,b){if(new Q(a,S).cmp(b)<0)throw Error('Outward upper bound failed');upperChecks++;}
function run(){
 for(let i=1;i<=32;i++){
  const V=q(i*i+2*i,17),Sv=q(2*(i+1),17),h=q((i+1)*(i+1)+1,17);
  const r=q(i+20,13),P=q(i-7,19),rp=q(i%7-3,5),L=q(i-10,11),M=q(i%5-2,7),N=q(-i-2,9);
  const a=q(i%3-1,23),b=q(i%4-2,29),c=q(i%6-3,31),Qu=q(i-9,37),Su=q(i-12,41),Pu=q(2*i-5,43);
  const e1=[one,zero,zero],eT=[zero,one,zero],en=[zero,zero,one],Xu=[P,V,Sv];
  const e1u=plus(scale(eT,rp.add(c)),scale(en,M.sub(b)));
  const eTu=plus(scale(e1,rp.add(c).neg()),scale(en,N.div(r).add(a)));
  const enu=plus(scale(e1,M.sub(b).neg()),scale(eT,N.div(r).add(a).neg()));
  const Xss=scale(en,L),Xsu=e1u;
  const Xuu=[scale(e1,Pu),scale(e1u,P),scale(eT,Qu),scale(eTu,V),scale(en,Su),scale(enu,Sv)].reduce(plus);
  const normal=scale(cross(e1,Xu),one.div(h)),ns=plus(cross(Xss,Xu),cross(e1,Xsu)),nu=plus(cross(Xsu,Xu),cross(e1,Xuu));
  const normalDerivative=x=>scale(plus(x,scale(normal,dot(normal,x).neg())),one.div(h));
  const Ws=normalDerivative(ns),Wu=normalDerivative(nu),e2=scale(plus(Xu,scale(e1,P.neg())),one.div(h));
  const expected22=dot(scale(plus(Wu,scale(Ws,P.neg())),one.div(h)),e2).neg();
  const calc=bodySecondForm({r,rp,L,M,N,a,b,c,P,Q:V.sub(r),S:Sv,Qu,Su},{add,sub,mul,div,sqrt:x=>{equal(x,h.mul(h));return h;}});
  equal(calc.second.ss,dot(normal,Xss));equal(calc.second.su,dot(normal,Xsu));equal(calc.second.uu,dot(normal,Xuu));
  equal(calc.orthonormal.k11,dot(Ws,e1).neg());equal(calc.orthonormal.k12,dot(Ws,e2).neg());equal(calc.orthonormal.k22,expected22);
  const names=['A','B','Au','Bu','ee','ev','eeu','evu','T'],z={h:[BigInt(i+1),BigInt(37+i)]},v={};
  names.forEach((name,j)=>{z[name]=BigInt((i+3)*(j+2))*S/BigInt(100003+11*i+7*j);v[name]=new Q(z[name],S);});
  const hh=new Q(...z.h),As=[v.A,v.ee],Bs=intPoly(addPoly(As,[v.ev]),v.B),AUs=intPoly(addPoly(As.map(x=>x.mul(v.T)),[v.eeu]),v.Au);
  const BUs=intPoly(addPoly(addPoly(Bs.map(x=>x.mul(v.T)),AUs),[v.evu]),v.Bu),actual=transportAngularUpper(z);
  for(const [key,poly] of [['A',As],['B',Bs],['Au',AUs],['Bu',BUs]])upper(actual[key],at(poly,hh));
  const args={epsilon:z.ee,Jmin:S/2n,Jx:z.A,Nmin:S/7n,Nx:z.B,frequency:2*i+384};
  const exact=new Q(args.epsilon,S).mul(q(args.frequency).add(new Q(args.Jx,args.Jmin)).add(new Q(2n*args.Nx,args.Nmin))).div(new Q(args.Jmin,S));
  upper(physicalResidualDerivativeUpper(args),exact);
 }
 return {kind:'R286 exact ambient-normal and independent polynomial integration checks',equalities,upperChecks,all_passed:true,actual_shoulder_geometry:false};
}
if(require.main===module)process.stdout.write(JSON.stringify(run())+'\n');
module.exports={run};
