import {readFileSync,writeFileSync,mkdirSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {join,resolve} from 'node:path';
import {createHash} from 'node:crypto';
import {priceCurrentWholeFirstCorrection} from './2026-12-07-e68bc6c3-R550-current-whole-first-prices.mjs';
import {validateLockedCapPrices} from './2026-12-07-e68bc6c3-R520-locked-cap-majorants.mjs';
import {priceCurrentCapTransfer} from './2026-12-07-e68bc6c3-R550-current-full-cap-transfer.mjs';
const here=fileURLToPath(new URL('.',import.meta.url));
export function replayCurrentCaps(out){
 const read=p=>JSON.parse(readFileSync(join(here,p),'utf8'));
 const data=read('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),roots=read('2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json'),coverage=read('2026-12-06-e68bc6c3-R487-low-schur-complete-material-receipt.json'),
  liou=read('2026-12-07-e68bc6c3-R546-current-turning-liouville-receipt.json'),principal=read('2026-12-07-e68bc6c3-R546-current-principal-cap-receipt.json');
 const whole=priceCurrentWholeFirstCorrection(data,roots,coverage,liou,principal);
 whole.fullMajorants=validateLockedCapPrices(whole,principal);
 const transfer=priceCurrentCapTransfer(whole);
 whole.fullMajorants.priorValidatedRadialBound='.00271';
 whole.fullMajorants.wholeNormalizedRadialMajorant='.00152';
 mkdirSync(out,{recursive:true});
 for(const [name,value] of Object.entries({'current-whole-form-receipt':whole,'current-full-cap-transfer-receipt':transfer})){
  const text=JSON.stringify(value,null,2)+'\n',file='2026-12-07-e68bc6c3-R550-'+name+'.json';
  if(Buffer.byteLength(text)>=100000)throw Error('short receipt limit');
  writeFileSync(join(out,file),text);console.log(JSON.stringify({file,bytes:Buffer.byteLength(text),sha256:createHash('sha256').update(text).digest('hex')}));
 }
}
if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url))replayCurrentCaps(resolve(process.argv[2]||'.'));
