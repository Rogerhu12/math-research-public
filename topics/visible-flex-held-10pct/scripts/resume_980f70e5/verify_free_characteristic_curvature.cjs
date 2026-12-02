'use strict';
const fs=require('node:fs'),crypto=require('node:crypto');
const {audit}=require('./shared_raw_shoulder.cjs'),{freeGeometry}=require('./free_equator_geometry.cjs');
const {bounds}=require('./free_characteristic_curvature.cjs');
const sha=x=>crypto.createHash('sha256').update(x).digest('hex');
function main(argv){
 const opt={};for(let i=0;i<argv.length;i+=2){if(!['--field','--support','--raw','--fixed','--physical','--joint','--equator','--angles','--radial-samples'].includes(argv[i])||!argv[i+1])throw Error('Unknown validation argument');opt[argv[i].slice(2)]=argv[i+1]}
 const names=['field','support','raw','fixed','physical','joint','equator'],buf=Object.fromEntries(names.map(k=>[k,fs.readFileSync(opt[k])])),inputs=Object.fromEntries(names.map(k=>[k,sha(buf[k])])),d=Object.fromEntries(names.map(k=>[k,JSON.parse(buf[k])]));
 const {field:checkpoint,support:eq,raw,fixed,joint,equator}=d;if(checkpoint.binding.equator!=='free'||checkpoint.binding.raw!==joint.canonical_sha256||equator.canonical!==joint.canonical_sha256)throw Error('Shape or equator binding mismatch');
 for(const k of ['support','raw','fixed','physical'])if(joint.inputs[k]!==inputs[k]||checkpoint.binding.inputs[k]!==inputs[k])throw Error('Original geometry binding mismatch: '+k);
 if(equator.support_sha256!==inputs.support||checkpoint.field.K!==equator.order||checkpoint.field.final.f>2e-10)throw Error('Missing accepted original field');
 for(const [axis,words] of Object.entries(joint.words)){const modes=axis==='z_even_cos_hex'?raw.even:raw.odd;for(const [m,w] of Object.entries(words)){const i=modes.indexOf(Number(m));if(i<0)throw Error('Missing original mode');raw[axis][i]=w}}
 const signature=[raw.R_hex,raw.W_hex,raw.z_mean_hex,raw.odd,raw.even,raw.x_odd_cos_hex,raw.y_odd_sin_hex,raw.z_even_cos_hex];
 if(sha(JSON.stringify(signature)+'\n')!==joint.canonical_sha256)throw Error('Actual material curve differs');
 if(checkpoint.field.tableau || checkpoint.field.bubble || checkpoint.field.bubbles || checkpoint.field.dense || (checkpoint.field.method && checkpoint.field.method!=='hermite-simpson')) throw Error('This verifier requires the original cubic Hermite-Simpson field.');
 const {rows,...result}=audit(checkpoint.field,eq,raw,fixed,256,3,ctx=>bounds(eq,equator,fixed,ctx,{angles:Number(opt.angles||320),radial:Number(opt['radial-samples']||72)}),freeGeometry);
 console.log(JSON.stringify({source:sha(fs.readFileSync(__filename)),enclosure_source:sha(fs.readFileSync(require.resolve('./free_characteristic_curvature.cjs'))),inputs,rows_sha256:sha(JSON.stringify(rows)+'\n'),...result},null,2))
}
if(require.main===module)main(process.argv.slice(2));
