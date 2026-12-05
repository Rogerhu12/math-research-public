"use strict";
// R392 frozen angle case, with a real root-jet-preserving negative radial clock.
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
function dec(s){let [a,b=""]=s.split(".");const z=BigInt((a||"0")+b);return rat(z,10n**BigInt(b.length))}
const ev=["0.025787485927693726","-0.01396476898176856","-0.009436620122505223","-0.004508596104744795","-0.0004251855697270804","0.002526516656604447","0.0006175430231490779"].map(dec);

// Imported R392 frozen angle bounds on the unchanged waist:
// min rho>.73395651; 2 sup |rho_phi|<5.995852; the physical support
// calculation gives min P>.9346468, max P<1.0653532, P(pi/2)>1.0495769.
// R394 bounds the initial normalized entropy by .0104 for the same waist.
const pmin=rat(9346,10000),pmax=rat(10654,10000),p90=rat(10495,10000);
function absI(a){if(a[1]<=0n)return neg(a);if(a[0]>=0n)return a;return I(0n,mx(-a[0],a[1]));}
function focus(D,L,h,rlo,rhi,rmax,zroot,N=3200){ // arguments in thousandths
const T=100000000n, S=BigInt(D)*T/2000n, ell=BigInt(L)*T/1000n, z0=BigInt(zroot)*T/1000n+BigInt(h)*T/2000n;
const fl=x=>BigInt(x)*T/1000n, rl=fl(rlo),rh=fl(rhi),rm=fl(rmax),zp=z0+rootFloor(ell*ell-rm*rm,2)+1n;
let bound=5n*T;
for(let i=0;i<N;i++){const u=S*BigInt(i)/BigInt(N),v=(S*BigInt(i+1)+BigInt(N-1))/BigInt(N);const z=rootFloor(mx(0n,S*S-v*v),2);const dr=mx(0n,rl-v,u-rh),dz=mx(0n,z-z0),dp=mx(0n,z-zp);bound=mn(bound,rootFloor(dr*dr+dz*dz,2)+rootFloor(u*u+dp*dp,2));}return bound-ell}

