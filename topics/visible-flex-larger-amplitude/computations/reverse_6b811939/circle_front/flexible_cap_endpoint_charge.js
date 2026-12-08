'use strict';
// R1421 endpoint charge for a=17/10 and 10/17 on the physical cap y*=13/30.
const bits=64n, unit=1n<<bits, one=[unit,unit],zero=[0n,0n];
const floor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b), ceil=(a,b)=>-floor(-a,b);
const rat=(a,b=1)=>[floor(BigInt(a)*unit,BigInt(b)),ceil(BigInt(a)*unit,BigInt(b))];
const rng=(a,b,d)=>[rat(a,d)[0],rat(b,d)[1]];
const min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[1],a[1]-b[0]];
function mul(a,b){const z=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [floor(z.reduce(min),unit),ceil(z.reduce(max),unit)];}
function div(a,b){if(b[0]<=0n)throw Error('nonpositive interval denominator');return mul(a,[floor(unit*unit,b[1]),ceil(unit*unit,b[0])]);}
const sq=a=>a[0]>=0n||a[1]<=0n?mul(a,a):[0n,ceil(max(-a[0],a[1])**2n,unit)];
function isqrt(n){if(n<0n)throw Error('sqrt domain');if(n===0n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2)),t;
 while((t=(x+n/x)>>1n)<x)x=t;return x;}
const rt=a=>[isqrt(a[0]*unit),isqrt(a[1]*unit)+1n], mid=a=>(a[0]+a[1])>>1n;
const R=rat(217,500),tau=rat(18,100),two=rat(2),three=rat(3),four=rat(4),o=rat(37,100);
function material(a,t,r){const d=sq(r),k=sub(one,d),p=sq(t),den=add(one,p),cs=div(sub(one,p),den),sn=div(mul(two,t),den),
 x=mul(r,cs),y=mul(r,sn),e=div(one,a),tx=mul(a,x),ty=mul(e,y),g=add(sq(tx),sq(ty)),W=sub(k,g);
 if(W[0]<=0n)return null;const w=rt(W),h=add(mul(tx,x),mul(ty,y)),nx=div(mul(two,mul(w,tx)),k),ny=div(mul(two,mul(w,ty)),k),nz=sub(one,div(mul(two,g),k));
 return {d,k,g,w,h,x,y,e,nx,ny,nz};}
function state(a,r,t){
 const m=material(a,t,r);if(!m)throw Error('invalid true cap');
 const {e,d,k,w,h,x,y,nx,ny,nz}=m,tx=mul(a,x),ty=mul(e,y),T=add(a,e),k2=sq(k);
 const S11=div(add(mul(w,a),div(mul(T,sq(tx)),w)),k2);
 const S22=div(add(mul(w,e),div(mul(T,sq(ty)),w)),k2);
 const S12=div(mul(T,mul(tx,ty)),mul(k2,w));
 const co=sub(two,div(mul(two,d),three)),cf=div(mul(four,h),three);
 const fx=mul(x,sub(co,mul(a,cf))),fy=mul(y,sub(co,mul(e,cf)));
 const fz=add(o,div(mul(four,sub(mul(sq(w),w),one)),mul(three,T)));
 return {S11,S22,S12,sig:add(mul(fx,nx),add(mul(fy,ny),mul(fz,nz)))};
}
function charge(nr=160,nt=192){const rstar=rat(13,30),a=rat(17,10),e=div(one,a);let sum=zero;
 for(let i=0;i<nr;i++)for(let j=0;j<nt;j++){
 const r=mul(rstar,rng(i,i+1,nr)),t=rng(j,j+1,nt),s=state(a,r,t),v=state(e,r,t);
 const detNeg=sub(sq(sub(s.S12,v.S12)),mul(sub(s.S11,v.S11),sub(s.S22,v.S22)));
 const density=div(mul(rat(32),mul(r,mul(sq(sub(one,sq(r))),mul(detNeg,add(s.sig,v.sig))))),add(one,sq(t)));
 sum=add(sum,mul(density,div(rstar,rat(nr*nt))));}
 return {nr,nt,lo:sum[0].toString(),hi:sum[1].toString(),bits:64,passed:sum[0]>rat(47,10)[1]};
}
module.exports={charge};if(require.main===module){const x=charge();if(!x.passed)throw Error('lower charge not enclosed');console.log(JSON.stringify(x));}
