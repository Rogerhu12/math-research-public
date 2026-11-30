#!/usr/bin/env node
/** Restore a completed narrative retention ledger from its original formatter config and fixed whole notes.
 * node restore_ended_narrative_ledger.mjs REPRESENTED --repo REPOSITORY > ORIGINAL.json
 */
import {readFile} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
const sha = value => createHash('sha256').update(value).digest('hex');
const bytes = value => Buffer.byteLength(value);
const repo = process.argv[3] === '--repo' ? process.argv[4] : '.';
if (!process.argv[2] || ![3,5].includes(process.argv.length) || !repo) throw Error('Supply one represented ledger and optional --repo path');

function originalFile(spec, commit) {
  const body = execFileSync('git', ['-C',repo,'cat-file','blob',commit+':'+spec.path], {maxBuffer:100000});
  const blob = createHash('sha1').update('blob '+body.length+'\0').update(body).digest('hex');
  if (body.length !== spec.bytes || sha(body) !== spec.sha256 || blob !== spec.git_blob_sha)
    throw Error('Original input identity differs: '+spec.path);
  return body.toString('utf8');
}

function extractConfig(source) { const left = source.indexOf('const CONFIG='); const right = source.indexOf(';\nconst bytes=', left); if (left < 0 || right < 0) throw Error('Missing immutable original config'); return JSON.parse(source.slice(left + 'const CONFIG='.length, right)); }
function recoveredRow(c, original, layout, sha, bytes) {
  const re = /^\x60{3}json[ \t]*\r?\n([\s\S]*?)^\x60{3}[ \t]*(?:\r?\n|$)/gm;
  const blocks = Array.from(original.matchAll(re), (m, i) => {
    const first = original.slice(0, m.index).split('\n').length;
    const last = first + m[0].split('\n').length - 1 - (m[0].endsWith('\n') ? 1 : 0);
    return {ordinal:i+1, label:c.block_labels[i], first_line:first, last_line:last,
      fenced_bytes:bytes(m[0]), fenced_sha256:sha(m[0]), json_bytes:bytes(m[1]), json_sha256:sha(m[1])};
  });
  if (blocks.length !== c.block_labels.length) throw Error('Inconsistent block count');
  const prose = original.replace(re, '');
  const fields = {action:'replace_human_observation_narrative_only',note_id:c.note_id,run_label:c.run_label,
    original_complete_file:c.original, replacement_complete_file:c.expected_output,
    original_non_json_bytes:bytes(prose), original_non_json_sha256:sha(prose),
    all_original_non_json_segments_retained_verbatim:true,
    all_original_traceback_and_python_source_fences_retained_verbatim:true,
    complete_original_json_block_count:blocks.length,block_map:blocks,terminal_guide:c.terminal_text};
  return Object.fromEntries(layout.map(key => [key, fields[key]]));
}

const document = JSON.parse(await readFile(process.argv[2], 'utf8'));
const spec = document.replacement_entries;
if (spec.schema !== 'ended-administrative-narrative-replacement-rows-v1') throw Error('Use a represented historical ledger');
const code = originalFile(document.complete_text_reproducer.file, spec.original_administrative_commit);
const config = extractConfig(code);
document.replacement_entries = config.map(c =>
  recoveredRow(c, originalFile(c.original,c.original.restore_commit),spec.fields,sha,bytes));
const output = Buffer.from(JSON.stringify(document)+'\n');
const blob = createHash('sha1').update('blob '+output.length+'\0').update(output).digest('hex');
if (output.length !== spec.whole_original.bytes || sha(output) !== spec.whole_original.sha256 || blob !== spec.whole_original.git_blob_sha)
  throw Error('Whole original delivery differs');
process.stdout.write(output);
