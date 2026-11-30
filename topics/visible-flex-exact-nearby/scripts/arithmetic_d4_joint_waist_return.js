"use strict";
// Exact dyadic intervals and Taylor enclosures for the mixed four-return coefficient.
const Q=1n<<100n;
function fl(a,b){return a>=0n?a/b:-((-a+b-1n)/b);}
function ce(a,b){return -fl(-a,b);}
const lo=(a,b)=>a<b?a:b,hi=(a,b)=>a>b?a:b;
function frac(n,d=1){let x=BigInt(n)*Q,b=BigInt(d);return [fl(x,b),ce(x,b)];}
const O=frac(0),I=frac(1);
function add(a,b){return [a[0]+b[0],a[1]+b[1]];}
function neg(a){return [-a[1],-a[0]];}
function sub(a,b){return add(a,neg(b));}
function mul(a,b){let q=[a[0]*b[0],a[1]*b[0],a[0]*b[1],a[1]*b[1]];return [fl(q.reduce(lo),Q),ce(q.reduce(hi),Q)];}
function div(a,b){if(b[0]<=0n&&b[1]>=0n)throw Error("zero denominator");if(b[1]<0n)return div(neg(a),neg(b));return [fl(a[0]*Q,a[0]<0n?b[0]:b[1]),ce(a[1]*Q,a[1]<0n?b[1]:b[0])];}
function scale(a,n,d=1){let N=BigInt(n),D=BigInt(d);if(N<0n)return neg(scale(a,-N,D));return [fl(a[0]*N,D),ce(a[1]*N,D)];}
function abs(a){return hi(-a[0],a[1]);}
function inflate(a,r){return [a[0]-r,a[1]+r];}
function strict(a,num,den=1){return a[0]>frac(num,den)[1];}
function check(a,m){if(!a)throw Error(m);}
function numeric(a){return a.map(x=>Number(x)/Number(Q));}
function horner(a,x){let v=a[a.length-1];for(let i=a.length-2;i>=0;i--)v=add(mul(v,x),a[i]);return v;}
function ls(a,b){const n=Math.max(a.length,b.length),v=[];for(let i=0;i<n;i++)v.push(add(a[i]||O,b[i]||O));return v;}
function ln(a){return a.map(neg);}
function ld(a,b){return ls(a,ln(b));}
function lt(a,v,w=1){return a.map(x=>scale(x,v,w));}
let ord=0;
function lm(a,b){const n=Math.min(ord+1,a.length+b.length-1),r=[];for(let j=0;j<n;j++){let v=O;for(let k=Math.max(0,j+1-b.length);k<=Math.min(j,a.length-1);k++)v=add(v,mul(a[k],b[j-k]));r.push(v);}return r;}
function lp(a,n){let b=[I];while(n>0){if(n%2)b=lm(a,b);n=Math.floor(n/2);if(n)a=lm(a,a);}return b;}
function li(a){const r=[div(I,a[0])];for(let j=1;j<=ord;j++){let w=O;for(let k=1;k<=Math.min(j,a.length-1);k++)w=add(w,mul(a[k],r[j-k]));r.push(neg(mul(r[0],w)));}return r;}
const one=[I],zero=[O];
const cadd=(a,b)=>[ls(a[0],b[0]),ls(a[1],b[1])],
cmul=(a,b)=>[ld(lm(a[0],b[0]),lm(a[1],b[1])),ls(lm(a[0],b[1]),lm(a[1],b[0]))],
conj=a=>[a[0],ln(a[1])], itimes=(a,k)=>[lt(a[1],-k),lt(a[0],k)];
function geo(t,h,hp,y,yp){
  const sech=ld(one,lm(t,t)),q=ld(one,lt(sech,81,64)),k=lt(sech,1,4),
    ih=li(h),ell=lm(hp,ih),U=ld(lm(h,yp),lm(hp,y)),den=ls(one,lt(lm(U,U),4)),
    Hin=lm(den,ih),C=lt(lm(lm(lm(h,y),U),li(den)),-4);
  const low=lp(sech,2),lp1=lt(lm(t,low),-4),P=ld(one,lt(lm(t,t),43)),
   sc20=lp(sech,10),high=lm(sc20,P),
   hp1=ls(lt(lm(t,high),-20),lt(lm(lm(sc20,t),sech),-86)),
   tl=lt(ld(lp1,lm(ell,low)),1,4),th=lt(ld(hp1,lm(ell,high)),1,20),
   N=lt(lm(ls(lm(q,lm(low,high)),lm(tl,th)),Hin),2);
  return {sech,q,k,ell,C,Hin,low,high,tl,th,N};
}
const basic=(t,h,hp,y,yp,g)=>[g.sech,hp,lm(g.k,h),yp,lm(ls(g.q,g.k),y)];
function momentEqs(w){
  const [t,h,hp,y,yp,mode,mp]=w, g=geo(t,h,hp,y,yp), b=lt(ld(mp,lm(g.ell,mode)),1,16);
  return [...basic(t,h,hp,y,yp,g),mp,lm(ls(lt(g.q,256),g.k),mode),lm(ls(lt(mode,16),lm(g.C,b)),g.N)];
}
const pi=[frac(3141592653589793238462643383279n,10n**30n)[0],frac(3141592653589793238462643383280n,10n**30n)[1]];
const kappa=[frac(515388203202207568727676231996n,10n**30n)[0],frac(515388203202207568727676231997n,10n**30n)[1]];
const D=10n**30n, kl=515388203202207568727676231996n, kh=kl+1n;
check(64n*kl*kl<17n*D*D&&64n*kh*kh>17n*D*D,"exact decimal algebraic bracket");
function atanBracket(n){
 const p=10n**80n;let a=0n,b=0n;
 for(let j=0;j<95;j++){let d=BigInt(2*j+1)*n**BigInt(2*j+1),l=fl(p,d),h=ce(p,d);if(j%2){a-=h;b-=l;}else{a+=l;b+=h;}}
 a-=ce(p,191n*n**191n);return [a,b];
}
const m5=atanBracket(5n),m239=atanBracket(239n), piFloor=3141592653589793238462643383279n,
 piLo=16n*m5[0]-4n*m239[1],piHi=16n*m5[1]-4n*m239[0];
