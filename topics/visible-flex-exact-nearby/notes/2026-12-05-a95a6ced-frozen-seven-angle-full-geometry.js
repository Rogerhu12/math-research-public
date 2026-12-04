"use strict";
// Frozen angle case, commit 52157430edecbd7a88d5ec9f04f84d7e814b69ff.
// Decimal coefficients below are treated as exact rationals.

// Fixed-point, closed intervals. Every comparison tests the entire interval.
const S=10n**90n;
function fd(a,b){return a>=0n?a/b:-((-a+b-1n)/b)}
const cu=(a,b)=>-fd(-a,b);
const mn=(...xs)=>xs.reduce((a,b)=>a<b?a:b), mx=(...xs)=>xs.reduce((a,b)=>a>b?a:b);
function rat(a,b=1){a=BigInt(a);b=BigInt(b);return [fd(a*S,b),cu(a*S,b)]}
const I=(a,b)=>[a,b],lo=a=>[a[0],a[0]],hi=a=>[a[1],a[1]],one=rat(1),zero=rat(0);
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[1],a[1]-b[0]];
const mul=(a,b)=>{let t=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [fd(mn(...t),S),cu(mx(...t),S)]};
function div(a,b){if(b[0]<=0n)throw Error("division through zero");return mul(a,[fd(S*S,b[1]),cu(S*S,b[0])])}
const neg=a=>[-a[1],-a[0]],pos=a=>[mx(a[0],0n),mx(a[1],0n)],max=(a,b)=>[mx(a[0],b[0]),mx(a[1],b[1])];
// Integer Newton iteration gives floor(n^(1/k)) exactly.
function rootFloor(n,k){if(n<=1n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/k));while(true){let y=(BigInt(k-1)*x+n/(x**BigInt(k-1)))/BigInt(k);if(y>=x)return x;x=y}}
function rt(a,k=2){if(a[0]<0n)throw Error("negative root");let b=S**BigInt(k-1);return [rootFloor(a[0]*b,k),rootFloor(a[1]*b,k)+1n]}
function pow(a,k){if(a[0]<0n)throw Error("power needs positive interval");let z=one;for(;k;k>>=1){if(k&1)z=mul(z,a);a=mul(a,a)}return z}
const f=a=>Number(a)/Number(S);
const check=(v,m)=>{if(!v)throw Error(m)};
const H=rat(32,100),e=rat(2,100),lam=rat(15,100),delta=rat(22,1000);
const C=sub(rat(2,3),rat(993993685275221n,10000000000000000000n)),half=rat(1,2),threeHalf=rat(3,2),four=rat(4);
function kernel(x,upper){if(x[0]>=S)return zero;let x2=pow(x,2),v=div(div(x2,sub(one,x2)),rat(64));return upper?hi(div(one,pow(add(one,v),64))):lo(pow(pos(sub(one,v)),64))}
let num=zero,den=zero,numUp=zero,denLo=zero;
const N0=256;
for(let j=0;j<N0;j++){
  let left=rat(j,N0),right=rat(j+1,N0);
  num=add(num,mul(rt(left,3),kernel(right,false)));den=add(den,kernel(left,true));
  numUp=add(numUp,kernel(pow(left,3),true));denLo=add(denLo,kernel(right,false));
}
// At the single negative vertex the convolution increases the minimum.
// Use the sloping-side derivative and the integral of |u|^(1/3) against the bump.
let gain=mul(mul(div(rat(3*1732,1000),rat(71,80)),rt(rat(1,36),3)),mul(rt(delta,3),div(num,den)));
let A2max=rat(114,100),ren=lo(sub(one,mul(e,A2max)));
let rhoMin=lo(add(one,div(mul(lam,sub(add(rat(-2),gain),mul(e,A2max))),ren)));
// R391's signed-side derivative bound, evaluated with the same kernel.
let Gbase=mul(rat(3,10),mul(div(rat(1733,1000),rat(883,1000)),mul(rat(39,10),mul(rat(126,100),mul(threeHalf,div(numUp,denLo))))));
let Gini=hi(div(Gbase,mul(ren,sub(one,mul(rat(2),e)))));
check(rhoMin[0]>rat(733,1000)[1]&&Gini[1]<rat(647,100)[0],"initial angular bounds");
function dec(s){let [a,b=""]=s.split(".");const z=BigInt((a||"0")+b);return rat(z,10n**BigInt(b.length))}
const ev=["0.025787485927693726","-0.01396476898176856","-0.009436620122505223","-0.004508596104744795","-0.0004251855697270804","0.002526516656604447","0.0006175430231490779"].map(dec);
const ev0=[rat(2,100)];
function absI(a){if(a[1]<=0n)return neg(a);if(a[0]>=0n)return a;return I(0n,mx(-a[0],a[1]))}
function scalarRange(evec){
 let mlo=2n*S,mhi=0n;
 for(let i=0;i<4000;i++){
  let x=I(rat(-2000+i,2000)[0],rat(-1999+i,2000)[1]),p=one,q=x,dp=one;for(let j=0;j<evec.length;j++){dp=add(dp,mul(rat(2*j+2),mul(evec[j],q)));[p,q]=[q,sub(mul(rat(2),mul(x,q)),p)];}mlo=mn(mlo,dp[0]);mhi=mx(mhi,dp[1]);
 }return [lo(I(mlo,mlo)),hi(I(mhi,mhi))]
}
const [dmin,dmax]=scalarRange(ev);
const fp=I(rat(883,1000)[0],rat(71,80)[1]);
const pars=[one];for(let i=0;i<128;i++)pars.push(mul(pars[i],rat(3*i+2,3*i+3)));
function fk(n){n=Math.abs(n);if(n%6!==2)return zero;let k=(n-2)/6;
 let raw=div(div(pars[k],rat(3*k+1)),fp),smo=I(mx(-S,sub(one,mul(half,pow(mul(rat(n),delta),2)))[0]),S);
 return mul(mul(k%2===1?neg(raw):raw,smo),half)
}
function meanVal(evec){let m=zero;for(let j=0;j<evec.length;j++)m=add(m,mul(rat(2*j+2),mul(evec[j],fk(2*j+2))));return m}
const m7=meanVal(ev),m0=meanVal(ev0);
const newMin=lo(add(one,div(mul(lam,sub(add(rat(-2),gain),m7)),sub(one,m7))));
function upperDerivativeRatio(){
 // a is vertex offset / delta, t=(positive one-sided displacement/delta)^(1/3).
 // All gridded offsets below use nanounits; products are below 2^53.
 let pup=[],step=1000000;
 for(let j=0;j<=1000;j++)pup.push(kernel(rat(j,1000),true)[1]);
 let maxSum=0n;
 for(let j=-200;j<200;j++){
   let amin=10000000*j,amax=amin+10000000,sum=0n;
   for(let k=0;k<1443;k++){
      let left=amin-(k+1)**3,right=amax-k**3;
      let distance=Math.max(0,left,-right),bin=Math.min(1000,Math.floor(distance/step));
      sum+=pup[bin];
   }
   maxSum=mx(maxSum,sum);
 }
 // denLo sums normalized half-kernel lower endpoints on N0 cells.
 return hi(div(mul(rat(3*N0,2000),I(maxSum,maxSum)),denLo));
}
const boundOne=upperDerivativeRatio();
const oldRate=mul(rat(3,10),mul(div(rat(1733,1000),rat(883,1000)),mul(rat(39,10),boundOne)));
const newSlope=hi(div(oldRate,mul(sub(one,m7),dmin)));
// Laurent coefficients of exp(i*n*sum e_j sin(2*j*r)), with integer powers of e^(2ir).
function multiply(a,b){
 let out=new Map();
 for(const [k,u] of a)for(const [j,v] of b)out.set(k+j,add(out.get(k+j)||zero,mul(u,v)));
 return out
}
function freqValue(n,evec){
 let J=new Map(),D=new Map([[0,one]]),am=zero,top=15;
 for(let j=1;j<=evec.length;j++){let a=mul(rat(n,2),evec[j-1]);J.set(j,a);J.set(-j,neg(a));
   let z=mul(rat(j),evec[j-1]);D.set(j,z);D.set(-j,z);am=add(am,mul(rat(n),absI(evec[j-1])));}
 let term=new Map([[0,one]]),sum=new Map(term);
 for(let m=1;m<=top;m++){term=multiply(term,J);for(const [k,u] of term){let v=div(u,rat(m));term.set(k,v);sum.set(k,add(sum.get(k)||zero,v));}}
 let final=multiply(sum,D),value=zero;for(let [k,c] of final)value=add(value,mul(c,fk(n+2*k)));
 let factorial=1n;for(let j=1n;j<=16n;j++)factorial*=j;
 const eq=hi(mul(rat(3),div(pow(am,16),rat(factorial)))); // |f|<=2 and sup psi' <1.5.
 return add(value,I(-eq[1],eq[1]));
}
let errSum=zero;const cutoff=20;
for(let n=2;n<=cutoff;n+=2){
 const y7=div(freqValue(n,ev),sub(one,m7)),y0=div(freqValue(n,ev0),sub(one,m0));
 const dist=hi(div(mul(rat(2),mul(lam,absI(sub(y7,y0)))),rat(n*n-1)));errSum=hi(add(errSum,dist));
}
// sum over even n>N of 1/[n(n^2-1)] <= 1/[(1-1/(N+2)^2)*4*N^2].
let remain=div(rat(8*417,1000),mul(rat(314,100),mul(rat(4*cutoff*cutoff),sub(one,rat(1,(cutoff+2)**2)))));
const pertP=hi(add(errSum,remain));
console.log({dmin:f(dmin[0]), dmax:f(dmax[1]),mean:[f(m7[0]),f(m7[1])],minrho:f(newMin[0]),oneSidedKernel:f(boundOne[1]),slope:f(newSlope[1]),firstRows:f(errSum[1]),tail:f(remain[1]),supportDifference:f(pertP[1])});

