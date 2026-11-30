import fs from 'node:fs';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';

const raw = fs.readFileSync(process.argv[2], 'utf8');
const tag = 'verified_sources';
const layout = JSON.parse(raw)[tag];
const hash = data => createHash('sha256').update(data).digest('hex');
const canonical = execFileSync('git', ['cat-file', 'blob', layout.source.git_blob_sha]);
if (canonical.length !== layout.source.bytes || hash(canonical) !== layout.source.sha256) {
  throw Error('Wrong original source readback');
}
const originalRows = JSON.parse(canonical)[tag];
const rows = layout.rows.map(index => {
  if (!Number.isInteger(index)) return index;
  const original = originalRows[index];
  return Object.fromEntries(layout.original_key_order.map(key => [
    key, key === 'local_file' && layout.local_path_prefix !== undefined
      ? layout.local_path_prefix + original.name : original[key]
  ]));
});
const token = JSON.stringify(layout);
if (raw.indexOf(token) < 0 || raw.indexOf(token) !== raw.lastIndexOf(token)) {
  throw Error('Missing or ambiguous source readback locator');
}
const output = Buffer.from(raw.replace(token, () => JSON.stringify(rows)));
const git = createHash('sha1').update('blob ' + output.length + '\0').update(output).digest('hex');
if (output.length !== layout.original.bytes || hash(output) !== layout.original.sha256 ||
    git !== layout.original.git_blob_sha) throw Error('Original readback identity mismatch');
process.stdout.write(output);
