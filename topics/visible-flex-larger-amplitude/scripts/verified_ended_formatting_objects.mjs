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
 return readVerified(identity(key,stage));
}
async function readVerified(v){
 const raw=local(v);
 if(raw!==null)return verify(raw,v);
 const r=await fetch(v.url);if(!r.ok)throw Error('Unavailable historical formatting bytes: '+r.status);
 return verify(await r.arrayBuffer(),v);
}

const previouslyPacked='be6684134952b6e97362d8b801c29481af0cbb37';
const precedingV1='0c2a7e230cebed5f508dd86f1b5ae2cfc2dd6e96';
const endedCatalogs=[
 ["complete-delivery-json-lexical-format-delivery.json",9229,"2bbb6b48ba63e48860c7bbccecd0c05949cbc88b7fdf233db9fe480cc73aad91","27d6cfa8f9d6c52e841a753a44a30dfb059e7a7e"],
 ["complete-ready-json-lexical-format-delivery.json",7787,"c6cce93e76c5f523b8dfadf77a33f3f57daf17b874b0352d1223a6757f19132d","38f6d522fb59f6e0cb9d965aca61e12a5fd447db"],
 ["complete-retention-json-lexical-format-delivery.json",3410,"b605a4edda4249f3d64e90146a33620899151236adc2321d303c43b9e538cb32","e80f83aa882e2d37eda263dbb402f3163648f1ea"],
 ["historical-notes-complete-json-lexical-format-delivery.json",4822,"2167fe2f17090784d1b5c3355273c716164857ac86cbc755655b17ea242252a0","3d88e47cfd79cd6eb2a3f06f9173ab59916fb379"],
 ["historical-numerical-results-json-lexical-format-delivery.json",8489,"1dcab82371f730dcd4e34cd2c8e3e11889065a937322a443a501035693ac36af","813c5ac4c4d1875b56231bd562573ad17b27673f"],
 ["historical-reader-receipts-json-lexical-format-delivery.json",5008,"3b5e338f2e69723a39c9bc37e1fde0ef10a3f34220eb685a7c6fb4ce85cb62e5","96a81531c6b9e1d418e18460c5542d15f65cf953"],
 ["historical-report-readback-json-lexical-format-delivery.json",12403,"419e4a73984d5bde2725e782dc3fa587df0b90d845f8ca596fe1ac8350bdbe6c","f432f981497aa5c21f91cd5f3b984e9c39ac7428"],
 ["historical-source-plans-json-lexical-format-delivery.json",7843,"4b4097153b5a9c816edbde62d02059a6d002c6e61b66b039802095d456cee9d7","25185a6488ad9193e788ad7b2ef389119fedc043"],
 ["terminal01-18-complete-followup-json-lexical-format-delivery.json",11175,"e788009bb3852dbe51cff0db7d15cca936d98054c3e2c99df19952c2a2669ff6","02f2243117b12d72e4ce9a005c599d157b98c088"],
 ["terminal19-24-complete-followup-json-lexical-format-delivery.json",10445,"963e9caf5b25737e9865471c111667537530c24ef7919630b1d5e5ebbc40bd42","1630ccc5a3f774ac68cb1945b0dce1b07fe2325e"],
 ["historical-returned-source-metadata-json-lexical-format-map.json",3529,"df62aa7a50e62ef43423cff0a556f912fcd4b45aab8f08b251e42d7a3e39b920","d861685ac0d1383b21428a3eea95c8ab1d4fc2ac"],
 ["historical-source-receipts-json-lexical-format-map.json",3420,"43d0345862d720f4b61e72519f987f11ab1645c34378d79887b4dc6b7bd80717","3ecfdd8a14fe356eed81012b49b5eb46354bae76"]
];
export async function verifiedAdditionalCatalog(marker, schema, intermediate) {
 const row=endedCatalogs.find(r=>r[3]===marker);
 if(!row) throw Error('Unrecognized historical formatting catalog');
 const [name,size,sha,blob]=row,path=prefix+'computations/'+name;
 const packed=await readVerified({size,sha,blob,url:root+previouslyPacked+'/'+path});
 const catalog=JSON.parse(packed.toString('utf8')),map=catalog.complete_file_map;
 if(catalog.schema!==schema || map.schema!=='historical-format-map-using-original-and-formatted-json-blobs-v2') throw Error('Historical formatting schema differs');
 const target=intermediate?map.previous_complete_catalog:map.original_catalog;
 const ref=intermediate?precedingV1:map.published_commit;
 return readVerified({size:target.bytes,sha:target.sha256,blob:target.git_blob_sha,url:root+ref+'/'+path});
}
