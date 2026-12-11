'use strict';
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const digest = value => crypto.createHash('sha256').update(value).digest('hex');
function restore(caller, base, baseSHA, sourceSHA, edits) {
  let root = path.dirname(path.resolve(caller));
  while (path.basename(root) !== 'visible-flex-larger-amplitude') {
    const parent = path.dirname(root);
    if (parent === root) throw new Error('Topic root absent');
    root = parent;
  }
  const basePath = path.resolve(root, base);
  if (!basePath.startsWith(root + path.sep)) throw new Error('Invalid base path');
  const data = fs.readFileSync(basePath);
  if (digest(data) !== baseSHA) throw new Error('Base source digest changed');
  const lines = data.toString('utf8').match(/[^\n]*\n|[^\n]+$/g) || [];
  for (const [first, last, replacement] of edits.slice().reverse()) {
    lines.splice(first, last - first, ...replacement);
  }
  const source = lines.join('');
  if (digest(Buffer.from(source)) !== sourceSHA) throw new Error('Original source digest changed');
  return source;
}
module.exports = {restore};
