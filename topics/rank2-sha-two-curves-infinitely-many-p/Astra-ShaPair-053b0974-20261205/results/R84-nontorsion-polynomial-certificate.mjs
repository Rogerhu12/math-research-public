import {readFileSync} from "node:fs";
const source=readFileSync(new URL("R43-supplement-fixed-polynomial-sources-and-the-complete-common-divisor.md",import.meta.url),"utf8");
const A=[137,219].map(d=>source.match(new RegExp("A"+d+"=\\[([^\\]]+)\\]"))[1].split(",").map(BigInt));
if(A[0].some(x=>x%16n)||A[1].some(x=>x%64n))throw Error("content");
function divZ(a,b){a=a.slice();let q=Array(a.length-b.length+1).fill(0n);for(let k=q.length-1;k>=0;k--){let c=a[k+b.length-1]/b.at(-1);if(c*b.at(-1)!==a[k+b.length-1])throw Error("nonintegral");q[k]=c;for(let j=0;j<b.length;j++)a[k+j]-=c*b[j];}if(a.some(x=>x))throw Error("remainder");return q;}
function factorDegrees(aa,p){
const res=x=>(x%p+p)%p,trim=a=>{while(a.length&&a.at(-1)===0)a.pop();return a;};
const power=(a,n)=>{let r=1;while(n){if(n%2)r=r*a%p;a=a*a%p;n=Math.floor(n/2);}return r;};
const rem=(a,b)=>{a=trim(a.slice());const inv=power(b.at(-1),p-2);while(a.length>=b.length){let k=a.length-b.length,c=a.at(-1)*inv%p;for(let j=0;j<b.length;j++)a[k+j]=res(a[k+j]-c*b[j]);trim(a);}return a;};
const gcd=(a,b)=>{a=trim(a.slice());b=trim(b.slice());while(b.length){[a,b]=[b,rem(a,b)];}let t=power(a.at(-1),p-2);return a.map(x=>x*t%p);};
const f=trim(aa.map(x=>Number((x%BigInt(p)+BigInt(p))%BigInt(p))));let inv=power(f.at(-1),p-2);for(let i=0;i<f.length;i++)f[i]=f[i]*inv%p;
const deriv=f.slice(1).map((x,i)=>x*(i+1)%p);if(gcd(f,deriv).length!==1)throw Error("not squarefree");
const mul=(a,b)=>{let r=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)r[i+j]=(r[i+j]+a[i]*b[j])%p;return rem(r,f);};
const powpoly=(a,n)=>{let r=[1];while(n){if(n%2)r=mul(r,a);a=mul(a,a);n=Math.floor(n/2);}return r;};
const divide=(a,b)=>{a=a.slice();let q=Array(a.length-b.length+1).fill(0),iv=power(b.at(-1),p-2);for(let k=q.length-1;k>=0;k--){let c=a[k+b.length-1]*iv%p;q[k]=c;for(let j=0;j<b.length;j++)a[k+j]=res(a[k+j]-c*b[j]);}if(trim(a).length)throw Error("poly remainder");return trim(q);};
let h=[0,1],left=f.slice(),degrees=[];
for(let d=1;d<f.length&&left.length>1;d++){h=powpoly(h,p);let diff=h.slice();while(diff.length<2)diff.push(0);diff[1]=res(diff[1]-1);let g=gcd(left,trim(diff));const deg=g.length-1;if(deg%d)throw Error("DDF");for(let j=0;j<deg/d;j++)degrees.push(d);if(deg)left=divide(left,g);}
if(left.length!==1)throw Error("incomplete");
return degrees;
}
const c137=divZ(A[0].map(x=>x/16n),[0n,5n,-2n,1n]);
const c219=divZ(A[1].map(x=>x/64n),[0n,5n,-2n,1n]);
const g219=divZ(c219,[-3n,3n,7n,1n]);
const cases=[[c137,229,[31]],[c137,13,[2,2,27]],[g219,5,[48]],[g219,13,[2,2,4,12,28]],[g219,17,[10,18,20]]];
const results=cases.map(([a,p,expected])=>{const actual=factorDegrees(a,p);if(JSON.stringify(actual)!==JSON.stringify(expected))throw Error("factor degree mismatch");return {degree:a.length-1,prime:p,factor_degrees:actual};});
console.log(JSON.stringify(results));
