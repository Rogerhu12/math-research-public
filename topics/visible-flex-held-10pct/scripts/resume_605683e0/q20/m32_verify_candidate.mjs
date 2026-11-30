// Full independent replay at all M32 candidate nodes. Keep the source iterate's independent SHA gate.
import fs from 'node:fs';
import assert from 'node:assert/strict';
const [native,run,output,candidate]=process.argv.slice(2);
if(!candidate)throw Error('Expected recovered native root, source artifact, output, and candidate gzip.');
let source=fs.readFileSync(new URL('./m32_plateau.mjs',import.meta.url),'utf8');
function once(s,a,b){assert.equal(s.split(a).length,2);return s.replace(a,b);}
source=once(source,'const rec=JSON.parse(gunzipSync(bytes)),cp=rec.checkpoint,cfg=',
 `const rec=JSON.parse(gunzipSync(bytes)),candidate=fs.readFileSync(process.argv[5]),
 cp=JSON.parse(gunzipSync(candidate)).checkpoint,cfg=`);
source=once(source,'assert.equal(global,rec.iteration.norm);assert.equal(minA,rec.iteration.minA);assert.equal(minD,rec.iteration.minD);',
 `assert.deepEqual(cp.cutHeight,rec.checkpoint.cutHeight);assert.deepEqual(cp.rawStates,cp.rawNode.map(n=>cp.states[n]));assert.deepEqual(cp.rawNode,rec.checkpoint.rawNode);
 assert.deepEqual(cp.parameters,rec.checkpoint.parameters);assert(cp.states.every(s=>s.length===64&&s.every(Number.isFinite)));assert(Number.isFinite(global));`);
source=once(source,'source_sha256:sha(bytes),iteration:12','source_sha256:sha(bytes),candidate_sha256:sha(candidate),iteration:12');
process.argv=process.argv.slice(0,2).concat([native,run,output,candidate]);
await import('data:text/javascript;base64,'+Buffer.from(source).toString('base64'));
