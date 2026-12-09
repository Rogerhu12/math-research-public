import fs from 'node:fs';
import crypto from 'node:crypto';
import {fileURLToPath} from 'node:url';
const mark='"complete_source_sha256_map":',tail=",\"ret28_file_identity_sharing\":\"verified-whole-file-names-and-sha256-v1\"}\n";
const old=[57232,"76056aa209bf95ee92d3fc3696f10badf92469769c1e108546b527b3c76f9927","de904cb7478d9e98710ed969bf78248c546adfbd"],fresh=[32167,"62dba5ad0c3c56dd22fe95153e003c393dcb658761acf3f147dec1e2493529aa","567215bc3632343601806b7f7719fe5e5df109ea"],oldNormalized=[57222,"7920ea81d85917645e9e4740c99daa4b95dfcdc24566104968b11d116dc896ca"],freshNormalized=[32157,"5e4452436ad06e27765ff7b138b2cc40bec6e33f9bc661fcb83805709b447a72"];
function catalog(d){const names=Object.keys(d.verified_complete_sources);if(names.length!==31||names.some(n=>!/^[-a-zA-Z0-9_.]+$/.test(n)||d.verified_complete_sources[n].path!=='computations/'+n||!/^[a-f0-9]{64}$/.test(d.verified_complete_sources[n].sha256)))throw Error('changed whole-file identity catalog');if(d.entries.length!==10)throw Error('changed receipt count');return names;}
function undo(s){const d=JSON.parse(s),names=catalog(d);if(!s.endsWith(tail))throw Error('changed source-identity boundary');let i=0,count=0;
const t=(s.slice(0,-tail.length)+'}\n').replace(/"complete_source_sha256_map":\{"verified_file_ids":"([A-Za-z0-9+/=]+)"\}/g,(_,word)=>{if(d.entries[i++].complete_source_sha256_map.verified_file_ids!==word)throw Error('source map order');const ids=Array.from(Buffer.from(word,'base64'));if(Buffer.from(ids).toString('base64')!==word||new Set(ids).size!==ids.length||ids.some(j=>j>=names.length))throw Error('invalid source file reference');count+=ids.length;return mark+JSON.stringify(Object.fromEntries(ids.map(j=>[names[j],d.verified_complete_sources[names[j]].sha256])));});if(i!==10||count!==226)throw Error('source count');return t;}

function guard(s,id){const b=Buffer.from(s),h=crypto.createHash('sha256').update(b).digest('hex');if(b.length!==id[0]||h!==id[1]||(id[2]&&crypto.createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==id[2]))throw Error('Ret28 whole file identity differs');}
export function restoreRet28Text(s){guard(s,fresh);const out=undo(s);guard(out,old);return out;}
export function restoreRet28Object(doc){if(!doc.ret28_file_identity_sharing)return doc;const s=JSON.stringify(doc)+'\n';guard(s,freshNormalized);const out=undo(s);guard(out,oldNormalized);return JSON.parse(out);}
if(process.argv[1]&&fileURLToPath(import.meta.url)===process.argv[1])process.stdout.write(restoreRet28Text(fs.readFileSync(process.argv[2],'utf8')));
