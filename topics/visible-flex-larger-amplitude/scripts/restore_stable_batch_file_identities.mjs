import { administrativeInput } from './verified_stable_publication_inventory.mjs';
import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';

const {raw} = await administrativeInput(readFileSync(process.argv[2], 'utf8'), process.argv[2]);
if(process.argv[3]==='--compact-manifest'){process.stdout.write(raw);process.exit(0);}
const {files} = JSON.parse(raw);
const table = files.published_file_identities;
const tree = execFileSync('git', ['rev-parse', table.public_import + ':' + table.topic], {encoding:'utf8'}).trim();
if (tree !== table.tree) throw Error('Wrong original publication tree');
const listing = execFileSync('git', ['ls-tree', '-r', '-z', tree], {maxBuffer:16 * 1024 * 1024});
const names = [];
for (const entry of listing.toString('utf8').split('\0')) {
  if (!entry) continue;
  const tab = entry.indexOf('\t');
  if (/^[0-7]+ blob [0-9a-f]+$/.test(entry.slice(0,tab))) names.push(entry.slice(tab+1));
}
names.sort((a,b) => Buffer.compare(Buffer.from(a), Buffer.from(b)));
if (names.length !== table.blob_paths) throw Error('Incomplete original tree names');
const rows = table.rows.map(([index,bytes,sha256]) => {
  if (!Number.isInteger(index) || index<0 || index>=names.length) throw Error('Invalid path index');
  return {path:table.path_prefix + names[index],bytes,sha256};
});
const token = JSON.stringify(files);
if (raw.split(token).length !== 2) throw Error('Ambiguous field');
const out = Buffer.from(raw.replace(token, () => JSON.stringify(rows)));
const sha = createHash('sha256').update(out).digest('hex');
const oid = createHash('sha1').update('blob ' + out.length + '\0').update(out).digest('hex');
if (out.length !== table.original.bytes || sha !== table.original.sha256 || oid !== table.original.git_blob_sha)
  throw Error('Original complete administrative note identity differs');
process.stdout.write(out);
