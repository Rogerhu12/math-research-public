// Restore the original label of each already literal immutable table link.
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const current = readFileSync(process.argv[2], 'utf8');
const match = current.match(/\n<!-- original table link labels (\{[^\n]+\}) -->\n$/);
if (!match) throw Error('No original table link information');
const binding = JSON.parse(match[1]);
const lines = current.slice(0,match.index).split('\n');
for (const i of binding.rows) {
  if (!lines[i].startsWith('|')) throw Error('Invalid source row');
  lines[i] = lines[i].replace(/<(https:\/\/github\.com\/Rogerhu12\/math-research-public\/blob\/[0-9a-f]{40}\/topics\/visible-flex-larger-amplitude\/[A-Za-z0-9_./-]+)>/g, (original,url) => {
    if (!url.startsWith(binding.prefix)) throw Error('Wrong immutable URL');
    return '[' + url.slice(binding.prefix.length) + '](' + url + ')';
  });
}
const out = Buffer.from(lines.join('\n'));
if (out.length !== binding.bytes || createHash('sha256').update(out).digest('hex') !== binding.sha256) throw Error('Original Markdown differs');
process.stdout.write(out);
