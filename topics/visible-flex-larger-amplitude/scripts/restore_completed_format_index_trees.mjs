// Print the complete earlier administrative format-index bytes using two original directory trees.
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';

const data = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const table = data.files;
function directory(tree) {
  return execFileSync('git', ['ls-tree', '-z', tree], { encoding: 'utf8' })
    .split('\0').filter(Boolean).map(row => {
      const tab = row.indexOf('\t');
      const [mode, type, sha] = row.slice(0,tab).split(' ');
      return { type, name: row.slice(tab+1), sha };
    }).filter(row => row.type === 'blob');
}
const before = directory(table.old_tree);
const after = directory(table.new_tree);
data.files = table.rows.map(([i,j,oldSize,newSize]) => {
  const a = before[i], b = after[j];
  if (a.name !== b.name) throw Error('Source tree entries disagree');
  return { path: table.directory + '/' + a.name, original: {git_blob_sha:a.sha,bytes:oldSize}, formatted: {git_blob_sha:b.sha,bytes:newSize} };
});
const text = JSON.stringify(data) + '\n';
if (Buffer.byteLength(text) !== table.original.bytes ||
    createHash('sha256').update(text).digest('hex') !== table.original.sha256) {
  throw Error('Complete original formatting receipt differs');
}
process.stdout.write(text);
