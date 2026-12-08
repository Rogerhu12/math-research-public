import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {actualPolarTracePrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-cap-trial-flux-interface.mjs';
import {readBalancedMeridianInput} from './2026-12-07-e68bc6c3-R580-balanced-meridian-input.mjs';

const p=pairedFieldPrimitives(),cap=actualPolarTracePrimitives();
const {I,ONE,one,zero,two,mul,div,sub,add,neg,sq,absTop,cd,upper}=p;
const {sc,S,N,power,trace}=cap,ab=v=>[0n,absTop(v)];
function isqrt(x){if(x===0n)return x;let k=1n<<BigInt(Math.ceil(x.toString(2).length/2));
 for(;;){let h=(k+x/k)>>1n;if(h>=k)return k;k=h;}}
const rt=x=>[isqrt(x[0]*ONE),isqrt(x[1]*ONE)+1n],sum=(...x)=>x.reduce(add,zero);
const w=['3312066147000273019922233541979523467','3312066147000278903333586311955077264'].map(BigInt);
const E=p.ep(I('10.4')[0]),Ep=p.ep(I('10.4')[1]);
const ex=[E[0],Ep[1]],Y=add(I('.4175'),add(div(mul(I('1.3325'),ex),two),div(I('-.1675'),mul(two,ex))));
const rn=rt(sub(div(I('.835'),Y),div(I('.3975'),sq(Y)))),u=neg(rt(sub(one,sq(rn))));
const packet=readBalancedMeridianInput(process.argv[2]),end=packet.jets.end;
function norms(coeff){
 const f=trace(coeff),base=power(101n,140n,N+1),ns=BigInt(3*(N+1));
 const radius=k=>sc(cd(f.tailM*base*ns**BigInt(k)*100n,26n*S));
 let s=[radius(0),radius(1),radius(2)];
 for(let j=1;j<=N;j++){
  let v=mul(sc(power(101n,100n,j)),sc((f.v[j]<0n?-f.v[j]:f.v[j])+f.round));
  for(let k=0;k<3;k++){s[k]=add(s[k],v);v=mul(v,I(3*j));}
 }
 return {mean:[sc(f.v[0]-f.round)[0],sc(f.v[0]+f.round)[1]],s};
}
const v=norms(end.slice(0,97)),p0=norms(end.slice(97,194)),iw=div(one,sq(w));
const vm=v.mean,pm=p0.mean,wm=sub(mul(two,vm),mul(iw,sq(pm))),cm=sub(mul(iw,mul(u,pm)),one);
const Werr=sum(mul(two,v.s[0]),mul(iw,sum(mul(p0.s[0],add(mul(two,ab(pm)),p0.s[0])),sq(v.s[1]))));
const Cerr=mul(iw,add(v.s[2],mul(ab(u),p0.s[0]))),Wlo=sub(wm,Werr);
if(Wlo[0]<=I('4')[0])throw Error('positive northern W');
const jm=div(one,mul(wm,rt(wm))),jMax=div(one,mul(Wlo,rt(Wlo)));
const A=mul(cm,jm),da=mul(jMax,sum(Cerr,div(mul(I('1.5'),mul(ab(cm),Werr)),Wlo)));
const mix=mul(jMax,mul(iw,add(p0.s[1],mul(ab(u),v.s[1]))));
const centre=mul(two,sub(mul(A,pm),mul(I('-.000004099098897'),vm)));
const error=mul(two,sum(mul(da,ab(pm)),mul(add(ab(A),da),p0.s[0]),mul(mix,v.s[1]),
 mul(I('.000000001235'),ab(vm)),mul(I('.143446096'),add(v.s[0],v.s[1])),
 mul(add(ab(A),da),I('.000000000000000000697820'))));
console.log('R596_NORTH_TRUE_SCALE',JSON.stringify({state:packet.stateSha256,meanPerLogScaleQ128:centre.map(String),
 radiusHMinusHalfPerLogScale:upper(error[1]),radiusPerUnitEta:upper(mul(I('1.235'),error)[1]),
 wienerValue:upper(v.s[0][1]),wienerGradient:upper(v.s[1][1]),mixed:upper(mix[1]),slopeOsc:upper(p0.s[0][1])}));