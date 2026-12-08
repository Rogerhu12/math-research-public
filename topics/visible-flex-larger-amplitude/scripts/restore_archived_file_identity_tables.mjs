import { administrativeInput } from './verified_stable_publication_inventory.mjs';
import fs from 'node:fs';
import {createHash} from 'node:crypto';
const {raw,archived} = await administrativeInput(fs.readFileSync(process.argv[2], 'utf8'), process.argv[2]);
if(process.argv[3]==='--compact-manifest'){process.stdout.write(raw);process.exit(0);}
const label = archived?'archived_file_identity_table_v1':'completed_file_inventory_columns_v1';
function decode(table) {
  const rows = table.values.map(values => {
    const row = {};
    let index = 0;
    for (const [name, field] of table.columns) {
      if (field.constant !== undefined) row[name] = field.constant;
      else if (field.from !== undefined) {
        const source = row[field.from];
        const part = field.basename ? source.split('/').pop() : source;
        row[name] = (field.prefix || '') + part + (field.suffix || '');
      } else if (field.format === 'path') {
        row[name] = (field.prefix || '') + values[index++] + (field.suffix || '');
      } else row[name] = values[index++];
    }
    return row;
  });
  if (table.kind === 'path_to_digest') return Object.fromEntries(rows.map(row=>[row.path,row.digest]));
  return rows;
}
const tables = [];
function visit(node) {
  if (!node || typeof node !== 'object') return;
  if (Object.hasOwn(node,label)) {
    tables.push(node);
    return;
  }
  for (const value of Object.values(node)) visit(value);
}
visit(JSON.parse(raw));
let original = raw;
let source;
for (const holder of tables) {
  const token = JSON.stringify(holder);
  if (original.indexOf(token) < 0 || original.indexOf(token) !== original.lastIndexOf(token)) {
    throw Error('Ambiguous table locator');
  }
  const table = holder[label];
  if (table.original) source = table.original;
  original = original.replace(token, () => JSON.stringify(decode(table)));
}
const output = Buffer.from(original);
if (!source || output.length !== source.bytes ||
    createHash('sha256').update(output).digest('hex') !== source.sha256 ||
    createHash('sha1').update('blob ' + output.length + '\0').update(output).digest('hex') !== source.git_blob_sha) {
  throw Error('Original complete manifest identity mismatch');
}
process.stdout.write(output);
