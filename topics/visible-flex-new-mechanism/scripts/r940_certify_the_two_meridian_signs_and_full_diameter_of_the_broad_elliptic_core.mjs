function main(){
// Fixed-point interval enclosure. All integer endpoints denote multiples of 10^-12.
const Q=10n**12n;
const min=(...a)=>a.reduce((x,y)=>x<y?x:y);
const max=(...a)=>a.reduce((x,y)=>x>y?x:y);
const floor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b);
const ceil=(a,b)=>-floor(-a,b);
const rat=(a,b=1)=>[floor(BigInt(a)*Q,BigInt(b)),ceil(BigInt(a)*Q,BigInt(b))];
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
function mul(a,b){const q=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [floor(min(...q),Q),ceil(max(...q),Q)]}
function div(a,b){if(b[0]<=0n)throw Error('divisor');return mul(a,[floor(Q*Q,b[1]),ceil(Q*Q,b[0])])}
const span=(a,b)=>[a[0],b[1]],clip=a=>[max(0n,min(Q,a[0])),max(0n,min(Q,a[1]))];
const nonneg=a=>[max(0n,a[0]),max(0n,a[1])],ring=a=>[a[0]<=0n&&a[1]>=0n?0n:min(a[0]*a[0],a[1]*a[1])/Q,ceil(max(a[0]*a[0],a[1]*a[1]),Q)];
function isqrt(a){if(a<0n)throw Error('sqrt');if(a===0n)return 0n;let x=1n<<BigInt(Math.ceil(a.toString(2).length/2));let v=(x+a/x)/2n;while(v<x){x=v;v=(x+a/x)/2n}return x;}
const sqrt=a=>[isqrt(a[0]*Q),isqrt(a[1]*Q)+1n],hyp=(a,b)=>sqrt(add(ring(a),ring(b)));
const zero=rat(0),one=rat(1),B=rat(53,100),eta=rat(45,1000),H=rat(1081,1000),R=rat(94,100),d=rat(8,100),D=rat(96,100),e=rat(4,100),x=span(rat(301,100),rat(322,100)),z=span(rat(74,1000),rat(1,10));
const pol=(a,coeff)=>coeff.reduceRight((p,c)=>add(c,mul(a,p)),zero);
function step(q){const u=clip(q);return pol(u,[zero,zero,zero,rat(10),rat(-15),rat(6)])}
function I(q){let u=clip(q);return add(pol(u,[zero,zero,zero,zero,rat(5,2),rat(-3),one]),nonneg(sub(q,one)))}
function values(t,L){
 const p=div(t,d),q=div(sub(one,t),d),a=sub(one,div(mul(d,I(p)),D));
 const y=add(H,div(mul(mul(L,d),sub(I(div(one,d)),I(q))),D));
 const zd=div(step(p),D),yd=div(mul(L,step(q)),D);
 const dy=sub(y,H),u=clip(div(dy,e)),v=nonneg(sub(dy,e));
 const wp=mul(mul(B,e),I(div(dy,e)));
 const w=mul(B,add(add(mul(ring(e),pol(u,[zero,zero,zero,zero,zero,rat(1,2),rat(-1,2),rat(1,7)])),mul(mul(e,rat(1,2)),v)),mul(rat(1,2),ring(v))));
 return {a,y,zd,yd,w,wp};
}
function certify(L){
 const m=1024;let p=values(zero,L),S=zero,W=zero,maxbox=0n;
 for(let i=1;i<=m;i++){const q=values(rat(i,m),L),v=span(q.yd,p.yd),at=neg(span(p.zd,q.zd));
   const wt=mul(span(p.wp,q.wp),v);
   S=add(S,hyp(add(mul(at,x),mul(eta,wt)),v));W=add(W,hyp(add(mul(at,z),wt),v));
   const b0=add(mul(p.a,x),mul(eta,q.w)),b1=add(mul(p.a,z),q.w);
   maxbox=max(maxbox,add(add(ring(b0),ring(b1)),ring(q.y))[1]);p=q;
 }
 const gap=add(div(sub(W,S),rat(m)),mul(sub(one,eta),p.w));
 const diameter=mul(rat(2),add(R,sqrt([maxbox,maxbox])));
 return {gap:gap.map(String),diameter:diameter.map(String)};
}
const low=certify(rat(21,10)),high=certify(rat(232,100));
if(BigInt(low.gap[1])>=0n || BigInt(high.gap[0])<=0n || BigInt(high.diameter[1])>=94n*Q/10n)throw Error(JSON.stringify({low,high}));
return {low,high,unit:'1e-12',boxes:1024};

}
console.log(JSON.stringify(main()));