check(newMin[0]>rat(733,1000)[1]&&newSlope[1]<rat(647,100)[0]&&dmin[0]>0n&&dmax[1]<rat(3,2)[0],"frozen angular input");
const waistFloor=rat(733,1000),gradCap=rat(647,100);
let co=[one];
for(let k=0;k<16;k++){co.push(div(add(mul(mul(rat(-9,4),C),co[k]),mul(rat(9,4),co[k-1]||zero)),rat((3*k+3)*(3*k+2))))}
let dc=co.slice(1).map((v,k)=>mul(rat(k+1),v));
const rem=rat(4,20922789888000n);
function hor(x,cs){let z=zero;for(let j=cs.length-1;j>=0;j--)z=add(mul(z,x),cs[j]);return z}
const dx=rat(1,10000),N=8736,ix=8230,im=4200;
check(pow(rat(N-1,10000),3)[1]<C[0]&&pow(rat(N,10000),3)[0]>C[1],"simple root location");
// R391's near-waist rectangle, followed by the unscaled dissipative variables.
let l=waistFloor,h=rat(23,20),G=gradCap,wbar,wlow,un,raw,vlo=one;
let sl=zero,tilt=zero,turn=zero,outV=zero,outD=zero,drift=zero,peak=zero,quot=zero;
for(let i=0;i<N;i++){
  let x0=rat(i,10000),x1=rat(i+1,10000),x=I(x0[0],x1[1]),x2=pow(x,2),x3=pow(x,3),q=pos(sub(C,x3));
  let z=add(hor(x3,co),I(-rem[1],rem[1])),v=pos(add(mul(mul(rat(-2),x2),hor(x3,dc)),I(-rem[1],rem[1])));
  let D=add(pow(H,2),pow(v,2)),sd=rt(D),sq=rt(mul(x,q)),ss=div(mul(threeHalf,sd),pow(z,2));
  let b=div(mul(threeHalf,v),z), b2=div(mul(mul(mul(mul(threeHalf,v),x),q),z),D);
  let n=div(mul(mul(H,sq),pow(z,2)),D),e0=div(mul(sq,z),sd);
  let U,u,w,wm,aabs,mabs,cabs,amin;
  if(i<ix){
    let ll=lo(sub(l,mul(rat(25),dx))),hh=hi(add(h,mul(rat(25),dx)));
    let b1low=lo(sub(sub(div(one,mul(four,x1)),div(mul(rat(3),x2),mul(four,q))),b2));
    let dl=hi(add(mul(pos(sub(neg(b1low),mul(lo(b2),pow(ll,2)))),sub(hh,ll)),mul(rat(386,1000),hi(b2))));
    let dh=hi(add(mul(pos(sub(neg(b1low),lo(b2))),sub(hh,ll)),mul(hi(b2),sub(pow(hh,3),hh))));
    check(mx(dl[1],dh[1])<25n*S&&ll[0]>0n,"rectangle");
    l=lo(sub(l,mul(dx,dl)));h=hi(add(h,mul(dx,dh)));
    U=hi(mul(hh,e0));u=hi(mul(half,mul(e0,sub(hh,ll))));
    w=lo(div(mul(ll,sd),mul(H,z)));wm=hi(div(mul(hh,sd),mul(H,z)));
    aabs=hi(mul(mul(n,e0),hh));amin=lo(mul(mul(n,e0),ll));
    mabs=hi(mul(n,div(sub(hh,ll),add(hh,ll))));cabs=hi(div(one,w));
    if(i+1===ix){raw=hi(mul(h,e0));wlow=lo(div(mul(l,sd),mul(H,z)));wbar=hi(div(mul(h,sd),mul(H,z)));un=hi(mul(half,mul(e0,sub(h,l))))}
  }else{
    check(div(one,mul(four,x0))[1]<div(mul(rat(3),pow(x0,2)),mul(four,hi(q)))[0],"damping");
    U=hi(add(raw,mul(rat(5),dx)));let rate=hi(mul(mul(b,U),add(one,pow(U,2))));
    check(rate[1]<5n*S,"raw barrier");raw=hi(add(raw,mul(dx,rate)));
  }
  let U2=pow(U,2),gain1=mul(b,add(rat(2),mul(four,U2))),gain2=mul(rat(2),mul(b,U2)),rate;
  if(i<im){
    let tl=lo(sub(sub(sub(div(one,mul(four,x1)),div(mul(rat(3),x2),mul(four,q))),b2),b));
    rate=hi(max(gain1,sub(gain2,mul(rat(2),tl))));
  }else{
    let th=hi(sub(sub(sub(div(one,mul(four,x0)),div(mul(rat(3),pow(x0,2)),mul(four,hi(q)))),lo(b2)),lo(b)));
    rate=hi(max(add(mul(rat(2),th),gain1),gain2));
  }
  check(mul(dx,rate)[1]<S/100n,"gradient growth");
  G=hi(div(G,sub(one,mul(dx,rate))));
  if(i+1===im)G=hi(mul(G,n));
  if(i>=ix){
    // Transport estimates for |v| from both sides, and separately for |u|.
    let loss=hi(mul(half,mul(ss,mul(z,G)))),ku=hi(mul(b,pos(sub(U2,one)))),kw=hi(mul(b,add(one,U2)));
    w=lo(sub(mul(wlow,sub(one,mul(dx,ku))),mul(dx,loss)));
    wm=hi(div(add(wbar,mul(dx,loss)),sub(one,mul(dx,kw))));
    u=hi(div(add(un,mul(dx,mul(n,loss))),sub(one,mul(dx,ku))));
    check(w[0]>0n,"physical curvature radius");
    wlow=w;wbar=wm;un=u;
    cabs=hi(div(one,w));mabs=hi(div(u,w));aabs=hi(max(div(pow(u,2),w),mul(pow(n,2),wm)));amin=neg(aabs);
  }
  let dist=mul(dx,ss),aa=hi(add(tilt,mul(dist,aabs))),mm=hi(add(turn,mul(dist,mabs)));
  // Horizontal shape uses the correlated physical ratios M/C and A/C.
  let eta=hi(div(mm,sub(one,mul(half,pow(aa,2))))),part=lo(sub(one,mul(eta,u)));
  let kd=lo(sub(pow(part,2),pow(mul(mul(eta,n),wm),2)));check(kd[0]>0n&&part[0]>0n,"horizontal curvature");
  quot=max(quot,hi(div(mul(mul(pow(n,2),wm),add(one,pow(eta,2))),kd)));
  // Spectral radius of the entrywise upper matrix; its entries are nonnegative.
  let adif=sub(aabs,cabs),dsq=I(0n,mx(adif[1]*adif[1],adif[0]*adif[0])/S+1n);
  peak=max(peak,hi(mul(half,add(add(aabs,cabs),rt(add(dsq,mul(four,pow(mabs,2))))))));
  let proj=amin[0]<0n?amin:lo(mul(amin,sub(one,mul(half,pow(add(aa,mm),2)))));
  // On the last cell the physical interval can be shorter. Positive additions
  // there are omitted in a lower bound and negative additions kept in full.
  let dmin=(i+1===N)?I(0n,dist[1]):dist;
  let end=lo(add(outV,mul(dmin,proj)));outD=lo(add(outD,mul(dmin,lo(I(mn(outV[0],end[0]),mn(outV[0],end[0]))))));outV=end;
  sl=hi(add(sl,dist));drift=hi(add(drift,mul(dist,aa)));tilt=aa;turn=mm;vlo=lo(I(mn(vlo[0],w[0]),mn(vlo[0],w[0])));
}
const evidence={wlow:wlow[0],terminalGap:G[1],length:sl[1],tilt:tilt[1],turn:turn[1],outward:outD[0],drift:drift[1],peak:peak[1],quotient:quot[1]};
console.log(Object.fromEntries(Object.entries(evidence).map(([k,v])=>[k,f(v)])));

