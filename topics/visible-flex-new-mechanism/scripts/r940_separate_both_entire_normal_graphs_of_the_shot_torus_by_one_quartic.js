// A one-variable proof over both full parameter boxes of the meridian.
// Dyadic intervals. All operations are outward rounded on a fixed BigInt grid.
const bits=96n,one=1n<<bits;
const z0=[0n,0n],uno=[one,one];
function num(a,b=1){let x=BigInt(a)*one,y=BigInt(b),t=x/y; return [t-(t*y>x?1n:0n),t+(t*y<x?1n:0n)]}
function mm(a,b=a){return [num(a,1000)[0],num(b,1000)[1]]}
function add(a,b){return [a[0]+b[0],a[1]+b[1]]}
function sub(a,b){return [a[0]-b[1],a[1]-b[0]]}
function neg(a){return [-a[1],-a[0]]}
function scale(a,n){n=BigInt(n);return n>=0n?[a[0]*n,a[1]*n]:[a[1]*n,a[0]*n]}
function mul(a,b){
 let [x,y]=a,[u,v]=b,p,q;
 if(x>=0n){if(u>=0n){p=x*u;q=y*v}else if(v<=0n){p=y*u;q=x*v}else{p=y*u;q=y*v}}
 else if(y<=0n){if(u>=0n){p=x*v;q=y*u}else if(v<=0n){p=y*v;q=x*u}else{p=x*v;q=x*u}}
 else if(u>=0n){p=x*v;q=y*v}else if(v<=0n){p=y*u;q=x*u}
 else{p=x*v<y*u?x*v:y*u;q=x*u>y*v?x*u:y*v}
 return [p>>bits,-((-q)>>bits)]
}
function inv(a){if(a[1]<0n)return neg(inv(neg(a)));if(a[0]<=0n)throw Error("zero divisor");
 return [one*one/a[1],(one*one+a[0]-1n)/a[0]]}
function div(a,b){return mul(a,inv(b))}
function sq(a){let c=mul(a,a);if(c[0]<0n)c[0]=0n;return c}
function isqrt(x){if(x<=1n)return x;let z=1n<<BigInt((x.toString(2).length+1)>>1);
 for(;;){let y=(z+x/z)>>1n;if(y>=z)return z;z=y}}
function sqrt(a){if(a[0]<0n)throw Error("negative");return [isqrt(a[0]*one),isqrt(a[1]*one)+1n]}
function pos(a){return a[0]>0n}
function out(a){return a.map(v=>Number(v)/Number(one))}
const R=mm(3249),h=mm(4373),s=mm(1187),gap=sub(h,s);
const params=[
 [1, mm(96),mm(-440),mm(387),mm(-1897),[num(-283887,1e6)[0],num(-283886,1e6)[1]]],
 [-1,[num(-1387161,1e6)[0],num(-1387159,1e6)[1]],mm(761),mm(35),mm(206),
     [num(263147,1e6)[0],num(263149,1e6)[1]]]
];
function check(x,[sign,d,e,g,l,c]){
 // Radius polynomial, plus its first two derivatives in x = sin(t).
 const a=[R,mm(sign*2300),mm(146),scale(c,-sign),mm(203),scale(d,sign),z0,
          scale(e,sign),z0,scale(g,sign),z0,scale(l,sign)];
 let b=z0,p=z0,q=z0;
 for(let j=11;j>=1;j--){
  b=add(a[j],mul(x,b));p=add(scale(a[j],j),mul(x,p));
  if(j>=2)q=add(scale(a[j],j*(j-1)),mul(x,q));
 }
 let r=add(R,mul(x,b)),X=sq(x),w=sub(uno,X);
 if(!pos(sub(r,s))||!pos(sub(sq(mm(5926)),add(sq(r),mul(sq(h),w))))) return 0;
 let L2=add(mul(sq(p),w),mul(sq(h),X));
 let det=mul(h,sub(mul(mul(x,q),w),p));
 if(!pos(sub(mul(sq(L2),L2),sq(mul(s,det)))))return 0;
 let L=sqrt(L2),m=scale(p,sign),H=sub(h,mul(s,div(m,L)));
 let Y=div(mul(w,sq(H)),sq(gap)),u;
 if(x[0]>one/4n)u=div(sub(uno,Y),x);
 else{
  if(!pos(add(L,m)))return 0;
  let B=div(sub(sq(h),sq(p)),mul(L,add(L,m)));
  u=div(mul(x,sub(sub(sq(H),scale(mul(mul(s,gap),B),2)),mul(sq(s),mul(X,sq(B))))),sq(gap));
 }
 // (X_s - R)/x plus the separating graph correction, tested with its sign.
 let c1=mul(sub(mm(112),mul(mm(450),Y)),u);
 return pos(sub(scale(add(b,c1),sign),div(mul(s,h),L)))?1:0;
}
for(let par of params){
 let boxes=0,depth=0;
 function visit(a,b,d){if(check([a,b],par)){++boxes;depth=Math.max(depth,d);return}
 if(d===34)throw Error("unresolved "+out([a,b]));let c=(a+b)>>1n;visit(a,c,d+1);visit(c,b,d+1)}
 visit(0n,one,0); console.log(par[0],boxes,depth);
}
