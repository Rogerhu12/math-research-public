import fs from 'node:fs';
import {createHash} from 'node:crypto';
const d = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const table = d.source_and_input_sha256.archived_file_identity_table_v1;
const spec = table.path_prefixes_v1;
if (!spec || !Array.isArray(spec.prefixes)) throw Error('Missing path dictionary');
table.values = table.values.map(row => {
  const path = row[0];
  if (typeof path === 'string') return row;
  if (!Array.isArray(path) || path.length !== 2 || !Number.isInteger(path[0]) ||
      path[0] < 0 || path[0] >= spec.prefixes.length || typeof path[1] !== 'string')
    throw Error('Invalid path');
  return [spec.prefixes[path[0]] + path[1] + (spec.suffix || ''), ...row.slice(1)];
});
delete table.path_prefixes_v1;
const out = Buffer.from(JSON.stringify(d) + '\n');
const old = spec.original;
if (out.length !== old.bytes ||
    createHash('sha256').update(out).digest('hex') !== old.sha256 ||
    createHash('sha1').update('blob ' + out.length + '\0').update(out).digest('hex') !== old.git_blob_sha)
  throw Error('Complete original manifest identity differs');
process.stdout.write(out);
