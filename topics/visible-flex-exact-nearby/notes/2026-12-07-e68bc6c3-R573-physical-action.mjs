import{readFileSync}from'node:fs';
import{physicalSlopeCurvature}from'./2026-12-06-e68bc6c3-R487-low-schur-physical-curvature-column.mjs';
const d=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url)));
const k=physicalSlopeCurvature(d,4.061398403453756e-6,6.581255954053919e-7);
const S=1n<<128n,lo=4671n*S/1000n,hi=6232n*S/1000n+1n,fee=3281n*S/1000000000n+1n;
function root(n){if(n<=0n)return 0n;let v=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let a=(v+n/v)/2n;if(a>=v)return v+1n;v=a;}}
let total=0n;
for(let i=0n;i<2048n;i++){let l=lo+i*(hi-lo)/2048n,r=lo+(i+1n)*(hi-lo)/2048n, x=k.at([l-k.southJoin[1],r-k.southJoin[0]]).k;
total+=(r-l)*root((fee-x[0])*S);}
console.log('R573 upper sum:',String(total*1000000000n/(S*S)+1n));if(total*1000n>=669n*S*S)throw Error('action fee');

// Direct verification of the four signed Fourier sums. The exponential of
// the positive denominator argument is bounded below by its Taylor sum.
const j=262144n;
const x=306n*S/100000n,y=104n*S/10000n;
const gx=x-(x*x+2n*S-1n)/(2n*S),gy=y-(y*y+2n*S-1n)/(2n*S);
const geo=root(gx*gy)-1n;
for(const [q,num,den] of [[25n,14n,54n],[4096n,84n,39n],[8192n,12n,28n],[16384n,31n,9n]]){
  const a=155n*j-520n*q-23000000n;
  let term=S,sum=S;
  for(let i=1n;i<=1200n;i++){term=term*a/(100000n*i);sum+=term;}
  if(8n*(1n+j)**3n*(1n+q)**3n*10n**den*S*S>=num*sum*geo)throw Error('Fourier sum at '+q);
}
