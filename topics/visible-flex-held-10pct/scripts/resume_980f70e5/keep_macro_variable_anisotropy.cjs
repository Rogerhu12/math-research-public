"use strict";
/* R230: exact rational interval bounds for a variable anisotropic core on the original fixed metric. */

const absB=x=>x<0n?-x:x;
function gcd(a,b){a=absB(a);b=absB(b);while(b){const t=a%b;a=b;b=t;}return a;}
class Q {
 constructor(n,d=1n){n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d;}if(d===0n)throw Error("zero divisor");const g=gcd(n,d);this.n=n/g;this.d=d/g;}
 add(b){const g=gcd(this.d,b.d);return new Q(this.n*(b.d/g)+b.n*(this.d/g),(this.d/g)*b.d);}
 neg(){return new Q(-this.n,this.d);}
 sub(b){return this.add(b.neg());}
 mul(b){const g=gcd(this.n,b.d),h=gcd(b.n,this.d);return new Q((this.n/g)*(b.n/h),(this.d/h)*(b.d/g));}
 div(b){return this.mul(new Q(b.d,b.n));}
 abs(){return new Q(absB(this.n),this.d);}
 cmp(b){const c=this.n*b.d-b.n*this.d;return c<0n?-1:c>0n?1:0;}
 pow(k){return k>=0?new Q(this.n**BigInt(k),this.d**BigInt(k)):new Q(this.d**BigInt(-k),this.n**BigInt(-k));}
 toString(){return this.n+"/"+this.d;}
 num(){return Number(this.n*10n**80n/this.d)/1e80;}
}
const q=(n,d=1)=>new Q(n,d), Z=q(0),O=q(1);
const qmax=(...x)=>x.reduce((a,b)=>a.cmp(b)>0?a:b);
const qmin=(...x)=>x.reduce((a,b)=>a.cmp(b)<0?a:b);
class Iv {
 constructor(l,h=l){if(l.cmp(h)>0)throw Error("bad interval");this.l=l;this.h=h;}
 add(b){return new Iv(this.l.add(b.l),this.h.add(b.h));}
 neg(){return new Iv(this.h.neg(),this.l.neg());}
 sub(b){return this.add(b.neg());}
 mul(b){const v=[this.l.mul(b.l),this.l.mul(b.h),this.h.mul(b.l),this.h.mul(b.h)];return new Iv(qmin(...v),qmax(...v));}
 div(b){if(b.l.cmp(Z)<=0&&b.h.cmp(Z)>=0)throw Error("division interval contains zero");return this.mul(new Iv(O.div(b.h),O.div(b.l)));}
 absmax(){return qmax(this.l.abs(),this.h.abs());}
 pow(k){let ans=new Iv(O);for(let i=0;i<k;i++)ans=ans.mul(this);return ans;}
}
const iv=(n,d=1)=>new Iv(q(n,d));
const key=(a,b)=>a+","+b;
function poly(entries){const p=new Map();for(const [a,b,v]of entries)p.set(key(a,b),v);return p;}
function padd(...pp){const a=new Map();for(const p of pp)for(const [k,v]of p)a.set(k,a.has(k)?a.get(k).add(v):v);for(const [k,v]of a)if(v.l.n===0n&&v.h.n===0n)a.delete(k);return a;}
function psc(p,c){const a=new Map();for(const[k,v]of p){const w=v.mul(c);if(w.l.n!==0n||w.h.n!==0n)a.set(k,w);}return a;}
function pmul(p,r){const a=new Map();for(const[k,v]of p){const[i,j]=k.split(",").map(Number);for(const[t,w]of r){const[u,z]=t.split(",").map(Number),kk=key(i+u,j+z),ww=v.mul(w);a.set(kk,a.has(kk)?a.get(kk).add(ww):ww);}}for(const[k,v]of a)if(v.l.n===0n&&v.h.n===0n)a.delete(k);return a;}
function pder(p,j){const a=new Map();for(const[k,v]of p){const ex=k.split(",").map(Number);const n=ex[j];if(n){ex[j]--;a.set(key(...ex),v.mul(iv(n)));}}return a;}
function pint(p,j){const a=new Map();for(const[k,v]of p){const ex=k.split(",").map(Number);ex[j]++;a.set(key(...ex),v.div(iv(ex[j])));}return a;}
function psel(p,n){return new Map([...p].filter(([k])=>k.split(",").map(Number).reduce((a,b)=>a+b,0)===n));}
function gram(X){const V=[0,1].map(i=>X.map(p=>pder(p,i)));return [[0,0],[0,1],[1,1]].map(([i,j])=>padd(...V[i].map((v,c)=>pmul(v,V[j][c]))));}
function pnorm(p,r,minDegree=0){let x=Z;for(const[k,v]of p){const n=k.split(",").map(Number).reduce((a,b)=>a+b,0);if(n>=minDegree)x=x.add(v.absmax().mul(r.pow(n)));}return x;}
const RR=q(5314247560297185n,18014398509481984n),KK=q(2304076008151647n,5668530730983664n),r0=q(2951479051793529n,295147905179352825856n),end=q(9,500);
function construct(lo,hi){
 const la=new Iv(lo,hi),K=new Iv(KK),R=new Iv(RR);
 const x=poly([[1,0,iv(1)]]),y=poly([[0,1,iv(1)]]),one=poly([[0,0,iv(1)]]);
 const s=padd(pmul(x,x),pmul(y,y));
 const omega=psc(padd(one,psc(s,iv(-2,3).div(R.pow(2))),psc(pmul(s,s),iv(1,5).div(R.pow(4)))),K);
 const wr=pmul(omega,omega);
 const g=[padd(one,pmul(pmul(x,x),wr)),pmul(pmul(x,y),wr),padd(one,pmul(pmul(y,y),wr))];
 const kx=K.mul(la),ky=K.div(la),ax=K.pow(2).sub(kx.pow(2)).div(iv(6)),ay=K.pow(2).sub(ky.pow(2)).div(iv(6));
 let X=[padd(x,poly([[3,0,ax]])),padd(y,poly([[0,3,ay]])),poly([[2,0,kx.div(iv(-2))],[0,2,ky.div(iv(-2))]])];
 for(let m=2;m<=5;m++){
   const old=gram(X);const F=g.map((a,i)=>psel(padd(a,psc(old[i],iv(-1))),2*m));
   const f=psc(padd(pder(pder(F[0],1),1),pder(pder(F[2],0),0),psc(pder(pder(F[1],0),1),iv(-2))),iv(1,2));
   const c=[m===2?la.mul(K).div(iv(6).mul(R.pow(2))):m===3?la.mul(K).div(iv(-30).mul(R.pow(4))):iv(0)];
   for(let j=0;j<m;j++){const a=2*(m-j);c.push((f.get(key(a-2,2*j))||iv(0)).sub(ky.mul(iv(a*(a-1))).mul(c.at(-1))).div(kx.mul(iv((2*j+1)*(2*j+2)))));}
   const zz=poly(c.map((v,j)=>[2*m-2*j,2*j,v]));
   const uu=pint(padd(psc(F[0],iv(1,2)),psc(pmul(x,pder(zz,0)),kx)),0);
   const vv=pint(padd(psc(F[2],iv(1,2)),psc(pmul(y,pder(zz,1)),ky)),1);
   X=[padd(X[0],uu),padd(X[1],vv),padd(X[2],zz)];
 }
 const GG=gram(X),rem=g.map((a,i)=>padd(a,psc(GG[i],iv(-1))));
 if(lo.cmp(hi)===0)for(const pp of rem)for(const [kk,vv]of pp)if(kk.split(',').map(Number).reduce((a,b)=>a+b,0)<=10&&(vv.l.n||vv.h.n))throw Error('exact low-order cancellation failed');
 // All homogeneous coefficients through degree 10 vanish identically by the R229 recurrence.
 const nn=rem.map(p=>pnorm(p,end,12));const macro=qmax(nn[0].add(nn[1]),nn[1].add(nn[2]));
 const base=[padd(x,poly([[3,0,ax]])),padd(y,poly([[0,3,ay]])),
 padd(poly([[2,0,kx.div(iv(-2))],[0,2,ky.div(iv(-2))]]),psc(pmul(s,s),K.div(iv(6).mul(R.pow(2)))),psc(pmul(pmul(s,s),s),K.div(iv(-30).mul(R.pow(4)))))];
 let d0=Z,d1=Z,d2=Z;
 for(let j=0;j<3;j++){
   const delta=padd(X[j],psc(base[j],iv(-1)));
   for(const[k,v]of delta){const n=k.split(",").map(Number).reduce((a,b)=>a+b,0);
    // Below degree4 the two displayed maps agree identically, even though interval dependency loses cancellation.
    if(n<4)continue;
    const c=v.absmax();
    d0=d0.add(c.mul(r0.pow(n)));
    d1=d1.add(c.mul(q(n).add(q(15,48))).mul(r0.pow(n-1)));
    d2=d2.add(c.mul(q(n*(n-1)).add(q(2*n).mul(q(15,48))).add(q(15,36)).add(q(15,48))).mul(r0.pow(n-2)));
   }
 }
 let horiz=Z,hess=Z;
 for(let j=0;j<3;j++){const pp=j<2?padd(X[j],psc(j===0?x:y,iv(-1))):X[j];for(const[kk,vv]of pp){const n=kk.split(',').map(Number).reduce((a,b)=>a+b,0);if(j<2&&n>=1)horiz=horiz.add(vv.absmax().mul(q(n)).mul(end.pow(n-1)));if(n>=2)hess=hess.add(vv.absmax().mul(q(n*(n-1))).mul(end.pow(n-2)));}}
 return {macro,d0,d1,d2,horiz,curvature:hess.div(O.sub(horiz).pow(2)),counts:X.map(x=>x.size)};
}

