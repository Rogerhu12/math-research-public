// Restore exact historical audit fields from complete immutable public JSON documents.
import fs from 'node:fs';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {restoreCompletedAdministrativeSharing} from './completed_administrative_sharing.mjs';
const doc = restoreCompletedAdministrativeSharing(JSON.parse(fs.readFileSync(process.argv[2], 'utf8')));
const binding = doc.original_public_audit_sources;
const git = (...args) => execFileSync('git', args, {maxBuffer: 100000});
const digest = (algorithm, bytes) => crypto.createHash(algorithm).update(bytes).digest('hex');
const sources = binding.sources.map(([commit,path,size,blob,sha]) => {
  const candidate = commit + ':' + path;
  if (size >= 100000 || git('rev-parse', candidate).toString().trim() !== blob ||
      Number(git('cat-file', '-s', candidate)) !== size) throw new Error('Historical source metadata mismatch');
  const bytes = git('cat-file', 'blob', candidate);
  if (bytes.length !== size || digest('sha256', bytes) !== sha) throw new Error('Historical source SHA256 mismatch');
  return JSON.parse(bytes);
});
const get = (root, parts) => parts.reduce((value, key) => value[key], root);
for (const [index, [place,role,sourcePath,keys]] of binding.members.entries()) {
  const parent = get(doc, place.slice(0,-1)), key = place.at(-1), current = parent[key];
  if (current.original_public_audit_member !== index) throw new Error('Unbound audit field');
  const original = get(sources[role], sourcePath);
  if (!keys) {parent[key] = original; continue;}
  const overrides = current.literal_fields || {};
  parent[key] = Object.fromEntries(keys.map(k => [k, Object.hasOwn(overrides,k) ? overrides[k] : original[k]]));
}
delete doc.original_public_audit_sources;
const bytes = Buffer.from(JSON.stringify(doc) + '\n');
const [size,sha,blob] = binding.whole_original;
const oid = digest('sha1', Buffer.concat([Buffer.from('blob ' + bytes.length + '\0'),bytes]));
if (bytes.length !== size || digest('sha256',bytes) !== sha || oid !== blob) throw new Error('Complete original audit identity mismatch');
process.stdout.write(bytes);
