"use strict";
/* Exact high-axis polar disk at the R235 center, using the original R230 rational arithmetic. */
const {Q}=require("./keep_macro_variable_anisotropy.cjs");
const q=(a,b=1)=>new Q(a,b), zero=q(0), one=q(1);
const ab=n=>n<0n?-n:n;
function gcd(a,b){a=ab(a);b=ab(b);while(b){const c=a%b;a=b;b=c;}return a;}
function choose(n,j){let z=1n;for(let t=1;t<=j;t++)z=z*BigInt(n+1-t)/BigInt(t);return z;}
function larger(a,b){return a.cmp(b)<0?b:a;}
const K=q(2304076008151647n,5668530730983664n),R=q(5314247560297185n,18014398509481984n),b=q(9,500);
const r0=q(2951479051793529n,295147905179352825856n),edge=q(5188146770730811n,288230376151711744n);
const lambda=q(1887837746971938391n,2251799813685248000n);
const p2=q(7536911404105491n,22517998136852480000n),p3=q(2719939245359903n,90071992547409920000n);
const key=(a,b)=>a*64+b, two=k=>[k>>6,k%64], singleton=(a,b,v)=>new Map([[key(a,b),v]]);
function plus(...terms){const out=new Map();for(const t of terms)for(const[k,v]of t){const w=(out.get(k)||zero).add(v);if(w.n)out.set(k,w);else out.delete(k);}return out;}
function scale(p,c){return new Map([...p].map(([k,v])=>[k,v.mul(c)]).filter(([,v])=>v.n));}
function mult(p,t){const out=new Map();for(const[k,v]of p)for(const[j,w]of t)out.set(k+j,(out.get(k+j)||zero).add(v.mul(w)));return plus(out);}
function diff(p,j){const out=new Map();for(const[k,v]of p){const[a,b]=two(k),n=j?b:a;if(n)out.set(k-(j?1:64),v.mul(q(n)));}return out;}
function integral(p,j){return new Map([...p].map(([k,v])=>[k+(j?1:64),v.div(q(two(k)[j]+1))]));}
function degree(p,n){return new Map([...p].filter(([k])=>{const[a,b]=two(k);return a+b===n;}));}
function product(A,B){return [[0,0],[0,1],[1,1]].map(([i,j])=>plus(...A.map((p,k)=>mult(diff(p,i),diff(B[k],j)))));}
function cross(A,B){const p=product(A,B),s=product(B,A);return p.map((v,i)=>plus(v,s[i]));}
function delta(A,B){return A.map((p,i)=>plus(p,scale(B[i],q(-1))));}
function build(p4,p5,lambdaNow=lambda,p2Now=p2,p3Now=p3){
 const x=singleton(1,0,one),y=singleton(0,1,one),unit=singleton(0,0,one),ss=plus(mult(x,x),mult(y,y));
 const omega=scale(plus(unit,scale(ss,q(-2,3).div(R.pow(2))),scale(mult(ss,ss),q(1,5).div(R.pow(4)))),K),w=mult(omega,omega);
 const g=[plus(unit,mult(mult(x,x),w)),mult(mult(x,y),w),plus(unit,mult(mult(y,y),w))];
 const kx=K.mul(lambdaNow),ky=K.div(lambdaNow),a=K.pow(2).sub(kx.pow(2)).div(q(6)),c=K.pow(2).sub(ky.pow(2)).div(q(6));
 let X=[plus(x,singleton(3,0,a)),plus(y,singleton(0,3,c)),plus(singleton(2,0,kx.div(q(-2))),singleton(0,2,ky.div(q(-2))))];
 const base=[X[0],X[1],plus(X[2],scale(mult(ss,ss),K.div(q(6).mul(R.pow(2)))),scale(mult(mult(ss,ss),ss),K.div(q(-30).mul(R.pow(4)))))];
 const par=[zero,zero,p2Now,p3Now,p4,p5,zero];
 for(let m=2;m<=6;m++){
  const F=delta(g,product(X,X)).map(v=>degree(v,2*m));
  const f=scale(plus(diff(diff(F[0],1),1),diff(diff(F[2],0),0),scale(diff(diff(F[1],0),1),q(-2))),q(1,2));
  const initial=m===2?kx.div(q(6).mul(R.pow(2))):m===3?kx.div(q(-30).mul(R.pow(4))):zero;
  const co=[initial.add(par[m].mul(K).mul(b.pow(2-2*m)).div(q(2*m*(2*m-1))))];
  for(let j=0;j<m;j++){const n=2*(m-j);co.push((f.get(key(n-2,2*j))||zero).sub(ky.mul(q(n*(n-1))).mul(co[j])).div(kx.mul(q((2*j+1)*(2*j+2)))));}
  const z=new Map(co.map((v,i)=>[key(2*m-2*i,2*i),v]));
  X=[plus(X[0],integral(plus(scale(F[0],q(1,2)),scale(mult(x,diff(z,0)),kx)),0)),
     plus(X[1],integral(plus(scale(F[2],q(1,2)),scale(mult(y,diff(z,1)),ky)),1)),plus(X[2],z)];
 }
 return {X,base,g};
}
function trigTerm(a,b,k){
 const n=a+b;if(n<k||(n-k)%2)return 0n;
 const h=(n-k)/2;let s=0n;
 for(let u=Math.max(0,h-b);u<=Math.min(a,h);u++){const w=h-u;s+=((w+Math.floor(b/2))%2?-1n:1n)*choose(a,u)*choose(b,w);}
 return s*(k?2n:1n);
}
function ring(p,mode,d){
 let z=zero;for(const[k,v]of p){const[a,b]=two(k),n=a+b;if(b%2)throw Error("Height parity");if(n<d)continue;
 let f=trigTerm(a,b,mode);for(let j=0;j<d;j++)f*=BigInt(n-j);z=z.add(v.mul(q(f,2n**BigInt(n))).mul(edge.pow(n-d)));
 }return z;
}

