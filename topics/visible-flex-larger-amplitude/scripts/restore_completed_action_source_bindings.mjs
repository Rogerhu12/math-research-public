// Reconstruct the original completed Actions source-binding audit on stdout.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';

if (process.argv.length !== 3) throw new Error('Pass one completed source-binding audit path.');
import {originalJobCatalog} from './restore_closed_run_job_catalogs.mjs';
const audit = JSON.parse(originalJobCatalog(fs.readFileSync(process.argv[2])));
const shared = audit.file_bindings;
if (shared.schema !== 'completed-source-paths-from-original-files-v1') throw new Error('Unexpected source-binding audit.');
const source = shared.original_source_manifest;
const ref = source.snapshot + ':' + source.path;
const invoke = (...args) => execFileSync('git', args);
if (invoke('rev-parse', ref).toString().trim() !== source.git_blob_sha ||
    Number(invoke('cat-file', '-s', ref)) !== source.bytes || source.bytes >= 100000) {
  throw new Error('Unexpected original source manifest identity.');
}
const canonical = invoke('cat-file', 'blob', ref);
const digest = (algorithm, bytes) => crypto.createHash(algorithm).update(bytes).digest('hex');
if (digest('sha256', canonical) !== source.sha256) throw new Error('Original source manifest SHA256 mismatch.');
const sources = JSON.parse(canonical).original_files;
const decode = (value, name) => {
  if (Array.isArray(value)) return value.map(item => decode(item, name));
  if (value && typeof value === 'object') {
    if (Object.keys(value).length === 1 && value.original_source_basename === true) return name;
    throw new Error('Unknown source name reference.');
  }
  return value;
};
audit.file_bindings = shared.ordered_associations.map(([requestOrRun, form], index) => [
  index, requestOrRun, ...decode(shared.original_request_member_paths[form], path.posix.basename(sources[index][0])),
]);
const raw = Buffer.from(JSON.stringify(audit) + '\n');
const old = shared.whole_original;
const git = digest('sha1', Buffer.concat([Buffer.from('blob ' + raw.length + '\0'), raw]));
if (raw.length !== old.bytes || digest('sha256', raw) !== old.sha256 || git !== old.git_blob_sha) {
  throw new Error('Original whole binding audit did not match its pinned identities.');
}
process.stdout.write(raw);
