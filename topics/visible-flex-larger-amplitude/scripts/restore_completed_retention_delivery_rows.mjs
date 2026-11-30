// Expand complete historical retention-delivery rows from the unchanged companion ledgers.
import fs from 'node:fs';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';

const doc = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const meta = doc.original_retention_delivery_bindings;
const git = (...args) => execFileSync('git', args, {maxBuffer: 100000});
const hash = (algo, data) => crypto.createHash(algo).update(data).digest('hex');
const read = (commit, [path, size, oid, sha256]) => {
  const name = commit + ':' + path;
  if (size >= 100000 || git('rev-parse', name).toString().trim() !== oid ||
      Number(git('cat-file', '-s', name)) !== size) throw new Error('Original companion metadata mismatch');
  const bytes = git('cat-file', 'blob', name);
  if (bytes.length !== size || hash('sha256', bytes) !== sha256) throw new Error('Original companion SHA256 mismatch');
  return JSON.parse(bytes);
};
const source = meta.companions.map(q => read(meta.snapshot, q));
const get = (value, path) => path.reduce((x,k) => x[k], value);
for (const member of meta.members) {
  const pr = doc[member];
  doc[member] = pr.ordered_rows.map(([form, collection, index, ...literals]) => {
    if (form === null) return collection;
    const [role, base] = pr.source_collections[collection];
    const item = get(source[role], base)[index];
    let cursor = 0;
    return Object.fromEntries(pr.fields_in_original_order[form].map(op => {
      if (typeof op === 'string') return [op, item[op]];
      const [field, [how, ...v]] = op;
      if (how === 'topic_path') return [field, 'topics/visible-flex-larger-amplitude/' + get(item, v)];
      if (how === 'copy') return [field, get(item, v)];
      if (how === 'constant') return [field, v[0]];
      if (how === 'literal') return [field, literals[cursor++]];
      throw new Error('Unknown original row field operation');
    }));
  });
}
delete doc.original_retention_delivery_bindings;
const restored = Buffer.from(JSON.stringify(doc) + '\n');
const [size, sha256, oid] = meta.original_receipt;
const actual = hash('sha1', Buffer.concat([Buffer.from('blob ' + restored.length + '\0'), restored]));
if (restored.length !== size || hash('sha256', restored) !== sha256 || actual !== oid) {
  throw new Error('Complete original delivery failed its pinned byte identities');
}
process.stdout.write(restored);
