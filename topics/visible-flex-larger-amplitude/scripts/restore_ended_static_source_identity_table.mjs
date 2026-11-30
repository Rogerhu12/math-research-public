import fs from 'node:fs';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';

const raw = fs.readFileSync(process.argv[2], 'utf8');
const doc = JSON.parse(raw);
const tag = Object.keys(doc).find(k => doc[k]?.schema === 'archived-static-source-table-v1');
const table = doc[tag];
const digest = b => createHash('sha256').update(b).digest('hex');
const bytes = execFileSync('git', ['cat-file', 'blob', table.source.git_blob_sha]);
if (bytes.length !== table.source.bytes || digest(bytes) !== table.source.sha256) {
  throw Error('Wrong retained source identity report');
}
const canonical = JSON.parse(bytes)[table.source_column];
const rows = table.rows.map((item,i) => {
  if (typeof item !== 'number') return item;
  const source = canonical[item];
  const result = {};
  for (const name of table.column_order) {
    if (name === 'file') result.file = table.file_prefix + source.file;
    else if (name === 'bytes' || name === 'sha256') result[name] = source[name];
    else result[name] = table.column_values[name][i];
  }
  return result;
});
const token = JSON.stringify(table);
if (raw.indexOf(token)<0 || raw.indexOf(token)!==raw.lastIndexOf(token)) throw Error('Table locator');
const result = Buffer.from(raw.replace(token, () => JSON.stringify(rows)));
if (result.length !== table.original.bytes || digest(result) !== table.original.sha256) {
  throw Error('Original full byte identity mismatch');
}
process.stdout.write(result);
