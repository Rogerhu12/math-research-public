// Recreate an ended clerical source-inventory table using Git directory metadata only.
import fs from 'node:fs';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';
const receipt=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const key=Object.keys(receipt).find(k=>receipt[k]?.format==='historical-directory-sizes-and-literal-sha256-v1');
if (!key) throw new Error('Historical inventory representation absent');
const shared=receipt[key];
const run=(...args)=>execFileSync('git',args,{maxBuffer:16_000_000});
const tables=shared.directories.map(([declared,path])=>{
  const out=run('ls-tree','-z',shared.commit+':'+path).toString();
  return out.split('\0').filter(Boolean).map(line=>{
    const i=line.indexOf('\t');
    const [,type,git]=line.slice(0,i).trim().split(/\s+/);
    return {type,git,path:declared+'/'+line.slice(i+1)};
  }).filter(x=>x.type==='blob').sort((a,b)=>Buffer.compare(Buffer.from(a.path),Buffer.from(b.path)));
});
receipt[key]=shared.rows.map(row=>{
  if (typeof row[0]==='string') return row;
  const [dir,index,size,sha]=row,item=tables[dir]?.[index];
  if (!item || !/^[a-f0-9]{64}$/.test(sha)) throw new Error('Historical row differs');
  return [item.path,size,sha,item.git];
});
const bytes=Buffer.from(JSON.stringify(receipt,null,2)+'\n'), id=shared.original;
const sha=crypto.createHash('sha256').update(bytes).digest('hex');
const git=crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
if (bytes.length!==id.bytes || sha!==id.sha256 || git!==id.git_blob_sha) throw new Error('Whole original differs');
process.stdout.write(bytes);
