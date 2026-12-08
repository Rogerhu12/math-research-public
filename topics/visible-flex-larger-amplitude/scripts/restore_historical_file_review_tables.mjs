import {restoreInlineReview} from './restore_inline_review_identity_columns.mjs';
// Restore the administrative lists of files examined in a completed historical review.
import {readFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';

const doc = restoreInlineReview(JSON.parse(readFileSync(process.argv[2], 'utf8')));
const provenance = doc.closed_file_review_tables;
const git = (...a) => execFileSync('git', a, {maxBuffer: 16000000});
const directories = provenance.directories.map(([commit, dir, tree, originalDirectory]) => {
  if (git('rev-parse', commit + ':' + dir).toString().trim() !== tree) throw Error('Reviewed tree changed');
  const files = git('ls-tree', '-z', tree).toString('utf8').split('\0').filter(Boolean)
    .map(line => {const tab=line.indexOf('\t');return [line.slice(tab+1), ...line.slice(0,tab).split(' ')];})
    .filter(e=>e[2]==='blob').sort((a,b)=>Buffer.compare(Buffer.from(a[0]),Buffer.from(b[0])));
  return {commit,files,originalDirectory};
});
for (const name of provenance.fields) {
  const table = doc[name].reviewed_file_table;
  doc[name] = table.rows.map(row => {
    if (!Array.isArray(row)) return row;
    const [shape, which, index, bytes, sha256, ...extra] = row;
    const d = directories[which], [filename,, ,git_blob_sha] = d.files[index];
    const derived = {path:d.originalDirectory + '/' + filename, bytes, sha256, git_blob_sha, restore_commit:d.commit};
    let n = 0;
    const obj = Object.fromEntries(table.schemas[shape].map(key=>[key,
      Object.hasOwn(derived,key) ? derived[key] : Object.hasOwn(table.constant_fields,key) ? table.constant_fields[key] : extra[n++]]));
    if(n!==extra.length) throw Error('Unexpected extra review fields');
    return obj;
  });
}
delete doc.closed_file_review_tables;
const bytes=Buffer.from(JSON.stringify(doc)+'\n');
const id=provenance.original;
const gitHash=createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
if(bytes.length!==id.bytes||gitHash!==id.git_blob_sha||createHash('sha256').update(bytes).digest('hex')!==id.sha256)
  throw Error('Restored whole historical review metadata differs');
process.stdout.write(bytes);
