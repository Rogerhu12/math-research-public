'use strict';
// Independent exact normal contractions against the whole-cell curvature bound.
const p=require('./certified_signed_polynomial.cjs');
const g=require('./certified_angular_shoulder_curvature.cjs');
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a;}
class Q{
 constructor(n,d=1n){n=BigInt(n);d=BigInt(d);if(!d)throw Error('Zero denominator');if(d<0n){n=-n;d=-d;}const k=gcd(n,d);this.n=n/k;this.d=d/k;}
 add(b){return new Q(this.n*b.d+b.n*this.d,this.d*b.d);}neg(){return new Q(-this.n,this.d);}
 sub(b){return this.add(b.neg());}mul(b){return new Q(this.n*b.n,this.d*b.d);}div(b){return new Q(this.n*b.d,this.d*b.n);}
 cmp(b){const x=this.n*b.d-b.n*this.d;return x<0n?-1:x>0n?1:0;}
}
const q=(n,d=1)=>new Q(n,d),zero=q(0),one=q(1),poly=x=>p.rational(x.n,x.d),S=p.SCALE;
const plus=(a,b)=>a.map((v,j)=>v.add(b[j])),scale=(v,a)=>v.map(x=>x.mul(a));
const dot=(a,b)=>a.reduce((s,x,j)=>s.add(x.mul(b[j])),zero);
const abs=x=>x.n<0n?x.neg():x;
let checks=0,spectralChecks=0;
function exactPSD(U,a,b,c){
 const u=new Q(U,S);
 for(const sign of [one,one.neg()]){
  const d1=u.sub(a.mul(sign)),d2=u.sub(c.mul(sign));
  if(d1.cmp(zero)<0||d2.cmp(zero)<0||d1.mul(d2).sub(b.mul(b)).cmp(zero)<0)throw Error('Exact signed spectral PSD check failed');
 }
 spectralChecks++;
}
function upper(a,b){if(new Q(a,S).cmp(b)<0)throw Error('Curvature upper bound failed');checks++;}
function lower(a,b){if(new Q(a,S).cmp(b)>0)throw Error('Transverse lower bound failed');checks++;}
function run(){
 for(let i=1;i<=128;i++){
  const n=i+1,V=q(n*n-1,17),Sv=q(2*n,17),h=q(n*n+1,17),r=q(i+20,13),rp=q(i%7-3,5);
  const L=q(i-70,11),M=q(i%5-2,7),N=q(-i-2,9),J=q(i%3+2,5),rpp=M.mul(M).sub(L.mul(N)).div(r);
  const e=[q(i%3-1,23),q(i%4-2,29),q(i%6-3,31)],P=q(i-17,19),v=[P,V.sub(r),Sv];
  const Qu=q(i-9,37),Su=q(i-12,41),vx=[zero,Qu.mul(J),Su.mul(J)];
  const A=BigInt(i%3)*S/1009n,B=BigInt(i%4)*S/1013n,Bu=BigInt(i%5)*S/1019n;
  const actualE=e.slice();actualE[i%3]=actualE[i%3].add(new Q(A,S));
  const actualP=P.add(new Q(i%2?B:-B,S)),actualQu=Qu.add(new Q(i%2?Bu:0n,S)),actualSu=Su.add(new Q(i%2?0n:Bu,S));
  const e1=[one,zero,zero],eT=[zero,one,zero],en=[zero,zero,one],Xu=[actualP,V,Sv];
  const e1u=plus(scale(eT,rp.add(actualE[2])),scale(en,M.sub(actualE[1])));
  const eTu=plus(scale(e1,rp.add(actualE[2]).neg()),scale(en,N.div(r).add(actualE[0])));
  const enu=plus(scale(e1,M.sub(actualE[1]).neg()),scale(eT,N.div(r).add(actualE[0]).neg()));
  const Xss=scale(en,L),Xsu=e1u,Xuu=[scale(e1u,actualP),scale(eT,actualQu),scale(eTu,V),scale(en,actualSu),scale(enu,Sv)].reduce(plus);
  const normal=[zero,Sv.div(h).neg(),V.div(h)],ss=dot(normal,Xss),su=dot(normal,Xsu),uu=dot(normal,Xuu);
  const k12=su.sub(actualP.mul(ss)).div(h),k22=uu.sub(q(2).mul(actualP).mul(su)).add(actualP.mul(actualP).mul(ss)).div(h.mul(h));
  const constants=g.originalConstants({r:poly(r),rpp:poly(rpp),M:poly(M),N:poly(N),Mx:p.integer(0),Nx:p.integer(0),J:poly(J),Jx:p.integer(0),ee:0n,ev:0n,frequency:0});
  const result=g.curvatureUpper({r:poly(r),rp:poly(rp),M:poly(M),N:poly(N),e:e.map(poly),v:v.map(poly),vx:vx.map(poly),A,B,Bu,constants});
  upper(result.k11,abs(ss));upper(result.k12,abs(k12));upper(result.k22,abs(k22));lower(result.hmin,h);exactPSD(result.principal_curvature_upper,ss,k12,k22);
 }
 const unit={r:p.integer(1),rpp:p.integer(-1),M:p.integer(0),N:p.integer(-1),Mx:p.integer(0),Nx:p.integer(0),J:p.integer(1),Jx:p.integer(0),ee:0n,ev:0n,frequency:0};
 const constants=g.originalConstants(unit),result=g.curvatureUpper({...unit,rp:p.integer(0),e:[0,0,0].map(p.integer),v:[0,0,0].map(p.integer),vx:[0,0,0].map(p.integer),A:0n,B:0n,Bu:0n,constants});
 if(result.principal_curvature_upper!==S||constants.T!==0n)throw Error('Exact unit-sphere coefficient check failed');

 const denominator=new p.Poly(0,2,0,[S/2n,S,2n*S,S,S/2n],0n),N=p.negate(denominator),J=p.add(denominator,p.integer(1));
 const derivative=x=>{const z=p.differentiateInput(x.degree,x.order,x.parity,x.a.map(n=>[n,S]),'angle');return p.fromRationals(z.degree,z.order,z.parity,z.words);};
 const nonconstant=[];
 for(const boxes of [64,128]){
  const z={r:p.integer(1),rpp:p.integer(-1),M:p.integer(0),N,Mx:p.integer(0),Nx:derivative(N),J,Jx:derivative(J),ee:0n,ev:0n,frequency:4,angular_boxes:boxes};
  const constants=g.originalConstants(z),ans=g.curvatureUpper({...z,rp:p.integer(0),e:[0,0,0].map(p.integer),v:[0,0,0].map(p.integer),vx:[0,0,0].map(p.integer),A:0n,B:0n,Bu:0n,constants});
  if(p.range(N)[1]<=0n||p.range(J)[0]>0n||constants.nmin<=0n||constants.jmin<=0n||ans.principal_curvature_upper!==5n*S)throw Error('Independent nonconstant denominator model failed');
  // At theta=pi/4: N=-1, J=2, N_x=4 and |L_u|=2 exactly.
  if(constants.T<2n*S)throw Error('Independent exact angular derivative escaped');
  nonconstant.push({boxes,negative_N_upper:-Number(constants.nmin)/Number(S),J_lower:Number(constants.jmin)/Number(S),principal_curvature_exactly_five:true,physical_derivative_covers_exact_value_two:true});
 }

 const rationalBound=x=>p.ceil(p.abs(x.n)*S,x.d);
 const matrices=[[zero,zero,zero],[q(1,3),zero,q(-5,7)],[zero,q(7,11),zero]];
 for(let i=1;i<=1024;i++)matrices.push([q(i%2?-i:i,17+i%13),q((i*37)%509-254,23+i%11),q(i%3?i+7:-i-7,29+i%17)]);
 for(const [a,b,c] of matrices){
  const A=rationalBound(a),B=rationalBound(b),C=rationalBound(c),U=g.symmetricSpectralUpper(A,B,C);
  exactPSD(U,a,b,c);
  if(U>(A>C?A:C)+B)throw Error('Spectral bound exceeded the former row bound');
 }
 const report={exact_upper_and_lower_checks:checks,exact_two_sided_spectral_PSD_checks:spectralChecks,unit_sphere_bound_exactly_one:true,nonconstant,actual_original_shoulder_certificate:false};
 process.stdout.write(JSON.stringify(report)+'\n');return report;
}
if(require.main===module)run();
module.exports={run};
