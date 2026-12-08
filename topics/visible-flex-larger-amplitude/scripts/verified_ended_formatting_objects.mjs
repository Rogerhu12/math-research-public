// Fixed whole objects for the two ended whitespace ledgers. No scientific reader uses this table.
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';

const root='https://raw.githubusercontent.com/Rogerhu12/math-research-public/';
const prefix='topics/visible-flex-larger-amplitude/';
const paths={
 inventory:'notes/2026-11-29-current-note-json-whitespace-inventory.json',
 archive:'computations/complete-archival-metadata-json-lexical-format-delivery.json'
};
const objects={
 'inventory/final':['5ca331c4626d87177ceff4778ad427887ad4bd9f',24294,'22a4e9c09eb53d22855d1c5875410661a9c7148e250d4733d46a8834de24e01e','83d657647323677af99c17b24d87c81227a6a21e'],
 'archive/final':['40da28db2b3e002530b62c8745ff3d3f839e1d24',30602,'335befc99109fc7e78dada5b0380869fe63f8535537302618ddca0018aa21c55','46c24962427f690606a49c6a90daaf7b8bc77993'],
 'archive/intermediate':['0c2a7e230cebed5f508dd86f1b5ae2cfc2dd6e96',18969,'7c1f4da4d844d1e03da44fce1bc9bd4d8b215617716a8422aa6d22fd56dac80d','bea061a4c894d5315a2f76d63d0f5a527a036563'],
 'inventory/packed':['f3590be6a1f1a1dbaaa77cfe954032271a57c864',22079,'a90f07ec2026f557020de14e54b6127ef0f815f4c0b2fd6c281aeed5e3e25c1f','2c023d7925b2d593ab60185ef2c99a923b5d3045'],
 'archive/packed':['f3590be6a1f1a1dbaaa77cfe954032271a57c864',10441,'0cd2ab95f91ab002e70ac9b321f485f44ab6a9b4a8af3fa2a29e6f003b8997a6','5b690226073ab8fe0a715969c83e8d30644177fe']
};
function identity(key,stage) {
 const row=objects[key+'/'+stage];
 if(!row || !Object.hasOwn(paths,key)) throw Error('Unrecognized historical formatting object');
 const [commit,size,sha,blob]=row;
 return {size,sha,blob,url:root+commit+'/'+prefix+paths[key]};
}
function verify(raw,v) {
 const bytes=Buffer.from(raw),sha=createHash('sha256').update(bytes).digest('hex');
 const oid=createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
 if(bytes.length!==v.size||sha!==v.sha||oid!==v.blob) throw Error('Historical formatting identity differs');
 return bytes;
}
function local(v) {
 try {return execFileSync('git',['cat-file','blob',v.blob],{maxBuffer:100000,stdio:['ignore','pipe','ignore']});}
 catch {return null;}
}
export function verifiedFormattingSync(key,stage){
 const v=identity(key,stage),raw=local(v);
 if(raw!==null)return verify(raw,v);
 const code="(async()=>{const r=await fetch(process.argv[1]);if(!r.ok)throw Error('HTTP '+r.status);process.stdout.write(Buffer.from(await r.arrayBuffer()));})().catch(e=>{console.error(e.message);process.exitCode=1;})";
 return verify(execFileSync(process.execPath,['-e',code,v.url],{maxBuffer:100000}),v);
}
export async function verifiedFormatting(key,stage){
 const v=identity(key,stage),raw=local(v);
 if(raw!==null)return verify(raw,v);
 const r=await fetch(v.url);if(!r.ok)throw Error('Unavailable historical formatting bytes: '+r.status);
 return verify(await r.arrayBuffer(),v);
}
