#!/usr/bin/env node
/** Reconstruct complete retired historical Python or JavaScript source as text.
 * Every copied run of whole source lines names an independent complete source.
 * RET100O/P inputs are first recreated by their published normal reconstructors.
 */
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import crypto from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';

export function restoreWhole(parents,segments) {
  const out=[];
  for(const part of segments) {
    if(typeof part==='string'){out.push(part);continue;}
    if(!Array.isArray(part)||part.length!==3)throw new Error('Malformed whole-line reference');
    const [p,i,n]=part;
    if(!Number.isSafeInteger(p)||p<0||p>=parents.length||
       !Number.isSafeInteger(i)||i<0||!Number.isSafeInteger(n)||n<=0||
       i+n>parents[p].length)throw new Error('Invalid old source location');
    for(let j=i;j<i+n;j++)out.push(parents[p][j]);
  }
  return out.join('');
}
function at(base,name) {
  if(typeof name!=='string'||path.isAbsolute(name)||name.split('/').some(x=>!x||x==='.'||x==='..'))
    throw new Error('Invalid topic-relative path '+name);
  return path.join(base,name);
}
function hash(value,what) {return crypto.createHash(what).update(value).digest('hex');}
function checked(data,record) {
  const [name,length,sha,git]=record;
  const header=Buffer.from('blob '+data.length+'\0','utf8');
  if(data.length!==length||hash(data,'sha256')!==sha||
     hash(Buffer.concat([header,data]),'sha1')!==git)throw new Error('Original word identity differs: '+name);
  return data;
}
function main(args) {
  const here=path.dirname(fileURLToPath(import.meta.url));
  let topic=path.resolve(here,'..'),dest;
  for(let i=0;i<args.length;i+=2) {
    if(!args[i+1])throw new Error('Missing directory');
    if(args[i]==='--out')dest=path.resolve(args[i+1]);
    else if(args[i]==='--topic')topic=path.resolve(args[i+1]);
    else throw new Error('Unknown option '+args[i]);
  }
  if(!dest)throw new Error('Supply --out DIRECTORY');
  const m=JSON.parse(fs.readFileSync(at(topic,'computations/ret100q-closed-source-recovery.json'),'utf8'));
  const read=(root,rec)=>checked(fs.readFileSync(at(root,rec[0])),rec);
  const temp=fs.mkdtempSync(path.join(os.tmpdir(),'ret100q-sources-'));
  try {
    const roots={current:topic};
    for(const [family,entry,manifest] of m.prior_whole_reconstructors) {
      read(topic,entry);read(topic,manifest);
      const out=at(temp,family);
      execFileSync(process.execPath,[at(topic,entry[0]),'--topic',topic,'--out',out],{stdio:'pipe'});
      roots[family]=out;
    }
    const parents=m.retained_or_reconstructed_whole_parents.map(([family,rec])=>{
      if(!Object.hasOwn(roots,family))throw new Error('Unknown prior full source family');
      return read(roots[family],rec).toString('utf8').match(/[^\n]*\n|[^\n]+$/g)||[];
    });
    const words=new Map();
    for(const edit of m.complete_edit_documents) {
      const group=JSON.parse(read(topic,edit));
      for(const [i,segments] of group.members) {
        if(!Number.isSafeInteger(i)||!m.original_files[i]||words.has(i))throw new Error('Duplicate or unknown old file');
        words.set(i,checked(Buffer.from(restoreWhole(parents,segments),'utf8'),m.original_files[i]));
      }
    }
    if(words.size!==m.original_files.length)throw new Error('Missing original source texts');
    for(const [i,raw] of words) {
      const out=at(dest,m.original_files[i][0]);
      if(fs.existsSync(out)&&!fs.readFileSync(out).equals(raw))throw new Error('Different existing file '+out);
    }
    for(const [i,raw] of words) {
      const out=at(dest,m.original_files[i][0]);
      if(!fs.existsSync(out)){fs.mkdirSync(path.dirname(out),{recursive:true});fs.writeFileSync(out,raw,{flag:'wx'});}
    }
    process.stdout.write(JSON.stringify({out:dest,original_complete_sources:words.size,
      original_bytes:[...words.values()].reduce((n,x)=>n+x.length,0),whole_parents:parents.length})+'\n');
  } finally {fs.rmSync(temp,{recursive:true,force:true});}
}
if(process.argv[1]&&path.resolve(process.argv[1])===fileURLToPath(import.meta.url))main(process.argv.slice(2));
