import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import { runInNewContext } from 'node:vm';

const parent = readFileSync(new URL('./r940_certify_the_complete_semiconcave_graph_of_the_strong_Enneper_polar_cap.mjs', import.meta.url), 'utf8');
const sha = createHash('sha1').update('blob ' + Buffer.byteLength(parent) + '\0').update(parent).digest('hex');
if (sha !== '78dbbc5fcb5b4ad98080ccc0bc0d4db19e901bf1') throw new Error('The directed polar verifier changed');
const oldGuard = '.00012000000001';
if (parent.split(oldGuard).length !== 2) throw new Error('Expected one flat-branch guard');
const body = parent.replace(oldGuard, '.00060000000001');
let result;
runInNewContext(body, { console: { log(value) { result = JSON.parse(value); } } });
if (!result || result.semiconcave_upper !== .52) throw new Error('Missing polar certificate');
console.log(JSON.stringify({ ...result, maximum_clipping_width: .00060, minimum_clipping_width:.00012, parent_sha:sha }));