function verifyVariableCore(){
 const rows=[];let macro=Z,d0=Z,d1=Z,d2=Z,horiz=Z,curvature=Z;
 const limits={macro:q(4428n,10n**15n),d0:q(9280n,10n**24n),d1:q(4002n,10n**18n),d2:q(1414n,10n**12n),horiz:q(2503n,10n**8n),curvature:q(867,1000)};
 for(let i=0;i<4;i++){
  const lo=q(4,5).add(q(3*i,80)),hi=q(4,5).add(q(3*(i+1),80)),v=construct(lo,hi);
  for(const [name,limit]of Object.entries(limits))if(v[name].cmp(limit)>=0)throw Error("Failed exact bound: "+name);
  if(v.macro.cmp(q([4428,3201,2358,1767][i],10n**15n))>=0)throw Error("Cell macro bound failed");
  macro=qmax(macro,v.macro);d0=qmax(d0,v.d0);d1=qmax(d1,v.d1);d2=qmax(d2,v.d2);horiz=qmax(horiz,v.horiz);curvature=qmax(curvature,v.curvature);
  rows.push({lambda:[lo.toString(),hi.toString()],diagnostic_approximations:Object.fromEntries(Object.entries(v).filter(([k,x])=>x instanceof Q).map(([k,x])=>[k,x.num()]))});
 }
 // This point also checks every low-degree coefficient exactly, without interval width.
 const point=construct(q(841,1000),q(841,1000));
 if(point.macro.cmp(q(3306553n,10n**22n))>=0)throw Error("R229 regression failed");
 const lower=q(4,5),old=q(841,1000);
 const alphaRatio=O.div(lower.pow(2)).sub(O).div(O.div(old.pow(2)).sub(O));
 const betaRatio=O.div(lower).sub(O).div(O.div(old).sub(O));
 const m=qmax(O,alphaRatio,betaRatio);
 const base=q(499496014n,10n**20n).mul(m.pow(2));
 if(O.add(base).mul(O.add(q(603,200).mul(r0).pow(2))).cmp(q(4))>=0)throw Error("Deep derivative bound failed");
 const deep=base.add(q(4).add(limits.d1).mul(limits.d1));
 const whole=qmax(deep,macro),wholeClaim=q(9244n,10n**15n);
 if(whole.cmp(wholeClaim)>=0||wholeClaim.cmp(q(1n,10n**11n))>=0)throw Error("Whole fixed disk bound failed");
 const d=q(15,48),e=q(15,36),beta=KK.div(q(8));
 const alphas=KK.pow(2).mul(O.div(lower.pow(2)).sub(lower.pow(2))).div(q(6));
 const deepHorizontalD=alphas.mul(q(3).add(d)).mul(r0.pow(2)).add(limits.d1);
 const horizontalD2=alphas.mul(q(6).add(q(7).mul(d)).add(e)).mul(r0);
 const deepHessian=q(603,200).add(beta.mul(q(2).add(q(5).mul(d)).add(e))).add(horizontalD2).add(limits.d2);
 const deepCurvature=deepHessian.div(O.sub(deepHorizontalD).pow(2));
 if(deepHorizontalD.cmp(q(842n,10n**14n))>=0||deepCurvature.cmp(q(3218,1000))>=0)throw Error("Deep geometry bound failed");
 return {
  scope:"Entire original fixed polar disk through radius9/500; the spatial outer two-jet is free and requires continuation.",
  fixed_marked_metric:"8cbc474e6fba2c4b536974621eb27e6bc9c84af78ed846acba1cc7548ad78991",
  unmarked_metric:"c9ab14177a91a7cd49d5ba95f401032abee0d36fb0c2a9395ab4087d480a5159",
  lambda:["4/5","19/20"],subdivisions:4,height_degree:10,horizontal_degree:11,
  exact_claims:Object.fromEntries(Object.entries({...limits,deep:wholeClaim,whole:wholeClaim,deep_curvature:q(3218,1000),deep_horizontal_gradient:q(842n,10n**14n)}).map(([k,v])=>[k,v.toString()])),
  all_claims_checked_by_integer_cross_multiplication:true,
  rows,deep_diagnostics:{ratio:m.num(),old_bound_scaled:base.num(),deep:deep.num(),curvature:deepCurvature.num()},
  fixed_point_regression:point.macro.num()
 };
}
if(typeof module!=="undefined"&&module.exports){
 module.exports={verifyVariableCore,construct,Q,Iv};
 if(require.main===module){
  const args=process.argv.slice(2),at=args.indexOf("--out");
  const output=JSON.stringify(verifyVariableCore(),null,2)+"\n";
  if(at>=0){if(!args[at+1])throw Error("--out requires a path");require("node:fs").writeFileSync(args[at+1],output);}
  else process.stdout.write(output);
 }
}
