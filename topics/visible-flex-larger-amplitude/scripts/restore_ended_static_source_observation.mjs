// Emit the complete original static source-observation receipt without executing a scientific module.
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';

const digest = data => createHash('sha256').update(data).digest('hex');
const receipt = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const binding = receipt.closed_source_observation;
const bytes = execFileSync('git', ['show', binding.commit + ':' + binding.path]);
if (bytes.length !== binding.bytes || digest(bytes) !== binding.sha256) {
  throw Error('The full original momentum source does not match its saved identity');
}
const value = receipt.root_source_observation_metadata[0].value;
value.original_runtime_source = bytes.toString('utf8');
let instrumented = value.original_runtime_source;
for (const { before, after } of value.replacements) {
  if (instrumented.split(before).length !== 2) throw Error('Original edit is ambiguous');
  instrumented = instrumented.replace(before, () => after);
}
if (digest(instrumented) !== value.instrumented_runtime_source_sha256) throw Error('Instrumented text differs');
value.instrumented_runtime_source = instrumented;
delete receipt.closed_source_observation;
const original = JSON.stringify(receipt) + '\n';
if (Buffer.byteLength(original) !== binding.original_bytes || digest(original) !== binding.original_sha256) {
  throw Error('Static receipt does not match its original whole bytes');
}
process.stdout.write(original);
