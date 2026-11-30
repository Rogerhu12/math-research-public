// Actual fixed microtail material geometry at both physically used depths and on the rotational interior.
import fs from 'node:fs';
import zlib from 'node:zlib';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {pathToFileURL} from 'node:url';
import {scaledMicroTail} from './threefold_micro_scale.mjs';
const [src,cfgfile,pktFile,out]=process.argv.slice(2),sha=b=>createHash('sha256').update(b).digest('hex');
const b=fs.readFileSync(cfgfile),cp=JSON.parse(zlib.gunzipSync(fs.readFileSync(pktFile))),srcid='fcee905733016eff919ff6ca42bd3b345aefb2fd547435332ee8ef5b679ddd51';
if(sha(b)!==srcid||cp.source.template_config!==srcid||cp.response.converged!==true)throw Error('Wrong actual physical geometry');
const cfg=JSON.parse(b),root=path.join(src,'repro/source-root');
process.env.VISIBLE_FLEX_SOURCE_ROOT=root;process.env.CLOSING_TAIL_CACHE=path.join(root,'topics/large-amplitude-twist-flex/scripts');
const {createRecalibrationFactory}=await import(pathToFileURL(path.join(src,'scripts/closing_weighted_tail.mjs')));
const physical=scaledMicroTail(createRecalibrationFactory(cfg).assemble(),cp.source.h,cp.source.gamma,srcid);
const depth=cp.response.checkpoint.parameters.physicalDepth,rows=[],cuff=physical.parameters.rCuff;
let indistinct=0,maxDeepW=0,maxDeepWP=0;
for(let n=0;n<physical.cells.length;n++){
 for(const p of physical.cells[n].profiles){
  for(let i=0;i<=64;i++){
   const v=p(i/64),w=Math.exp(v.logw),wp=w*v.dlogwdx/v.drdx;
   if(n>=depth+1){maxDeepW=Math.max(maxDeepW,w);maxDeepWP=Math.max(maxDeepWP,Math.abs(wp));}
   if(n<=32 && v.r>cuff)rows.push([v.r,w,wp,n]);else indistinct++;
  }
 }
}
const end=physical.cells[depth].profiles[0](0).r;
if(!(end>cuff))throw Error('Active terminal circle is inside the flat cuff');
const raw={source_packet:sha(fs.readFileSync(pktFile)),source_config:srcid,cuff,contraction_inner_r:end,raw_depth:depth,
 max_sampled_w_in_rotational_inner_cells:maxDeepW,max_sampled_wprime_in_rotational_inner_cells:maxDeepWP,
 rows,samples_not_exported_beyond_32_or_at_cuff:indistinct,scope:'Sampled finite material. Exact inner surface is the rotational graph of the same original fixed meridian.'};
fs.writeFileSync(out,zlib.gzipSync(JSON.stringify(raw)));console.log(JSON.stringify({rows:rows.length,cuff,end,maxDeepW,maxDeepWP}));
