import { createHash } from 'node:crypto';
import { link, mkdir, mkdtemp, readFile, rm, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

import { restoreSource } from './reproduce_ret100r_prepared_sources.mjs';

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
  if (argv.length !== 2) throw new Error('usage: node reproduce_ret100s_historical_sources.mjs TOPIC_DIR OUTPUT_TOPIC_DIR');
  const root = path.resolve(rootArg);
  const output = path.resolve(outArg);
  const manifest = JSON.parse(await readFile(path.join(root, 'computations/ret100s-historical-physical-source-recovery.json'), 'utf8'));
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
      const work = await mkdtemp(path.join(path.dirname(dest), '.ret100-recovery-'));
      try {
        const complete = path.join(work, 'complete');
        await writeFile(complete, target, { flag: 'wx' });
        try {
          await link(complete, dest);
        } catch (error) {
          if (error.code !== 'EEXIST') throw error;
          verify(await readFile(dest), item.target);
        }
      } finally {
        await rm(work, { recursive: true, force: true });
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
