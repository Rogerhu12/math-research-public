"use strict";
// Every Laurent coefficient is an integer in units 2^-160; its common real/imaginary phase
// is i^ph. The remainder is a global weighted Wiener norm with weight (1025/1024)^|k|.
function algebra(K,g){
 const P=1n<<160n,B=g.SCALE/P,abs=x=>x<0n?-x:x,up=(x,y)=>(x+y-1n)/y;
 const weight=[P];for(let k=1;k<=2*K;k++)weight.push(up(weight[k-1]*1025n,1024n));
 const newA=ph=>({c:Array(2*K+1).fill(0n),e:0n,ph});
 function mag(a,weighted=true){let sum=0n;for(let j=0;j<a.c.length;j++){const n=abs(a.c[j]);sum+=weighted?n*weight[Math.abs(j-K)]:n*P;}return up(sum,P);}
 const unit=newA(0);unit.c[K]=P;
 function add(a,b,sign=1n){if(a.ph!==b.ph)throw Error('Incompatible Laurent phases');return {c:a.c.map((v,k)=>v+sign*b.c[k]),e:a.e+b.e,ph:a.ph};}
 function sc(a,x){const v=(x.l+x.h)/(2n*B),ee=up([abs(x.l-v*B),abs(x.h-v*B)].reduce((m,n)=>m>n?m:n),B);let r=newA(a.ph);
  let rem=0n;for(let j=0;j<a.c.length;j++){const n=a.c[j]*v;r.c[j]=n/P;rem+=abs(n%P)*weight[Math.abs(j-K)];}
  r.e=up(mag(a)*ee+(abs(v)+ee)*a.e,P)+up(rem,P*P);return r;}
 function mul(a,b){const phase=a.ph+b.ph,sign=phase>=2?-1n:1n,acc=Array(4*K+1).fill(0n),r=newA(phase%2);
  for(let j=0;j<a.c.length;j++){const x=a.c[j];if(x===0n)continue;for(let k=0;k<b.c.length;k++){const y=b.c[k];if(y!==0n)acc[j+k]+=x*y;}}
  let rem=0n;for(let k=-2*K;k<=2*K;k++){const n=acc[k+2*K];if(k<-K||k>K)rem+=abs(n)*weight[Math.abs(k)];else{r.c[k+K]=sign*n/P;rem+=abs(n%P)*weight[Math.abs(k)];}}
  r.e=up(a.e*(mag(b)+b.e)+b.e*mag(a),P)+up(rem,P*P);return r;}
 function series(input,ks,sine){const r=newA(sine?1:0);let rem=0n;
  for(let j=0;j<input.length;j++){const k=ks[j];if(sine&&!k)continue;if(k>K)throw Error('Finite input outside working spectrum');
   const x=typeof input[j]==='number'?g.fl(input[j]):input[j],c=x.div(g.q(k?2:1)),v=(c.l+c.h)/(2n*B),e=[abs(c.l-v*B),abs(c.h-v*B)].reduce((a,b)=>a>b?a:b);
   rem+=(k?2n:1n)*e*weight[k];if(sine){r.c[K+k]-=v;r.c[K-k]+=v;}else{r.c[K+k]+=v;if(k)r.c[K-k]+=v;}}
  r.e=up(rem,B*P);return r;}
 function primitive(a){const r=newA(1-a.ph),sg=a.ph?1n:-1n;r.e=a.e;let rem=0n;
  for(let k=-K;k<=K;k++)if(k){const c=a.c[K+k]*sg;r.c[K+k]=c/BigInt(k);if(c%BigInt(k))rem+=weight[Math.abs(k)];}r.e+=up(rem,P);return r;}
 const upper=a=>g.Q.box(0n,(mag(a)+a.e)*B), sup=a=>g.Q.box(0n,(mag(a,false)+a.e)*B);
 function dsup(a){let s=1024n*a.e;for(let j=0;j<a.c.length;j++)s+=BigInt(Math.abs(j-K))*abs(a.c[j]);return g.Q.box(0n,s*B);}
 function d2sup(a){let s=2098176n*a.e;for(let j=0;j<a.c.length;j++)s+=BigInt(j-K)**2n*abs(a.c[j]);return g.Q.box(0n,s*B);}
 function inverse(a,sqrt){const z=add(unit,a,-1n),u=upper(z);if(u.h>=g.dec('.15').h)throw Error('Inversion lost small domain');
  let sum=unit,p=unit,coef=g.q(1);for(let k=1;k<=16;k++){p=mul(p,z);if(sqrt)coef=coef.mul(g.q(2*k-1,2*k));sum=add(sum,sc(p,coef));}
  const tail=u.pow(17).div(g.q(1).sub(u));return {...sum,e:sum.e+up(tail.h,B)};}
 function sincos(a){const x=upper(a);if(x.h>=g.dec('.15').h)throw Error('Angle did not decompose about material angle');
  let s=newA(1),c=unit,p=unit,fact=1n;for(let j=1;j<=16;j++){p=mul(p,a);fact*=BigInt(j);const term=sc(p,g.q((j%4<2)?1:-1,fact));if(j%2)s=add(s,term);else c=add(c,term);}
  const er=x.pow(17).div(g.q(fact*17n)).div(g.q(1).sub(x));const rad=up(er.h,B);return [{...s,e:s.e+rad},{...c,e:c.e+rad}];}
 return {K,P,unit,newA,add,sc,mul,series,primitive,upper,sup,dsup,d2sup,inverse,sincos,mag,B};
}
module.exports={algebra};
