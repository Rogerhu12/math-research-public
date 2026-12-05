import fs from 'node:fs';
import crypto from 'node:crypto';
import path from 'node:path';
import {gunzipSync} from 'node:zlib';
import {library} from '../2026-12-06-e68bc6c3-matching-inner/metric-library.mjs';
import {makeLibrary} from '../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs';
import {fixed} from '../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs';
import {rootProjected} from '../2026-12-06-e68bc6c3-matching-weak-first/weak-root.mjs';
const [root,tableFile]=process.argv.slice(2),tb=fs.readFileSync(tableFile),tab=JSON.parse(tb).map(r=>r.map(z=>z.map(BigInt)));
if(crypto.createHash('sha256').update(tb).digest('hex')!=='369b14ce3b9b07874c8abf43794cf17a6f78209d84294bfa126d48c32cca017f')throw Error('geometry');
const small=library(.0625,30200),L={...makeLibrary(),metricLocal:small.metricLocal},weights=[-.125,.75,.375],fix=arr=>{const z=arr.reduce((v,x,j)=>fixed.add(v,fixed.mul(L.fi(x),L.interval(weights[j]))),L.interval(0)),n=arr.reduce((a,v,j)=>a+v*weights[j],0),r=L.absMax(L.sub(L.fi(n),z));if(r>L.interval('.00000000000001')[0])throw Error('scalar combination');return n;};
const rows=[];for(let i=0;i<400;i+=10){const r=['m','zero','p'].map(k=>JSON.parse(gunzipSync(fs.readFileSync(path.join(root,k+'-'+i+'.json.gz')))));for(let j=0;j<r[0].length&&rows.length<397;j++)rows.push([r[0][j].s.y,fix(r.map(a=>a[j][1][0][1])),fix(r.map(a=>a[j][1][1][1]))]);}
const g=rootProjected(rows,L,tab,16);if(BigInt(g.W[1])>=fixed.S||BigInt(g.minimumA)<=fixed.interval('1.14')[1])throw Error('normalization');console.log(JSON.stringify(g,null,2));
