import {readFileSync} from "node:fs";
const source=readFileSync(new URL("R43-supplement-fixed-polynomial-sources-and-the-complete-common-divisor.md",import.meta.url),"utf8");
const Q=[137,219].map(d=>source.match(new RegExp("A"+d+"=\\[([^\\]]+)\\]"))[1]
  .split(",").map(BigInt));
const p=233n, mod=p, limit=116;
const residue=x=>(x%mod+mod)%mod;
const C=[[1n]];
for(let i=1;i<=limit+1;i++) {
  const r=Array(i+1).fill(1n);
  for(let j=1;j<i;j++)r[j]=(C[i-1][j-1]+C[i-1][j])%mod;
  C.push(r);
}
const zero=()=>Array(limit+2).fill(0n);
function prodAt(F,G,i) {
  let x=0n;
  for(let j=0;j<=i;j++)if(F[j]&&G[i-j])x+=C[i][j]*F[j]*G[i-j];
  return x%mod;
}
function product(F,G) {
  const v=zero();
  for(let i=0;i<=limit;i+=4)v[i]=prodAt(F,G,i);
  return v;
}
const s=zero(), R=zero(), V=zero(), X=zero(), c=zero();
s[1]=1n;
for(let j=2;j<=limit+1;j+=4) {
  R[j]=prodAt(s,s,j); V[j+1]=R[j];
  if(j+3<=limit+1)s[j+3]=residue(-2n*prodAt(R,s,j+1));
}
for(let j=0;j<=limit;j+=4){X[j]=prodAt(R,R,j);c[j]=s[j+1];}
const cols=Q.map((q,ix)=>{
  const d=ix?219n:137n,H=zero();H[0]=1n;
  for(let j=4;j<=limit;j+=4)H[j]=d*prodAt(V,H,j-1)%mod;
  let A=zero();
  for(let l=q.length-1;l>=0;l--){A=product(A,X);A[0]=residue(BigInt(q[l]));}
  if(ix)A=product(A,c);
  return product(A,H);
});

const actual=cols.map(col=>Number(col[116]));
function power(a,n,m){let r=1n;a=(a%m+m)%m;while(n){if(n&1n)r=r*a%m;a=a*a%m;n>>=1n;}return r;}
const signs=[137n,73n,-3n,90n].map(x=>Number(power(x,116n,233n)));
if(JSON.stringify(actual)!=="[209,225]")throw Error("original half moments");
if((89*89+1)%233!==0||signs.some(x=>x!==232))throw Error("quadratic sign family");
console.log(JSON.stringify({prime:233,half_degree:116,original_half_moments:actual,i:89,legendre_residues:signs}));
