// New R574 constraint-column prices only; no old field or reference producer is replayed.
const U=1n<<160n;
const ceil=(a,b)=>(a+b-1n)/b;
function ratio(s){const [a,b='']=String(s).split('.');return [BigInt((a||'0')+b)*U,10n**BigInt(b.length)];}
const hi=s=>{const [n,d]=ratio(s);return ceil(n,d);};
const lo=s=>{const [n,d]=ratio(s);return n/d;};
const mul=(a,b)=>ceil(a*b,U),div=(a,b)=>ceil(a*U,b);
function isqrt(n){let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const sqrtLo=x=>isqrt(x*U);
function expHi(x){if(x<0n||x>U)throw Error('positive small exponential');let t=U,s=U;for(let k=1n;k<=80n;k++){t=ceil(mul(t,x),k);s+=t;}const next=ceil(mul(t,x),81n),r=ceil(x,82n);return s+div(next,U-r);}
const fmt=x=>String(x/U)+'.'+String(ceil(x%U*10n**12n,U)).padStart(12,'0');
const d=sqrtLo(lo('.621984')),C=hi('36.887'),G=hi('4.975');
const base=div(mul(C,G),18n*d),stationary=div(hi('.96'),6n*d);
const rows=[1,25,47,355,8192].map(J=>({J,forcedCoefficient:fmt(mul(base,expHi(div(G,6n*BigInt(J)*U))))}));
const result={scope:'sqrt(zeta(t)) weighted interior Y column; divide forcedCoefficient by j^2 for j>=J',stationaryCoefficient:fmt(stationary),baseCoefficient:fmt(base),rows};
console.log(JSON.stringify(result));
