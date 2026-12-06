import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { mkdir, readFile, writeFile } from 'node:fs/promises';
import { dirname, resolve } from 'node:path';

const [sourceRoot, recordPath, destinationRoot] = process.argv.slice(2);
assert.ok(sourceRoot && recordPath && destinationRoot, 'Expected source directory, layout record, and separate output directory');
assert.notEqual(resolve(sourceRoot), resolve(destinationRoot), 'Use a separate output directory');
const record = JSON.parse(await readFile(recordPath, 'utf8'));
const sha256 = (bytes) => createHash('sha256').update(bytes).digest('hex');
const gitBlob = (bytes) => createHash('sha1').update('blob ' + bytes.length + '\0').update(bytes).digest('hex');

function compact(bytes) {
  const out = [];
  let quoted = false;
  let escaped = false;
  for (const byte of bytes) {
    if (quoted) {
      out.push(byte);
      if (escaped) {
        escaped = false;
      } else if (byte === 92) {
        escaped = true;
      } else if (byte === 34) {
        quoted = false;
      }
    } else if (byte === 34) {
      out.push(byte);
      quoted = true;
    } else if (byte !== 32 && byte !== 10 && byte !== 13 && byte !== 9) {
      out.push(byte);
    }
  }
  assert.equal(quoted, false);
  return Buffer.from([...out, 10]);
}

async function emit(relativePath, bytes) {
  const destination = resolve(destinationRoot, relativePath);
  await mkdir(dirname(destination), { recursive: true });
  await writeFile(destination, bytes);
}

const originalLoader = await readFile(resolve(sourceRoot, record.loader.path));
assert.equal(sha256(originalLoader), record.loader.old_sha256);
assert.equal(gitBlob(originalLoader), record.loader.old_git);
let loader = originalLoader.toString('utf8');
let before = 0;
let after = 0;
for (const item of record.registries) {
  const bytes = await readFile(resolve(sourceRoot, item.path));
  assert.equal(bytes.length, item.old_bytes);
  assert.equal(sha256(bytes), item.old_sha256);
  assert.equal(gitBlob(bytes), item.old_git);
  const result = compact(bytes);
  assert.deepEqual(JSON.parse(result), JSON.parse(bytes));
  assert.deepEqual(compact(result), result);
  assert.equal(result.length, item.new_bytes);
  assert.equal(sha256(result), item.new_sha256);
  assert.equal(gitBlob(result), item.new_git);
  if (item.loader_checks_digest) {
    assert.equal(loader.split(item.old_sha256).length, 2);
    loader = loader.replace(item.old_sha256, item.new_sha256);
  } else {
    assert.equal(loader.includes(item.old_sha256), false);
  }
  await emit(item.path, result);
  before += bytes.length;
  after += result.length;
}
assert.equal(before, record.old_total_bytes);
assert.equal(after, record.new_total_bytes);
assert.equal(before - after, record.net_saved_bytes);
const newLoader = Buffer.from(loader);
assert.equal(newLoader.length, record.loader.bytes);
assert.equal(sha256(newLoader), record.loader.new_sha256);
assert.equal(gitBlob(newLoader), record.loader.new_git);
await emit(record.loader.path, newLoader);
