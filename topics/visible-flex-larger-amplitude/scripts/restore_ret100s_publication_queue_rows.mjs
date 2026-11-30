import {readFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';
import {basename,dirname,join} from 'node:path';
const input=process.argv[2],d=JSON.parse(readFileSync(input,'utf8'));
const manifest=JSON.parse(readFileSync(join(dirname(input),'ret100s-historical-physical-source-recovery.json'),'utf8'));
const original=manifest.first_exact_publication_and_companion_documents.find(r=>basename(r[0])===basename(input));
function verify(raw,id) {
  const s=createHash('sha256').update(raw).digest('hex');
  const h=createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex');
  if(!id||raw.length!==id[1]||s!==id[2]||h!==id[3])throw Error('Whole original identity differs');
}
for(const group of d.original_source_publications){
  for(const row of group.companion_documents){
    if(row.queue_step_ids_and_script?.project_original_steps!=='id,script')continue;
    const id=row.identity;
    if(id[1]>=100000)throw Error('Expected an original small whole text');
    const raw=execFileSync('git',['cat-file','blob',id[3]],{maxBuffer:100000});
    verify(raw,id);
    row.queue_step_ids_and_script=JSON.parse(raw).steps.map(s=>[s.id,s.script]);
  }
}
if(d.restoration_reader)delete d.restoration_reader;
const restored=Buffer.from(JSON.stringify(d)+'\n');
verify(restored,original);
process.stdout.write(restored);
