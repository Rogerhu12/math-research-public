// The exact projected right multiplier on the original ordinary high-frequency directions.
import {readFileSync} from 'node:fs';
import {gunzipSync} from 'node:zlib';
import {createHash} from 'node:crypto';
function verified(path,identity){
  const bytes=readFileSync(path);
  if(createHash('sha256').update(bytes).digest('hex')!==identity)throw Error('unmatched complete original input');
  return bytes;
}
function price(old,source,scores){
  const N=4*old.J,J=BigInt(old.J),K=(J-8192n)*10n/11n,S=10n**24n;
  const ceil=(p,q)=>(p+q-1n)/q;
  const d=x=>{const [a,b='']=x.split('.');return BigInt(a+b.padEnd(24,'0'))};
  function dyadicUpper(x){
    let b=new ArrayBuffer(8),v=new DataView(b);v.setFloat64(0,x);let n=v.getBigUint64(0);
    if(n>>63n)throw Error('negative upper');let exp=Number(n>>52n&2047n),m=n&((1n<<52n)-1n);
    if(exp===2047)throw Error('nonfinite');if(exp)m+=1n<<52n;
    let e=(exp||1)-1075;return e>=0?(m<<BigInt(e))*S:ceil(m*S,1n<<BigInt(-e))
  }
  function rootUp(a,b){let lo=0n,hi=S;while(hi**3n*b<a)hi*=2n;while(lo+1n<hi){let m=(hi+lo)/2n;if(m**3n*b>=a)hi=m;else lo=m}return hi}
  const frac=(a,b)=>rootUp(S**3n*a**4n,b**4n);
  const mul=(a,b)=>ceil(a*b,S),sumCeil=(a,b)=>ceil(a*S,b);
  const checks=[
    J-11n*K/10n>=8192n, 100n*10n**(64n+24n)<27n**64n,
    100n*10n**(8192n+100n)<27n**8192n,
    d('1.013')**2n>d('1.0251')*S,
    d('1.023')**6n*d('.9749')**5n*388n**2n>
      d('1.013')**4n*(388n*d('.9749')+d('.162'))**2n*S**5n,
    (d('1.013')*d('.839')*d('1.275676')+d('.153033')*d('1.419623')*S)<
      BigInt(N)*d('.000000319')*S**2n,
    d('1.11')*d('1.275676')*(388n*S+d('.839'))>d('1.4196')*(388n*S-d('.153033'))*S
  ];if(checks.includes(false))throw Error('exact normalization or contour gate '+checks);
  const u=mul(d('.001'),frac(J,K+1n)), cap=w=>d('.00000032')+d('.000000000000000000000002')+mul(d('1.023'),w);
  // Use a decimal upper after checking the actual binary64 supplier upper; retain all 3 source types separately.
  function line(w){let c=cap(w),den=d('1.4196'),decimal=z=>{let a=ceil(z,10n**15n);return String(a/10n**9n)+'.'+String(a%10n**9n).padStart(9,'0')};
    let fees=[...source.normalized,source.total].map(v=>decimal(ceil(dyadicUpper(v)*c,den)));return [decimal(w),decimal(c),...fees]}
  const relevant=scores.filter(([_,k])=>BigInt(k)>K).map(([v,k])=>{
    let w=dyadicUpper(v);if(BigInt(k)<J)w=mul(w,frac(J,BigInt(k)));return [w,k]});
  relevant.sort((a,b)=>a[0]===b[0]?b[1]-a[1]:a[0]>b[0]?-1:1);
  // The original R306 prefix remains available as a separately specified direction set.
  let rows={};const counts=[...new Set([0,1,4,8,16,32,64,128,256,512,relevant.length].map(k=>Math.min(k,relevant.length)))].sort((a,b)=>a-b);
  for(let k of counts){let w=k<relevant.length&&relevant[k][0]>u?relevant[k][0]:u;rows[k]=line(w)}
  let oldRows={};for(let k of [0,1,4,16,32,64,128,256,512,scores.length]){let skip=new Set(scores.slice(0,k).map(x=>x[1]));let first=relevant.find(x=>!skip.has(x[1]));oldRows[k]=line(first&&first[0]>u?first[0]:u)}
  return {J:Number(J),ordinary_low_through:Number(K),original_relevant_count:relevant.length,upper_scale:String(S),
    fields:['weight','right_multiplier','preJ_local','postJ','mean_nine_decimal','whole_infinite'],
    reordered:rows,original_R306_prefix:oldRows,order:relevant.map(x=>x[1])}
}
const old=JSON.parse(verified(process.argv[2],'2f3ff273a4dd085621dceaa9dd3dfb15d2f405da45df737f0af85b9c8eab7ed2'));
const source=JSON.parse(verified(process.argv[3],'aa30598741d19ba5571faadbee6d276b33702e08ae8465b78e5fa42c3ccf6560').toString().trimEnd().split('\n').at(-1));
const axisRaw=gunzipSync(verified(process.argv[4],'8bc68145b29e154ffaacbfbe4464501607d069d3efc6caffcb8028484ce17451'));
if(createHash('sha256').update(axisRaw).digest('hex')!==old.axis_json_sha)throw Error('different original axis order');
console.log(JSON.stringify(price(old,source,JSON.parse(axisRaw))));
