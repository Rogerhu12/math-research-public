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
function build(p4,p5){
 const x=singleton(1,0,one),y=singleton(0,1,one),unit=singleton(0,0,one),ss=plus(mult(x,x),mult(y,y));
 const omega=scale(plus(unit,scale(ss,q(-2,3).div(R.pow(2))),scale(mult(ss,ss),q(1,5).div(R.pow(4)))),K),w=mult(omega,omega);
 const g=[plus(unit,mult(mult(x,x),w)),mult(mult(x,y),w),plus(unit,mult(mult(y,y),w))];
 const kx=K.mul(lambda),ky=K.div(lambda),a=K.pow(2).sub(kx.pow(2)).div(q(6)),c=K.pow(2).sub(ky.pow(2)).div(q(6));
 let X=[plus(x,singleton(3,0,a)),plus(y,singleton(0,3,c)),plus(singleton(2,0,kx.div(q(-2))),singleton(0,2,ky.div(q(-2))))];
 const base=[X[0],X[1],plus(X[2],scale(mult(ss,ss),K.div(q(6).mul(R.pow(2)))),scale(mult(mult(ss,ss),ss),K.div(q(-30).mul(R.pow(4)))))];
 const par=[zero,zero,p2,p3,p4,p5,zero];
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
function ring(p,mode,d){
 let z=zero;for(const[k,v]of p){const[a,b]=two(k),n=a+b;if(b%2)throw Error("Height parity");if(n<d)continue;
 let f=trigTerm(a,b,mode);for(let j=0;j<d;j++)f*=BigInt(n-j);z=z.add(v.mul(q(f,2n**BigInt(n))).mul(edge.pow(n-d)));
 }return z;
}
function verify(){
 const a=build(zero,zero),B=build(q(1,100000),zero),C=build(zero,q(1,100000));
 const X=a.X,V=delta(B.X,X),W=delta(C.X,X);
 const blocks=[delta(a.g,product(X,X)),cross(X,V),cross(X,W),product(V,V),cross(V,W),product(W,W)];
 const weights=[1,24,24,576,576,576].map(n=>q(n));
 const entries=[zero,zero,zero];for(let i=0;i<6;i++)for(let j=0;j<3;j++)entries[j]=entries[j].add(weights[i].mul(angularBound(blocks[i][j])));
 const macro=larger(entries[0].add(entries[1]),entries[1].add(entries[2]));
 const old=q(841,1000),amp=larger(one,larger(one.div(lambda.pow(2)).sub(one).div(one.div(old.pow(2)).sub(one)),one.div(lambda).sub(one).div(one.div(old).sub(one))));
 const D=deepDerivative(delta(X,a.base)).add(q(24).mul(deepDerivative(V).add(deepDerivative(W))));
 const deep=q(499496014n,10n**20n).mul(amp.pow(2)).add(q(4).add(D).mul(D));
 if(macro.cmp(q(9490315n,10n**18n))>=0||deep.cmp(q(5215002n,10n**18n))>=0)throw Error("Fixed disk ceiling failed");
 const response={};for(const[n,F] of [[4,V],[5,W]])for(const k of [8,10])response["P"+n+"_cos"+k]=[0,1,2].map(d=>q(24).mul(ring(F[2],k,d)).num());
 return {center:"e29315392699f6804d4b3ce81cae99bb8deea34852d4dd106758eacc39b40d0b",
 fixed_marked_metric:"8cbc474e6fba2c4b536974621eb27e6bc9c84af78ed846acba1cc7548ad78991",lambda:lambda.toString(),P2:p2.toString(),P3:p3.toString(),
 P4:["-3/12500","3/12500"],P5:["-3/12500","3/12500"],height_degree:12,horizontal_degree:13,inner_radius:edge.toString(),
 macro_strict_bound:"9490315/1000000000000000000",deep_strict_bound:"5215002/1000000000000000000",macro:macro.num(),deep:deep.num(),signed_endpoint_height_radial_jets:response};
}
module.exports={verify};if(require.main===module){const out=JSON.stringify(verify(),null,2)+"\n";const at=process.argv.indexOf("--out");if(at>=0)require("node:fs").writeFileSync(process.argv[at+1],out);else process.stdout.write(out);}
