// Exact integer certificate for the two calibrated four-CM references.
// Run: node scripts/r192-two-fixed-cm-references.mjs
// For odd v, r_{x^2+2y^2}(v) = 2 sum_{d|v} chi_{-8}(d).
// Z[sqrt(-2)] is norm-Euclidean: rounding both coordinates gives norm <= 3/4.
// Factoring each v therefore gives the counts by split/inert valuations.
// The z sieve uses independent Cipolla roots. Every Number operation is
// on integers < 2^53; all identities involving products use BigInt.

const count=function(N) {
  const bound=Math.floor(Math.sqrt(N)), Z=Math.floor(Math.sqrt(N/8));
  const sieve=new Uint8Array(bound+1), ps=[];
  for(let q=2;q<=bound;q++)if(!sieve[q]){ps.push(q);if(q*q<=bound)for(let j=q*q;j<=bound;j+=q)sieve[j]=1;}
  const rem=Float64Array.from({length:Z+1},(_,z)=>N-8*z*z), good=new Float64Array(Z+1), dead=new Uint8Array(Z+1);good.fill(1);
  const power=(a,e,p)=>{let v=1;while(e>0){if(e&1)v=v*a%p;a=a*a%p;e=Math.floor(e/2);}return v;};
  const root=(x,p)=>{
    if(x===0)return 0;
    if(power(x,(p-1)/2,p)!==1)return -1;
    let a=0,w;while(true){w=(a*a-x)%p;if(w<0)w+=p;if(w!==0&&power(w,(p-1)/2,p)===p-1)break;a++;}
    const mul=([r,s],[t,u])=>[(r*t+((s*u)%p)*w)%p,(r*u+s*t)%p];
    let b=[a,1],v=[1,0],e=(p+1)/2;
    while(e){if(e&1)v=mul(v,b);b=mul(b,b);e=Math.floor(e/2);}
    if(v[1]!==0||v[0]*v[0]%p!==x)throw Error("Cipolla failed");return v[0];
  };
  for(const q of ps){
    if(q===2)continue;
    const iq=(1+(8-q%8)*q)/8, x=(N%q)*iq%q, r=root(x,q);
    if(r<0)continue;
    const starts=r===0?[0]:[r,q-r], split=q%8===1||q%8===3;
    for(const first of starts)for(let z=first;z<=Z;z+=q){
      let e=0;while(rem[z]%q===0){rem[z]/=q;e++;}
      if(split)good[z]*=e+1;else if(e%2)dead[z]=1;
    }
  }
  let A=0,B=0;for(let z=0;z<=Z;z++){
    if(dead[z])continue;let c=2*good[z]*(z===0?1:2);
    if(rem[z]>1){if(rem[z]%8!==1&&rem[z]%8!==3)continue;c*=2;}
    A+=c;if(z%2===0)B+=c;
  }
  return {N,N8:A,N32:B,a:B-A/2};
};
const rows=[
 [2473,80,28], [338801,2368,1168], [541587,1344,768], [74197419,29952,15040],
 [4129,144,68], [565673,3200,1536], [2236212723,136704,68480],
 [306361143051,2124288,1063168]
];
const assert=(ok,msg)=>{if(!ok)throw Error(msg);};
const isPrime=n=>{for(let d=2;d*d<=n;d++)if(n%d===0)return false;return n>=2;};
function pow(a,e,m){let r=1n;a%=m;while(e){if(e&1n)r=r*a%m;a=a*a%m;e>>=1n;}return r;}
function legendre(a,p){const q=BigInt(p);return Number(pow(BigInt(a), (q-1n)/2n,q));}
assert(isPrime(2473)&&isPrime(4129),"reference primes");
assert(2473===13**2+48**2&&4129===23**2+60**2,"Gaussian norms");
for(const t of [2473,4129]){
 assert(t%24===1,"ray at 2 and 3");
 for(const v of [73,137])assert(legendre(t,v)===1,"old split ray");
}
assert(legendre(4129,2473)===1,"same local type at 2473");
const values=[];
for(const [N,A,B] of rows){
 assert(Number.isSafeInteger(N)&&2*N<Number.MAX_SAFE_INTEGER,"integer safety");
 const r=count(N);
 assert(r.N8===A&&r.N32===B,"Tunnell count at "+N);
 assert(r.a!==0,"reference central zero");
 values.push(r);
 console.log(JSON.stringify(r));
}
function direct(N,c){
 let sum=0;
 for(let z=-Math.floor(Math.sqrt(N/c));c*z*z<=N;z++){
  const v=N-c*z*z;
  for(let x=-Math.floor(Math.sqrt(v/2));2*x*x<=v;x++){
   const y2=v-2*x*x, y=Math.floor(Math.sqrt(y2));
   if(y*y===y2)sum+=y===0?1:2;
  }
 }
 return sum;
}
for(const N of [2473,4129]){
 const r=values.find(v=>v.N===N);
 assert(direct(N,8)===r.N8&&direct(N,32)===r.N32,"independent direct count");
}
let oldProduct=1n,newProduct=1n;
for(const r of values.slice(0,4))oldProduct*=BigInt(r.a)**2n;
for(const r of values.slice(4))newProduct*=BigInt(r.a)**2n;
assert(oldProduct===2n**34n*3n**4n,"old normalized product numerator");
assert(newProduct===2n**50n,"new normalized product numerator");
assert(137*219===30003,"shared fourth quadratic factor");
console.log("PASS: all eight exact counts, independent small counts, local rays, and normalized products.");
