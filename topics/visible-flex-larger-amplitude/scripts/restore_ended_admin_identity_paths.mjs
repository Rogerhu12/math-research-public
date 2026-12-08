import {restoreInlineReview} from './restore_inline_review_identity_columns.mjs';
// Exact inverse for shared path prefixes in ended administrative identity metadata.
import fs from 'node:fs';
import crypto from 'node:crypto';
import {fileURLToPath} from 'node:url';
import {verifiedFormattingSync} from './verified_ended_formatting_objects.mjs';
const key='ended_administrative_identity_path_prefixes';
const digest=(kind,bytes)=>crypto.createHash(kind).update(bytes).digest('hex');
export function restoreAdministrativeIdentityPaths(doc) {
  doc=restoreInlineReview(doc);
  if(doc.whole_formatting_record==='inventory/2c023d7925b2d593ab60185ef2c99a923b5d3045' && doc.schema==='whole-current-note-json-whitespace-inventory-v1')
    doc=JSON.parse(verifiedFormattingSync('inventory','packed').toString('utf8'));
  const b=doc[key];
  if(!b || b.schema!=='ended-admin-identity-path-prefixes-v1' || !Array.isArray(b.prefixes)) throw Error('Unrecognized administrative path binding');
  if(!b.prefixes.every(p=>typeof p==='string' && p.length>0)) throw Error('Invalid complete prefix dictionary');
  function decode(value,root=false) {
    if(!value || typeof value!=='object') return value;
    if(Object.keys(value).length===1 && Object.hasOwn(value,'$ap')) {
      const p=value.$ap;
      if(!Array.isArray(p)||p.length!==2||!Number.isInteger(p[0])||p[0]<0||typeof b.prefixes[p[0]]!=='string'||typeof p[1]!=='string') throw Error('Invalid identity path token');
      return b.prefixes[p[0]]+p[1];
    }
    if(Array.isArray(value)) return value.map(v=>decode(v));
    return Object.fromEntries(Object.entries(value).filter(([k])=>!root||k!==key).map(([k,v])=>[k,decode(v)]));
  }
  const original=decode(doc,true),raw=Buffer.from(JSON.stringify(original)+'\n');
  const [size,sha,blob]=b.whole_original;
  const oid=digest('sha1',Buffer.concat([Buffer.from('blob '+raw.length+'\0'),raw]));
  if(!(size>0&&size<100000)||raw.length!==size||digest('sha256',raw)!==sha||oid!==blob) throw Error('Complete preceding administrative file differs');
  return original;
}
if(process.argv[1] && fileURLToPath(import.meta.url)===process.argv[1]) {
  const file=process.argv[2],size=fs.statSync(file).size;
  if(!(size>0&&size<100000)) throw Error('Expected a complete small text file');
  const raw=fs.readFileSync(file),text=raw.toString('utf8');
  if(raw.length!==size||Buffer.byteLength(text)!==size) throw Error('Incomplete UTF-8 text');
  process.stdout.write(JSON.stringify(restoreAdministrativeIdentityPaths(JSON.parse(text)))+'\n');
}
