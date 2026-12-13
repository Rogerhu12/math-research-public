'use strict';
// Whole-cell upper and lower sums for the alternating optical test.
// All variables are intervals of integers in units of 10^(-40).
const S=10n**40n;
const I=n=>Array.isArray(n)?n:[BigInt(n)*S,BigInt(n)*S],Z=I(0);
const abs=n=>n<0n?-n:n;
function floor(x,d){if(d<0n)return floor(-x,-d);return x/d-(x%d<0n?1n:0n)}
function plus(a,b){a=I(a);b=I(b);return [a[0]+b[0],a[1]+b[1]]}
function neg(a){a=I(a);return [-a[1],-a[0]]}
function sub(a,b){return plus(a,neg(b))}
function prod(a,b){
 let [x,y]=a,[u,v]=b;
 if(x>=0n)return u>=0n?[x*u,y*v]:v<=0n?[y*u,x*v]:[y*u,y*v];
 if(y<=0n)return u>=0n?[x*v,y*u]:v<=0n?[y*v,x*u]:[x*v,x*u];
 if(u>=0n)return [x*v,y*v];
 if(v<=0n)return [y*u,x*u];
 let lo=x*v,hi=x*u,b1=y*u,b2=y*v;return [lo<b1?lo:b1,hi>b2?hi:b2]
}
function round([x,y]){return [floor(x,S),-floor(-y,S)]}
function mul(a,b,...t){let r=round(prod(I(a),I(b)));for(let v of t)r=round(prod(r,I(v)));return r}
function div(a,b){
 let [x,y]=I(b);if(x<=0n&&y>=0n)throw Error("zero denominator");
 return mul(a,[floor(S*S,y),-floor(-S*S,x)])
}
function root(x){
 function r(v){if(v<0n)throw Error("negative");if(!v)return v;let a=v,b;while((b=(a+v/a)>>1n)<a)a=b;return a}
 return [r(S*x[0]),r(S*x[1])+1n]
}
function upper(a){a=I(a);return -a[0]>a[1]?-a[0]:a[1]}
function sym(a){let t=upper(a);return [-t,t]}


function rat(a,b=1){return div(a,b)}
function range(a,b){return [a[0],b[1]]}
function sq(x){return mul(x,x)}
function dec(a){return div(a,1000)}
function trig(x,sign){
 // sign=1 for hyperbolic functions, -1 for circular
 if(upper(x)>22n*S/10n)throw Error("argument exceeds 2.2")
 let term=I(1),c=term,s=Z;
 for(let k=1;k<=34;k++){
   term=div(mul(term,x),k);
   let y=(sign<0&&(k&2))?neg(term):term;
   if(k&1)s=plus(s,y);else c=plus(c,y)
 }
 // 10*2.2^35/35! < 1e-25
 let eps=10n**15n;
 return [c,s].map(v=>plus(v,[-eps,eps]))
}
function step([F,P,Y,V],a,sign,x){
 let b=mul(a,sign);
 let [c,s]=trig(x,sign),[u,v]=trig(mul(2,x),sign);
 return [plus(mul(F,c),div(mul(P,s),a)),plus(mul(P,c),mul(b,F,s)),
         plus(mul(Y,u),div(mul(V,v),a)),plus(mul(V,u),mul(b,Y,v))]
}
function printed([x,y]){
 const unit=S/1000000n;
 return [floor(x,unit).toString(),(-floor(-y,unit)).toString()]
}
const pi=range(div(3141592653589793,10**15),div(3141592653589794,10**15));
const tau=mul(pi,root(I(2)),dec(217));
function main(N){
 let init=step([1,0,0,1],dec(1430),1,dec(1060));
 let out=Z,z=Z,m=Z;
 for(let [a,h] of [[dec(627),dec(545)],[dec(311),sub(tau,dec(545))]]){
   let val=Z,dt=div(h,N)
   for(let j=0;j<N;++j){
     let x=mul(dt,range(I(j),I(j+1)));
     let [f,p,y,v]=step(init,a,-1,x);
     let F=mul(p,y),P=mul(f,v);
     let u=div(sub(plus(sq(F),sq(P)),mul(4,F,P)),12);
     val=plus(val,mul(dt,plus(1,sq(p)),u));
     let w=plus(z,x);
     m=plus(m,mul(dt,a,f,p,y,w,sub(tau,w)))
   }
   console.log('BLOCK',printed(val))
   out=plus(out,val);z=plus(z,h);init=step(init,a,-1,h)
 }
 let h=sub(div(mul(tau,tau,tau),3),div(mul(2,tau,tau,tau,tau,tau),15));
 let low=sub(div(mul(2,m,m),h),out);
 console.log('TOTAL',printed(out),'MOMENT',printed(m),'TEST',printed(low));
 if(out[1]>=-6n*S||low[0]<=30n*S)throw Error("insufficient separation")
}
main(1024)
