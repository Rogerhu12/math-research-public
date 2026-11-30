// Recover exact completed November 15 documentary receipts from their original source tables.
import fs from 'node:fs';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';

const input = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const original = input.documentary_source_projection.original_whole;
const digest = (algo, value) => crypto.createHash(algo).update(value).digest('hex');
const git = args => execFileSync('git', args, {maxBuffer:12*1024*1024});
function whole(id) {
  const size = Number(git(['cat-file', '-s', id]).toString().trim());
  if (!Number.isInteger(size) || size >= 100000) throw Error('Expected a complete small historical text');
  const raw = git(['cat-file', 'blob', id]);
  if (raw.length !== size || raw.includes(0)) throw Error('Source length or type mismatch');
  return raw;
}
async function readJson(id) {
  const raw = whole(id.git_blob_sha);
  if (raw.length !== id.bytes || digest('sha256',raw) !== id.sha256) throw Error('Original primary table mismatch');
  return JSON.parse(raw);
}
async function listBlobs(tree) {
  const listing = git(['ls-tree', '-z', '-l', tree]).toString('utf8');
  const files = listing.split('\0').filter(Boolean).flatMap(row => {
    const i = row.indexOf('\t');
    const [,type,sha,size] = row.slice(0,i).trim().split(/\s+/);
    return type === 'blob' ? [{path:row.slice(i+1), sha, size:Number(size)}] : [];
  });
  return files.sort((a,b) => Buffer.compare(Buffer.from(a.path),Buffer.from(b.path)));
}
async function readDigest(row) {
  const raw = whole(row.sha);
  if (raw.length !== row.size) throw Error('Original dispatch source size mismatch');
  return digest('sha256',raw);
}

async function restore(doc, readJson, readDigest, listBlobs) {
  const m = doc.documentary_source_projection;
  delete doc.documentary_source_projection;
  if (m.primary_identity_table) {
    const primary = await readJson(m.primary_identity_table);
    const common = primary.verified_sources.map(r => ({source:r.name, bytes:r.bytes, sha256:r.sha256,
      in_primary64:true, verification_method:m.verification_method}));
    const extra = doc.added_observer_sources.map((r,i) => ({source:r.source, bytes:m.additional_bytes[i],
      sha256:r.sha256, in_primary64:false, verification_method:m.verification_method}));
    doc.sources = common.concat(extra).sort((a,b) => a.source < b.source ? -1 : a.source > b.source ? 1 : 0);
    doc.checks.splice(m.label_position, 0, ...doc.sources.map(r => ({label:m.check_prefix + r.source, passed:true})));
  } else {
    const files = await listBlobs(m.source_directory_tree);
    const chosen = m.original_dispatch_file_ordinals.map(i => files[i]);
    if (m.label_position !== undefined) {
      doc.checks.splice(m.label_position, 0, ...chosen.map(r => m.check_prefix + m.source_directory + '/' + r.path));
    } else {
      for (const r of chosen) {
        const s = await readDigest(r);
        doc.actual_dispatch_source_payloads.push({file:m.source_directory + '/' + r.path, bytes:r.size, sha256:s});
      }
    }
  }
  return JSON.stringify(doc) + '\n';
}

const raw = Buffer.from(await restore(input,readJson,readDigest,listBlobs));
const identity = digest('sha1',Buffer.concat([Buffer.from('blob ' + raw.length + '\0'),raw]));
if (raw.length !== original.bytes || digest('sha256',raw) !== original.sha256 || identity !== original.git_blob_sha) {
  throw Error('Complete original receipt mismatch');
}
process.stdout.write(raw);
