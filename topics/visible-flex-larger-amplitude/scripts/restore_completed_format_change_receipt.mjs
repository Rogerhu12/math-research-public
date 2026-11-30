// Recover an administrative receipt for a completed, independently committed file-format change.
import fs from 'node:fs';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';

const [receipt] = process.argv.slice(2);
const document = JSON.parse(fs.readFileSync(receipt, 'utf8'));
const key = Array.isArray(document.columns) && document.rows?.format ? 'rows' : 'reports';
const source = document[key];
if (source.format !== 'whole-before-and-after-scientific-files-v1') throw new Error('Unknown receipt format');
const git = (...args) => execFileSync('git', args, {maxBuffer: 20_000_000});
const digest = (algorithm, bytes) => crypto.createHash(algorithm).update(bytes).digest('hex');
function directory(commit, expected) {
  const tree = git('rev-parse', commit + ':' + source.directory).toString().trim();
  if (tree !== expected) throw new Error('Unexpected historical directory');
  const records = git('ls-tree', '-z', tree).toString().split('\0').filter(Boolean);
  return new Map(records.map(line => {
    const tab = line.indexOf('\t');
    const [, type, oid] = line.slice(0, tab).split(' ');
    return [line.slice(tab + 1), {type, oid}];
  }).filter(([, item]) => item.type === 'blob'));
}
const old = directory(source.before_commit, source.before_tree);
const next = directory(source.after_commit, source.after_tree);
const names = [...old.keys()].sort();
const verified = new Map();
function identity(id) {
  if (verified.has(id)) return verified.get(id);
  const size = Number(git('cat-file', '-s', id));
  if (!Number.isInteger(size) || size < 1 || size >= 100000) throw new Error('Unexpected original whole-file size');
  const bytes = git('cat-file', 'blob', id);
  if (bytes.length !== size) throw new Error('Incomplete original whole file');
  const values = [size, id, digest('sha256', bytes)];
  verified.set(id, values);
  return values;
}
document[key] = source.ordered_receipt_rows.map(([position, ...tail]) => {
  const name = names[position];
  if (!name || !name.endsWith('.json') || !next.has(name)) throw new Error('Unknown original path');
  const before = identity(old.get(name).oid), after = identity(next.get(name).oid);
  if (source.pointer_sets) tail[0] = source.pointer_sets[tail[0]];
  tail.splice(source.repeated_original_sha256_column - 7, 0, before[2]);
  return [source.directory + '/' + name, ...before, ...after, ...tail];
});
const bytes = Buffer.from(JSON.stringify(document) + '\n');
const pinned = source.original_receipt;
const oid = digest('sha1', Buffer.concat([Buffer.from('blob ' + bytes.length + '\0'), bytes]));
if (bytes.length !== pinned.bytes || digest('sha256', bytes) !== pinned.sha256 || oid !== pinned.git_blob_sha) {
  throw new Error('Complete recovered receipt failed its historical identities');
}
process.stdout.write(bytes);
