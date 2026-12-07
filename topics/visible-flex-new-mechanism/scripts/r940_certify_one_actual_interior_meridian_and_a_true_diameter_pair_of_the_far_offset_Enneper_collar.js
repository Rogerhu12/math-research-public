'use strict';
// Endpoints are signed integer multiples of 2^-70. No transcendental values are used.
const sc=1n<<70n;
function floor(a,b){if(b<=0n)throw Error('den');return a>=0n?a/b:-((-a+b-1n)/b)}
const ceil=(a,b)=>-floor(-a,b),mn=(a,b)=>a<b?a:b,mx=(a,b)=>a>b?a:b;
function rat(a,b=1){a=BigInt(a)*sc;b=BigInt(b);return [floor(a,b),ceil(a,b)]}
function isqrt(n){if(n<0n)throw Error('sqrt');if(n<2n)return n;let v=1n<<BigInt((n.toString(2).length+1)>>1);for(;;){let w=(v+n/v)>>1n;if(w>=v)return v;v=w}}
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
function mul(a,b){let x=a[0]*b[0],y=a[1]*b[0],z=a[0]*b[1],w=a[1]*b[1];return [floor(mn(mn(x,y),mn(z,w)),sc),ceil(mx(mx(x,y),mx(z,w)),sc)]}
function sq(a){let t=mx(a[0]*a[0],a[1]*a[1]);return [a[0]<=0n&&a[1]>=0n?0n:floor(mn(a[0]*a[0],a[1]*a[1]),sc),ceil(t,sc)]}
const rt=a=>[isqrt(mx(0n,a[0])*sc),isqrt(mx(0n,a[1])*sc)+1n];
function inv(a){if(a[0]<=0n)throw Error('inverse');return [floor(sc*sc,a[1]),ceil(sc*sc,a[0])]}
const sum=a=>a.reduce(add,rat(0)),dot=(a,b)=>sum(a.map((v,i)=>mul(v,b[i]))),len=a=>rt(sum(a.map(sq)));
const cut=a=>[mx(0n,a[0]),mx(0n,a[1])],mvec=(c,v)=>v.map(x=>mul(c,x)),vadd=(a,b)=>a.map((x,i)=>add(x,b[i])),vsub=(a,b)=>a.map((x,i)=>sub(x,b[i]));
const cross=(a,b)=>[0,1,2].map(i=>sub(mul(a[(i+1)%3],b[(i+2)%3]),mul(a[(i+2)%3],b[(i+1)%3])));

