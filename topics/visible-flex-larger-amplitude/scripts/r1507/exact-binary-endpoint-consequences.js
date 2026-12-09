'use strict';
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){const t=a%b;a=b;b=t;}return a;};
function frac(n,d=1n){if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return[n/g,d/g];}
const add=(a,b)=>frac(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),mul=(a,b)=>frac(a[0]*b[0],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b)),sq=a=>mul(a,a),gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
function exactDouble(x){const d=new DataView(new ArrayBuffer(8));d.setFloat64(0,x,false);const b=d.getBigUint64(0,false),sgn=(b>>63n)?-1n:1n,e=Number((b>>52n)&2047n),f=b&((1n<<52n)-1n);if(e===2047)throw Error('nonfinite');let n=e?((1n<<52n)+f):f;const k=(e?e-1023: -1022)-52;return k>=0?frac(sgn*(n<<BigInt(k))):frac(sgn*n,1n<<BigInt(-k));}
function run(){
 const one=frac(1n),vx=exactDouble(.018),vy=exactDouble(.026),vz=exactDouble(.01),upper=exactDouble(1.000174000000007),tau=exactDouble(.315),mu=exactDouble(3.171),D=exactDouble(3.1485),mark=exactDouble(.6465758211485519),A=exactDouble(.3234279559760785);
 const volume=sub(add(one,sq(vy)),mul(add(one,sq(vx)),sq(upper)));
 const tests={volumeFactorPositive:gt(volume,frac(0n)),positiveA:gt(A,frac(0n)),focalProductBelowOne:gt(one,mul(mu,tau)),reachAboveOneTenthD:gt(mul(frac(10n),tau),D),materialRatioAbove20535Over100000:gt(mul(frac(100000n),mark),mul(frac(20535n),D)),DbelowDecimal:gt(frac(3148500000000001n,1000000000000000n),D),reachAboveDecimal:gt(tau,frac(3149999999999999n,10000000000000000n)),markAboveDecimal:gt(mark,frac(64657582114855n,100000000000000n))};
 if(Object.values(tests).some(x=>!x))throw Error('exact scalar comparison failed');
 const words=Object.fromEntries(Object.entries({vx,vy,vz,A,mUpper:upper,tau,mu,D,mark,volumeNumeratorFactor:volume}).map(([k,v])=>[k,v.map(String)]));
 return{words,tests,scope:'Exact binary64 constants and scalar consequences of the completed whole-domain certificates. No spatial certificate or original search is rerun.'};
}
if(typeof module!=='undefined')module.exports={run};
if(typeof require!=='undefined'&&require.main===module)console.log(JSON.stringify(run()));
