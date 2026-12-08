/* Recover only the actual signed 47-mode R590 jet rows needed by new comparisons. */
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const stem='2026-12-07-e68bc6c3-';
const read=k=>readFileSync(new URL('./'+stem+k,import.meta.url),'utf8');
const hash=s=>createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0'+s).digest('hex');
const input=read('R589-signed-material-continuation.mjs'),lock=read('R590-physical-rotation-on-forty-seven-meridians.mjs');
if(hash(input)!=='6e8aa1e97ca60817a2e34a33ced5f6df829e61d8'||hash(lock)!=='503aaa25abe668f27944fd8f1f678b6f4e65a06c')throw Error('different trial data');
const k=lock.slice(lock.indexOf('const trialStart='),lock.indexOf('change("b?'));
const src=Function('s',k+'\nreturn s')(input);
const piece=src.slice(src.indexOf('function tube46('),src.indexOf('const weak=weakCore'))+'\nreturn z;}';
const tube=Function(piece+'\nreturn tube46')();
const core={};for(const k of ['middle-radial-jet-prices','outer-polar-green-prices','nonlinear-radial-degree'])core[k+'.mjs']=read('R539-'+k+'.mjs');
core['R570-original-twenty-five-mode-degree.mjs']=read('R570-original-twenty-five-mode-degree.mjs');
core['true-newton-remainder.mjs']='';
const md=JSON.parse(read('R539-middle-radial-coefficient-receipt.json')),co=JSON.parse(read('R539-outer-polar-coefficient-receipt.json'));
md.upper[56]=md.upper[56].map((a,i)=>Math.max(a,[2.588,.09,.77,1.13,.34,.14,60,1.594,.633,.391,2.42,.815,.894,.146,.035,.0181][i]));
// The trial remainder is unused by the jet extraction, which stops before the weak and strong tests.
const result=tube(core,()=>()=>null,md,co,'3.2e-11','1.18',8500,'1.482e-9');
if(process.argv[2])writeFileSync(process.argv[2],JSON.stringify(result));
