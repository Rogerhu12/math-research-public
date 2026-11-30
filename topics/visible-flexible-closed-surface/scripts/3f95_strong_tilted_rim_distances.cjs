'use strict';
/* Intrinsic distance across opposite radius-one cuff points of the tilted disk.
   Arguments are exact rational strings, integral endpoints use 2^-78 arithmetic. */
const S=1n<<78n, min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
function floor(a,b){return a<0n?-((-a+b-1n)/b):a/b;}
const ceil=(a,b)=>-floor(-a,b);
function q(x,y=1n){return [floor(BigInt(x)*S,BigInt(y)),ceil(BigInt(x)*S,BigInt(y))];}
function rational(s){let [x,y='1']=s.split('/');return q(x,y);}
const Z=q(0),O=q(1);
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]], sub=(a,b)=>[a[0]-b[1],a[1]-b[0]];
const mul=(a,b)=>{let m=[a[0]*b[0],a[1]*b[0],a[0]*b[1],a[1]*b[1]];return [floor(m.reduce(min),S),ceil(m.reduce(max),S)];};
const div=(a,b)=>{if(b[0]<=0n)throw Error('positive denominator required');return mul(a,[floor(S*S,b[1]),ceil(S*S,b[0])]);};
const sq=a=>[a[0]<=0n&&0n<=a[1]?0n:floor(min(a[0]*a[0],a[1]*a[1]),S),ceil(max(a[0]*a[0],a[1]*a[1]),S)];
function sqrtint(a){if(a<0n)throw Error('negative square');if(a<2n)return a;let h=1n<<BigInt((a.toString(2).length+1)>>1);while(true){let b=(h+a/h)>>1n;if(b>=h)return h;h=b;}}
const sqrt=a=>[sqrtint(max(0n,a[0])*S),1n+sqrtint(a[1]*S)];
const pi=[q(3141592653589793238462643383279502884197n,10n**39n)[0],q(3141592653589793238462643383279502884198n,10n**39n)[1]];
function factorial(n){let a=1n;for(let j=2;j<=n;j++)a*=BigInt(j);return a;}
const coeff=[0,1].map(o=>Array.from({length:11},(_,j)=>q(j%2?-1:1,factorial(2*j+o))));
function trig(x,cosine){
  let h=div(pi,q(2)),k=floor(x[0]+x[1]+h[1],2n*h[1]);
  let t=sub(x,mul(q(k),h));if(t[0]<-S||t[1]>S)throw Error('reduction failed');
  let n=Number(((k+(cosine?1n:0n))%4n+4n)%4n),o=n%2===1?0:1,z=sq(t),y=coeff[o][10];
  for(let j=9;j>=0;j--)y=add(mul(y,z),coeff[o][j]);
  if(o)y=mul(y,t);if(n>=2)y=sub(Z,y);
  let tail=q(1,factorial(22))[1];return [y[0]-tail,y[1]+tail];
}
function run(params,n=8192){
  const [amp,f,a0,a1,a2]=params.map(rational);
  let target=Z,measured=Z;
  for(let i=0;i<n;i++){
    let r=[q(i,n)[0],q(i+1,n)[1]],x=sq(r),w=mul(q(-3),mul(x,sq(sub(O,x))));
    let shape=add(mul(amp,trig(mul(q(2),mul(pi,mul(f,x))),true)),add(a0,mul(x,add(a1,mul(x,a2)))));
    target=add(target,sqrt(add(O,div(sq(w),q(2)))));
    measured=add(measured,sqrt(add(O,sq(mul(w,shape)))));
  }
  target=div(target,q(n));measured=div(measured,q(n));
  let lower=sub(O,sq(div(measured,target)))[0];let scale=1000000000n;
  const display=a=>[Number(floor(a[0]*scale,S))/1e9,Number(ceil(a[1]*scale,S))/1e9];
  return {radial:n,targetHalf:display(target),physicalPathHalf:display(measured),
          markIndependentLower:Number(floor(lower*scale,S))/1e9};
}
const fields={
 fee8bb23:['13/20','17/20','0','0','0'],
 eca4242b:['7825295370640305/9007199254740992','3478944383477977/4503599627370496','0','0','0'],
 c9094b2c:['3953257051692809/4503599627370496','6923165371458517/9007199254740992','0','0','0'],
 '3170c15c':['8074450473328013/9007199254740992','429921148157563/562949953421312','2525719803296755/36028797018963968','-2496468091981845/9007199254740992','8625877200918709/18014398509481984']};
if(typeof module!=='undefined')module.exports={run,fields};
if(typeof require!=='undefined'&&require.main===module)for(const [field,p] of Object.entries(fields))console.log(JSON.stringify({field,...run(p)}));
