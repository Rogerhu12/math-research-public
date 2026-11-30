// Restore only a completed root-publication removal list in its original documentary ledger.
import fs from 'node:fs';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';

const doc = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const meta = doc.delete_entries;
const git = (...args) => execFileSync('git', args, {maxBuffer: 1_000_000});
const digest = (algorithm, value) => crypto.createHash(algorithm).update(value).digest('hex');
const names = git('diff-tree', '--no-commit-id', '-r', '--no-renames', '--diff-filter=D', '--name-only', '-z',
                  meta.parent, meta.publication, '--', meta.topic).toString().split('\0').filter(Boolean).sort();
if (names.length !== meta.original_row_count) throw new Error('Historical deletion scope mismatch');
doc.delete_entries = meta.original_row_order.map(i => {
  const path = names[i], name = meta.parent + ':' + path;
  if (!path || !path.endsWith('.json')) throw new Error('Invalid original generated document');
  const size = Number(git('cat-file', '-s', name));
  if (!Number.isInteger(size) || size < 1 || size >= 100000) throw new Error('Unexpected historical document size');
  const raw = git('cat-file', 'blob', name);
  const version = git('rev-parse', name).toString().trim();
  const sha256 = digest('sha256', raw);
  if (raw.length !== size) throw new Error('Incomplete historical document');
  const original = {path, bytes:size, git_blob_sha:version, sha256, expected_old_bytes:size,
                    expected_old_git_blob_sha:version, expected_old_sha256:sha256, ...meta.original_constant_fields};
  return Object.fromEntries(meta.original_field_order.map(key => [key, original[key]]));
});
const restored = Buffer.from(JSON.stringify(doc) + '\n');
const oid = digest('sha1', Buffer.concat([Buffer.from('blob ' + restored.length + '\0'), restored]));
const [bytes, sha256, gitBlob] = meta.original_ledger;
if (restored.length !== bytes || digest('sha256', restored) !== sha256 || oid !== gitBlob) {
  throw new Error('Whole original publication ledger mismatch');
}
process.stdout.write(restored);
