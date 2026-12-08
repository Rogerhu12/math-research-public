import {restoreInlineReview} from './restore_inline_review_identity_columns.mjs';
// Exact inverse for ended administrative publication-audit duplicate fields.
import fs from 'node:fs';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
const digest=(algorithm,bytes)=>crypto.createHash(algorithm).update(bytes).digest('hex');
const git=(...args)=>execFileSync('git',args,{maxBuffer:100000});
const get=(root,parts)=>parts.reduce((v,key)=>{
  if (v && v.ended_admin_rows) {
    const [schemas,rows]=v.ended_admin_rows, [kind,...cells]=rows[key];
    return Object.fromEntries(schemas[kind].map((name,i)=>[name,cells[i]]));
  }
  return v[key];
},root);
export function restoreCompletedAdministrativeSharing(doc) {
  doc=restoreInlineReview(doc);
  const literals=doc.completed_administrative_literal_dictionary;
  if (literals) {
    const decode=value=>{
      if (!value || typeof value!=='object') return value;
      if (Object.keys(value).length===1 && Object.hasOwn(value,'$ad')) {
        if (!Number.isInteger(value.$ad) || typeof literals[value.$ad]!=='string') throw new Error('Invalid administrative literal');
        return literals[value.$ad];
      }
      if (Array.isArray(value)) return value.map(decode);
      return Object.fromEntries(Object.entries(value).map(([key,v])=>[key,decode(v)]));
    };
    const original={...doc};
    delete original.completed_administrative_literal_dictionary;
    doc=decode(original);
  }
  const binding=doc.completed_administrative_sharing;
  if (!binding) return doc;
  if (!['ended-publication-audit-whole-value-sharing-v1','ended-administrative-audit-whole-value-sharing-v2'].includes(binding.schema)) throw new Error('Unrecognized sharing scope');
  const active=new Set(), originals=new Map();
  function expand(value,root=false) {
    if (!value || typeof value!=='object') return value;
    if (Object.keys(value).length===1 && value.ended_admin_duplicate) {
      const path=value.ended_admin_duplicate, tag=JSON.stringify(path);
      if (active.has(tag)) throw new Error('Cyclic duplicate');
      active.add(tag);
      const result=expand(get(doc,path));
      active.delete(tag);
      return result;
    }
    if (Object.keys(value).length===1 && value.ended_admin_original) {
      const record=expand(get(doc,value.ended_admin_original));
      if (!originals.has(record.git_blob_sha)) {
        const ref=(record.restore_commit || record.source_commit)+':'+record.path;
        if (!(record.bytes>0 && record.bytes<100000) ||
            git('rev-parse',ref).toString().trim()!==record.git_blob_sha ||
            Number(git('cat-file','-s',ref))!==record.bytes) throw new Error('Original metadata changed');
        const raw=git('cat-file','blob',ref);
        const oid=digest('sha1',Buffer.concat([Buffer.from('blob '+raw.length+'\0'),raw]));
        if (raw.length!==record.bytes || digest('sha256',raw)!==record.sha256 || oid!==record.git_blob_sha) throw new Error('Original whole identity changed');
        originals.set(record.git_blob_sha,JSON.parse(raw));
      }
      return originals.get(record.git_blob_sha);
    }
    if (Object.keys(value).length===1 && value.ended_admin_request_fields) {
      const [sourcePath,member,form,prefix]=value.ended_admin_request_fields;
      const original=expand({ended_admin_original:sourcePath});
      const fields=get(original,member);
      const allowed=new Set(['role','path','name','bytes','sha256','git_blob_sha']);
      for (const record of Object.values(fields)) {
        if (!record || typeof record.path!=='string' || !Number.isInteger(record.bytes) ||
            typeof record.sha256!=='string' || typeof record.git_blob_sha!=='string' ||
            Object.keys(record).some(k=>!allowed.has(k))) throw Error('Expected complete file metadata only');
      }
      if (form==='verbatim') return fields;
      if (form==='ordered-values') return Object.values(fields);
      if (form==='observed-paths') return Object.fromEntries(Object.entries(fields).map(([role,v])=>[role,{
        original_path:v.path,git_blob_sha:v.git_blob_sha,path:prefix+'/'+v.path,bytes:v.bytes,sha256:v.sha256
      }]));
      throw Error('Unknown ended metadata layout');
    }
    if (Object.keys(value).length===1 && value.ended_admin_source_files) {
      const [commit,prefix,names,omitGit]=value.ended_admin_source_files;
      if (!/^[0-9a-f]{40}$/.test(commit) || typeof prefix!=='string' ||
          !Array.isArray(names) || names.some(n=>typeof n!=='string'||n.includes('/')) ||
          !Array.isArray(omitGit)) throw Error('Invalid ended source list');
      return names.map((name,i)=>{
        const path=prefix+name,ref=commit+':'+path,blob=git('rev-parse',ref).toString().trim();
        const size=Number(git('cat-file','-s',ref));
        if (!(size>0&&size<100000)) throw Error('Expected whole small original source');
        const raw=git('cat-file','blob',ref);
        const actual=digest('sha1',Buffer.concat([Buffer.from('blob '+raw.length+'\0'),raw]));
        if(raw.length!==size||actual!==blob) throw Error('Original source bytes differ');
        const row={path,bytes:raw.length,sha256:digest('sha256',raw),git_blob_sha:blob};
        if(omitGit.includes(i)) delete row.git_blob_sha;
        return row;
      });
    }
    if (Object.keys(value).length===1 && value.ended_admin_git_pack_rows) {
      const [sourcePath,form,options]=value.ended_admin_git_pack_rows;
      const original=expand({ended_admin_original:sourcePath});
      if(form==='pack') return original.registered_before.map(r=>{
        if(!/^pack-[0-9a-f]{40}\.pack$/.test(r.pack)) throw Error('Invalid original pack identity');
        return [r.pack.slice(5,-5),r.objects,r.bytes,r.index_sha256];
      });
      if(form==='index') return original.before.records.map(r=>[r.index,r.objects,r.pack_bytes,r.index_sha256]);
      if(form==='backup') {
        const [prefix,backupSuffix,reportSuffix]=options;
        return original.files.map(r=>{
          const stamp=r.path.slice(prefix.length,-backupSuffix.length);
          if(r.path!==prefix+stamp+backupSuffix || r.completed_report!==prefix+stamp+reportSuffix)
            throw Error('Original completed backup association differs');
          return [stamp,r.sha256,r.bytes,r.report_sha256];
        });
      }
      throw Error('Unknown completed Git metadata form');
    }
    if (Object.keys(value).length===1 && value.ended_admin_rows) {
      const [schemas,rows]=value.ended_admin_rows;
      return rows.map(([kind,...cells])=>{
        const keys=schemas[kind];
        if (!keys || keys.length!==cells.length) throw new Error('Administrative row width differs');
        return expand(Object.fromEntries(keys.map((key,i)=>[key,cells[i]])));
      });
    }
    if (Array.isArray(value)) return value.map(v=>expand(v));
    return Object.fromEntries(Object.entries(value).filter(([key])=>!root || key!=='completed_administrative_sharing').map(([key,v])=>[key,expand(v)]));
  }
  const result=expand(doc,true), raw=Buffer.from(JSON.stringify(result)+'\n');
  const [size,sha,blob]=binding.whole_original;
  const oid=digest('sha1',Buffer.concat([Buffer.from('blob '+raw.length+'\0'),raw]));
  if (raw.length!==size || digest('sha256',raw)!==sha || oid!==blob) throw new Error('Full original administrative audit differs');
  return result;
}
if (process.argv[1] && fileURLToPath(import.meta.url)===process.argv[1]) {
  const result=restoreCompletedAdministrativeSharing(JSON.parse(fs.readFileSync(process.argv[2],'utf8')));
  process.stdout.write(JSON.stringify(result)+'\n');
}
