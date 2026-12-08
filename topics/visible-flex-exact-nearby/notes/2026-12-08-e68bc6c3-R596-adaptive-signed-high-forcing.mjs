import {readFileSync,writeFileSync,unlinkSync} from 'node:fs';
import {createHash} from 'node:crypto';

// Refine only the original high-force intervals whose own material H1-dual
// density uncertainty exceeds the new budget. The known centers in every
// accepted cell are copied without recomputing the field or its projection.
const old=new URL('./2026-12-08-e68bc6c3-R596-high-material-forcing.mjs',import.meta.url);
let high=readFileSync(old,'utf8');
const key=createHash('sha1').update('blob '+Buffer.byteLength(high)+'\0').update(high).digest('hex');
if(key!=='6a7439a0d13c50b7fb666a6bfb7be3b3306199fe'||process.argv.length!==7)throw Error('different projection evaluator or missing parent stream');
function change(a,b){if(high.split(a).length!==2)throw Error('missing projection anchor');high=high.replace(a,b);}
change('process.argv.length!==6','process.argv.length!==7');
change('writeFileSync(tmp,s);', `replace("readFileSync(join(oldDir,'packed-'+shard+n))","readFileSync(join(oldDir,'force-'+shard+n))");
replace("const target=1.5e-17","const target=6e-18");
replace("e*e/((j?.5:1)*(1+9*j*j))","2*e*e/(1+9*(j+47)**2)");
replace("Math.min(5,Math.max(0,Math.ceil(Math.log2(Math.sqrt(price)/target)/7)))","Math.min(4,Math.max(0,Math.ceil(Math.log2(Math.sqrt(price)/target)/7)))");
writeFileSync(tmp,s);`);
const driven=new URL('./.r596-directed-high-refinement-'+process.pid+'.mjs',import.meta.url);
writeFileSync(driven,high);
try{await import(driven.href);}finally{unlinkSync(driven);}
