// No dependencies. The fixed inputs are exact. The printed intervals
// refer to the piecewise constant reference before smoothing.
'use strict';
const scale=10n**36n;
function floor(a,b) {
  if(b<0n) return floor(-a,-b);
  return a/b-(a%b<0n ? 1n:0n);
}
function lowerRoot(a){
  if(a<0n) throw Error('root');
  if(a===0n)return 0n;
  let b=a,c;
  while((c=(b+a/b)>>1n)<b)b=c;
  return b;
}
const L=x=>Array.isArray(x)?x:[BigInt(x)*scale,BigInt(x)*scale];
const neg=x=>[-L(x)[1],-L(x)[0]];
const plus=(...x)=>x.map(L).reduce(([a,b],[c,d])=>[a+c,b+d]);
const mul=(...x)=>x.map(L).reduce(([a,b],[c,d])=>{
  let k=[a*c,a*d,b*c,b*d].sort((p,q)=>p<q?-1:p>q?1:0);
  return [floor(k[0],scale),-floor(-k[3],scale)];
});
const div=(x,y)=>{
  let [a,b]=L(y);if(a<=0n&&b>=0n)throw Error('zero');
  return mul(x,[floor(scale**2n,b),-floor(-(scale**2n),a)]);
};
const sq=x=>mul(x,x);
const root=x=>[lowerRoot(scale*L(x)[0]),1n+lowerRoot(scale*L(x)[1])];
const sym=x=>[neg(x)[0],L(x)[1]];
function atanRecip(k){
  let s=L(0),w=div(1,k);
  for(let i=0;i<30;i++){
    s=plus(s,div(w,2*i+1));w=div(neg(w),k*k);
  }
  return plus(s,sym(w));
}
const pi=plus(mul(16,atanRecip(5)),mul(-4,atanRecip(239)));
const tau=div(mul(14,pi,root(5)),100);
if(tau[0]<=0n || tau[1]>=scale)throw Error('angle');
function trig(i){
  let s=L(0),w=i===1?tau:L(1);
  for(let k=i;k<32;k+=2){
    s=plus(s,w);w=div(mul(neg(w),tau,tau),(k+1)*(k+2));
  }
  return plus(s,sym(w));
}
const a=div(21,10),b=div(7,10),E=div(173,100);
const H=div(plus(E,div(1,E)),2),S=div(plus(E,neg(div(1,E))),2);
const D=trig(0),T=trig(1);
function twice(c,s,i){return [plus(sq(c),mul(i,s,s)),mul(2,c,s)]}
const [H2,S2]=twice(H,S,1),[H4,S4]=twice(H2,S2,1);
const [D2,T2]=twice(D,T,-1),[D4,T4]=twice(D2,T2,-1);
const x=H,p=mul(a,S),h=H2,k=mul(2,a,S2);
const F=plus(mul(x,D),div(mul(p,T),b)),P=plus(mul(p,D),neg(mul(b,x,T)));
const phi=plus(mul(h,D2),div(mul(k,T2),mul(2,b)));
const phip=plus(mul(k,D2),neg(mul(2,b,h,T2)));
const q=div(neg(phip),mul(2,phi));
const Y=plus(D4,div(mul(q,T4),b)),Yp=mul(4,plus(mul(b,T4),neg(mul(q,D4))));
const Y0=plus(mul(Y,H4),neg(div(mul(Yp,S4),mul(4,a))));
const Yp0=plus(mul(Yp,H4),neg(mul(4,a,Y,S4)));
function Q(B,f,p,Y,Yp){
  return plus(mul(Yp,plus(sq(f),div(mul(5,p,p),B))),mul(-16,f,p,Y));
}
const J=plus(neg(mul(b,b,h,h)),neg(div(sq(k),4)));
const QB=plus(Q(sq(a),x,p,Y,Yp),neg(Yp0));
const QE=plus(Q(neg(sq(b)),F,P,1,mul(-4,q)),neg(Q(neg(sq(b)),x,p,Y,Yp)));
const C=div(plus(mul(a,a,QB),mul(J,QE)),mul(8,Yp0));
const z=plus(div(S,mul(a,x)),div(T,mul(b,x,F)));
const R=div(1,root(plus(sq(F),neg(sq(div(P,q))))));
const M=div(sq(R),q),sn=div(P,mul(q,F)),zc=plus(z,neg(mul(sn,M)));
const fmax=root(plus(sq(x),sq(div(p,b))));
const kneg=mul(b,b,fmax,fmax,fmax),kcap=div(sq(q),mul(R,R,R));
const checks={tau,x,p,h,k,F,P,phi,phip,q,Y,Yp,Y0,Yp0,J,QB,QE,C,z,R,M,sn,zc,
              fmax,kneg,kcap,ztop:plus(zc,M),excess:plus(mul(zc,M),sq(M),neg(sq(R)))};
function write(v){
 let w=(v<0n?-v:v).toString().padStart(10,'0');
 return (v<0n?'-':'')+w.slice(0,-9)+'.'+w.slice(-9);
}
for(let [name,[lo,hi]] of Object.entries(checks)){
 let a=floor(lo,10n**27n),b=-floor(-hi,10n**27n);
 console.log(name,write(a),write(b));
}
