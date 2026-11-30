#!/usr/bin/env node
import {createHash} from 'node:crypto';
import {readFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';

function expand(compact, original) {
  const account = compact.shared_observer_source;
  const result = {};
  for (const key of Object.keys(original)) {
    if (Object.hasOwn(compact, key)) result[key] = compact[key];
    else if (account.fields.includes(key)) result[key] = original[key];
    else throw Error('Missing field ' + key);
  }
  const templates = original.complete_trace_segments[0].full_text.split('\n');
  for (const trace of result.complete_trace_segments) {
    const table = trace.full_text;
    const lines = table.lines.map(([stamp, type, ...args]) => {
      if (type === 'same') return stamp + templates[args[0]].slice(args[1]);
      if (type === 'frame') return stamp + args[0]+'  File "'+table.frame_paths[args[1]]+'", line '+args[2]+', in '+args[3];
      if (type === 'literal') return stamp + args[0];
      throw Error('Invalid original traceback record');
    });
    trace.full_text = lines.join('\n');
  }
  return JSON.stringify(result)+'\n';
}
const receipt = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const spec = receipt.shared_observer_source;
const base = execFileSync('git', ['cat-file','blob',spec.git_blob_sha], {maxBuffer:100000});
const hash = data => createHash('sha256').update(data).digest('hex');
if (base.length !== spec.bytes || hash(base) !== spec.sha256) throw Error('Original administrative source mismatch');
const output = Buffer.from(expand(receipt, JSON.parse(base)));
if (output.length !== spec.prior_bytes || hash(output) !== spec.prior_sha256) throw Error('Original failure readback mismatch');
process.stdout.write(output);
