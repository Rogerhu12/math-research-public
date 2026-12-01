'use strict';
// Pay only the unproved ee6d leaf cells. The old and new kernels remain separately identified.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const canonical=require('./3f95_short_waist_d2_canonical_meridian_gram.cjs');
const base=require('./3f95_short_waist_d2_tiled_meridian_tube.cjs');
const sparse=require('./3f95_short_waist_d2_sparse_normal_rows.cjs');
const parentSha='848c5a9b71d63118964a5d774f4eb8b196a8e9f690bda226699a116e4647756f';
const parentRoot='df6374acb2a004e8dbc213401313df248aa2a0104afa637f822844c844893b33';
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const [dir,pfile,output,max='17',budget='4']=process.argv.slice(2);
if(!output||!Number.isSafeInteger(+budget)||+budget<1||!Number.isSafeInteger(+max)||+max<1)throw Error('usage: FIELD-DIR ORIGINAL-32768-PARTIAL OUTPUT MAX-LEVELS ROW-BUDGET');
const data=canonical.input(dir),raw=fs.readFileSync(pfile);
if(sha(raw)!==parentSha)throw Error('unrecognized partial ee6d certificate');
const initial=JSON.parse(raw);
if(initial.oldsha!==parentRoot||initial.mode!=='tube'||initial.steps!==8192||initial.nbase!==128||
 initial.history.length!==10||initial.history.at(-1).angles!==32768||initial.progress.n!==65536||initial.progress.cursor!==144||
 JSON.stringify(initial.fields)!==JSON.stringify(data.tags))throw Error('different parent computation');
const files=Object.keys(require.cache).filter(f=>path.basename(f).startsWith('3f95_')).sort();
const sources=Object.fromEntries(files.map(f=>[path.basename(f),sha(fs.readFileSync(f))]));
const continuation=JSON.stringify({parentSha,fields:data.tags,sources});
let state=initial;
if(fs.existsSync(output)){
  state=JSON.parse(fs.readFileSync(output));
  if(state.continuation!==continuation||state.signature!==initial.signature||state.oldsha!==parentRoot||
    JSON.stringify(state.fields)!==JSON.stringify(data.tags))throw Error('different kernel or field in checkpoint');
}
if(state.rows.length){
  const setupRows=state.rows.concat(state.progress?.next??[]);
  const o=sparse.setup(data.field,data.physical,initial.steps,setupRows);
  while(state.rows.length&&state.history.length<+max){
    state=base.step(o,state,r=>console.log(JSON.stringify(r)),32,+budget,sparse);
    state.continuation=continuation;
    fs.writeFileSync(output+'.tmp',JSON.stringify(state)+'\n');
    fs.renameSync(output+'.tmp',output);
  }
}
console.log(JSON.stringify({field:data.tags.at(-1),levels:state.history.length,radialRows:state.rows.length,zeroUnpaid:!state.rows.length}));
if(state.rows.length)process.exitCode=1;
