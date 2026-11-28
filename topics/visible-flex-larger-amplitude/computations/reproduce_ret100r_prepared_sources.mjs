import { createHash } from 'node:crypto';
import { mkdir, readFile, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

export function restoreSource(parent, spans) {
  const output = [];
  for (const span of spans) {
    if (typeof span === 'string') {
      output.push(span);
    } else {
      const [start, count] = span;
      if (!Array.isArray(span) || span.length !== 2 || !Number.isSafeInteger(start) ||
          !Number.isSafeInteger(count) || count <= 0 || start < 0 || start + count > parent.length) {
        throw new Error('Invalid whole-parent text span');
      }
      output.push(parent.slice(start, start + count));
    }
  }
  return output.join('');
}

function verify(bytes, row) {
  const [, size, sha256, git] = row;
  const exact = createHash('sha256').update(bytes).digest('hex');
  const blob = createHash('sha1').update('blob ' + bytes.length + '\0').update(bytes).digest('hex');
  if (bytes.length !== size || exact !== sha256 || blob !== git) {
    throw new Error('Whole file identity mismatch: ' + row[0]);
  }
}

function located(root, name) {
  const p = path.resolve(root, name);
  if (!p.startsWith(root + path.sep)) throw new Error('Path escapes its source tree');
  return p;
}

async function run(argv) {
  const [rootArg, outArg] = argv;
  if (argv.length !== 2) throw new Error('usage: node reproduce_ret100r_prepared_sources.mjs TOPIC_DIR OUTPUT_TOPIC_DIR');
  const root = path.resolve(rootArg);
  const output = path.resolve(outArg);
  const manifest = JSON.parse(await readFile(path.join(root, 'computations/ret100r-closed-prepared-source-recovery.json'), 'utf8'));
  let count = 0;
  for (const doc of manifest.complete_source_patch_documents) {
    const bytes = await readFile(located(root, doc[0]));
    verify(bytes, doc);
    const group = JSON.parse(bytes.toString('utf8'));
    for (const item of group.complete_sources) {
      const bytes = await readFile(located(root, item.parent[0]));
      verify(bytes, item.parent);
      const target = Buffer.from(restoreSource(bytes.toString('utf8'), item.text_spans), 'utf8');
      verify(target, item.target);
      const dest = located(output, item.target[0]);
      await mkdir(path.dirname(dest), { recursive: true });
      try {
        await writeFile(dest, target, { flag: 'wx' });
      } catch (error) {
        if (error.code !== 'EEXIST') throw error;
        verify(await readFile(dest), item.target);
      }
      count += 1;
    }
  }
  if (count !== manifest.original_files.length) throw new Error('Incomplete set of recovered sources');
  process.stdout.write(JSON.stringify({ reconstructed_whole_files: count }) + '\n');
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  await run(process.argv.slice(2));
}
