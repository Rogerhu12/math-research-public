'use strict';
// Pay only the unproved 6ad9 leaf cells. The old and new kernels remain separately identified.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const canonical=require('./3f95_short_waist_d2_joint_exchange_gram.cjs');
const base=require('./3f95_short_waist_d2_tiled_meridian_tube.cjs');
const sparse=require('./3f95_short_waist_d2_sparse_normal_rows.cjs');
const parentSha='44675be10b2a7ebec63b96a7bc896b7294718374bd40abc84595ba49385fb0a8';
const panels=8192;
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const [dir,pfile,output,max='17',budget='4']=process.argv.slice(2);
if(!output||!Number.isSafeInteger(+budget)||+budget<1||!Number.isSafeInteger(+max)||+max<1)throw Error('usage: FIELD-DIR ORIGINAL-4096-PARTIAL OUTPUT MAX-LEVELS ROW-BUDGET');
const data=canonical.input(dir),raw=fs.readFileSync(pfile);
if(sha(raw)!==parentSha)throw Error('unrecognized partial 6ad9 certificate');
const initial=JSON.parse(raw);
const tags=[data.tags[0],...data.tags.slice(2)];
if(initial.history.length!==7||initial.history.at(-1).angles!==4096||
 initial.progress.n!==8192||initial.progress.cursor!==352||initial.rows.length!==1692||
 JSON.stringify(initial.tags)!==JSON.stringify(tags))throw Error('different parent computation');
const files=Object.keys(require.cache).filter(f=>path.basename(f).startsWith('3f95_')).sort();
const sources=Object.fromEntries(files.map(f=>[path.basename(f),sha(fs.readFileSync(f))]));
const continuation=JSON.stringify({parentSha,fields:data.tags,sources});
let state={...initial,alwaysDouble:true};
if(fs.existsSync(output)){
  state=JSON.parse(fs.readFileSync(output));
  if(state.continuation!==continuation||state.alwaysDouble!==true||
    JSON.stringify(state.tags)!==JSON.stringify(tags))throw Error('different kernel or field in checkpoint');
}
if(state.rows.length){
  const setupRows=state.rows.concat(state.progress?.next??[]);
  const o=sparse.setup(data.field,data.physical,panels,setupRows,true);
  while(state.rows.length&&state.history.length<+max){
    state=base.step(o,state,r=>console.log(JSON.stringify(r)),32,+budget,sparse);
    state.continuation=continuation;
    fs.writeFileSync(output+'.tmp',JSON.stringify(state)+'\n');
    fs.renameSync(output+'.tmp',output);
  }
}
console.log(JSON.stringify({field:data.tags.at(-1),levels:state.history.length,radialRows:state.rows.length,zeroUnpaid:!state.rows.length}));
if(state.rows.length)process.exitCode=1;
