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

if (d.historical_commit_and_directory_rows) {
  const packed=d.historical_commit_and_directory_rows;
  if (packed.format!=='matched-original-publication-metadata-v1') throw Error('Unknown publication representation');
  const git=(...args)=>execFileSync('git',args,{maxBuffer:16000000}).toString();
  const root='topics/visible-flex-larger-amplitude/';
  d.original_source_publications=d.original_source_publications.map(([commit,context,history,rows])=>{
    const raw=git('cat-file','commit',commit);
    const at=raw.indexOf('\n\n'),head=raw.slice(0,at).split('\n');
    const parents=head.filter(x=>x.startsWith('parent ')).map(x=>x.slice(7));
    const when=head.find(x=>x.startsWith('committer '))?.match(/ (\d+) [+-]\d{4}$/);
    if(at<0||parents.length!==1||!when)throw Error('Historical release commit differs');
    const date=new Date(Number(when[1])*1000).toISOString().replace('.000Z','Z');
    const title=raw.slice(at+2).split('\n',1)[0];
    const tree=git('rev-parse',commit+':'+root+'scripts/resume_20261126').trim();
    const directories=new Map;
    const companions=rows.map(([group,index,size,sha,disposition,status,mentions,...queue])=>{
      const name=['computations','notes'][group];
      if(!name)throw Error('Unknown original companion directory');
      if(!directories.has(name)){
        const tree=git('rev-parse',commit+':'+root+name).trim();
        const list=git('ls-tree','-z',tree).split('\0').filter(Boolean).map(line=>{
          const at=line.indexOf('\t'),[,type,oid]=line.slice(0,at).split(' ');
          return {name:line.slice(at+1),type,oid};
        }).filter(x=>x.type==='blob').sort((a,b)=>Buffer.compare(Buffer.from(a.name),Buffer.from(b.name)));
        directories.set(name,{tree,list});
      }
      const dir=directories.get(name),file=dir.list[index];
      if(!file||queue.length>1)throw Error('Missing historical companion');
      const entry={identity:[name+'/'+file.name,size,sha,file.oid],tree:dir.tree,disposition,
        document_declared_status:status,literal_run_mentions:mentions};
      if(queue.length)entry.queue_step_ids_and_script=queue[0];
      return entry;
    });
    return {commit,parent:parents[0],at:date,title,source_directory_tree:tree,
      closed_historical_context:context,history,companion_documents:companions};
  });
  delete d.historical_commit_and_directory_rows;
  verify(Buffer.from(JSON.stringify(d)+'\n'),packed.previous);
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
