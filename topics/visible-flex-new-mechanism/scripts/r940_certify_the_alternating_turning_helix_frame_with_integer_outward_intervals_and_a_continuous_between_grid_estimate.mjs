// All coordinate endpoints are integers in units of 10^(-16).
const M=10n**16n;
const raw=n=>typeof n==='number'?[BigInt(n)*M,BigInt(n)*M]:n;
function floor(n,d){let q=n/d;return n%d<0n?q-1n:q}
const ceil=(n,d)=>-floor(-n,d);
function neg(v){let [a,b]=raw(v);return [-b,-a]}
function sum(...xs){let l=0n,h=0n;for(let x of xs){let [a,b]=raw(x);l+=a;h+=b}return [l,h]}
function sub(a,b){return sum(a,neg(b))}
function mul(...xs){
 let l=M,h=M;
 for(let x of xs){
  let [a,b]=raw(x),r=[a*l,a*h,b*l,b*h];
  l=floor(r.reduce((u,v)=>u<v?u:v),M);
  h=ceil(r.reduce((u,v)=>u>v?u:v),M)
 }
 return [l,h]
}
function div(x,y){let [a,b]=raw(y);if(a<=0n)throw Error('denominator');return mul(x,[floor(M*M,b),ceil(M*M,a)])}
function rootI(x){let [l,h]=raw(x);if(l<0n)throw Error('root');
 function r(n){let a=0n,b=n+1n;while(b-a>1n){let c=(a+b)/2n;if(c*c<=n)a=c;else b=c}return a}
 return [r(l*M),r(h*M)+1n]
}
const sq=x=>mul(x,x);
const show=x=>x.map(q=>Number(q)/1e16);
function cert(x,lo,hi,unit=1000000){
 if(x[0]<=div(lo,unit)[1]||x[1]>=div(hi,unit)[0])throw Error(JSON.stringify({lo,hi,unit,got:show(x)}))
}
function trig(x,n){
 if(x[0]<0n||x[1]>M)throw Error('trig argument');
 let v=n?x:raw(1),s=v;
 for(let j=n+2;j<=24;j+=2){v=neg(div(mul(v,x,x),j*(j-1)));s=sum(s,v)}
 return sum(s,[-1n,1n]) // first omitted factorial is at least 25!
}
function evolution(A,c,m,d){
 const w=rootI(sum(sq(c),sq(m))),ang=mul(w,d);
 const p=div(trig(ang,1),w),q=div(sub(1,trig(ang,0)),sq(w)),g=div(sub(d,p),sq(w));
 const [T,N,V,I]=A;
 function r(a,b,z,k=0){return T.map((t,j)=>sum(mul(t,a),mul(N[j],b),mul(V[j],z),mul(I[j],k)))}
 return [r(sub(1,mul(c,c,q)),mul(c,p),neg(mul(c,m,q))),
         r(neg(mul(c,p)),trig(ang,0),neg(mul(m,p))),
         r(neg(mul(c,m,q)),mul(m,p),sub(1,mul(m,m,q))),
         r(sub(d,mul(c,c,g)),mul(c,q),neg(mul(c,m,g)),1)]
}
const I=[[1,0,0],[0,1,0],[0,0,1],[0,0,0]],rt=rootI(2),c1=div(21,10),m1=div(126,100);
function factory(lam){
 const c=div(div(13,10),rootI(sum(1,sq(lam)))),m=neg(mul(lam,c));
 function pose(t){
    const A=evolution(I,c,m,div(Math.min(720,t),1000));
    return t<=720?A:evolution(A,c1,m1,div(t-720,1000))
 }
 const [T,N,V,J]=pose(1000),cb=mul(T[0],rt),sb=mul(T[2],rt);
 const flat=r=>sum(mul(r[0],cb),mul(r[2],sb)),height=r=>sub(mul(r[0],sb),mul(r[2],cb));
 const D=sum(J[1],flat(J));
 function info(t){
    const [A,B,C,E]=pose(t);
    const x=sub(D,E[1]),y=neg(flat(E)),h=height(E);
    const r2=sum(sq(x),sq(y)),d2=sum(r2,sq(h));
    const dot=sub(sum(mul(x,B[1]),mul(y,flat(B))),mul(h,height(B)));
    const det=sub(mul(x,flat(A)),mul(y,A[1]));
    const rc=div(27,100),balls=sum(rootI(sum(d2,sq(rc),neg(mul(2,rc,dot)))),rc);
    const slope=sub(mul(h,height(A)),sum(mul(x,A[1]),mul(y,flat(A))));return {slope,r:rootI(r2),d:rootI(d2),dot,det,balls,h,tvz:neg(height(C))}
 }
 return {info,def:sub(T[1],div(1,rt)),c,m,focal:sum(c,div(sq(m),c)),cb,sb,nz:neg(height(N)),vz:neg(height(V))}
}
const a=div(1888744,1000000),b=div(1888745,1000000);
const lo=factory(a).def,hi=factory(b).def;
cert(lo,0,1);cert(hi,-1,0);
const z=factory([a[0],b[1]]);
cert(z.c,608000,609000);cert(z.m,-1150000,-1148000);cert(z.focal,2700000,2800000);
cert(z.vz,687000,689000);cert(z.nz,725000,727000);cert(z.cb,760000,762000);
const marks=z.info(677);
cert(marks.slope,100000,500000);
cert(marks.h,400770,400774);
cert(marks.r,1082827,1082834);
cert(z.info(1000).r,1100000,1102000);
cert(z.info(1000).h,484000,487000);
let ranges={r:[1074000,1103000],d:[1076000,1206000],dot:[783000,1111000],det:[816000,1102000],balls:[1000000,1275000]};
for(let i=0;i<=1000;i+=10){
 let q=z.info(i);
 for(const [k,[l,h]] of Object.entries(ranges))cert(q[k],l,h)
}
console.log('TURNING_FRAME',JSON.stringify({left:show(lo),right:show(hi),height:show(marks.h),radius:show(marks.r),vz:show(z.vz)}));