// Integrate the original positive meridian, then use its monotone-radius tail.
function polarLength(){
const cc=[one];for(let j=0;j<64;j++)cc.push(div(add(mul(mul(rat(-9,4),C),cc[j]),mul(rat(9,4),cc[j-1]||zero)),rat((3*j+3)*(3*j+2))));
const dc=cc.slice(1).map((v,j)=>mul(rat(j+1),v));
let f64=1n;for(let j=1n;j<=64n;j++)f64*=j;check(16n*8n**64n*10n**23n<f64,"degree-64 tail");
const err=rat(1,10n**23n);
const hpol=(u,c)=>{let b=zero;for(let j=c.length-1;j>=0;j--)b=add(mul(b,u),c[j]);return b};
function mer(x){let y=pow(x,3),ve=mul(mul(rat(-2),pow(x,2)),hpol(y,dc));return [add(hpol(y,cc),I(-err[1],err[1])),add(ve,I(-err[1],err[1]))]}
let length=zero;
for(let j=3494;j<8000;j++){
let x=I(rat(j,4000)[0],rat(j+1,4000)[1]),[z,v]=mer(x);
let m=I(0n,mx(v[1],-v[0])),ds=div(mul(threeHalf,rt(add(pow(H,2),pow(m,2)))),pow(z,2));length=hi(add(length,mul(rat(1,4000),ds)));
}
const [z,v]=mer(rat(2));check(v[1]<0n,"monotone tail");
let tail=div(rt(add(one,pow(div(H,neg(v)),2))),z);return hi(add(length,tail))[1];
}

