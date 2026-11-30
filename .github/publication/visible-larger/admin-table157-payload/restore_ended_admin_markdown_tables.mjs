// Restore only duplicate administrative identity tables; never execute their sources.
import fs from 'node:fs';
import {execFileSync} from 'node:child_process';
import {createHash} from 'node:crypto';
const hash=(type,b)=>createHash(type).update(b).digest('hex');
function check(b,r){
 if(b.length!==r.bytes||hash('sha256',b)!==r.sha256||hash('sha1',Buffer.concat([Buffer.from('blob '+b.length+'\0'),b]))!==r.git_blob_sha)throw Error('Complete original identity differs');
}
function renderTable(t,sources){
 const get=(v,p)=>p.reduce((a,k)=>a[k],v);
 let rows=[];
 if(t.items) rows=t.items.map(p=>({value:get(sources[p[0]],p.slice(1))}));
 else for(const g of t.groups){const v=get(sources[g[0]],g.slice(1));rows.push(...(Array.isArray(v)?v.map(value=>({value})):Object.entries(v).map(([key,value])=>({key,value}))));}
 if(t.select) rows=t.select.map(i=>rows[i]);
 return t.header+rows.map((entry,i)=>t.row.replace(/\{([A-Za-z0-9_.$]+)(?::(relative|base|commas|known))?\}/g,(_,key,op)=>{
  let v=key==='$n'?i+1:key==='$key'?entry.key:key==='$label'?t.labels[i]:get(entry.value,key.split('.'));
  if(op==='known')return v===null?'null':'known';
  if(typeof v!=='string'&&typeof v!=='number')throw Error('Expected an exact metadata field: '+key);
  v=String(v);
  if(op==='relative'){const p='topics/visible-flex-larger-amplitude/';if(!v.startsWith(p))throw Error('Original topic path differs');v=v.slice(p.length);}
  if(op==='base')v=v.split('/').pop();
  if(op==='commas')v=v.replace(/\B(?=(\d{3})+(?!\d))/g,',');
  return v;
 })).join('');
}
const file=process.argv[2];
if(!(fs.statSync(file).size<100000))throw Error('Expected a complete small Markdown file');
const raw=fs.readFileSync(file,'utf8'),begin='\n<!-- ended-admin-table-bindings ',at=raw.lastIndexOf(begin);
if(at<0||!raw.endsWith(' -->\n'))throw Error('Missing exact administrative binding');
const binding=JSON.parse(raw.slice(at+begin.length,-5));
if(binding.schema!=='ended-admin-identity-tables-v1')throw Error('Wrong administrative schema');
const sources=binding.sources.map(r=>{
 if(!(r.bytes>0&&r.bytes<100000))throw Error('Original source size out of scope');
 const size=Number(execFileSync('git',['cat-file','-s',r.git_blob_sha],{encoding:'utf8'}).trim());
 if(size!==r.bytes)throw Error('Original source metadata differs');
 const b=execFileSync('git',['cat-file','blob',r.git_blob_sha],{maxBuffer:100000});
 check(b,r);
 return JSON.parse(b.toString('utf8'));
});
let body=raw.slice(0,at);
binding.tables.forEach((t,i)=>{
 const re=new RegExp('<!-- ended-admin-table '+i+' -->\\n[^\\n]*\\n','g'),m=[...body.matchAll(re)];
 if(m.length!==1)throw Error('Table marker must occur exactly once');
 body=body.replace(re,()=>renderTable(t,sources));
});
const restored=Buffer.from(body);
check(restored,binding.original);
process.stdout.write(restored);
