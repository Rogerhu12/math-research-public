import {readFileSync,writeFileSync,mkdirSync} from 'node:fs';
import {resolve,join} from 'node:path';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
import {priceWholeFirstCorrection} from './2026-12-07-e68bc6c3-R520-locked-whole-first-prices.mjs';
import {validateLockedCapPrices} from './2026-12-07-e68bc6c3-R520-locked-cap-majorants.mjs';
import {priceLockedRawCapHalfWeights} from './2026-12-07-e68bc6c3-R520-locked-raw-half-weights.mjs';
const here=fileURLToPath(new URL('.',import.meta.url)),read=p=>JSON.parse(readFileSync(join(here,p),'utf8'));
export function replayLockedWholeCapPrices(output){
 const data=read('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),roots=read('2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json'),
 coverage=read('2026-12-06-e68bc6c3-R487-low-schur-complete-material-receipt.json'),
 liou=read('2026-12-07-e68bc6c3-R508-locked-turning-liouville-receipt.json'),principal=read('2026-12-07-e68bc6c3-R508-locked-principal-cap-receipt.json');
 const prices=priceWholeFirstCorrection(data,roots,coverage,liou,principal);
 Object.assign(prices,{physicalConstantAbsolute:'8.959390e-11',positiveControlAbsolute:'7.860204e-10',localCoefficientRun:47714810046});
 prices.fullMajorants=validateLockedCapPrices(prices,principal);
 mkdirSync(output,{recursive:true});
 const files={'2026-12-07-e68bc6c3-R520-locked-whole-cap-prices-receipt.json':prices,'2026-12-07-e68bc6c3-R520-locked-raw-half-weights-receipt.json':priceLockedRawCapHalfWeights()};
 for(const [name,value] of Object.entries(files)){const text=JSON.stringify(value,null,2)+'\n';writeFileSync(join(output,name),text);console.log(JSON.stringify({name,bytes:Buffer.byteLength(text),sha256:createHash('sha256').update(text).digest('hex')}));}
}
if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url))replayLockedWholeCapPrices(resolve(process.argv[2]||'.'));
