// Exact finite certificate for the remaining degree-31 polynomial of P137.
// Run: node scripts/theta137-degree31-certificate.mjs
const A=["0","1360","674016","-13021952","-376694528","3056311680","-23350714880","138904600320","-262751276800","-1148127940416","-30276456064","43372087139584","-194297374089984","393982140237440","-457947003580416","441169120601856","-621715730332416","912404036069344","-925951475580352","604144588148480","-204163820877056","-56701520568704","123547636444672","-80747411880704","29315435836160","-5132401747776","-281575001216","288750765824","-24068899072","-7759604352","558281728","4855040","-1157376","-20144","-32"].map(BigInt);
let a=A.slice(1).map(x=>x/16n), B=Array(a.length-2).fill(0n);
if(A[0]!==0n||A.some(x=>x%16n))throw Error("content or origin");
while(a.length>=3){const k=a.length-3,c=a.pop();B[k]=c;a[k]-=5n*c;a[k+1]+=2n*c;}
if(a.some(x=>x)||B.length!==32||B.at(-1)!==-2n)throw Error("exact cofactor");
const certificates=[{"p":11,"cert":[{"degree":6,"coefficients":[5,9,0,3,4,3,1],"finalZero":true,"gcdDegrees":[{"prime":2,"degree":0},{"prime":3,"degree":0}]},{"degree":25,"coefficients":[6,4,2,8,7,9,2,1,5,6,2,7,5,10,0,2,0,5,7,6,4,1,4,1,7,1],"finalZero":true,"gcdDegrees":[{"prime":5,"degree":0}]}]},{"p":13,"cert":[{"degree":2,"coefficients":[9,5,1],"finalZero":true,"gcdDegrees":[{"prime":2,"degree":0}]},{"degree":2,"coefficients":[11,8,1],"finalZero":true,"gcdDegrees":[{"prime":2,"degree":0}]},{"degree":27,"coefficients":[3,12,12,11,11,9,3,12,10,9,3,10,4,2,12,2,2,11,2,7,2,6,3,7,4,4,1,1],"finalZero":true,"gcdDegrees":[{"prime":3,"degree":0}]}]}];
function verify({p,cert}){
 const mod=x=>((x%p)+p)%p;
 const trim=a=>{while(a.length&&a.at(-1)===0)a.pop();return a;};
 function ipow(a,n){let r=1;for(;n;n=Math.floor(n/2),a=a*a%p)if(n%2)r=r*a%p;return r;}
 function rem(a,b){a=a.slice();const inv=ipow(b.at(-1),p-2);for(trim(a);a.length>=b.length;trim(a)){const n=a.length-b.length,c=a.at(-1)*inv%p;for(let j=0;j<b.length;j++)a[n+j]=mod(a[n+j]-c*b[j]);}return a;}
 function monic(a){const v=ipow(a.at(-1),p-2);return a.map(x=>x*v%p);}
 function gcd(a,b){while(b.length)[a,b]=[b,rem(a,b)];return monic(a);}
 function mul(a,b,f){const c=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]=mod(c[i+j]+a[i]*b[j]);return f?rem(trim(c),f):trim(c);}
 function pow(a,n,f){let r=[1];for(;n;n=Math.floor(n/2),a=mul(a,a,f))if(n%2)r=mul(r,a,f);return r;}
 function difference(n,f){let x=[0,1];for(let j=0;j<n;j++)x=pow(x,p,f);x[1]=mod((x[1]||0)-1);return trim(x);}
 const f=monic(B.map(x=>Number((x%BigInt(p)+BigInt(p))%BigInt(p))));
 let product=[1],degrees=[];
 for(const {degree:n,coefficients:g} of cert){
  if(g.length-1!==n||g.at(-1)!==1||difference(n,g).length)throw Error("Frobenius test");
  for(let r=2;r<=n;r++)if(n%r===0){let prime=true;for(let d=2;d*d<=r;d++)if(r%d===0)prime=false;if(prime&&gcd(g,difference(n/r,g)).length!==1)throw Error("proper-degree factor");}
  product=mul(product,g);degrees.push(n);
 }
 if(JSON.stringify(product)!==JSON.stringify(f))throw Error("factor product");
 for(let i=0;i<cert.length;i++)for(let j=0;j<i;j++)if(gcd(cert[i].coefficients,cert[j].coefficients).length!==1)throw Error("repeated factor");
 return {p,degrees,allPassed:true};
}
const output=certificates.map(verify);
const subsets=ds=>{let s=new Set([0]);for(const d of ds)s=new Set([...s,...[...s].map(x=>x+d)]);return s;};
const left=subsets(output[0].degrees),right=subsets(output[1].degrees);
const common=[...left].filter(x=>right.has(x)).sort((a,b)=>a-b);
if(JSON.stringify(common)!=="[0,31]")throw Error("degree obstruction");
console.log(JSON.stringify({exactDegree:31,checks:output,commonPossibleFactorDegrees:common}));