const zero=rat(0),one=rat(1),q=rat(23,20),R=rat(51,100),h=rat(9,500),sw=rat(11,25),width=rat(1,10),late=rat(7,4),Y=rat(7,8),rt2=rt(rat(1,2));
function pow(v,n){let t=one;while(n--)t=mul(t,v);return t}
function pos(v){return [mx(0n,v[0]),mx(0n,v[1])]}
function clip(v){return [mn(sc,mx(0n,v[0])),mn(sc,mx(0n,v[1]))]}
function smoothIntegral(t,h){
 const z=clip(mul(t,inv(h)));
 return add(pos(sub(t,h)),mul(mul(h,pow(z,4)),add(rat(5,2),mul(z,sub(z,rat(3))))));
}
function trig(x){
 // For |x|<=2 the remainder after order 24 is bounded by 2^25/25!.
 if(x[0]<-2n*sc||x[1]>2n*sc)throw Error('trig range');
 let c=one,s=zero,p=one,fac=1n;
 for(let i=1;i<=24;i++){p=mul(p,x);fac*=BigInt(i);let term=mul(p,rat(1n,fac));
 if(i%4===0)c=add(c,term);if(i%4===1)s=add(s,term);if(i%4===2)c=sub(c,term);if(i%4===3)s=sub(s,term);}
 const er=rat(2n**25n,fac*25n)[1];return [[c[0]-er,c[1]+er],[s[0]-er,s[1]+er]];
}
function frame(c,s){
 const w=add(one,sq(q)),i=inv(w),c2=sub(sq(c),sq(s)),c3=mul(c,sub(mul(rat(4),sq(c)),rat(3))),s3=mul(s,sub(rat(3),mul(rat(4),sq(s))));
 const X=[sub(mul(q,c),mul(mul(pow(q,3),rat(1,3)),c3)),add(mul(q,s),mul(mul(pow(q,3),rat(1,3)),s3)),mul(sq(q),c2)];
 const T=mvec(i,[sub(c,mul(sq(q),c3)),add(s,mul(sq(q),s3)),mul(mul(rat(2),q),c2)]);
 const N=mvec(i,[mul(mul(rat(-2),q),c),mul(mul(rat(2),q),s),sub(one,sq(q))]);
 return {X,T,N,c2};
}
function midpoint(c,s,arc=Y){
 const {X,T,N,c2}=frame(c,s),v=pow(mul(rat(1,2),sub(one,c2)),6),K=mul(rat(2),inv(sq(add(one,sq(q)))));
 let A=zero,B=zero;const n=128,Ri=inv(R);
 for(let j=0;j<n;j++){
 const t=mul(arc,rat(2*j+1,2*n)),a=smoothIntegral(t,h),b=smoothIntegral(sub(t,sw),width);
 const phi=add(mul(mul(K,sub(t,a)),c2),sub(mul(v,sub(mul(mul(rat(2),Ri),a),mul(add(late,Ri),b))),mul(Ri,a)));
 const [co,si]=trig(phi);A=add(A,co);B=add(B,si);
 }
 const mid=vadd(X,mvec(mul(arc,rat(1,n)),vadd(mvec(A,T),mvec(B,N))));
 // T is unit, |T'|<=2: per-panel midpoint chord-integral error <= 2*Delta^2/4.
 const er=mul(sq(arc),rat(1,2*n))[1];
 return mid.map(x=>[x[0]-er,x[1]+er]);
}
const c=rat(9,41),s=rat(-40,41),L=[rat(9,10),zero,rat(-61,25)],Q=vadd(L,[zero,rat(-3,25),zero]),axis=[rat(-8,17),zero,rat(15,17)];
const start=midpoint(c,s),diag=midpoint(rt2,rt2),bare=len(vsub(start,Q)),diam=mul(rat(2),len([diag[0],diag[1],zero]));
const W=vsub(frame(mul(rt2,sub(c,s)),mul(rt2,add(c,s))).X,L);
const final=vadd(L,vadd(mvec(rt2,vsub(W,cross(axis,W))),mvec(mul(sub(one,rt2),dot(axis,W)),axis)));
const far=len(vsub(final,Q));if(!(bare[1]<rat(87,100)[0]&&diam[0]>rat(9,2)[1]&&far[0]>rat(313,100)[1]))throw Error('bounds');
const result={scale:String(sc),initial_chord:bare.map(String),initial_diameter_lower:String(diam[0]),final_chord:far.map(String),euclidean_midpoint_error:0.875**2/256};
console.log(JSON.stringify(result));
function tangentAt(c,s,arc) {
 const {T,N,c2}=frame(c,s),a=smoothIntegral(arc,h),b=smoothIntegral(sub(arc,sw),width);
 const v=pow(mul(rat(1,2),sub(one,c2)),6),Ri=inv(R),K=mul(rat(2),inv(sq(add(one,sq(q)))));
 const phi=add(mul(mul(K,sub(arc,a)),c2),sub(mul(v,sub(mul(mul(rat(2),Ri),a),mul(add(late,Ri),b))),mul(Ri,a)));
 const [co,si]=trig(phi);return vadd(mvec(co,T),mvec(si,N));
}
const near=[];
for (const [ex,ez,x] of [[zero,one,zero],[rat(-20,101),rat(99,101),rat(3,25)]]) {
 const C=[x,zero,rat(-27,10)],e=[ex,zero,ez],B=vadd(C,[zero,rat(3,25),zero]),ey=[zero,one,zero],s0=rat(9,10);
 const X=midpoint(zero,one,s0),T=tangentAt(zero,one,s0),u=rat(3,20),v=rat(1,4);
 const raw=len(vsub(vadd(X,mvec(u,T)),vadd(B,mvec(v,ey))));
 const upper=add(raw,mul(add(sq(u),sq(v)),rat(10,9)));
 const W=vsub(frame(neg(rt2),rt2).X,C);
 const moved=vadd(C,vadd(mvec(rt2,vsub(W,cross(e,W))),mvec(mul(sub(one,rt2),dot(e,W)),e)));
 const far=len(vsub(moved,B));
 if(!(upper[1]<rat(87,100)[0]&&far[0]>rat(3)[1]))throw Error('two geodesic near disk '+[upper,far]);
 near.push({source_x:x.map(String),chord_upper:String(upper[1]),terminal_chord_lower:String(far[0])});
}
console.log(JSON.stringify({other_two:near,scale:String(sc)}));
