/** Full-contour check of a finite material endpoint and its retained odd label.
 * U supplies the real periodic part of Y(y)=y+U(y) with complex coefficients at nonnegative frequencies.
 * All input binary64 coefficients below are mathematical dyadic values. */
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,I,as,qr,add,sub,neg,mul,div,sq,absTop,zero,one,two,fd,cd,max,ex,upper,scalar}=pairedFieldPrimitives();
const widen=(a,h)=>[a[0]-h,a[1]+h],point=x=>[x,x],hull=(a,b)=>[a[0]<b[0]?a[0]:b[0],max(a[1],b[1])];
function root(x){if(x<0n)throw Error('negative exact root');if(!x)return 0n;let t=1n<<BigInt(Math.ceil(x.toString(2).length/2));for(;;){const u=(t+x/t)>>1n;if(u>=t)return t;t=u;}}
function arctanInv(q){let b=BigInt(q),s=zero,sign=1;for(let n=0;;n++){const term=qr(1n,b*BigInt(2*n+1));if(term[1]<=2n)return widen(s,2n);
 s=sign>0?add(s,term):sub(s,term);sign=-sign;b*=BigInt(q*q);}}
const pi=sub(scalar(arctanInv(5),16),scalar(arctanInv(239),4)),rt3=root(3n*ONE*ONE),
 alpha=div(add(I(-1114),scalar([rt3,rt3+1n],3)),I(1693)),shift=mul(pi,alpha);
function trig(X){
 const x=div(X,I(32));if(absTop(x)>ONE/2n)throw Error('angle too large');
 const q=neg(sq(x));let C=one,S=x,b=one,a=x;
 for(let j=1;j<=17;j++){b=div(mul(b,q),I(2*j*(2*j-1)));a=div(mul(a,q),I(2*j*(2*j+1)));C=add(C,b);S=add(S,a);}
 C=widen(C,2n);S=widen(S,2n);for(let j=0;j<5;j++){const c=sub(sq(C),sq(S)),s=scalar(mul(C,S),2);C=c;S=s;}return [C,S];
}
function harmonics(n,C,S){
 const c=[one,C],s=[zero,S];for(let j=2;j<=n;j++){const k=j>>1,T=sub(sq(c[k]),sq(s[k])),U=scalar(mul(c[k],s[k]),2);
 if(j%2){c.push(sub(mul(T,C),mul(U,S)));s.push(add(mul(U,C),mul(T,S)));}else{c.push(T);s.push(U);}}
 return [c,s];
}
function hyperbolic(n,r){
 const a=ex(r),b=ex(neg(r)),H=[one],L=[zero];let A=one,B=one;
 for(let j=1;j<=n;j++){A=mul(A,a);B=mul(B,b);H.push(div(add(A,B),two));L.push(div(sub(A,B),two));}return [H,L];
}
function lifted(T,ha,beta,strip,hy,i,N){
 const x=mul(pi,qr(BigInt(2*i),BigInt(N))),[c,s]=harmonics(T.length-1,...trig(x));
 let X=add(add(x,T[0][0]),beta),d=strip;
 for(let j=1;j<T.length;j++){const [a,b]=T[j];
 X=add(X,scalar(mul(sub(mul(a,c[j]),mul(b,s[j])),hy[0][j]),2));
 d=sub(d,scalar(mul(add(mul(a,s[j]),mul(b,c[j])),hy[1][j]),2));}
 const [C,S]=harmonics(ha.length,...trig(X)),[H,L]=hyperbolic(ha.length,d);
 let re=X,im=d;for(let j=1;j<=ha.length;j++){re=add(re,mul(ha[j-1],mul(S[j],H[j])));im=add(im,mul(ha[j-1],mul(C[j],L[j])));}return [re,im];
}
/** n is a Fourier cutoff for the entire composed analytic defect. The actual map need not be bandlimited after composition. */
export function certifyOddEndpoint(U,H,beta,{strip='.004',outer='.04',n=2048,N=16384,m=6*n}={}){
 if(U.length<2||U.length%2||!(m>n&&N>m+n&&n>=1))throw Error('invalid de la Vallee Poussin sampler');
 const T=Array.from({length:U.length/2},(_,j)=>[as(U[2*j]),as(U[2*j+1])]),h=H.map(x=>scalar(as(x),3)),b=scalar(as(beta),3),R=I(outer),r=I(strip),g=sub(R,r);
 if(g[0]<=0n)throw Error('no analytic buffer');const [cosh,sinh]=hyperbolic(T.length-1,R);
 let maxU=absTop(T[0][0]),maxImag=R[1];
 for(let j=1;j<T.length;j++){const amp=point(2n*(absTop(T[j][0])+absTop(T[j][1])));maxU+=mul(amp,add(cosh[j],sinh[j]))[1];maxImag+=mul(amp,sinh[j])[1];}
 let M=maxU+absTop(sub(b,shift));for(let j=1;j<=h.length;j++)M+=mul(point(absTop(h[j-1])),ex(point(BigInt(j)*maxImag)))[1];
 const tail=div(mul(point(2n*M),ex(neg(scalar(g,n+1)))),sub(one,ex(neg(g))))[1],values=[],hy=hyperbolic(T.length-1,r);
 for(let i=0;i<N;i++)values.push(lifted(T,h,b,r,hy,i,N));
 let sampled=0n,where=0;for(let i=0;i<N;i++){
 const a=values[i],p=values[(N-i)%N],re=sub(div(sub(add(a[0],p[0]),i?scalar(pi,2):zero),two),shift),im=div(sub(a[1],p[1]),two),
 e=absTop(re)+absTop(im);if(e>sampled){sampled=e;where=i;}}
 const factor=qr(BigInt(m+n),BigInt(m-n)),all=add(mul(factor,point(sampled)),mul(add(one,factor),point(tail)))[1];
 return {angles:N,cutoff:n,averagingOrder:m,strip,outer,compositionAbsoluteBound:upper(M),
  omittedFourierTail:upper(tail),sampledBoundaryL1Upper:upper(sampled),samplePeak:where,fullEvenDefect:upper(all)};
}

