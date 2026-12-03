"use strict";
const P=require("./certified_signed_polynomial.cjs"),G=require("./joint_positive_annulus_guard.cjs"),B=require("./certified_signed_angular_boxes.cjs");
function audit(){
 const abs=n=>n<0n?-n:n,gcd=(a,b)=>{a=abs(a);b=abs(b);while(b){const t=a%b;a=b;b=t;}return a;};
 class F{
  constructor(n,d=1n){n=BigInt(n);d=BigInt(d);if(d<0n){n=-n;d=-d;}if(!d)throw Error("Zero exact denominator");const g=gcd(n,d);this.n=n/g;this.d=d/g;}
  add(y){return new F(this.n*y.d+y.n*this.d,this.d*y.d);}mul(y){return new F(this.n*y.n,this.d*y.d);}pow(k){return new F(this.n**BigInt(k),this.d**BigInt(k));}
 }
 const f=(n,d=1n)=>new F(n,d),S=P.SCALE,root=G.q(1,2).sqrt(),C=[[1,0],[0,1],[0,0],[0,-1],[-1,0],[0,-1],[0,0],[0,1]],T=[[0,0],[0,1],[1,0],[0,1],[0,0],[0,-1],[-1,0],[0,-1]];
 const shape=parity=>{const degree=3,order=3,c=Array((degree+1)*(2*order+1)).fill(0n);
  for(let j=0;j<=degree;j++)for(let k=0;k<=order;k++){if(parity&&!k)continue;const v=BigInt((j+k)%2?-1:1)*(S>>BigInt(3+j+2*k))*BigInt(j+1+k);c[j*7+3+k]=v;c[j*7+3-k]=parity?-v:v;}
  return new P.Poly(degree,order,parity,c,S>>30n);
 };
 function exactPoint(p,t,angle,frequency,sign){
  let a=f(0),b=f(0);const width=2*p.order+1;
  for(let j=0;j<=p.degree;j++)for(let k=-p.order;k<=p.order;k++){
   const index=((k*frequency*angle)%8+8)%8,[ca,cb]=(p.parity?T:C)[index],word=p.a[j*width+k+p.order]*BigInt(p.parity?-1:1),q=f(word,S).mul(t.pow(j));
   a=a.add(q.mul(f(ca)));b=b.add(q.mul(f(cb)));
  }
  a=a.add(f(sign*p.error,S));return G.q(a.n,a.d).add(G.q(b.n,b.d).mul(root));
 }
 let pointChecks=0,constantChecks=0;const positiveExamples=[];
 for(const parity of [0,1])for(const frequency of [1,2])for(const boxes of [64,128]){
  const p=shape(parity),r=B.enclose(p,{frequency,boxes});
  if(r.ranges.length!==boxes||r.period!=="2*pi")throw Error("Incomplete angular cover");
  for(const t of [f(0),f(1,3),f(1)])for(let angle=0;angle<8;angle++)for(const sign of [-1n,1n]){
   const q=exactPoint(p,t,angle,frequency,sign),index=angle*boxes/8;
   for(const side of [(index+boxes-1)%boxes,index]){const [lo,hi]=r.ranges[side];if(lo>q.l||hi<q.h)throw Error("Independent exact endpoint or radial value escaped a closed box");pointChecks++;}
  }
  const constant=new P.Poly(0,0,0,[-S/4n],S>>17n),cr=B.enclose(constant,{frequency,boxes});
  for(const [lo,hi]of cr.ranges){if(lo!==-S/4n-(S>>17n)||hi!==-S/4n+(S>>17n))throw Error("Uniform function remainder was not retained exactly");constantChecks++;}
 }
 const p=new P.Poly(0,2,0,[S/2n,S,2n*S,S,S/2n],0n);
 // 2+2 cos(x)+cos(2x)=2(cos(x)+1/2)^2+1/2.
 for(const frequency of [1,2])for(const boxes of [64,128]){
  const range=B.globalRange(B.enclose(p,{frequency,boxes})),nr=B.globalRange(B.enclose(P.negate(p),{frequency,boxes}));
  if(range[0]<=0n||range[0]>S/2n||range[1]!==5n*S||nr[1]>=0n||nr[1]<-S/2n||P.range(p)[0]>=0n||P.range(P.negate(p))[1]<=0n)throw Error("Exact positive-square denominator model failed");
  positiveExamples.push({frequency,boxes,lower:Number(range[0])/Number(S),upper:Number(range[1])/Number(S),negative_upper:Number(nr[1])/Number(S)});
 }
 return {point_checks:pointChecks,constant_remainder_checks:constantChecks,positive_square_examples:positiveExamples,all_passed:true};
}
module.exports={audit};if(require.main===module)console.log(JSON.stringify(audit()));
