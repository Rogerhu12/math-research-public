import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';

function verify(data, identity) {
  const sha = createHash('sha256').update(data).digest('hex');
  const oid = createHash('sha1').update('blob ' + data.length + '\0').update(data).digest('hex');
  if (data.length !== identity.bytes || sha !== identity.sha256 || oid !== identity.git_blob_sha)
    throw Error('Source identity mismatch for ' + identity.path);
}

const path = process.argv[2];
const input = readFileSync(path, 'utf8');
const document = JSON.parse(input);
const entries = Object.values(document).filter(x => x?.archived_role_dictionary);
if (entries.length !== 1) throw Error('Expected one original role dictionary');
const holder = entries[0], plan = holder.archived_role_dictionary;
const source = execFileSync('git', ['cat-file', 'blob', plan.source.git_blob_sha]);
verify(source, plan.source);
const shared = Object.entries(JSON.parse(source)[plan.source_key]);
const roles = Object.fromEntries(plan.ordered_rows.map(x => Number.isInteger(x) ? shared[x] : x));
const oldToken = JSON.stringify(holder);
if (input.split(oldToken).length !== 2) throw Error('Ambiguous replacement of ' + plan.target_key);
const out = Buffer.from(input.replace(oldToken, () => JSON.stringify(roles)), 'utf8');
verify(out, plan.original);
process.stdout.write(out);
