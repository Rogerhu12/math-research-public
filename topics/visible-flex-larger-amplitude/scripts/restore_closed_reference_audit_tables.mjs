#!/usr/bin/env node
// Reproduce the printed November 16 documentary audit tables from their pinned UTF-8 files.
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';
import {readFileSync} from 'node:fs';

const file = process.argv[2];
const source = readFileSync(file, 'utf8');
const marker = source.match(/^<!-- Closed source-address audit ([JTF]) (\d+) ([0-9a-f]{64}) -->\n[^\n]+\n/m);
if (!marker) throw new Error('Missing original paper identity');
const [, mode, length, originalHash] = marker;
let paper = source.replace(marker[0], '');
const patternSection = paper.split(/(?=^## )/m).find(s => s.startsWith(mode === 'F' ? '## 8.' : '## 7.'));
const patterns = [];
const count = mode === 'F' ? 16 : 15;
for (const line of patternSection.split('\n')) {
  const row = line.match(/^\| (\d+) \| `?([^|`]+?)`? \|/);
  if (row && Number(row[1]) === patterns.length && patterns.length < count) patterns.push(row[2]);
}
if (patterns.length !== count) throw new Error('Incomplete original search specification');
const revisions = {"F":"7af9e725e58983a740d3cb53c66b73166914e247","J":"71bdd520ca5427e2b619020d94560f6534f5fcfc","T":"439d4f63a4e60e831f4655c27704fca081db2e09"};
const identity = /^\| F?(\d+) \| (?:<https:\/\/github\.com\/Rogerhu12\/math-research-public\/blob\/[0-9a-f]{40}\/)?(topics\/[^|> ]+)>? \| (\d+) \| `?([0-9a-f]{40}|=tree)`? \| `?([0-9a-f]{64}|=Git)`?/gm;
const section = paper.split(/(?=^## )/m).find(s => s.startsWith(mode === 'F' ? '## 7.' : '## 6.'));
const files = new Map();
for (const row of section.matchAll(identity)) {
  const [, id, path, size, git, digest] = row;
  const actualGit = git === '=tree' ? execFileSync('git', ['rev-parse', revisions[mode]+':'+path], {encoding:'utf8'}).trim() : git;
  files.set(Number(id), {path, size:Number(size), git:actualGit, digest});
}
const cache = new Map();
function originalFile(item) {
  if (!item || item.size >= 100000 || !/\.(md|py|json|sh|js|mjs|yml)$/.test(item.path)) throw new Error('Expected a known small historical text file');
  if (cache.has(item.git)) return cache.get(item.git);
  const raw = execFileSync('git', ['cat-file','blob',item.git], {maxBuffer:100000});
  const digest = createHash('sha256').update(raw).digest('hex');
  if (raw.length !== item.size || (item.digest !== '=Git' && item.digest !== digest)) throw new Error(item.path);
  const data = {raw, digest};
  cache.set(item.git, data);
  return data;
}
function addressTable(raw) {
  const records = [];
  let lineNumber = 0, byteStart = 0;
  for (const line of raw.toString('latin1').match(/[^\n]*\n|[^\n]+$/g) || []) {
    lineNumber++;
    const hits = [];
    for (const [index, word] of patterns.entries()) {
      const offsets = [];
      let next = 0;
      while (true) {
        const at = line.indexOf(word, next);
        if (at === -1) break;
        offsets.push(at);
        next = at + word.length;
      }
      if (offsets.length) hits.push([index,offsets]);
    }
    if (hits.length) records.push([lineNumber,byteStart,line.length,hits]);
    byteStart += line.length;
  }
  if (mode === 'J') return '```json\n' + JSON.stringify(records) + '\n```';
  const header = mode === 'F' ? '| 行号 | 原行 start byte | 整行 bytes | 全部 pattern offsets |' : 'representation=`tracked_file_bytes`。\n\n| 原行 | 行起点byte | line_bytes | 全部pattern出现位置 |';
  const lines = records.map(([line,offset,bytes,hits]) => {
    const text = hits.map(([i,x]) => (mode === 'F' ? 'P'+i+'@' : i+':') + JSON.stringify(x)).join('; ');
    return '| '+line+' | '+offset+' | '+bytes+' | '+text+' |';
  });
  return [header, '| --- | --- | --- | --- |', ...lines].join('\n');
}
paper = paper.replace(identity, (row, id, path, size, sha, digest) => {
  if (digest !== '=Git') return row;
  const item = files.get(Number(id));
  return row.replace('=tree', item.git).replace('=Git', originalFile(item).digest);
});
paper = paper.replace(/^\[原行地址 (\d+)\]$/gm, (_, id) => addressTable(originalFile(files.get(Number(id))).raw));
const bytes = Buffer.from(paper);
if (bytes.length !== Number(length) || createHash('sha256').update(bytes).digest('hex') !== originalHash) throw new Error('Original complete paper mismatch');
process.stdout.write(bytes);
