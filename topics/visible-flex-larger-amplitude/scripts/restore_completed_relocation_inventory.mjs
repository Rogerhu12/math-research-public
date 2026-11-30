import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';

function verify(data, id) {
  const sha = createHash('sha256').update(data).digest('hex');
  const git = createHash('sha1').update('blob ' + data.length + '\0').update(data).digest('hex');
  if (data.length !== id.bytes || sha !== id.sha256 || git !== id.git_blob_sha)
    throw Error('Wrong complete file ' + id.path);
}

const text = readFileSync(process.argv[2], 'utf8');
const files = JSON.parse(text).files;
const ref = files.completed_relocation_receipt;
const saved = execFileSync('git', ['cat-file','blob',ref.source.git_blob_sha]);
verify(saved, ref.source);
const lines = saved.toString('utf8').trimEnd().split('\n');
if (lines.length !== ref.count) throw Error('Wrong receipt count');
const rows = lines.map((line,i) => {
  const row = JSON.parse(line);
  if (row.index !== i || row.full_SHA_readback_through_original_path !== true) throw Error('Readback differs');
  delete row.index;
  delete row.full_SHA_readback_through_original_path;
  return row;
});
const token = JSON.stringify(files);
if (text.split(token).length !== 2) throw Error('Ambiguous inventory member');
const restored = Buffer.from(text.replace(token, () => JSON.stringify(rows)));
verify(restored, ref.original);
process.stdout.write(restored);
