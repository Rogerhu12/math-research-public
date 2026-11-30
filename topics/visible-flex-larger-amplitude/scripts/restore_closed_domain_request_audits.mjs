// Expand the recorded fields of the concluded November 27 eight-manifest administrative review.
import {readFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';
const doc = JSON.parse(readFileSync(process.argv[2], 'utf8'));
const binding = doc.closed_domain_request_audit;
const sha = (algorithm, x) => createHash(algorithm).update(x).digest('hex');
const git = (...a) => execFileSync('git', a, {maxBuffer: 100000});
for (const [i, source] of binding.requests.entries()) {
  const target = doc.objects[i];
  const path = doc.restore_commit + ':' + binding.topic + target.request_path;
  if (source.bytes >= 100000 || Number(git('cat-file','-s',path)) !== source.bytes ||
      git('rev-parse',path).toString().trim() !== source.blob) throw Error('Original request metadata differs');
  const bytes = git('cat-file','blob',path);
  if (sha('sha256',bytes) !== target.request_sha256) throw Error('Original request bytes differ');
  const request = JSON.parse(bytes);
  target.original_complete_request_identity = request;
  function expand(list, project) {
    return list.map(value => Number.isInteger(value) ? project(request.verified_sources[value]) : value);
  }
  target.producer_source_checks = expand(target.producer_source_checks.source_rows,
    s => ({name:s.file,exists:true,bytes:s.bytes,sha256_matches:true}));
  target.root_full_small_source_identity_checks = expand(target.root_full_small_source_identity_checks.source_rows,
    s => ({path:'computations/'+s.file,original_sha256:s.sha256,current_bytes:s.bytes,current_sha256:s.sha256,current_matches_original:true}));
}
delete doc.closed_domain_request_audit;
const out = Buffer.from(JSON.stringify(doc) + '\n');
const blob = sha('sha1',Buffer.concat([Buffer.from('blob '+out.length+'\0'),out]));
if (out.length !== binding.bytes || sha('sha256',out) !== binding.sha256 || blob !== binding.git_blob_sha) throw Error('Whole original historical audit differs');
process.stdout.write(out);
