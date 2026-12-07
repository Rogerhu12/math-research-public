import {readFileSync,writeFileSync,mkdirSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {resolve,join} from 'node:path';
import {createHash} from 'node:crypto';
import {enclosePositiveLangerGerms} from './2026-12-07-e68bc6c3-R525-langer-germs.mjs';
import {priceCommonRadialAiryRemainder} from './2026-12-07-e68bc6c3-R525-radial-airy-price.mjs';
const here=fileURLToPath(new URL('.',import.meta.url)),read=name=>JSON.parse(readFileSync(join(here,name),'utf8'));
const out=resolve(process.argv[2]||'.');mkdirSync(out,{recursive:true});
const files={'2026-12-07-e68bc6c3-R525-langer-germs-receipt.json':enclosePositiveLangerGerms(read('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),read('2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json')),'2026-12-07-e68bc6c3-R525-radial-airy-price-receipt.json':priceCommonRadialAiryRemainder()};
for(const [name,value]of Object.entries(files)){const s=JSON.stringify(value,null,2)+'\n';writeFileSync(join(out,name),s);console.log(JSON.stringify({name,bytes:Buffer.byteLength(s),sha256:createHash('sha256').update(s).digest('hex')}));}
