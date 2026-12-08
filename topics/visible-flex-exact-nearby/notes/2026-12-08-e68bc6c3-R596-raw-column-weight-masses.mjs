import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {physicalGalerkinWeights} from './2026-12-06-e68bc6c3-R487-low-schur-true-physical-projection.mjs';

const src=readFileSync(new URL('./2026-12-07-e68bc6c3-R581-sixth-order-material-coefficients.py',import.meta.url));
const sha=createHash('sha1').update('blob '+src.length+'\0').update(src).digest('hex');
if(sha!=='87459e4660ba8bf60d4fcee0715725d5a20e92e9')throw Error('different physical column producer');
const modes=93, n=513, unit=1n<<128n;
const weights=physicalGalerkinWeights(modes-1,n-1,'.045'),sums=Array(modes).fill(0);
const probe=Array.from({length:n},()=>[0n,0n]);
for(let i=0;i<n;i++){
  probe[i]=[unit,unit];
  // With a single unit dyadic and zero alias allowance this is exactly the
  // Q128 interval returned by project() in the original physical producer.
  const row=weights.projectPoints(probe,0n);
  for(let j=0;j<modes;j++){
    const l=Number(row[j][0])/2**128,h=Number(row[j][1])/2**128;
    sums[j]+=Math.abs((h+l)/2);
  }
  probe[i]=[0n,0n];
}
const lower=sums.map(v=>Math.max(0,(1-1e-12)*v-1e-30));
if(Math.min(...lower)<.49||Math.max(...lower)>1.001)throw Error('physical-weight mass');
writeFileSync(process.argv[2],JSON.stringify(lower)+'\n');
