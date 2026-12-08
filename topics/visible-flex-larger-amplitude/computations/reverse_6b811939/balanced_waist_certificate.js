'use strict';
// Exact rational bounds for the fixed analytic balanced two-CDF waist.
// Runtime receipts belong in scratch. No sampled arrays are needed here.
function gcd(a,b){a=a<0n?-a:a;while(b){const t=a%b;a=b;b=t;}return a;}
function q(n,d=1n){n=BigInt(n);d=BigInt(d);if(!d)throw Error('zero denominator');if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return [n/g,d/g];}
const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>q(a[0]*b[1],a[1]*b[0]);
const cmp=(a,b)=>a[0]*b[1]<b[0]*a[1]?-1:a[0]*b[1]>b[0]*a[1]?1:0;
const min=(a,b)=>cmp(a,b)<=0?a:b,max=(a,b)=>cmp(a,b)>=0?a:b;
const point=a=>[a,a],I=(n,d=1)=>point(q(n,d));
const plus=(a,b)=>[add(a[0],b[0]),add(a[1],b[1])];
const minus=(a,b)=>[sub(a[0],b[1]),sub(a[1],b[0])];
function times(a,b){const z=[mul(a[0],b[0]),mul(a[0],b[1]),mul(a[1],b[0]),mul(a[1],b[1])];return [z.reduce(min),z.reduce(max)];}
function over(a,b){if(cmp(b[0],q(0))<=0&&cmp(b[1],q(0))>=0)throw Error('interval division');return times(a,[div(q(1),b[1]),div(q(1),b[0])]);}
function square(a){if(cmp(a[0],q(0))<=0&&cmp(a[1],q(0))>=0)return [q(0),max(mul(a[0],a[0]),mul(a[1],a[1]))];return times(a,a);}
function power(a,k){let z=I(1);while(k--)z=times(z,a);return z;}
function factorial(k){let z=1n;for(let j=2;j<=k;j++)z*=BigInt(j);return z;}
function atanInverse(m,N){let s=q(0);for(let k=0;k<N;k++){const t=q(k%2?-1:1,BigInt(2*k+1)*BigInt(m)**BigInt(2*k+1));s=add(s,t);}const next=q(N%2?-1:1,BigInt(2*N+1)*BigInt(m)**BigInt(2*N+1));const t=add(s,next);return [min(s,t),max(s,t)];}
function trig(x,odd,N=12){let z=I(0);for(let k=0;k<N;k++){const p=2*k+(odd?1:0),t=over(power(x,p),point(q(factorial(p))));z=k%2?minus(z,t):plus(z,t);}const p=2*N+(odd?1:0),r=div(power(x,p)[1],q(factorial(p)));return plus(z,N%2?[neg(r),q(0)]:[q(0),r]);}
function decimal(a,digits,up){const scale=10n**BigInt(digits),n=a[0]*scale;let z=n/a[1];if(up&&n%a[1]>0n)z++;if(!up&&n%a[1]<0n)z--;const sign=z<0n?'-':'';z=z<0n?-z:z;const s=z.toString().padStart(digits+1,'0');return sign+s.slice(0,-digits)+'.'+s.slice(-digits);}
const display=a=>[decimal(a[0],15,false),decimal(a[1],15,true)];
function certificate(){
 const pi=minus(times(I(16),atanInverse(5,12)),times(I(4),atanInverse(239,4)));
 const R=I(22,25),Kmax=I(20561,10000),C=I(17,5),epsilon=I(1,125),d=I(3,20);
 const lo=over(I(1),C),hi=over(C,Kmax),width=minus(hi,lo),halfpi=over(pi,I(2));
 const theta=times(halfpi,over(minus(hi,R),width)),H=plus(theta,d);
 const mu=over(minus(theta,over(times(epsilon,H),I(2))),minus(I(1),epsilon)),delta=minus(H,mu);
 const V=plus(plus(over(times(minus(I(1),epsilon),square(delta)),I(3)),over(times(epsilon,square(H)),I(12))),plus(times(minus(I(1),epsilon),square(minus(mu,theta))),times(epsilon,square(minus(over(H,I(2)),theta)))));
 const f=minus(plus(trig(theta,true),trig(theta,false)),I(1));
 const lowerGap=times(width,minus(f,times(I(3,4),V)));
 const shortWindow=over(times(I(2),times(minus(halfpi,H),hi)),R);
 if(cmp(lowerGap[0],q(271,500))<=0||cmp(shortWindow[0],q(99,50))<=0)throw Error('macro or window bound');
 if(cmp(mu[0],delta[1])<=0||cmp(H[1],halfpi[0])>=0||cmp(theta[1],q(1))>=0)throw Error('angle conditions');
 return {method:'BigInt rational Machin 12/4; alternating sine/cosine 12 terms; variance <= 1/3',
   pi:display(pi),theta:display(theta),mu:display(mu),delta:display(delta),varianceUpperExpression:display(V),
   lowerGapExpression:display(lowerGap),fiveTimesLowerGap:display(times(I(5),lowerGap)),shortMaterialWindow:display(shortWindow),
   certifiedGapGreaterThan:'0.542',certifiedWindowGreaterThan:'1.98',conditionalDiameterLessThan:'2.71',
   waistPrincipalCurvaturesAtMost:'3.4',requiresActualAbsKAtWaistAtMost:'2.0561'};
}
module.exports={certificate};
if(require.main===module)console.log(JSON.stringify(certificate()));
