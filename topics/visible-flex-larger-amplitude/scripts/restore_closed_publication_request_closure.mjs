// Recover a finished publication catalog from its original, separately tracked worker request.
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {readFileSync} from 'node:fs';

const doc = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const rule = doc.original_publication_request_members;
const git = (...args) => execFileSync('git', args, {maxBuffer: 100000});
const digest = (name, bytes) => createHash(name).update(bytes).digest('hex');
function verify(bytes, id) {
  const blob = createHash('sha1').update('blob ' + bytes.length + '\0').update(bytes).digest('hex');
  if (bytes.length !== id.bytes || digest('sha256', bytes) !== id.sha256 || blob !== id.git_blob_sha)
    throw Error('Complete historical publication bytes differ');
}
const source = doc.request;
const object = rule.original_trigger + ':' + source.path;
if (source.bytes >= 100000 || git('rev-parse', object).toString().trim() !== source.git_blob_sha)
  throw Error('Original request tree entry differs');
const raw = git('cat-file', 'blob', object);
verify(raw, source);
const request = JSON.parse(raw);
for (const [destination, key, form] of rule.members) {
  if (doc[destination].request_member !== key) throw Error('Unexpected request member at ' + destination);
  const part = request[key];
  if (form === 'ordered roles') doc[destination] = Object.values(part).flat(Infinity);
  else if (form === 'verbatim') doc[destination] = part;
  else throw Error('Unknown original field layout');
}
delete doc.original_publication_request_members;
const output = Buffer.from(JSON.stringify(doc, null, rule.indent) + '\n');
verify(output, rule.original);
process.stdout.write(output);
