import {fileURLToPath} from 'node:url';
import {readFileSync} from 'node:fs';
import {nonlinearCurvatureMesh,finiteRadialGap} from './2026-12-07-e68bc6c3-R556-raw-radial-airy.mjs';
import {uniformRadialTail} from './2026-12-07-e68bc6c3-R556-high-radial-airy.mjs';
export function replayRawRadialGap(){
 const read=f=>JSON.parse(readFileSync(new URL(f,import.meta.url)));
 const data=read('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),original=read('./2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json'),current=read('./2026-12-07-e68bc6c3-R556-current-two-turns-receipt.json'),germ=read('./2026-12-07-e68bc6c3-R556-langer-germs-receipt.json');
 const finite=[0,1].map(side=>finiteRadialGap(nonlinearCurvatureMesh(data,original,current,side,96),germ.rows[side]));
 return {variable:'lambda = nu^(2/3), D0 on the whole current 1/16 positive segment',finite,tail:uniformRadialTail(germ,finite)};
}
if(process.argv[1]===fileURLToPath(import.meta.url)) console.log(JSON.stringify(replayRawRadialGap(),null,2));