// Exclude the trial enclosing sphere by the root--pole arclength sum.
function focus(D,L,h,rlo,rhi,rmax,zroot,N=3200){ // arguments in thousandths
const T=100000000n, S=BigInt(D)*T/2000n, ell=BigInt(L)*T/1000n, z0=BigInt(zroot)*T/1000n+BigInt(h)*T/2000n;
const fl=x=>BigInt(x)*T/1000n, rl=fl(rlo),rh=fl(rhi),rm=fl(rmax),zp=z0+rootFloor(ell*ell-rm*rm,2)+1n;
let bound=5n*T;
for(let i=0;i<N;i++){const u=S*BigInt(i)/BigInt(N),v=(S*BigInt(i+1)+BigInt(N-1))/BigInt(N);const z=rootFloor(mx(0n,S*S-v*v),2);const dr=mx(0n,rl-v,u-rh),dz=mx(0n,z-z0),dp=mx(0n,z-zp);bound=mn(bound,rootFloor(dr*dr+dz*dz,2)+rootFloor(u*u+dp*dp,2));}return bound-ell}

check(wlow[0]>rat(18159,100000)[1]&&peak[1]<rat(68655,10000)[0]&&quot[1]<rat(25751,10000)[0],"complete negative shape");
check(sl[1]<rat(48942,100000)[0]&&tilt[1]<rat(738,1000)[0]&&turn[1]<rat(184,1000)[0],"frame and length");
check(outD[0]>rat(10225,100000)[1]&&drift[1]<rat(1834,10000)[0],"horizontal drift");
check(rt(sub(pow(rat(48942,100000),2),pow(rat(10225,100000),2)))[1]<rat(479,1000)[0],"root height");
const weight=div(lam,ren);
const oldtail=rat(871,63000);
const supP=hi(mul(weight,add(add(div(A2max,rat(3)),oldtail),mul(e,A2max))));
const pmin=lo(sub(sub(one,supP),pertP)),pmax=hi(add(add(one,supP),pertP));
const rows=lo(mul(sub(one,mul(rat(2),e)),rat(1129,1000)));
const p90=lo(sub(add(one,mul(lam,sub(sub(div(rows,rat(3)),oldtail),div(mul(rat(2),mul(e,A2max)),rat(6))))),pertP));
check(add(pmin,outD)[0]>rat(1036,1000)[1]&&add(pmax,drift)[1]<rat(1250,1000)[0]&&add(p90,outD)[0]>rat(1151,1000)[1],"root radii");
const detFloor=sub(sub(pmin,mul(pmax,turn)),drift);
const heightJac=sub(mul(detFloor,sub(one,mul(half,pow(tilt,2)))),mul(mul(add(pmax,drift),tilt),turn));
check(detFloor[0]>rat(55,100)[1]&&heightJac[0]>rat(23,100)[1],"belt injection");
const capLength=polarLength();
const focalMargin=focus(4055,1640,650,1036,1250,1151,479);
check(capLength<rat(1640,1000)[0]&&focalMargin>0n,"positive length and enclosing sphere");
const tailDiff=div(add(mul(rat(2),oldtail),div(mul(rat(2),mul(e,A2max)),rat(3))),ren);
const trans=mul(rat(272,100),mul(rat(416,1000),rat(877,1000)));
const harm=mul(rat(2,3),mul(rows,mul(rat(757,1000),rat(841,1000))));
const held=lo(mul(lam,sub(add(trans,harm),tailDiff)));
const newHeld=lo(sub(held,mul(rat(4),pertP)));check(newHeld[0]>rat(2056,10000)[1],"whole-image held");
console.log({capLength:f(capLength),focalMargin:Number(focalMargin)/1e8,horizontalSupportLower:f(newHeld[0])});