function binary(x){
 const d=new DataView(new ArrayBuffer(8));d.setFloat64(0,x);
 const v=d.getBigUint64(0),m=v&((1n<<52n)-1n),e=Number((v>>52n)&2047n);
 if(e===2047)throw Error("Nonfinite parameter");
 const c=((v>>63n)?-1n:1n)*(e?((1n<<52n)|m):m);const h=e?e-1075:-1074;
 return h<0?q(c,1n<<BigInt(-h)):q(c<<BigInt(h));
}
function angularBound(p){
 const byDegree=new Map();
 for(const[k,v] of p){const[a,b]=two(k),n=a+b;if(n<=12&&v.n!==0n)throw Error("Low-degree Gram mismatch");if(!byDegree.has(n))byDegree.set(n,[]);byDegree.get(n).push([a,b,v]);}
 let bound=zero;
 for(const[n,t]of byDegree){let den=1n;for(const[,,v]of t)den=den/gcd(den,v.d)*v.d;
  const sums=[Array(n+1).fill(0n),Array(n+1).fill(0n)];for(const[a,h,v]of t)for(let k=n%2;k<=n;k+=2)sums[h%2][k]+=v.n*(den/v.d)*trigTerm(a,h,k);
  const z=sums.flat().reduce((s,c)=>s+ab(c),0n);bound=bound.add(q(z,den*2n**BigInt(n)).mul(b.pow(n)));
 }return bound;
}
function deepDerivative(A){let z=zero;for(const p of A)for(const[k,v]of p){const[a,b]=two(k),n=a+b;if(n<4&&v.n)throw Error("Unexpected leading term");if(n>=4)z=z.add(v.abs().mul(q(n).add(q(15,48))).mul(r0.pow(n-1)));}return z;}

