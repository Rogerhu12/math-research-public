// Exact whole-byte inverse of a completed administrative output-map projection.
import fs from 'node:fs';
import crypto from 'node:crypto';
const digest=(a,b)=>crypto.createHash(a).update(b).digest('hex');
function verify(raw,record) {
  const git=digest('sha1',Buffer.concat([Buffer.from('blob '+raw.length+'\0'),raw]));
  if (raw.length!==record.bytes || digest('sha256',raw)!==record.sha256 || git!==record.git_blob_sha) throw new Error('Complete original identity differs');
}
const doc=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const binding=doc.completed_administrative_output_projection;
if (!binding || binding.schema!=='exact-ended-administrative-output-map-projection-v1') throw new Error('Unknown administrative projection');
if (!process.argv[3] || fs.statSync(process.argv[3]).size!==binding.independent_original.bytes || binding.independent_original.bytes>=100000) throw new Error('Supply the complete independently pinned small classification JSON');
const raw=fs.readFileSync(process.argv[3]);
verify(raw,binding.independent_original);
const source=JSON.parse(raw);
for (const field of ['producer_by_run','method_recipes','rows']) {
  if (JSON.stringify(doc[field])!==JSON.stringify({ended_administrative_output_projection:field})) throw new Error('Changed projection marker');
}
const order=[...new Set(source.removable.flatMap(row=>[row[5][0],row[6][0]]).map(String))];
doc.producer_by_run=Object.fromEntries(order.map(run=>{
  const p=source.producers.find(row=>String(row[0])===run);
  return [run,[p[1],p[2],p[4],p[5],p[6]]];
}));
doc.method_recipes=source.recipes;
doc.rows=source.removable.map(row=>[row[0].slice(doc.paths_prefix.length),...row.slice(1,5),...row[5],...row[6].slice(0,7),row[6][7]||row[6][8]]);
delete doc.completed_administrative_output_projection;
const original=Buffer.from(JSON.stringify(doc)+'\n');
verify(original,binding.whole_original);
process.stdout.write(original);
