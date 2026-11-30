import fs from 'node:fs';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';

const path = process.argv[2];
const raw = fs.readFileSync(path, 'utf8');
const tag = 'source_file_Actions_verification';
const shared = JSON.parse(raw)[tag];
const hash = value => createHash('sha256').update(value).digest('hex');
const base = execFileSync('git', ['cat-file', 'blob', shared.source.git_blob_sha]);
if (base.length !== shared.source.bytes || hash(base) !== shared.source.sha256) {
  throw Error('Wrong original source verification table');
}
const original = JSON.parse(base)[tag];
const rows = shared.rows.map(value => Number.isInteger(value) ? original[value] : value);
const token = JSON.stringify(shared);
if (raw.indexOf(token) < 0 || raw.indexOf(token) !== raw.lastIndexOf(token)) {
  throw Error('Missing or ambiguous original-table locator');
}
const output = Buffer.from(raw.replace(token, () => JSON.stringify(rows)));
if (output.length !== shared.original.bytes || hash(output) !== shared.original.sha256) {
  throw Error('Original reader receipt was not reconstructed');
}
process.stdout.write(output);