function sineAngular(x){let q=x,s=x;
 for(let j=1;j<=17;j++){q=neg(div(mul(q,pow(x,2)),rat(2*j*(2*j+1))));s=add(s,q)}
 let h=hi(div(mul(absI(q),pow(x,2)),rat(36*37)));return add(s,I(-h[1],h[1]));
}
const hc=sub(div(I(rat(314159,100000)[0],rat(314160,100000)[1]),rat(6)),delta);let actualHalf=hc;for(let j=1;j<=ev.length;j++)actualHalf=add(actualHalf,mul(ev[j-1],sineAngular(mul(rat(2*j),hc)))); check(actualHalf[1]<rat(514,1000)[0],"upper endpoint of the true circular plateau");
function run(warp){
const waistFloor=rat(7339,10000),gradCap=rat(6); let energy=rat(104,10000),meanError=zero,rmin=S,rmax=S,opl=zero;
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
  let extraB1=zero,extraElog=zero,rrClock=one;
  if(i>=2500&&i<7800){
    const rad=rat(53,100),uu=div(sub(x,rat(1,4)),rad),bu=mul(uu,sub(one,uu));
    const ylo=hi(bu)[0]>0n?div(one,hi(bu)):rat(120), yhi=lo(bu)[0]>0n?div(one,lo(bu)):null;
    const Ylo=lo(max(rat(4),ylo)), Yhi=yhi?hi(max(rat(4),yhi)):null;
    function Hk(k){
      function endpoint(arg,up){
        if(!arg)return zero;
        let xx=arg;if(xx[0]>rat(100)[1]){if(!up)return zero;xx=rat(100);}
        const zz=div(sub(xx,rat(4)),rat(65536));
        const ee=up?div(one,pow(add(one,zz),65536)):pow(pos(sub(one,zz)),65536);
        return mul(pow(xx,k),ee);
      }
      return I(endpoint(Yhi,false)[0],endpoint(Ylo,true)[1]);
    }
    const em0=Hk(0),em2=Hk(2),em3=Hk(3),em4=Hk(4),fac=rat(6,1000),dw=sub(one,mul(rat(2),uu));
    const G0=mul(fac,em0),G1=div(mul(fac,mul(dw,em2)),rad);
    const G2=div(mul(fac,sub(mul(mul(dw,dw),sub(em4,mul(rat(2),em3))),mul(rat(2),em2))),pow(rad,2));
    const b0=b,db0=add(mul(rat(9,4),mul(x,q)),pow(b0,2)),rr=add(one,div(mul(warp,G1),b0));
    const rder=div(mul(warp,sub(mul(G2,b0),mul(G1,db0))),pow(b0,2)),ph=mul(warp,G0);
    const h=I(add(one,ph)[0],div(one,sub(one,ph))[1]);check(rr[0]>0n,"positive clock");
    rrClock=rr;rmin=mn(rmin,rr[0]);rmax=mx(rmax,rr[1]);
    const kg=mul(warp,G1);extraB1=sub(mul(half,kg),div(rder,mul(four,rr)));
    extraElog=sub(kg,div(rder,mul(rat(2),rr)));b=add(b,kg);check(b[0]>0n,"increasing radius");
    z=div(z,h);ss=mul(ss,mul(h,rr));n=div(n,mul(h,rt(rr)));e0=div(e0,rt(rr));
  }
  if(i+1<N)opl=lo(add(opl,mul(dx,mul(threeHalf,rt(mul(mul(x,q),rrClock))))));
  let U,u,w,wm,aabs,mabs,cabs,amin;
  if(i<ix){
    let ll=lo(sub(l,mul(rat(25),dx))),hh=hi(add(h,mul(rat(25),dx)));
    let b1low=lo(add(sub(sub(div(one,mul(four,x1)),div(mul(rat(3),x2),mul(four,q))),b2),extraB1));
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
    let tl=lo(add(sub(sub(sub(div(one,mul(four,x1)),div(mul(rat(3),x2),mul(four,q))),b2),b),extraB1));
    rate=hi(max(gain1,sub(gain2,mul(rat(2),tl))));
  }else{
    let th=hi(add(sub(sub(sub(div(one,mul(four,x0)),div(mul(rat(3),pow(x0,2)),mul(four,hi(q)))),lo(b2)),lo(b)),extraB1));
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

let eSquared=pow(e0,2),d0=div(mul(H,z),sd),vinv=hi(mul(wm,d0));
  let kineticGain=hi(mul(rat(2),mul(b,sub(eSquared,one))));
  let weightGain=hi(mul(mul(b,eSquared),pow(add(one,vinv),2)));
  let growth;
  if(i<im){
   let elogLo=lo(add(sub(sub(sub(div(one,mul(rat(2),x1)),div(mul(rat(3),x2),mul(rat(2),q))),b),b2),extraElog));
   growth=hi(max(sub(kineticGain,mul(rat(2),elogLo)),weightGain));
  }else{
   let elogHi=hi(add(sub(sub(sub(div(one,mul(rat(2),x0)),div(mul(rat(3),pow(x0,2)),mul(rat(2),hi(q)))),lo(b)),lo(b2)),extraElog));
   growth=hi(max(kineticGain,add(mul(rat(2),elogHi),weightGain)));
  }
  // The clipped final cell can have smaller length, so a negative growth rate is discarded there.
  if(i+1===N)growth=pos(growth);
  let oldEnergy=energy;energy=hi(div(energy,sub(one,mul(dx,growth))));
  let energyEnvelope=hi(max(oldEnergy,energy));if(i<im)energyEnvelope=hi(mul(energyEnvelope,eSquared));
  meanError=hi(div(add(meanError,mul(mul(rat(2),dx),mul(b,energyEnvelope))),sub(one,mul(mul(rat(2),dx),mul(b,eSquared)))));
  if(i+1===im)energy=hi(mul(energy,eSquared));
  if(i+1===N){let lreal=div(v,sd),apos=div(one,z),mabs=hi(div(u,w)),X=hi(mul(apos,mabs));let ly=lo(lreal),slope=hi(div(X,add(ly,rt(add(pow(ly,2),pow(X,2))))));let qm=hi(mul(d0,rt(mul(mul(rat(2),energy),add(one,meanError)))));let quarter=hi(mul(rat(355,226),add(lreal,mul(slope,mul(apos,qm)))));check(quarter[1]<rat(1177,1000)[0],"quarter-turn");
    console.log({quarter:f(quarter[1]),energy:f(energy[1]),u:f(u[1]),axisLip:f(div(G,mul(rat(2),w))[1])});}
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

check(peak[1]<rat(6972,1000)[0]&&quot[1]<rat(2755,1000)[0],"whole negative shape");
check(sl[1]<rat(491,1000)[0]&&tilt[1]<rat(749,1000)[0]&&turn[1]<rat(188,1000)[0],"frame and length");
check(wlow[0]>rat(179,1000)[1]&&outD[0]>rat(100,1000)[1]&&drift[1]<rat(187,1000)[0],"radius and drift");
check(rt(sub(pow(sl,2),pow(outD,2)))[1]<rat(481,1000)[0],"root height");
check(add(pmin,outD)[0]>rat(1033,1000)[1]&&add(pmax,drift)[1]<rat(1254,1000)[0]&&add(p90,outD)[0]>rat(1148,1000)[1],"true root radii");
const detFloor=sub(sub(pmin,mul(pmax,turn)),drift);
const heightJac=sub(mul(detFloor,sub(one,mul(half,pow(tilt,2)))),mul(mul(add(pmax,drift),tilt),turn));
check(detFloor[0]>rat(54,100)[1]&&heightJac[0]>rat(20,100)[1],"belt injection");
check(rmin>rat(918,1000)[1]&&rmax<rat(1039,1000)[0],"clock bounds");
check(opl[0]>rat(520,1000)[1],"reference optical length for the waist metric");console.log({opl:f(opl[0]),rmin:f(rmin),rmax:f(rmax),detFloor:f(detFloor[0]),heightJac:f(heightJac[0])});
}
run(I(rat(-2,10)[0],rat(-1,10)[1]));run(I(rat(-1,10)[0],0n));
const margin=focus(4195,1690,650,1033,1254,1148,481,6400);
check(margin>0n,"enclosing diameter");console.log({focalMargin:Number(margin)/1e8});
