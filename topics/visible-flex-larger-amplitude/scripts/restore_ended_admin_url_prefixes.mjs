// Restore only shared URLs in ended administrative identity tables; no scientific file is opened.
import fs from 'node:fs';
import crypto from 'node:crypto';
const file=process.argv[2],size=fs.statSync(file).size;
if(size>=100000)throw Error('Expected a complete small text file');
const raw=fs.readFileSync(file),text=raw.toString('utf8');
if(raw.length!==size||Buffer.byteLength(text)!==size)throw Error('Incomplete UTF-8 text');
const marker='\n<!-- ended-admin-url-bindings ',at=text.lastIndexOf(marker);
if(at<0||!text.endsWith(' -->\n'))throw Error('Missing URL binding');
const binding=JSON.parse(text.slice(at+marker.length,-5));
if(binding.schema!=='ended-admin-url-prefix-v1')throw Error('Wrong schema');
const digest=(name,value)=>crypto.createHash(name).update(value).digest('hex');
let paper=text.slice(0,at);
if(binding.links?.length){
 const intro=/\n<!-- ended-admin-url-directory -->\n[^\n]*\n<!-- \/ended-admin-url-directory -->\n/g;
 if([...paper.matchAll(intro)].length!==1)throw Error('Directory notice count');
 paper=paper.replace(intro,'');
 for(const t of binding.links){
  if(!/^H\d+$/.test(t.tag)||!/^https:\/\/github\.com\/Rogerhu12\/math-research-public\/blob\/[0-9a-f]{40}\/topics\/visible-flex-larger-amplitude\/$/.test(t.prefix))throw Error('Wrong identity prefix');
  let count=0;
  paper=paper.replace(new RegExp('\\x60'+t.tag+'/([A-Za-z0-9_./-]+)\\x60','g'),(_,path)=>{count++;return '<'+t.prefix+path+'>';});
  if(count!==t.count)throw Error('Source URL count');
 }
}
for(const [i,t]of binding.tables.entries()){
 if(!/^https:\/\/github\.com\/Rogerhu12\/math-research-public\/blob\/[0-9a-f]{40}\/topics\/visible-flex-larger-amplitude\/notes\/$/.test(t.prefix))throw Error('Wrong fixed original directory');
 const re=new RegExp('<!-- ended-admin-url-table '+i+' -->\\n[^\\n]*\\n([\\s\\S]*?)<!-- /ended-admin-url-table '+i+' -->\\n','g');
 const matches=[...paper.matchAll(re)];
 if(matches.length!==1)throw Error('Table marker count');
 let count=0;
 const table=matches[0][1].replace(/^\| \x60([A-Za-z0-9_.-]+\.md)\x60 \| (\d+) \| ([0-9a-f]{64}) \|$/gm,(_,name,bytes,sha)=>{
  count++;return '| <'+t.prefix+name+'> | '+bytes+' | '+sha+' |';
 });
 if(count!==t.rows||Buffer.byteLength(table)!==t.bytes||digest('sha256',table)!==t.sha256)throw Error('Original identity table differs');
 paper=paper.replace(matches[0][0],table);
}
const out=Buffer.from(paper),o=binding.original;
const git=digest('sha1',Buffer.concat([Buffer.from('blob '+out.length+'\0'),out]));
if(out.length!==o.bytes||digest('sha256',out)!==o.sha256||git!==o.git_blob_sha)throw Error('Whole original Markdown differs');
process.stdout.write(out);