function inner(step=[],proof=false){
 const changes=Array.from({length:6},(_,i)=>binary(step[i]||0));
 const [dl,d2,d3,d4,d5,dz]=changes;
 const lam=lambda.add(dl),a=build(d4,d5,lam,p2.add(d2),p3.add(d3)),X=a.X;
 if(proof){const v=delta(a.g,product(X,X)).map(angularBound),macro=larger(v[0].add(v[1]),v[1].add(v[2])),old=q(841,1000),amp=larger(one,larger(one.div(lam.pow(2)).sub(one).div(one.div(old.pow(2)).sub(one)),one.div(lam).sub(one).div(one.div(old).sub(one))));const D=deepDerivative(delta(X,a.base)),deep=q(499496014n,10n**20n).mul(amp.pow(2)).add(q(4).add(D).mul(D));return {macro:macro.num(),deep:deep.num(),pass:larger(deep,macro).cmp(q(1,10**11))<0};}
 const port=[0,1,2].map(j=>Array.from({length:7},(_,k)=>ring(X[2],2*k,j).num()));
 // A common, fixed vertical origin is chosen at the displayed R235 center. Its fit increment remains a separate variable.
 port[0][0]+=1.2312483391024878+dz.num();return port;
}
// Exact Cartesian trace of all three physical jets from the same six polar words.
// radius is the actual common rational material radius. The physical vertical shift
// translates the entire polar patch once and is not part of the anisotropy polynomial.
function exactCartesianTrace(step=[],radius=b,physicalShift=0){
 const [dl,d2,d3,d4,d5,dz]=Array.from({length:6},(_,i)=>binary(step[i]||0));
 const model=build(d4,d5,lambda.add(dl),p2.add(d2),p3.add(d3)),X=model.X;
 const jet=X.map((poly,axis)=>[0,1,2].map(d=>Array.from({length:7},(_,i)=>{
  const mode=2*i+(axis<2?1:0);let z=zero;
  for(const [key,coef] of poly){const [px,py]=two(key),n=px+py;if(n<d)continue;
   if((py%2)!==(axis===1?1:0))throw Error("Cartesian reflection parity");
   let c=trigTerm(px,py,mode);for(let j=0;j<d;j++)c*=BigInt(n-j);
   z=z.add(coef.mul(q(c,2n**BigInt(n))).mul(radius.pow(n-d)));}
  if(axis===2&&d===0&&mode===0)z=z.add(binary(1.2312483391024878)).add(dz).add(binary(physicalShift));
  return z.toString();})));
 const pbound=p=>[...p.entries()].reduce((s,[k,x])=>s.add(x.abs().mul(radius.pow(two(k)[0]+two(k)[1]))),zero);
 const dxy=delta(X.slice(0,2),[singleton(1,0,one),singleton(0,1,one)]),eta=dxy.reduce((s,p)=>s.add(pbound(diff(p,0))).add(pbound(diff(p,1))),zero);
 const hs=X.reduce((s,p)=>s.add(larger(pbound(diff(diff(p,0),0)),pbound(diff(diff(p,1),1)))).add(pbound(diff(diff(p,0),1))),zero);
 const gram=delta(model.g,product(X,X)).map(angularBound),spectral=larger(gram[0].add(gram[1]),gram[1].add(gram[2]));
 const curvature=hs.div(one.sub(eta).pow(2)),xy=dxy.reduce((u,p)=>u.add(pbound(p)),zero),Zmin=binary(1.2312483391024878).add(dz).add(binary(physicalShift)).sub(pbound(X[2])),Zmax=Zmin.add(pbound(X[2]).mul(q(2))),slope=pbound(diff(X[2],0)).add(pbound(diff(X[2],1))).div(one.sub(eta));return {exact_radius:radius.toString(),physical_shift:binary(physicalShift).toString(),jet,macro:{macro_gram:spectral.toString(),horizontal_error:eta.toString(),hessian:hs.toString(),curvature:curvature.toString(),horizontal_position:xy.toString(),vertical_min:Zmin.toString(),vertical_max:Zmax.toString(),horizontal_graph_slope:slope.toString()}};
}
// The original 1152-stage/59-window meridian has Cartesian Hessian < 3.015.
// For H=S5(log(r/r_f)/6), |r H'|<=5/16 and r^2||Hess H||<473/1000.
function deepGeometry(step=[],physicalShift=0){
 const [dl,d2,d3,d4,d5,dz]=Array.from({length:6},(_,i)=>binary(step[i]||0));
 const model=build(d4,d5,lambda.add(dl),p2.add(d2),p3.add(d3)),x=singleton(1,0,one),y=singleton(0,1,one),ss=plus(mult(x,x),mult(y,y));
 const rot=plus(scale(ss,K.div(q(-2))),scale(mult(ss,ss),K.div(q(6).mul(R.pow(2)))),scale(mult(mult(ss,ss),ss),K.div(q(-30).mul(R.pow(4)))));
 const P=delta(model.X,[x,y,rot]),bounds=P.map(p=>{let pos=zero,first=zero,second=zero;for(const [key,c]of p){const [i,j]=two(key),n=i+j;if(n<2&&c.n)throw Error("Unexpected deep perturbation");if(!c.n)continue;const a=c.abs();pos=pos.add(a.mul(r0.pow(n)));first=first.add(a.mul(q(n).add(q(5,16))).mul(r0.pow(n-1)));second=second.add(a.mul(q(n*(n-1)).add(q(5*n,8)).add(q(473,1000))).mul(r0.pow(n-2)));}return {pos,first,second};});
 const rho=r0.add(bounds[0].pos).add(bounds[1].pos),eta=bounds[0].first.add(bounds[1].first),sig=one.sub(eta);
 if(sig.cmp(q(9999999999n,10000000000n))<=0)throw Error("Deep horizontal Jacobian");
 const rotationalHessian=q(603,200),hessian=bounds.reduce((z,b)=>z.add(b.second),rotationalHessian),curvature=hessian.div(sig.pow(2));
 const slope=rotationalHessian.mul(r0).add(bounds[2].first).div(sig),nz=one.sub(slope.pow(2));
 const rotSize=[...rot].reduce((z,[key,c])=>z.add(c.abs().mul(r0.pow(two(key)[0]+two(key)[1]))),zero),vertical=rotSize.add(rotationalHessian.mul(r0.pow(2)).div(q(2))).add(bounds[2].pos);
 const origin=binary(1.2312483391024878).add(dz).add(binary(physicalShift)),zlo=origin.sub(vertical),zhi=origin.add(vertical);
 if(zlo.cmp(one)<=0||nz.cmp(q(999,1000))<=0)throw Error("Deep physical graph");
 const support=zlo.mul(nz).sub(rho.mul(slope)),radius=zhi.add(rho.pow(2).div(zlo.mul(q(2))));
 return Object.fromEntries(Object.entries({rotationalHessian,hessian,curvature,horizontal_error:eta,vertical_slope:slope,normal_vertical:nz,support,radius,vertical_min:zlo,vertical_max:zhi}).map(([k,v])=>[k,v.toString()]));
}
if(typeof module!=="undefined")module.exports={inner,exactCartesianTrace,deepGeometry};
