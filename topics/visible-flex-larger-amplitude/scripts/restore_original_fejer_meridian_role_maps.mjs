/** Restore a completed administrative source catalog from its retained parameter maps. */
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';

function verify(bytes, expected) {
  const sha = createHash('sha256').update(bytes).digest('hex');
  const git = createHash('sha1')
    .update(Buffer.from('blob ' + bytes.length + '\0'))
    .update(bytes).digest('hex');
  if (bytes.length !== expected.bytes || sha !== expected.sha256 ||
      git !== expected.git_blob_sha) throw Error('Source identity mismatch: ' + expected.path);
}

const doc = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const sources = doc.source_sharing.sources.map(source => {
  const bytes = execFileSync('git', ['cat-file', 'blob', source.git_blob_sha]);
  verify(bytes, source);
  return JSON.parse(bytes);
});
const restored = {};
for (const [name, value] of Object.entries(doc.original_fields)) {
  const map = doc.source_sharing.maps[name];
  if (map === undefined) {
    restored[name] = value;
    continue;
  }
  const base = sources[map.source_index][map.source_key];
  const omitted = new Set(map.omit_keys);
  const result = {};
  for (const key of Object.keys(base)) {
    if (!omitted.has(key)) result[key] = Object.hasOwn(value, key) ? value[key] : base[key];
  }
  restored[name] = result;
}
const bytes = Buffer.from(JSON.stringify(restored) + '\n');
verify(bytes, doc.source_sharing.original);
process.stdout.write(bytes);
