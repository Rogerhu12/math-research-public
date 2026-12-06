/** Full-contour check of a finite material endpoint and its retained odd label.
 * U supplies the real periodic part of Y(y)=y+U(y) with complex coefficients at nonnegative frequencies.
 * All input binary64 coefficients below are mathematical dyadic values. */
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,I,as,qr,add,sub,neg,mul,div,sq,absTop,zero,one,two,fd,cd,max,ex,upper,scalar}=pairedFieldPrimitives();
export function lowerPhysicalQ128(x){
 const a=Number(x)/Number(ONE);
 return a-Math.abs(a)*2**-46-1e-32;
}
const coefficientBox=x=>Array.isArray(x)?[BigInt(x[0]),BigInt(x[1])]:as(x);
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
 const T=Array.from({length:U.length/2},(_,j)=>[coefficientBox(U[2*j]),coefficientBox(U[2*j+1])]),h=H.map(x=>scalar(as(x),3)),b=scalar(as(beta),3),R=I(outer),r=I(strip),g=sub(R,r);
 if(g[0]<=0n)throw Error('no analytic buffer');const [cosh,sinh]=hyperbolic(T.length-1,R);
 let maxU=absTop(T[0][0]),maxImag=R[1];
 for(let j=1;j<T.length;j++){const amp=point(2n*(absTop(T[j][0])+absTop(T[j][1])));maxU+=mul(amp,add(cosh[j],sinh[j]))[1];maxImag+=mul(amp,sinh[j])[1];}
 let M=maxU+absTop(sub(b,shift));for(let j=1;j<=h.length;j++)M+=mul(point(absTop(h[j-1])),ex(point(BigInt(j)*maxImag)))[1];
 const tail=div(mul(point(2n*M),ex(neg(scalar(g,n+1)))),sub(one,ex(neg(g))))[1],values=[],hy=hyperbolic(T.length-1,r);
 for(let i=0;i<N;i++)values.push(lifted(T,h,b,r,hy,i,N));
 let sampled=0n,sampledLower=0n,where=0;for(let i=0;i<N;i++){
 const a=values[i],p=values[(N-i)%N],re=sub(div(sub(add(a[0],p[0]),i?scalar(pi,2):zero),two),shift),im=div(sub(a[1],p[1]),two),
 e=absTop(re)+absTop(im);sampledLower=max(sampledLower,re[0],-re[1],im[0],-im[1]);if(e>sampled){sampled=e;where=i;}}
 const factor=qr(BigInt(m+n),BigInt(m-n)),all=add(mul(factor,point(sampled)),mul(add(one,factor),point(tail)))[1];
 return {angles:N,cutoff:n,averagingOrder:m,strip,outer,compositionAbsoluteBound:upper(M),
  omittedFourierTail:upper(tail),sampledBoundaryL1Upper:upper(sampled),sampledBoundaryInfinityLower:lowerPhysicalQ128(sampledLower),samplePeak:where,fullEvenDefect:upper(all)};
}

export function certifyInputLabelClock(U,H,{strip='.004',N=1024}={}){
 const T=Array.from({length:U.length/2},(_,j)=>[coefficientBox(U[2*j]),coefficientBox(U[2*j+1])]),h=H.map(x=>scalar(as(x),3)),r=I(strip);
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
 return {strip,N,frozenOddLabelDerivativeNorm:upper(derivH),materialDerivativeLower:lowerPhysicalQ128(minReal),realOddLabelDerivativeLower:lowerPhysicalQ128(lo),
  complexDerivativeLoss:upper(stripLoss),realPartInputClockDerivativeLower:lowerPhysicalQ128(lower),clockImaginaryBoundaryLower:lowerPhysicalQ128(mul(point(lower),r)[0])};
}

export function contourPrimitives(){return {pi,trig,harmonics,hyperbolic};}

/** Correct the supplied label against this finite endpoint, using one small physical translation.
 * The input metric and the transported polynomial are fixed. The directed contour test is separate. */
