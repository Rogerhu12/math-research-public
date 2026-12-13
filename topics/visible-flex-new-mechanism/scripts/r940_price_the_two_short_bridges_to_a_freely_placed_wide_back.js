'use strict';

// All constants are integers in units 10^-18. For x in [0,2], the
// alternating Taylor truncation after a positive term bounds from above.
const S=10n**18n;
const rat=(n,d=1n)=>n*S/d;
const ceil=(n,d)=>(n+d-1n)/d;
function trigUpper(x,sine){
  if(x<0n||x>2n*S) throw Error('outside Taylor range');
  let term=sine?x:S, sum=term, e=sine?1n:0n;
  for(let j=1n;j<=12n;j++){
    e+=2n;
    // Round positive magnitudes in the correct direction independently.
    // Instead of multiplying rounded previous terms compute from x^e.
    let factorial=1n;for(let k=2n;k<=e;k++)factorial*=k;
    const divisor=factorial*S**(e-1n),power=x**e;
    term=j%2n?power/divisor:ceil(power,divisor);
    sum+=j%2n?-term:term;
  }
  return sum;
}
function run(){
  const angle=rat(5113n,100000n), beta=rat(1883n,1000n);
  const central=rat(50317n,1000000n),spread=rat(4n,1000000n);
  let total=0n;
  for(let i=0n;i<64n;i++){
    const a=(i+1n)*angle,c=beta-(64n-i)*angle;
    const first=a>=rat(1570796n,1000000n)?S:trigUpper(a,true);
    const last=c<=0n?S:trigUpper(c,false);
    total+=ceil(central*(first<last?first:last),S)+spread;
  }
  if(total>=rat(1801n,1000n))throw Error('insufficient separation');
  return total.toString();
}
if(require.main===module)console.log(JSON.stringify({upperTimes1e18:run()}));
module.exports={run};