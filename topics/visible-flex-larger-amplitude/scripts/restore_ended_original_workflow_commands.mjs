// Reproduce the original full 14-command historical administrative audit from the original complete workflows.
import {readFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';
const doc = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const original = doc.closed_workflow_command_sources;
const sha256 = b => createHash('sha256').update(b).digest('hex');
for (const entry of doc.entries) {
  const [start, count] = entry.original_command_text.complete_workflow_byte_range;
  const source = entry.actual_run.source_commit + ':' + doc.original_workflow_path;
  const a = entry.original_workflow;
  const git = (...args) => execFileSync('git', args, {maxBuffer: 100000});
  if (a.bytes>=100000 || git('rev-parse',source).toString().trim() !== a.git_blob ||
      Number(git('cat-file','-s',source)) !== a.bytes) throw Error('Original workflow metadata differs');
  const whole = git('cat-file','blob',source);
  if (sha256(whole) !== a.sha256 || start<0 || count<1 || start+count>whole.length) throw Error('Workflow or command location differs');
  entry.original_command_text = whole.subarray(start, start+count).toString('utf8');
}
delete doc.closed_workflow_command_sources;
const out = Buffer.from(JSON.stringify(doc) + '\n');
if (out.length !== original.bytes || sha256(out) !== original.sha256) throw Error('Complete original ledger differs');
process.stdout.write(out);
