import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { basename } from 'node:path';

const ref='c25932bef3241a909839abd3a7e3ac89a647f71e', prefix='topics/visible-flex-larger-amplitude/notes/';
const pinned=new Map([["2026-11-13-root-sixth-window-stable-manifest.json","76e16844da5026b29df517f9211476b2d240b364"],["2026-11-12-root-r74-r79-stable-batch-v2.json","86434b547fd782ceed87d1822d0cc3909201df6f"],["2026-11-12-root-r81-r82-strong-r11-stable-batch.json","56d039deed3904afe3eca8428a6e74e35c1cdb8b"],["2026-11-12-root-r84-r87-stable-batch-v2.json","201b2cf1fda757f305bc258fec00d7ef97250109"],["2026-11-12-root-corrected-r63-r73-stable-batch.json","aa4d820580df92cf3f06ea53bcff11c01921eb0b"],["2026-11-13-closure-middle-and-r100-executed-stable-manifest.json","e951d0f7a67c4c3ea1fe3fa920dabe4144714a2d"],["2026-11-12-root-r70-r72-stable-batch.json","1c1de7ef5e0109b0ab25251231bf640007fbdaa9"],["2026-11-12-root-r80-r83-profile-stable-batch.json","4f6a3f1ac81a0d7db31adc677666315befde1c54"],["2026-11-13-root-R174-complete-residual-manifest.json","1c3c46ccdc97684289a4e8730e60e7b7798cff27"],["2026-11-13-root-R171-complete-residual-manifest.json","7e0de5fe3d11104209139da93edb5b31ddb79a73"]]);
const tag='completed_publication_inventory';
function hash(b){return [b.length,createHash('sha256').update(b).digest('hex'),createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')];}
function project(raw){
 const bytes=Buffer.from(raw),[length,sha,oid]=hash(bytes),j=JSON.parse(raw),f=j.files,keys=Object.keys(f);
 if(keys.length!==1)throw Error('Unexpected administrative inventory');
 const t=f[keys[0]],o=t.original;let sel,rows;
 if(keys[0]==='published_file_identities'){
  rows=t.rows;sel={topic_tree:t.tree,topic:t.topic,path_prefix:t.path_prefix,public_import:t.public_import,blob_paths:t.blob_paths,path_indices:rows.map(v=>v[0])};
 }else if(keys[0]==='archived_file_identity_table_v1'){
  const columns=t.columns.filter(c=>!['sha256','bytes'].includes(c[0])).map(c=>c[0]),prev=columns.map(()=>'');rows=t.values;
  const front=rows.map(values=>{const row={};let n=0;for(const [key,c]of t.columns){if(c.constant!==undefined)row[key]=c.constant;else if(c.from!==undefined){const p=row[c.from];row[key]=(c.prefix||'')+(c.basename?p.split('/').pop():p)+(c.suffix||'');}else if(c.format==='path')row[key]=(c.prefix||'')+values[n++]+(c.suffix||'');else row[key]=values[n++];}
   return columns.map((k,i)=>{const s=row[k];if(typeof s!=='string')throw Error('Unexpected inventory column');let n=0;while(n<prev[i].length&&n<s.length&&prev[i][n]===s[n])n++;prev[i]=s;return [n,s.slice(n)];});});
  sel={path_columns:columns,successive_common_prefix_lengths_and_suffixes:front};
 }else throw Error('Unexpected table encoding');
 const projected={[tag]:{...sel,rows:rows.length,byte_identical_manifest:ref,bytes:length,git_blob:oid,sha256:sha,original_bytes:o.bytes,original_git_blob:o.git_blob_sha,original_sha256:o.sha256}};
 const tok=JSON.stringify(f);if(raw.split(tok).length!==2)throw Error('Ambiguous inventory');
 return raw.replace(tok,()=>JSON.stringify(projected));
}
export async function administrativeInput(raw,file){
 const j=JSON.parse(raw);if(!j.files||!Object.hasOwn(j.files,tag))return {raw,archived:false};
 const name=basename(file),expect=pinned.get(name),row=j.files[tag];if(!expect||expect!==row.git_blob)throw Error('Unknown publication inventory');
 const path=prefix+name;let buf;
 try{buf=execFileSync('git',['show',ref+':'+path],{stdio:['ignore','pipe','pipe'],maxBuffer:4194304});}
 catch{const response=await fetch('https://raw.githubusercontent.com/Rogerhu12/math-research-public/'+ref+'/'+path);if(!response.ok)throw Error('Cannot load pinned original: '+response.status);buf=Buffer.from(await response.arrayBuffer());}
 if(hash(buf)[2]!==expect||project(buf.toString('utf8'))!==raw)throw Error('Publication inventory verification failed');
 const old=buf.toString('utf8');return {raw:old,archived:!!JSON.parse(old).files.archived_file_identity_table_v1};
}

const legacyRef='ca7403a6d766ac7ddeb9af2f37b3f5143021ff64';
const legacyPins=new Map([["topics/visible-flex-larger-amplitude/notes/2026-11-12-root-r74-r79-stable-batch-v2.json",{"path":"topics/visible-flex-larger-amplitude/notes/2026-11-12-root-r74-r79-stable-batch-v2.json","bytes":62859,"sha256":"28e60b96821b7df8adf95846be1fd8373ede7156af58f12ab53a569017701776","git_blob_sha":"6ceeb6427f08d25756e171549ec43908e2a87142","restore_commit":"ca7403a6d766ac7ddeb9af2f37b3f5143021ff64"}],["topics/visible-flex-larger-amplitude/notes/2026-11-12-root-r84-r87-stable-batch-v2.json",{"path":"topics/visible-flex-larger-amplitude/notes/2026-11-12-root-r84-r87-stable-batch-v2.json","bytes":60017,"sha256":"f9a98ff72dc810fd66d433e84cea200c6fc3c537b59845ee20aa8b01890f468d","git_blob_sha":"b27b7af6f48b61da59552cce30f3048054fbe33c","restore_commit":"ca7403a6d766ac7ddeb9af2f37b3f5143021ff64"}]]);
export async function legacyCanonical(repo,record,readLocal){
 const pin=legacyPins.get(record.path);let buf,error;
 try{buf=readLocal();}catch(e){error=e;}
 if(!pin){if(error)throw error;return buf;}
 for(const key of ['bytes','sha256','git_blob_sha','restore_commit'])
  if(record[key]!==pin[key])throw Error('Unrecognized legacy canonical identity');
 const matches=b=>{const [n,s,h]=hash(b);return n===pin.bytes&&s===pin.sha256&&h===pin.git_blob_sha;};
 if(buf&&matches(buf))return buf;
 try{buf=execFileSync('git',['-C',repo,'show',legacyRef+':'+record.path],{stdio:['ignore','pipe','pipe'],maxBuffer:4194304});}
 catch{const response=await fetch('https://raw.githubusercontent.com/Rogerhu12/math-research-public/'+legacyRef+'/'+record.path);
  if(!response.ok)throw Error('Cannot load pinned legacy canonical: '+response.status);
  buf=Buffer.from(await response.arrayBuffer());}
 if(!matches(buf))throw Error('Complete legacy canonical identity differs');
 return buf;
}
