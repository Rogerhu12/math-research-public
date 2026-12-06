#!/usr/bin/env node
/* Ordinary removal of archived raw numerical payloads. Old array provenance logs are outputs, not current input or source. Full blob provenance
 * remains in this small manifest and in immutable git history. */
import {execFileSync} from 'node:child_process';
import {writeFileSync} from 'node:fs';
const historical='topics/visible-flex-exact-nearby/notes/complete_same_F_directional_matrices_ci/';
const topic='topics/visible-flex-exact-nearby',notes=topic+'/notes/',prefix='2026-12-06-e68bc6c3-',
 git=(...args)=>execFileSync('git',args,{encoding:'utf8',maxBuffer:32*1024*1024}).trim(),
 base=git('rev-parse','HEAD'),rows=git('ls-tree','-r','-l','HEAD','--',topic).split('\n').map(s=>{const m=s.match(/^\d+ blob ([a-f0-9]+)\s+(\d+)\t(.*)$/);return m?{blob:m[1],bytes:Number(m[2]),path:m[3]}:null;}).filter(Boolean),
 oldNames=new Set(['frozen-threefold-scalar-32-input.json','mobius-scalar-first-kw-checkpoint.json','mobius-scalar-first-truecap-checkpoint.json','scalar-harmonic-coordinate-checkpoint.json']),
 keep=['R487-scalar-sixth-first-state-000.json','R487-scalar-sixth-first-state-024.json','R487-scalar-sixth-first-state-048.json','R487-scalar-sixth-first-state-072.json','R487-scalar-sixth-order-times.json','R487-scalar-harmonic-coordinate-checkpoint.json','amplitude-frozen-conformal-metric-data.json'],
 selected=rows.filter(x=>{if(x.path.startsWith(historical)&&/\/evidence\/scientific-array-origin-inventory-\d+\.json$/.test(x.path))return true;if(!x.path.startsWith(notes+prefix))return false;const n=x.path.slice((notes+prefix).length);return oldNames.has(n)||/^(high-order|bidirectional)-threefold-34-scalar-(v|vt|vtt)-\d+\.json$/.test(n)||/^R487-direct-scalar-first-state-\d+\.json$/.test(n)||/^R487-46-(micro|positive)-scalar-delta-(v|vt|vtt)-\d+\.json$/.test(n);}),
 before=rows.reduce((s,x)=>s+x.bytes,0),removed=selected.reduce((s,x)=>s+x.bytes,0);
for(const n of keep)if(!rows.some(x=>x.path===notes+prefix+n)||selected.some(x=>x.path===notes+prefix+n))throw Error('current dependency protection failed: '+n);
if(selected.length<10||removed<1e6)throw Error('unexpected archived payload inventory');
const groups={};for(const x of selected){const n=x.path.startsWith(historical)?'historical-same-F-array-origin-inventories':x.path.slice((notes+prefix).length),g=n.replace(/-(v|vt|vtt)-\d+\.json$/,'-columns').replace(/-\d+\.json$/,'-columns');groups[g]=(groups[g]||0)+x.bytes;}
const receipt={status:'ordinary deletion of archived numerical payloads; full git history retained',run:process.env.GITHUB_RUN_ID,baseCommit:base,rootRule:git('rev-parse','HEAD:README.md'),topicRule:git('rev-parse','HEAD:'+topic+'/README.md'),beforeBytes:before,removedBytes:removed,projectedBytes:before-removed,groups,filePrefix:notes,files:selected.map(x=>[x.path.slice(notes.length),x.blob,x.bytes]),fileColumns:['relative path','blob SHA','bytes'],historicalTree:git('rev-parse','HEAD:'+historical.slice(0,-1)),
 recovery:'git show <baseCommit>:<path> restores the exact recorded blob; do not rerun successful certificates',protectedCurrentInputs:keep.map(n=>notes+prefix+n)};
const path=notes+prefix+'archived-payload-deletions.json',text=JSON.stringify(receipt)+'\n';
if(Buffer.byteLength(text)>=100000)throw Error('manifest too large');
writeFileSync(path,text);console.log(JSON.stringify({before,removed,after:before-removed,files:selected.length,groups}));
if(before-removed+Buffer.byteLength(text)>198000000)throw Error('selected safe cleanup does not yet leave sufficient directory room');
for(const x of selected)git('rm','--',x.path);
