#!/usr/bin/env node
import {execFileSync} from 'node:child_process';
import {mkdirSync,writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
const topic='topics/visible-flex-exact-nearby',
 lines=execFileSync('git',['ls-tree','-r','-l','HEAD','--',topic],{encoding:'utf8',maxBuffer:32*1024*1024}).trim().split('\n'),
 rows=lines.map(s=>{const m=s.match(/^\d+ blob ([a-f0-9]+)\s+(\d+)\t(.*)$/);return m?{sha:m[1],bytes:Number(m[2]),path:m[3]}:null;}).filter(Boolean),
 order=a=>a.slice().sort((a,b)=>b.bytes-a.bytes),out=resolve(process.argv[2]);
mkdirSync(out,{recursive:true});
const groupMap={};for(const x of rows){const rel=x.path.slice(topic.length+1),pp=rel.split('/');const g=pp.length>2?pp.slice(0,2).join('/'):pp[0];(groupMap[g]??={group:g,bytes:0,files:0}).bytes+=x.bytes;groupMap[g].files++;}
const r={status:'read-only tracked-blob storage inventory',run:process.env.GITHUB_RUN_ID,head:execFileSync('git',['rev-parse','HEAD'],{encoding:'utf8'}).trim(),
 totalBytes:rows.reduce((n,x)=>n+x.bytes,0),files:rows.length,largest:order(rows).slice(0,40),sessionLargest:order(rows.filter(x=>x.path.includes('e68bc6c3'))).slice(0,150),groupSizes:Object.values(groupMap).sort((a,b)=>b.bytes-a.bytes).slice(0,60)};
writeFileSync(resolve(out,'2026-12-06-e68bc6c3-storage-inventory.json'),JSON.stringify(r,null,2)+'\n');
console.log(JSON.stringify(r));