export function certifyInputLabelClock(U,H,{strip='.004',N=1024}={}){
 const T=Array.from({length:U.length/2},(_,j)=>[as(U[2*j]),as(U[2*j+1])]),h=H.map(x=>scalar(as(x),3)),r=I(strip);
 if(N<16||T.length>800||h.length>240)throw Error('unintended contour size');
 const Y=[0n,ONE,0n,0n],Q=[0n,ONE,0n,0n];let derivH=0n;
 for(let j=1;j<T.length;j++){let A=2n*(absTop(T[j][0])+absTop(T[j][1])),theta=ex(scalar(r,j));for(let k=1;k<=3;k++){Y[k]+=mul(point(A*BigInt(j)**BigInt(k)),theta)[1];}}
 const inputImag=mul(r,point(Y[1]))[1];
 for(let j=1;j<=h.length;j++){const A=absTop(h[j-1]),theta=ex(point(inputImag*BigInt(j)));derivH+=A*BigInt(j);
  for(let k=1;k<=3;k++)Q[k]+=mul(point(A*BigInt(j)**BigInt(k)),theta)[1];}
 let minReal=1n<<512n;for(let i=0;i<N;i++){const x=mul(pi,qr(BigInt(2*i),BigInt(N))),[c,s]=harmonics(T.length-1,...trig(x));
 let V=one;for(let j=1;j<T.length;j++)V=sub(V,scalar(add(mul(T[j][0],s[j]),mul(T[j][1],c[j])),2*j));
 if(V[0]<minReal)minReal=V[0];}
 const samplingLoss=div(mul(point(Y[3]),sq(div(pi,I(N)))),two)[1];minReal-=samplingLoss;
 if(minReal<=0n||derivH>=ONE)throw Error('real odd label lost orientation');
 const lo=mul(point(minReal),point(ONE-derivH))[0],Y1=point(Y[1]),Y2=point(Y[2]),Y3=point(Y[3]),
 third=add(add(mul(point(Q[3]),mul(Y1,sq(Y1))),scalar(mul(point(Q[2]),mul(Y1,Y2)),3)),mul(point(Q[1]),Y3)),
 stripLoss=div(mul(sq(r),third),two)[1],lower=lo-stripLoss;
 return {strip,N,materialDerivativeLower:-upper(-minReal),realOddLabelDerivativeLower:-upper(-lo),
  complexDerivativeLoss:upper(stripLoss),realPartInputClockDerivativeLower:-upper(-lower),clockImaginaryBoundaryLower:-upper(-mul(point(lower),r)[0])};
}