function leastSquaresEndpointColumns(cols,rhs,n,total){
 const diag=[],v=new Float64Array(total);for(let j=0;j<=n;j++){const a=cols[j];let m=0;
   for(let i=j;i<total;i++)m=Math.hypot(m,a[i]);const sig=a[j]<0?m:-m;if(Math.abs(sig)<1e-12)throw Error('ill-conditioned endpoint label columns');
   diag[j]=sig;let sum=0;for(let i=j;i<total;i++){v[i]=a[i]-(i===j?sig:0);sum+=v[i]*v[i];}
   for(let k=j+1;k<=n+1;k++){const col=k>n?rhs:cols[k];let dot=0;for(let i=j;i<total;i++)dot+=v[i]*col[i];dot*=2/sum;for(let i=j;i<total;i++)col[i]-=dot*v[i];}}
  const x=new Float64Array(n+1);for(let j=n;j>=0;j--){let z=rhs[j];for(let k=j+1;k<=n;k++)z-=cols[k][j]*x[k];x[j]=z/diag[j];}
 return x;
}
export function correctFiniteOddLabel(U,label,{angles=1024,iterations=2}={}){
 const n=label.coefficients.length,center=x=>Array.isArray(x)?Number((x[0]+x[1])>>1n)/2**128:x,
 c=U.map(center),gamma=label.coefficients.map(x=>3*x),target=Math.PI*label.target,total=angles/2+1,
 nodes=Array.from({length:total},(_,i)=>{const y=2*Math.PI*i/angles;let e=c[0],o=y;
  for(let j=1;j<c.length/2;j++){e+=2*c[2*j]*Math.cos(j*y);o-=2*c[2*j+1]*Math.sin(j*y);}return[e,o];});
 let b=3*label.beta;const history=[];
 for(let iter=0;iter<iterations;iter++){
  const cols=Array.from({length:n+1},()=>new Float64Array(total)),rhs=new Float64Array(total);let largest=0;
  for(let i=0;i<total;i++){const [e,o]=nodes[i],z=e+b,w=i===0||i===total-1?Math.SQRT1_2:1;let f=z-target,d=1;
   for(let j=1;j<=n;j++){const C=Math.cos(j*o),a=Math.sin(j*z)*C;f+=gamma[j-1]*a;d+=gamma[j-1]*j*Math.cos(j*z)*C;cols[j-1][i]=w*a;}
   cols[n][i]=w*d;rhs[i]=-w*f;largest=Math.max(largest,Math.abs(f));}
  const x=leastSquaresEndpointColumns(cols,rhs,n,total);
  for(let k=0;k<n;k++)gamma[k]+=x[k];b+=x[n];history.push({beforeSampled:largest,translationStep:x[n]/3,maxHarmonicStep:Math.max(...x.slice(0,n).map(Math.abs))/3});
 }return {coefficients:gamma.map(x=>x/3),beta:b/3,target:label.target,history};
}

/** Pure design of the genuine physical additive scalar constant (no terminal angular translation). */
export function correctPhysicalScalarConstant(U,Z,label,{angles=1024,iterations=3,initial=0}={}){
 const n=label.coefficients.length,center=x=>Array.isArray(x)?Number((x[0]+x[1])>>1n)/2**128:x,c=U.map(center),d=Z.map(center),
  gamma=label.coefficients.map(x=>3*x),target=Math.PI*label.target,total=angles/2+1,history=[];let scalarConstant=initial;
 const nodes=Array.from({length:total},(_,i)=>{const y=2*Math.PI*i/angles;let e=c[0],o=y,pe=d[0],po=0;
  for(let j=1;j<c.length/2;j++){const co=2*Math.cos(j*y),si=2*Math.sin(j*y);e+=c[2*j]*co;o-=c[2*j+1]*si;if(2*j<d.length){pe+=d[2*j]*co;po-=d[2*j+1]*si;}}return[e,o,pe,po];});
 for(let it=0;it<iterations;it++){const cols=Array.from({length:n+1},()=>new Float64Array(total)),rhs=new Float64Array(total);let peak=0;
  for(let i=0;i<total;i++){const[e,o,pe,po]=nodes[i],z=e+scalarConstant*pe,t=o+scalarConstant*po,w=i===0||i+1===total?Math.SQRT1_2:1;let f=z-target,g=pe;
   for(let j=1;j<=n;j++){const sc=Math.sin(j*z),co=Math.cos(j*t),b=sc*co;f+=gamma[j-1]*b;
    g+=gamma[j-1]*j*(Math.cos(j*z)*co*pe-sc*Math.sin(j*t)*po);cols[j-1][i]=w*b;}
   cols[n][i]=w*g;rhs[i]=-w*f;peak=Math.max(peak,Math.abs(f));}
  const corr=leastSquaresEndpointColumns(cols,rhs,n,total);for(let j=0;j<n;j++)gamma[j]+=corr[j];scalarConstant+=corr[n];
  history.push({sampledBefore:peak,scalarStep:corr[n],labelStep:Math.max(...corr.slice(0,n).map(Math.abs))/3});}
 return {scalarConstant,coefficients:gamma.map(z=>z/3),target:label.target,history};
}
