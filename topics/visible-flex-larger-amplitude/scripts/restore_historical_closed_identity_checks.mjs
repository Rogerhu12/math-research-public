import {originalInventoryRows} from './closed_scope_directory_members.mjs';
import {readFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';

const doc=JSON.parse(readFileSync(process.argv[2],'utf8'));
const key=Object.keys(doc).find(k=>doc[k] && doc[k].historical_tree_rows);
const ref=doc[key].historical_tree_rows;
const directories=ref.directories.map(([dir,tree,rootpath])=>{
  const actual=execFileSync('git',['rev-parse',ref.commit+':'+rootpath],{encoding:'utf8'}).trim();
  if(actual!==tree)throw Error('Historical directory identity differs: '+dir);
  const raw=execFileSync('git',['ls-tree','-z',tree],{encoding:'utf8',maxBuffer:16000000});
  const files=[];
  for(const entry of raw.split('\0')){
    if(!entry)continue;
    const tab=entry.indexOf('\t'),head=entry.slice(0,tab).split(' ');
    if(head[1]==='blob')files.push([entry.slice(tab+1),head[2]]);
  }
  files.sort((a,b)=>Buffer.compare(Buffer.from(a[0]),Buffer.from(b[0])));
  return files;
});
const rangeSpec = ref.directory_index_and_bytes;
ref.directory_index_and_bytes = originalInventoryRows(rangeSpec, directories);
if (process.argv[3] === '--prior-directory-ranges') {
  const old = Buffer.from(JSON.stringify(doc)+'\n');
  if (!rangeSpec.prior_sha256 || createHash('sha256').update(old).digest('hex')!==rangeSpec.prior_sha256) throw Error('Preceding complete inventory differs');
  process.stdout.write(old);
  process.exit(0);
}
doc[key]=ref.directory_index_and_bytes.map(row=>{
  const [d,i,size,sourceSha]=row;
  if(typeof d==="string")return row;
  const [name,sha]=directories[d][i];
  const path=ref.directories[d][0]+'/'+name;
  return sourceSha===undefined?[path,size,sha]:[path,size,sourceSha,sha];
});
const raw=Buffer.from(JSON.stringify(doc)+'\n'),id=ref.original;
const hash=(name)=>createHash(name);
if(raw.length!==id.bytes||hash('sha256').update(raw).digest('hex')!==id.sha256||
   hash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex')!==id.git_blob_sha)
  throw Error('Complete historical inventory differs');
process.stdout.write(raw);
