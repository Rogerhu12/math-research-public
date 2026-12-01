// Genuine low observation of both direct physical free waves, including the raw P0 rank.
// Node.js v24.  Pass the R326 coefficient-reader path as argv[2].
const fs = require('node:fs');
const crypto = require('node:crypto');
const raw = fs.readFileSync(process.argv[2]);
if (crypto.createHash('sha256').update(raw).digest('hex') !== '82de958252a9ed9f6257543d15b2e5315b331ce4c6fd8022f0f596943e54c1d7') throw Error('R326 full literal coefficient contract');
const coeff = raw.toString('utf8');
const start = coeff.indexOf('function post(gh)');
if (start < 0) throw Error('R274 formula prefix');
const newTarget = String.raw`
function min(...x){return x.reduce((a,b)=>a<b?a:b)}
function lowFixed(s){let t=String(s).split("."), f=t[1]||"";return BigInt((t[0]||"0")+f)*S/10n**BigInt(f.length)}
function eneg(x){if(x<0n)throw Error("nonnegative exponent");let lo=S,t=S;for(let n=1;n<=64;n++){t=(t*x)/(S*BigInt(n));lo+=t}return ceilDiv(S*S,lo)}
function oneMinus(a){if(a>=S)throw Error("positive denominator");return ceilDiv(S*S,S-a)}
const ss=dec("1.013"),E=dec(".0000002211"),gg=dec("1.275676");
const f0=F[0],f1=F[1],alpha=dec(".839"),gauge=f0+mul(f1,invN);
const irmin=q(10000,9749),oneOverM3=prod(irmin,root(irmin)),oneOverM5=mul(oneOverM3,irmin);
const trueZ=dec(".000053"),invT=oneMinus(prod(one+q(192,97),f0,invN));
function wholeR(g1,g2){return mul(invT,mul(g2,oneOverM3+prod(dec(".162"),oneOverM5,invN))+mul(g1,prod(ss,alpha,invN,invN)+prod(trueZ,one+mul(alpha,q(1,4)),invN)))}
const reg2=wholeR(q(1,32),q(1,32*388));
const near2=wholeR(dec(".074255760"),prod(dec(".074255760"),q(1,396)));
const large4=[[150,dec(".180")],[190,dec(".157491")],[401,dec(".952715")],[692,dec(".772649")]];
const vr2=dec(".000625460"),vr3=dec(".0000005540"),cr2=dec(".000091228"),cr3=dec(".000000241731");
const invgeom=oneMinus(eneg(lowFixed(".8"))),invgeomK=oneMinus(eneg(lowFixed(".76")));
const cap0=prod(K[0],root(pinv));
function eleft(J,rsize){let n=J+1;const e0=q((100*n-105*rsize)*4,1000);
 const lower=e0-1n;return prod(ss,E,q(4*rsize))+prod(two,root(prod(q(rsize),invgeom)),eneg(lower))}
function lowActual(J,all){
  const gmax=dec(".952715");
  const ng=max(...large4.map(([k,g])=>mul(q(4*k),g)));
  const ell=large4.reduce((sum,[k,gk])=>sum+prod(gk,gk,eneg(q(8*(95*k-100*J),1000)-1n)),0n);
  const perturb=(g1,numer,r2in)=>prod(invN,ss,E,numer)+prod(invN,trueZ,one+mul(alpha,q(1,4)),g1)+prod(invN,invN,ss,alpha,g1)+prod(invN,gauge,r2in);
  const four=mul(invN,root(mul(ell,invgeom)))+perturb(gmax,ng,vr2);
  // On C6 or any stronger complement every k<=169 has g<=1/32.
  // For 170..2240 compare the auxiliary angular contour and full real path;
  // on k>=2241 use the actual ASQ28 contour; combine disjoint input ranges.
  const model=prod(gg,root(prod(invgeom,invgeomK)),eneg(q(4*(95*170-100*J),1000)-1n));
  const oldfar=prod(gg,dec(".0000064"));
  // Adding the two disjoint input blocks before the shared true-inverse and gauge majorants is safe.
  const creg=mul(invN,model+oldfar)+perturb(gg,mul(q(4*2240),gg),cr2);
  const cJ=min(cr2,root(pow(reg2,2)+pow(creg,2)));
  return all?min(vr2,root(pow(cJ,2)+pow(near2,2)+pow(four,2))):cJ
}
function cost(J,rsize,all) {
 const r2=all?vr2:cr2, r3=all?vr3:cr3, small=lowActual(J,all), leak=eleft(J,rsize),shift=rsize-96;
 const mPrime=mul(q(1,4),root(q(2,shift)));
 function zeroth(a0,a1){
  const b0=mul(a0,pinv),b1=mul(a1,pinv)+prod(a0,dp,pinv,pinv);
  const push=mul(b0,leak)+prod(ss,mPrime,iH,b1);
  const rank=prod(iH-one,root(pinv),b1,q(1,4*(J+1)));
  return min(prod(cap0,a0,r2),prod(cap0,a0,small)+mul(push+rank,r2))
 }
 function once(a0,a1){
  const b0=mul(a0,pinv), b1=mul(a1,pinv)+prod(a0,dp,pinv,pinv);
  return min(prod(K[1],root(pinv),a0,r2),prod(cap0,b0+mul(q(1,4),b1),r3))
 }
 function postLow(gh) {
  const l0=mul(gh[0],pinv),l1=mul(gh[1],pinv)+prod(gh[0],dp,pinv,pinv);
  const l2=mul(gh[2],pinv),l3=mul(gh[3],pinv)+prod(gh[2],dp,pinv,pinv);
  return mul(sx,zeroth(l0,l1)+prod(K[1],root(pinv),l1,r2))+once(l2,l3)+prod(K[2],root(pinv),l3,r2)
 }
 let sum=0n;
 for(let h=0;h<order;h++){
  let gh=times(power4(iw,h+1),scale(first,u[h+1]+v[h+1]));
  if(h+2<=order)gh=plus(gh,times(power4(iw,h+2),plus(scale(a0,u[h+2]),scale(b0,v[h+2]))));
  if(h===0)gh=plus(gh,[fv[1],fv[2],0n,0n]);
  sum+=mul(pow(invN,h),postLow(gh))
 }
 const s0=mul(Sr[0],pinv),sd1=mul(Sr[1],pinv)+prod(Sr[0],dp,pinv,pinv);
 const s1=prod(two,Sr[1],pinv)+prod(Sr[0],dp,pinv,pinv);
 const s11=prod(two,Sr[2],pinv)+prod(q(3),Sr[1],dp,pinv,pinv)+prod(Sr[0],ddp,pinv,pinv)+prod(two,Sr[0],dp,dp,pinv,pinv,pinv);
 const s2=mul(Sr[2],pinv)+prod(Sr[1],dp,pinv,pinv);
 const seam=zeroth(s0,sd1)+once(s1,s11)+prod(K[2],root(pinv),s2,r2);
 return {total:prod(phase,ix,sum+seam+mul(dec(".000002245"),r2)),near:small,leak:leak,fixed:sum,seam:seam}
}
let out={};
for(const all of [true,false]){
 let best;
 for(let J=124;J<=141;J++){for(let rsize=102;rsize<=Math.floor((J-2)/1.05);rsize++){
  const z=cost(J,rsize,all);if(!best||z.total<best.z.total)best={J,rsize,z}
 }}
 out[all?"all":"C6"]={J:best.J,intermediate:best.rsize,...Object.fromEntries(Object.entries(best.z).map(([k,v])=>[k,display(v)]))}
}
console.log(JSON.stringify(out))
`;
new Function('console', coeff.slice(0,start) + newTarget)(console);
