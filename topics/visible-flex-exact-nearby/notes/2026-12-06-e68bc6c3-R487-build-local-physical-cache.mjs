#!/usr/bin/env node
/* Reproduce the numerical input once. The binary cache stays outside git. */
import {mkdirSync,writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {serialize} from 'node:v8';
import {createHash} from 'node:crypto';
const out=resolve(process.argv[2]);
mkdirSync(out,{recursive:true});
const P=await import('./2026-12-06-e68bc6c3-R487-scalar-physical-microphase-refits.mjs');
const h=a=>createHash('sha256').update(Buffer.from(new Float64Array(a).buffer)).digest('hex');
const stateSha256=h(P.current.Z.flat()),timesSha256=createHash('sha256').update(JSON.stringify(P.currentTimes)).digest('hex');
if(stateSha256!=='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203')throw Error('current physical input identity changed: '+stateSha256);
if(timesSha256!=='86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8')throw Error('physical time identity changed');
writeFileSync(resolve(out,'physical-input.v8'),serialize({current:P.current,currentTimes:P.currentTimes,metricData:P.metricData,harmonic:P.harmonic,checkpoint:P.checkpoint,stateSha256,timesSha256}));
console.log(JSON.stringify({status:'temporary numerical input cache, not a certificate',stateSha256,timesSha256,out}));
