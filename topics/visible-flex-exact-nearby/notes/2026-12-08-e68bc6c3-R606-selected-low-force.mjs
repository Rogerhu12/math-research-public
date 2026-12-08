import {readFileSync,writeFileSync,unlinkSync} from 'node:fs';
import {createHash} from 'node:crypto';
const source=new URL('./2026-12-07-e68bc6c3-R570-packed-force-stream.mjs',import.meta.url);
const bytes=readFileSync(source),key=createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
if(key!=='f9aa4ae5b1e2c408d8a0dbcfbafa5d8ded126778'||process.argv.length!==7)throw Error('unknown original force or physical input');
const old='const depth=Math.min(5,Math.max(0,Math.ceil(Math.log2(Math.sqrt(price)/target)/7)));';
const extra="const depths=JSON.parse(readFileSync(join(oldDir,'depths.json'),'utf8'));if(depths.length!==rows.length||depths.some(n=>!Number.isInteger(n)||n<0||n>3))throw Error('invalid selected rows');";
let text=bytes.toString();
if(text.split(old).length!==2||text.split('const target=1.5e-17;').length!==2)throw Error('original refinement anchors');
text=text.replace(old,'const depth=depths[i];').replace('const target=1.5e-17;',extra);
const tmp=new URL('./.r606-low-source-'+process.pid+'.mjs',import.meta.url);
writeFileSync(tmp,text);
try{await import(tmp.href);}finally{unlinkSync(tmp);}
