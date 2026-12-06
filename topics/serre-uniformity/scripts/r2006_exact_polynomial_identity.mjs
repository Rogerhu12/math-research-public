// R2006 exact proof-forced polynomial certificate.
// Arrays are in ascending powers of Baran's coordinate y.
// No original exceptional prime is searched.
const add=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]||0n)+(b[i]||0n));
const mul=(a,b)=>{const c=Array(a.length+b.length-1).fill(0n);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return c;};
const scale=(a,n)=>a.map(x=>x*n);
const power=(a,n)=>{let b=[1n];while(n-->0)b=mul(b,a);return b;};
const f1=[4n,-6n,3n,1n],f2=[4n,3n,3n,1n],f3=[2n,-3n,-3n,5n];
const G=[1n,-3n,0n,1n],P=mul(mul(f1,f2),f3);
const S=[4n,0n,-6n,-4n,9n,3n,1n];
const R=[19n,-72n,84n,-10n,-36n,12n,7n];
const Q=[-2n,4n,-3n,1n,1n];
const lhs=add(add(power(P,2),scale(mul(P,power(G,3)),-4n)),scale(power(G,6),16n));
const rhs=scale(mul(power(S,2),R),3n);
if(lhs.length!==rhs.length||lhs.some((x,i)=>x!==rhs[i]))throw Error("first identity fails");
const lhs2=add(P,scale(power(G,3),4n));
const rhs2=scale(mul([1n,1n],power(Q,2)),9n);
if(lhs2.length!==rhs2.length||lhs2.some((x,i)=>x!==rhs2[i]))throw Error("second identity fails");
console.log(JSON.stringify({verified:true,identities:["P^2-4PG^3+16G^6=3S^2R","P+4G^3=9(y+1)Q^2"],degree:18,coefficients:lhs.map(String)}));
