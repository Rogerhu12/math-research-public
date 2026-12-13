'use strict';
// No dependencies. Work at the discontinuous block limit.
// All variables are intervals of integers in units of 10^(-32).
const S=10n**32n;
const I=n=>Array.isArray(n)?n:[BigInt(n)*S,BigInt(n)*S];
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

const sq=x=>mul(x,x);
function cell(I0,s,a,t){
 let [f,p,z,Y,U,Z,V]=I0,c=div(1,root(sub(1,mul(s,t,t)))),r=mul(t,c);
 function pair(x,y,j){
   let C=I(1),R=I(0);
   for(let i=0;i<j;i++)[C,R]=[plus(mul(C,c),mul(s,R,r)),plus(mul(R,c),mul(C,r))];
   return [plus(mul(x,C),div(mul(y,R),a)),plus(mul(y,C),mul(s,x,a,R))]
 }
 let [F,P]=pair(f,p,1);
 return [F,P,plus(z,div(r,mul(a,f,F))),...pair(Y,U,2),...pair(Z,V,3)]
}
let b=div(115,100),E=div(183,100),x=div(34,100),w=div(sub(sq(E),1),plus(sq(E),1));
let base=[1,0,0,1,0,1,0],P0=cell(base,-1,1,x),P1=cell(P0,1,b,w);
let [,,,Y,U,Z,V]=P1;
let d=div(sub(mul(Y,V),mul(Z,U)),plus(mul(Y,Z),mul(U,V)));
let P2=cell(P1,-1,1,d),[F,P,z,Y2,U2,Z2,V2]=P2,q=div(neg(U2),Y2),Q=sq(q);
let top=plus(z,div(1,mul(F,plus(P,mul(q,F)))));
function drift(v,B,y=null){
 let [f,p,z,Y,U,Z,V]=v,dy=1;
 if(y!==null)dy=sq(y);
 function mode(j,A,T){
   let l=j*j-1,r=div(neg(A),mul(l,f)),t=div(neg(r),j),h=plus(mul(r,p),div(T,j*l));
   let R=div(sub(div(mul(p,A),f),mul(j,T)),mul(l,f));
   return [r,t,h,R,div(neg(R),j),mul(p,R)]
 }
 let [a,c,h,r,g,k]=mode(2,Y,U),[m,n,H,R,G,K]=mode(3,Z,V);
 let l=plus(mul(2,a),c),u=plus(mul(3,m),n);
 let D=div(neg(mul(f,plus(mul(dy,l,u),mul(6,h,H)))),2);
 let A=div(neg(mul(f,f,plus(mul(dy,plus(mul(r,R),mul(g,G))),mul(k,K)))),2);
 let E=div(sub(plus(mul(dy,r,u),mul(3,k,H)),plus(mul(dy,R,l),mul(2,K,h))),2);
 let J=sub(sub(mul(f,A),mul(f,f,p,E)),mul(B,f,f,D));
 if(y===null)return plus(mul(f,E),mul(sub(top,z),J));
 return div(mul(y,dy,plus(mul(f,E),div(J,mul(f,plus(p,mul(q,f)))))),q)
}
function quad(M){
 let cost=I(0);
 function integral(t,fn){
   let s=I(0);
   for(let j=0;j<M;j++){let u=mul(div([BigInt(j)*S,BigInt(j+1)*S],M),t);s=plus(s,fn(u))}
   cost=plus(cost,div(mul(t,s),M));
 }
 for(let [r,a,t,s] of [[-1,1,x,base],[1,b,w,P0],[-1,1,d,P1]])
   integral(t,v=>div(drift(cell(s,r,a,v),mul(r,a,a)),mul(a,sub(1,mul(r,v,v)))));
 const alpha=div(plus(F,div(P,q)),2),beta=div(sub(F,div(P,q)),2);
 integral(1,y=>drift([plus(alpha,mul(beta,y,y)),mul(q,sub(alpha,mul(beta,y,y))),0,Y2,neg(mul(q,Y2)),Z2,neg(mul(q,Z2))],Q,y));
 return sub(div(1,24),cost)
}
function write(v){
 let w=abs(v).toString().padStart(10,'0');
 return (v<0n?'-':'')+w.slice(0,-9)+'.'+w.slice(-9);
}
function show(k,v){
 let [a,b]=I(v);
 console.log(k,write(floor(a,10n**23n)),write(-floor(-b,10n**23n)))
}
for(let [j,r] of [P0,P1,P2].entries())r.forEach((v,i)=>show('f p z Y U Z V'.split(' ')[i]+j,v));
for(let [k,v] of Object.entries({w,d,q,top,K:mul(Q,...Array(3).fill(root(sub(sq(F),div(sq(P),Q))))), drift:quad(4096)}))show(k,v)
