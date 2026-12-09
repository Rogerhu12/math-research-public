import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {pathToFileURL} from 'node:url';
const root=process.env.LARGER_ADMIN_WORK,base=path.join(root,'repo/topics/visible-flex-larger-amplitude');
const read=p=>fs.readFileSync(p,'utf8'),write=(p,s)=>{fs.mkdirSync(path.dirname(p),{recursive:true});fs.writeFileSync(p,s);};
const hash=(b,kind='sha256')=>crypto.createHash(kind).update(b).digest('hex');
const blob=b=>hash(Buffer.concat([Buffer.from('blob '+b.length+'\0'),b]),'sha1');
const reader=read(path.join(root,'inline-reader.mjs'));
const decoder=reader.split('\n').slice(6,15).filter(x=>!x.startsWith('import ')).join('\n');
const unpack=Function(decoder+';return unpack;')();
const oldEncoded=(await import(pathToFileURL(path.join(base,'scripts/reviewed_whole_file_reference_records.mjs')).href)).wholeFileReferenceRecords;
const rows=unpack(oldEncoded),oldCount=rows.length,oldRowBytes=JSON.stringify(rows),map=new Map(rows.map((r,i)=>[JSON.stringify(r),i]));
function numbers(v){const a=[];for(let n of v){if(!Number.isSafeInteger(n)||n<0)throw Error('integer');do{const c=n%128;n=Math.floor(n/128);a.push(c+(n?128:0));}while(n);}return Buffer.from(a).toString('base64');}
function column(v){
 if(v.every(x=>x===v[0]))return['c',v[0],v.length];
 if(v.some(x=>x===null)){const groups=[[],[]],order=v.map(x=>{const k=x===null?0:1;groups[k].push(x);return k;});return['m',numbers(order),groups.map(column)];}
 if(v.every(x=>Number.isSafeInteger(x)&&x>=0))return['v',numbers(v)];
 if(v.every(x=>typeof x==='string'&&/^[0-9a-f]{64}$/.test(x)))return['h',32,Buffer.from(v.join(''),'hex').toString('base64')];
 if(v.every(x=>typeof x==='string'&&/^[0-9a-f]{40}$/.test(x)))return['h',20,Buffer.from(v.join(''),'hex').toString('base64')];
 if(v.every(x=>typeof x==='string')){const order=v.map((_,i)=>i).sort((a,b)=>v[a]<v[b]?-1:v[a]>v[b]?1:a-b),prefix=[],tails=[];let prev='';for(const i of order){let n=0;while(n<prev.length&&n<v[i].length&&prev[n]===v[i][n])n++;prefix.push(n);tails.push(v[i].slice(n));prev=v[i];}return['p',numbers(order),numbers(prefix),tails];}
 return['s',v];
}
function packed(v){const keys=['path','bytes','sha256','git_blob_sha'];return{inline_identity_columns:[keys,keys.map(k=>column(v.map(r=>r[k])))]};}
const candidateList=JSON.parse(read(path.join(root,'metadata-candidates.json')));
let sharedKey=null,emptyTable={inline_identity_columns:[['source','sha256'],[['s',[]],['s',[]]]]};
for(const e of candidateList){const p=path.join(base,'computations',e.path);if(fs.existsSync(p)){try{const tag=JSON.parse(read(p)).inline_whole_file_identity_projections;if(tag){sharedKey=tag.table.inline_shared_identity_columns;break;}}catch{}}}
if(!sharedKey)throw Error('missing existing shared-table key');
const identityKeys=['path','bytes','sha256','git_blob_sha'];
function identity(v){
 return typeof v.path==='string'&&v.path.length>3&&!/[#\n]/.test(v.path)&&/^[a-f0-9]{64}$/.test(v.sha256||'')&&
 (!Object.hasOwn(v,'bytes')||v.bytes===null||Number.isSafeInteger(v.bytes)&&v.bytes>=0)&&
 (!Object.hasOwn(v,'git_blob_sha')||v.git_blob_sha===null||/^[a-f0-9]{40}$/.test(v.git_blob_sha))&&
 !Object.keys(v).some(k=>/^(?:offset|byte_range|line_range|start_line|end_line|slice|chunk)$/.test(k));
}
function estimate(v){if(!v||typeof v!=='object')return 0;if(Array.isArray(v))return v.reduce((a,x)=>a+estimate(x),0);return (identity(v)?110:0)+Object.entries(v).filter(([k])=>!identityKeys.includes(k)).reduce((a,[k,x])=>a+estimate(x),0);}
const eligible=[];
for(const e of candidateList){
 const relative='computations/'+e.path,p=path.join(base,relative);
 if(!fs.existsSync(p))continue;const raw=fs.readFileSync(p);if(raw.length>=100000)throw Error('oversized candidate');
 let obj;try{obj=JSON.parse(raw);}catch{continue;}
 if(Object.keys(obj).some(k=>/^(?:inline_|ret28_|ret80_)/.test(k)))continue;
 const compact=JSON.stringify(obj)+'\n',pretty=JSON.stringify(obj,null,2)+'\n',text=raw.toString('utf8');
 if(text!==compact&&text!==pretty)continue;
 eligible.push({path:relative,obj,raw,pretty:text===pretty&&text!==compact,score:estimate(obj)});
}
eligible.sort((a,b)=>b.score-a.score||a.path.localeCompare(b.path));
const chosen=eligible.filter(e=>e.score>700).slice(0,80),locks={},prettyAdds=[],changes=[],proof=[];
fs.mkdirSync(path.join(root,'identity-originals'),{recursive:true});
for(const e of chosen){
 const orders=[],orderMap=new Map();let count=0;
 function walk(v){
  if(!v||typeof v!=='object')return v;if(Array.isArray(v))return v.map(walk);
  if(identity(v)){
   const row={path:v.path,bytes:v.bytes??null,sha256:v.sha256,git_blob_sha:v.git_blob_sha??null},key=JSON.stringify(row);
   let i=map.get(key);if(i===undefined){i=rows.length;rows.push(row);map.set(key,i);}
   const order=Object.keys(v),ok=JSON.stringify(order);let oi=orderMap.get(ok);if(oi===undefined){oi=orders.length;orders.push(order);orderMap.set(ok,oi);}
   const out={$wf:i,$fo:oi};for(const [k,x] of Object.entries(v)){if(!identityKeys.includes(k)||x===null)out[k]=walk(x);}count++;return out;
  }
  return Object.fromEntries(Object.entries(v).map(([k,x])=>[k,walk(x)]));
 }
 const obj=walk(e.obj);obj.inline_whole_file_identity_projections={schema:'whole-file-identity-projections-v1',path:e.path,table:{inline_shared_identity_columns:sharedKey},hash_table:emptyTable,orders};
 const text=JSON.stringify(obj)+'\n';if(text.length>=e.raw.length)throw Error('non-saving projection');
 const oid=blob(e.raw),sha=hash(e.raw);locks[e.path]=[e.raw.length,sha,oid,count,0,orders.length];if(e.pretty)prettyAdds.push(e.path);
 const saved=path.join(root,'identity-originals',oid+'.json');fs.writeFileSync(saved,e.raw);
 write(path.join(base,e.path),text);changes.push(e.path);
 proof.push({path:e.path,before:{bytes:e.raw.length,sha256:sha,git_blob_sha:oid},after:{bytes:Buffer.byteLength(text),sha256:hash(text),git_blob_sha:blob(Buffer.from(text))},references:count,orders:orders.length,pretty:e.pretty,original_local:saved});
}
let helper=read(path.join(root,'whole-reader.mjs'));const marker='const wholeFileProjectionLocks=',start=helper.indexOf(marker)+marker.length,end=helper.indexOf(';\nexport function',start),oldLocks=JSON.parse(helper.slice(start,end));
for(const [k,v]of Object.entries(locks)){if(Object.hasOwn(oldLocks,k))throw Error('existing projection');oldLocks[k]=v;}
helper=helper.slice(0,start)+JSON.stringify(oldLocks)+helper.slice(end);
write(path.join(base,'scripts/restore_reviewed_whole_file_projections.mjs'),helper);changes.push('scripts/restore_reviewed_whole_file_projections.mjs');
let main=reader;const pm='const wholeFilePrettyPaths=new Set(',pa=main.indexOf(pm)+pm.length,pb=main.indexOf(');',pa),pp=JSON.parse(main.slice(pa,pb));main=main.slice(0,pa)+JSON.stringify([...pp,...prettyAdds])+main.slice(pb);
write(path.join(base,'scripts/restore_inline_review_identity_columns.mjs'),main);changes.push('scripts/restore_inline_review_identity_columns.mjs');
const partNames=[],partSizes=[],chunk=300;
for(let at=0;at<rows.length;at+=chunk){const number=partNames.length+1,name='reviewed_whole_file_reference_records_'+number+'.mjs',text='export const records='+JSON.stringify(packed(rows.slice(at,at+chunk)))+';\n';if(Buffer.byteLength(text)>=100000)throw Error('large metadata part');write(path.join(base,'scripts',name),text);partNames.push(name);partSizes.push(Math.min(chunk,rows.length-at));changes.push('scripts/'+name);}
const imports=partNames.map((name,i)=>"import {records as p"+i+"} from './"+name+"';").join('\n'),order=partSizes.flatMap((n,i)=>Array(n).fill(i));
write(path.join(base,'scripts/reviewed_whole_file_reference_records.mjs'),imports+'\nexport const wholeFileReferenceRecords={inline_mixed_identity_columns:['+JSON.stringify(numbers(order))+',['+partNames.map((_,i)=>'p'+i).join(',')+']]};\n');changes.push('scripts/reviewed_whole_file_reference_records.mjs');
for(const relative of changes)if(fs.statSync(path.join(base,relative)).size>=100000)throw Error('oversized output '+relative);
if(JSON.stringify(rows.slice(0,oldCount))!==oldRowBytes)throw Error('old identity indices changed');
const result={old_indices_and_values_preserved:true,format:'complete-file-metadata-projections-v1',original_count:oldCount,new_count:rows.length,files:proof,changes,shared_key:sharedKey,meaning:'Only complete-file identity fields are shared. Every scientific field, numerical parameter, code string, command, role, and original return stays literal; old row indices are unchanged.'};
write(path.join(root,'whole-identity-manifest.json'),JSON.stringify(result,null,2)+'\n');
console.log(JSON.stringify({candidates:candidateList.length,canonical_unpacked:eligible.length,selected:chosen.length,old_rows:oldCount,new_rows:rows.length,references:proof.reduce((a,x)=>a+x.references,0),gross_saving:proof.reduce((a,x)=>a+x.before.bytes-x.after.bytes,0),changes:changes.length}));
