import {readFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';

function expand(doc, read) {
  const ref = doc.original_static_readback;
  const sources = ref.sources.map(read);
  for (const [field, index] of Object.entries(ref.whole_fields || {})) {
    doc[field] = sources[index];
  }
  if (ref.check_prefix) {
    const {source, prefix, expected_passed} = ref.check_prefix;
    const rows = sources[source].source_checks.map(row => ({
      check: prefix + row.file, passed: expected_passed
    }));
    doc.checks = rows.concat(doc.checks);
  }
  if (ref.file_origins) {
    const origins = ref.file_origins.flatMap(([n, origin]) => Array(n).fill(origin));
    const original = sources[ref.source_table].source_checks;
    if (origins.length !== original.length) throw Error('Source count differs');
    doc.actual_git_sources = original.map(({file, bytes, sha256}, index) => ({
      file, bytes, sha256, origin: origins[index]
    }));
    doc.frozen_files = ref.frozen_sources.flatMap(index => {
      const {directory, files} = sources[index];
      return files.map(row => ({directory, ...row}));
    });
  }
  delete doc.original_static_readback;
  return JSON.stringify(doc) + '\n';
}

const doc = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const {
  source_commit: commit, original: expected
} = doc.original_static_readback;
const hash = (algorithm, bytes) => createHash(algorithm).update(bytes).digest('hex');
function matches(bytes, expected) {
  const whole = Buffer.concat([Buffer.from('blob ' + bytes.length + '\0'), bytes]);
  return bytes.length === expected.bytes && hash('sha256', bytes) === expected.sha256 &&
    hash('sha1', whole) === expected.git_blob_sha;
}
const expanded = Buffer.from(expand(doc, descriptor => {
  const data = execFileSync('git', ['show', commit + ':' + descriptor.path]);
  if (!matches(data, descriptor)) throw Error('Source identity differs: ' + descriptor.path);
  return JSON.parse(data);
}));
if (!matches(expanded, expected)) throw Error('Original complete readback identity differs');
process.stdout.write(expanded);
