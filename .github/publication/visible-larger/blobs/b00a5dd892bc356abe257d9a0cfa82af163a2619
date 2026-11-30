// Restore only administrative file-identity copies; never apply reconstruction edits.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const digest=(kind,data)=>crypto.createHash(kind).update(data).digest('hex');
function check(raw,rec) {
  const git=digest('sha1',Buffer.concat([Buffer.from('blob '+raw.length+'\0'),raw]));
  if (raw.length!==rec.bytes || digest('sha256',raw)!==rec.sha256 || git!==rec.git_blob_sha) throw new Error('Original whole identity differs');
}
const file=process.argv[2],doc=JSON.parse(fs.readFileSync(file,'utf8'));
const binding=doc.ended_administrative_member_records;
if (!binding || binding.schema!=='original-independent-member-records-only-v1' ||
    JSON.stringify(doc.delete_entries)!==JSON.stringify({ended_administrative_member_records:true})) throw new Error('Administrative scope differs');
const originals=binding.source_artifact_indexes.map(index=>{
  const rec=doc.artifacts_excluding_this_manifest[index];
  const source=path.join(path.dirname(file),path.basename(rec.path));
  if (!(rec.bytes>0 && rec.bytes<100000) || fs.statSync(source).size!==rec.bytes) throw new Error('Original metadata differs');
  const raw=fs.readFileSync(source);
  check(raw,rec);
  return JSON.parse(raw);
});
doc.delete_entries=binding.members.map(([volume,member,canonical])=>({
  ...originals[volume].members[member].record,
  canonical_index:canonical,
  complete_delta_volume_index:volume
}));
delete doc.ended_administrative_member_records;
const raw=Buffer.from(JSON.stringify(doc)+'\n');
check(raw,binding.whole_original);
process.stdout.write(raw);
