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

// These three completed format-change receipts repeat dependency objects from
// independently committed publication deliveries. Open the immutable administrative
// delivery in its own historical directory before reusing its exact declaration.
function expandDeliverySources() {
  const shared = source.shared_delivery_sources;
  if (!shared) return;
  if (shared.format !== 'completed-delivery-dependencies-v1') throw new Error('Unknown dependency source schema');
  const trees = shared.directories.map(({commit, path, tree}) => {
    if (git('rev-parse', commit + ':' + path).toString().trim() !== tree) throw new Error('Unexpected delivery tree');
    return git('ls-tree', '-z', tree).toString().split('\0').filter(Boolean).map(line => {
      const tab = line.indexOf('\t');
      const [, type, oid] = line.slice(0, tab).split(' ');
      return {name:line.slice(tab+1), type, oid};
    }).filter(item => item.type === 'blob').sort((a,b) => a.name < b.name ? -1 : a.name > b.name ? 1 : 0);
  });
  const cache = new Map();
  for (const row of source.ordered_receipt_rows) {
    if (!Array.isArray(row[5])) continue;
    const [group, position, keys] = row[5];
    const file = trees[group]?.[position];
    if (!file?.name.endsWith('delivery.json')) throw new Error('Unexpected publication delivery name');
    if (!cache.has(file.oid)) {
      const size = Number(git('cat-file','-s',file.oid));
      if (!Number.isInteger(size) || size < 1 || size >= 100000) throw new Error('Unexpected whole delivery size');
      const data = git('cat-file','blob',file.oid);
      if (data.length !== size) throw new Error('Incomplete publication delivery');
      const dependencies = JSON.parse(data).$complete_original_delivery_layout?.dependencies;
      if (!dependencies) throw new Error('Missing original dependency declaration');
      cache.set(file.oid, dependencies);
    }
    const original = cache.get(file.oid);
    row[5] = Object.fromEntries(shared.key_sets[keys].map(key => {
      if (!Object.hasOwn(original, key)) throw new Error('Unknown original dependency');
      return [key, original[key]];
    }));
  }
  delete source.shared_delivery_sources;
  const data = Buffer.from(JSON.stringify(document) + '\n');
  const oid = digest('sha1', Buffer.concat([Buffer.from('blob ' + data.length + '\0'), data]));
  if (data.length !== shared.previous.bytes || oid !== shared.previous.git_blob_sha ||
      digest('sha256', data) !== shared.previous.sha256) throw new Error('Incomplete previous whole receipt');
}
expandDeliverySources();


function expandSourceProjectionTails() {
  const shared = source.shared_publication_request_columns;
  if (!shared) return;
  if (shared.format !== 'historical-publication-request-columns-v1') throw new Error('Unknown request declaration schema');
  const manifests = shared.sources.map(({commit,path,bytes,git_blob_sha,sha256}) => {
    const id = git('rev-parse',commit+':'+path).toString().trim();
    if (id !== git_blob_sha || bytes < 1 || bytes >= 100000 || Number(git('cat-file','-s',id)) !== bytes)
      throw new Error('Unexpected original publication manifest');
    const raw = git('cat-file','blob',id);
    if (raw.length !== bytes || digest('sha256',raw) !== sha256) throw new Error('Incomplete publication manifest');
    return JSON.parse(raw).rows;
  });
  source.ordered_receipt_rows = source.ordered_receipt_rows.map(row => {
    if (row.length !== 4 || !Array.isArray(row[3])) return row;
    const [file,index] = row[3];
    const donor = manifests[file]?.[index];
    if (!donor) throw new Error('Missing request declaration');
    const req = donor[12].request;
    return [row[0],row[1],donor[9],donor[10],row[2],req.path,req.bytes,req.git_blob_sha,req.sha256];
  });
  delete source.shared_publication_request_columns;
  const data = Buffer.from(JSON.stringify(document)+'\n');
  const id = digest('sha1',Buffer.concat([Buffer.from('blob '+data.length+'\0'),data]));
  const previous = shared.previous;
  if (data.length !== previous.bytes || id !== previous.git_blob_sha || digest('sha256',data) !== previous.sha256)
    throw new Error('Complete previous source-projection receipt failed its historical identities');
}
expandSourceProjectionTails();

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
