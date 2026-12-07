/* Independent exact arithmetic check of the native Faber reciprocity.
 * Uses no Coleman value or candidate reciprocity to calculate either side.
 * At X=(2,3), the canonical extension coordinate is -1.
 * D^n(1/x)/(n!) is evaluated as an exact rational number before mod p.
 * Four primes check normalization, not an infinite-prime claim.
 * Run with: node check_native_flex_faber_at_six.js
 */
function checkNativeFaberAtSix(p){
 const P=BigInt(p), mod=a=>((a%P)+P)%P;
 const pow=(a,n)=>{let b=1n;for(a=mod(a);n>0n;n>>=1n,a=mod(a*a))if(n&1n)b=mod(b*a);return b;};
 const inv=a=>pow(a,P-2n);
 const put=(m,k,v)=>{v=(m.get(k)||0n)+v;if(v)m.set(k,v);else m.delete(k);};
 const D=a=>{let b=new Map();for(const[key,v]of a){const[e,h,u]=key.split(",").map(Number);if(h===0)put(b,[e-1,1,u].join(","),2n*BigInt(e)*v);else{put(b,[e+2,0,u].join(","),BigInt(2*e+3)*v);put(b,[e-1,0,u].join(","),2n*BigInt(e)*v);}if(u)put(b,[e+1,h,u-1].join(","),-BigInt(u)*v);}return b;};
 let F=new Map([["-1,0,2",1n]]);for(let j=0;j<p-1;j++)F=D(F);
 const evalMod=a=>{let r=0n;for(const[key,v]of a){let[e,h,u]=key.split(",").map(Number);r=mod(r+mod(v)*pow(2n,BigInt(((e%(p-1))+(p-1))%(p-1)))*(h?3n:1n)*(u%2?-1n:1n));}return r;};
 const fv=evalMod(F);
 let g=new Map([["-1,0,0",1n]]),fact=1n;const n=p*p-3;for(let j=1;j<=n;j++){g=D(g);fact*=BigInt(j);}
 let min=0;for(const k of g.keys())min=Math.min(min,Number(k.split(",")[0]));
 let num=0n;for(const[key,v]of g){const[e,h]=key.split(",").map(Number);num+=v*(1n<<BigInt(e-min))*(h?3n:1n);}
 let den=fact*(1n<<BigInt(-min)),numv=0,denv=0;
 while(num!==0n&&num%P===0n){num/=P;numv++;}while(den%P===0n){den/=P;denv++;}
 if(numv<denv)throw Error("negative valuation "+p);
 const cf=numv>denv?0n:mod(mod(num)*inv(den));
 const N=(p-2)/3;let a=1n,b=1n;for(let j=1;j<=N;j++){a=mod(a*BigInt(N+j));b=mod(b*BigInt(j));}
 const K=mod(-a*inv(b)*inv(pow(4n,BigInt(N))));
 const rhs=mod(-K*K*cf);
 if(rhs!==fv)throw Error("Faber mismatch "+p+" "+fv+" "+rhs);
 return {p,X:[2,3],canonical_u:-1,index:n,coefficient:Number(cf),full_F:Number(fv),K:Number(K),passed:true};
}
for (const p of [11,17,23,29]) console.log(JSON.stringify(checkNativeFaberAtSix(p)));
