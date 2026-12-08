'use strict';
const U=1n<<64n, pow=24n;
const f=(n,d)=>n>=0n?n/d:-((-n+d-1n)/d),ceil=(n,d)=>-f(-n,d);
function root24(n){let l=0n,h=U+1n;while(h-l>1n){const m=(l+h)/2n;if(m**pow<=n)l=m;else h=m;}return l;}
function lower(M=4096){
 const m=BigInt(M),k=443n*U/100n,A=99n*U/400n,L=33n*U/50n,B=m**pow;let sum=0n;
 for(let j=1n;j<=m;j++){const root=root24(((B-j**pow)*U**pow)/B),x=f(f(k*A,U)*root,U);
 const sl=x-ceil(x**3n,6n*U**2n)+f(x**5n,120n*U**4n)-ceil(x**7n,5040n*U**6n);
 sum+=sl;}
 const s=f(8n*L*k*A*sum,m*U**3n);
 if(!(1000n*s>5133n*U))throw Error('insufficient charge');
 return {M,scale:U.toString(),k:'443/100',chargeLower:s.toString()};}
module.exports={lower};if(require.main===module)console.log(JSON.stringify(lower()));