check(piLo>piFloor*10n**50n&&piHi<(piFloor+1n)*10n**50n,"Machin pi bracket");
check(mul(kappa,kappa)[0]<=frac(17,64)[0]&&mul(kappa,kappa)[1]>=frac(17,64)[1],"turn scale");
function rayEqs(w){
 const [su,cu,t,h,hp,y,yp,Y2,T2,mr,mi,er,ei,sr,si,cr,ci]=w;
 const g=geo(t,h,hp,y,yp), speed=lm([kappa],lm(cu,liSqrtSec(t))),v2=lm(speed,speed);
 const dx=[...basic(t,h,hp,y,yp,g),ls(ls(lm(g.ell,Y2),lt(T2,16)),lm(g.C,g.N)),
   ls(ld(lt(lm(g.q,Y2),16),lm(g.ell,T2)),lt(g.N,-16))].map(v=>lm(speed,v));
 const M=[mr,mi],M2=cmul(M,M),M4=cmul(M2,M2),M5=cmul(M4,M),
   E=[er,ei],S=[sr,si],Hin=g.Hin,H2=lm(Hin,Hin),
   vl=[ln(lm(speed,lm(g.low,Hin))),ln(lm(g.tl,Hin))],vh=[ln(lm(speed,lm(g.high,Hin))),lm(g.th,Hin)],
   el=cmul(vl,conj(M)),eh=cmul(vh,M5),
   vc=[ls(ln(lm(speed,lm(Y2,Hin))),lt(lm(speed,lm(H2,lm(g.high,g.low))),2)),
     ls(lm(T2,Hin),lm(H2,ld(lm(g.tl,g.high),lm(g.th,g.low))))],
   ec=cadd(cmul(vc,M4),cadd(itimes(cmul(el,S),-4),itimes(cmul(eh,E),20)));
 const ray=[...el,...eh,...ec].map(v=>lm(speed,v));
 return [cu,ln(su),...dx,lt(lm(v2,mi),-4),lt(lm(v2,mr),4),...ray].map(v=>lm([scale(pi,1,2)],v));
}
function isqrt(n){if(n<=1n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
function sqrtI(a){check(a[0]>0n,"positive sqrt");const l=isqrt(a[0]*Q),h=isqrt(a[1]*Q);return [l,h*h===a[1]*Q?h:h+1n];}
function liSqrtSec(t){const a=ld(one,lm(t,t)),v=[sqrtI(a[0])],den=scale(v[0],2);for(let j=1;j<=ord;j++){let r=a[j]||O;for(let k=1;k<j;k++)r=sub(r,mul(v[k],v[j-k]));v.push(div(r,den));}return v;}
function coeff(w,rhs,order){
 const c=w.map(a=>[a]);for(let j=0;j<order;j++){ord=j;const F=rhs(c);for(let k=0;k<w.length;k++)c[k].push(scale(F[k][j]||O,1,j+1));}return c;
}
function integrate(w,rhs,steps,dt,order,limits){
 const M=limits.map(v=>frac(v));for(let it=0;it<steps;it++){
  const box=w.map((b,i)=>inflate(b,mul(M[i],dt)[1]));
  ord=0;const f=rhs(box.map(v=>[v]));f.forEach((z,i)=>check(abs(z[0])<M[i][0],"Picard "+it+"/"+i+" "+numeric(z[0])));
  const c=coeff(w,rhs,order-1),rem=coeff(box,rhs,order);
  for(let i=0;i<w.length;i++)c[i].push(rem[i][order]);
  w=c.map(v=>horner(v,dt));
 }
 return w;
}
function regularSlope(){
 let term=I,F=I,Fp=O;
 for(let j=1;j<=100;j++){term=mul(term,frac((2*j-2-35)*(2*j+35),8*j*(16+j)));F=add(F,term);Fp=add(Fp,scale(term,2*j));}
 const tail=abs(term);F=inflate(F,tail);Fp=inflate(Fp,410n*tail);
 check(strict(neg(F),6,10000000),"hypergeometric tail normalization"); return sub(frac(-16),scale(div(Fp,F),1,2));
}

const slope=regularSlope(),b0=scale(slope,1,16);
const mw=integrate([O,I,O,I,O,I,slope,O],momentEqs,512,frac(1,256),8,[2,1,1,5,5,100,400,200]);
const y2=neg(div(inflate(mw[7],frac(1,10**10)[1]),b0));
check(strict(mw[7],-169526,100000)&&strict(neg(mw[7]),169525,100000),"true pole moment compact block");
check(strict(y2,-324381,100000)&&strict(neg(y2),324380,100000),"mixed Neumann waist value");
const rw=integrate([O,I,O,I,O,I,O,y2,O,I,O,O,O,O,O,O,O],rayEqs,256,frac(1,256),7,[2,2,2,1,1,2,2,100,100,4,4,10,10,10,10,200,200]);


const c0=[O,O],oneZ=[I,O],sqrtHalf=sqrtI(frac(1,2));
const zadd=(a,b)=>[add(a[0],b[0]),add(a[1],b[1])],
 zneg=z=>[neg(z[0]),neg(z[1])],zcon=z=>[z[0],neg(z[1])],
 zmul=(a,b)=>[sub(mul(a[0],b[0]),mul(a[1],b[1])),add(mul(a[0],b[1]),mul(a[1],b[0]))],
 zi=(z,k)=>[scale(z[1],-k),scale(z[0],k)];
function phase(k,a){const j=((k*a/4)%8+8)%8;return [[I,O],[sqrtHalf,sqrtHalf],[O,I],[neg(sqrtHalf),sqrtHalf],[neg(I),O],[neg(sqrtHalf),neg(sqrtHalf)],[O,neg(I)],[sqrtHalf,neg(sqrtHalf)]][j];}
function comp(f,g){
 const eh=zmul(f.e,phase(-4,g.a)),sh=zmul(f.s,phase(20,g.a));
 return {a:f.a+g.a,e:zadd(g.e,eh),s:zadd(g.s,sh),c:zadd(zadd(g.c,zmul(f.c,phase(16,g.a))),zadd(zi(zmul(eh,g.s),-4),zi(zmul(sh,g.e),20)))};
}
function inv(f){const g={a:-f.a,e:zneg(zmul(f.e,phase(-4,-f.a))),s:zneg(zmul(f.s,phase(20,-f.a))),c:c0};g.c=zneg(comp(f,g).c);return g;}
const plus={a:1,e:rw.slice(11,13),s:rw.slice(13,15),c:rw.slice(15,17)};
const minus={a:-1,e:zneg(zcon(plus.e)),s:zneg(zcon(plus.s)),c:zneg(zcon(plus.c))};
const ret=comp(inv(minus),plus),ret2=comp(ret,ret),ret4=comp(ret2,ret2);
check(strict(ret4.c[0],7153,1000000)&&strict(neg(ret4.c[0]),-7154,1000000),"mixed four-return real part");
check(abs(ret4.c[1])<frac(3,1000000000)[0],"mixed four-return imaginary part");
console.log(JSON.stringify({aspect:"1/2",modes:[-4,20],momentSteps:512,momentOrder:8,tail:"1/10^10",raySteps:256,rayOrder:7,
 trueRegularMixedWaist:["-324381/100000","-324380/100000"],mixedFourReturnReal:["7153/1000000","7154/1000000"],mixedFourReturnMaxAbsImag:"3/10^9"}));