function sinLower(x){
  return sub(add(sub(x,div(pow(x,3),rat(6))),div(pow(x,5),rat(120))),div(pow(x,7),rat(5040)));
}
function cosLower(x){
  return sub(add(sub(one,div(pow(x,2),rat(2))),div(pow(x,4),rat(24))),div(pow(x,6),rat(720)));
}
check(sinLower(rat(43,100))[0]>rat(416,1000)[1]&&cosLower(rat(1,2))[0]>rat(877,1000)[1],"translation trigonometry");
check(sinLower(rat(86,100))[0]>rat(757,1000)[1]&&sinLower(one)[0]>rat(841,1000)[1],"second harmonic trigonometry");

function sineAngular(x){let q=x,s=x;
 for(let j=1;j<=17;j++){q=neg(div(mul(q,pow(x,2)),rat(2*j*(2*j+1))));s=add(s,q)}
 let h=hi(div(mul(absI(q),pow(x,2)),rat(36*37)));return add(s,I(-h[1],h[1]));
}
const halfCut=lo(sub(rat(314159,600000),delta)); // pi>3.14159, monotone psi.
let wc=halfCut;for(let j=1;j<=ev.length;j++)wc=add(wc,mul(ev[j-1],sineAngular(mul(rat(2*j),halfCut))));
const circleWidth=lo(mul(rat(2),wc)),gripLevel=rat(1,5);
const gripWidth=hi(add(rat(86,100),mul(rat(164,100),rt(pow(gripLevel,3)))));
const minClock=rt(sub(pow(H,2),mul(sub(pow(rat(115,100),2),one),pow(mul(half,pow(gripLevel,2)),2))));
check(circleWidth[0]>rat(1025,1000)[1]&&gripWidth[1]<circleWidth[0],"common circular arc");
check(minClock[0]>mul(rat(997,1000),H)[1]&&mul(threeHalf,minClock)[0]>rat(4785,10000)[1],"circular height");
check(add(rat(65,100),mul(rat(2),mul(rat(4785,10000),gripLevel)))[0]>rat(841,1000)[1],"grip height");
const axisLip=hi(div(G,mul(rat(2),wlow)));check(un[1]<rat(497,1000)[0]&&axisLip[1]<rat(5744,100)[0],"symmetry-axis estimates");
console.log({uAtRoot:f(un[1]),uThetaAtRoot:f(axisLip[1]),width:f(circleWidth[0])});
