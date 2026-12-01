'use strict';

const prefix = require('./3f95_root_material_margin_d2_prefix.cjs');
const observer = require('./3f95_r262_d2_planar_band_observe.cjs');
const model = require('./3f95_short_waist_d2_full_complement.cjs');
const physical = require('./3f95_short_waist_d2_closed_position_steps.cjs');
const exchange = require('./3f95_short_waist_d2_prefix_position_exchange.cjs');
const crypto = require('node:crypto');

const firstSHA = '47f3848177d91a1b8fc7a259481f022927cb90bba45ce986fc2fe59c3e8e47ab';
const phases = [0, .523, Math.PI / 2];

function bytes(c) {
  const b = Buffer.alloc(8 * c.length);
  c.forEach((v,i) => b.writeDoubleLE(v,8*i));
  return b;
}

function section(body) {
  return {...physical.fixed,delta:body.knots.at(-1)-1,fixedBand:body,
    innerRelease:1,decay1:.7,decay2:.48};
}

function mesh(body,angles,junctions,flatSamples,radialOffset,offset,mode,radial) {
  const opts={...section(body),angles,junctions,flatSamples,radialOffset,offset};
  return physical.prepare(model.full(opts),mode,radial,angles,offset);
}

function solve(body,second,prior,save) {
  const m=second?6:4, k=second?17:12, flat=second?22:20;
  const train=mesh(body,96,second?36:34,flat,second? .271:.191,second? .327:.137,m,k);
  const regular=mesh(body,24,second?11:12,flat,second? .091:.28,.27,m,k);
  const parent=new Float64Array(train.cols.length);
  if (second) {
    const source=physical.prepare({tables:[],S:1},4,12,20).cols;
    for(let i=0;i<train.cols.length;i++) {
      const {j,k,axis}=train.cols[i];
      const idx=source.findIndex(t=>t.j===j&&t.k===k&&t.axis===axis);
      if(idx>=0)parent[i]=prior[idx];
    }
  }
  const result=exchange.robust(train,regular,parent,second?20:10);
  const file=bytes(result.c);
  const coefficientSHA=crypto.createHash('sha256').update(file).digest('hex');
  if(save)require('node:fs').writeFileSync(save,file);
  const test=mesh(body,128,second?80:77,flat,.319,.41,m,k);
  const observations=phases.map(phase=>({phase,parent:physical.score(test,parent,phase),
    child:physical.score(test,result.c,phase)}));
  return {coefficients:result.c,report:{coefficientSHA,columns:train.cols.length,
    accepted:result.history.length-1,training:result.history,observations}};
}

function main() {
 const body=prefix.build(),sha=observer.coefficientDigest(body);
 const args=process.argv.slice(2),flag=args.indexOf('--new-prefix');
 const independent=flag>=0,expected=independent?args[flag+1]:prefix.registered;
 if(typeof expected!=='string'||!/^[a-f0-9]{64}$/.test(expected)||sha!==expected)
   throw Error('unexpected original 216-interval field, actual '+sha);
 if(independent&&args.includes('--second'))throw Error('independent manifest currently covers the first 91 controls');
 const save=args.includes('--save');
 const result=solve(body,false,null,save?'waist-prefix-91.f64le':null);
 const output={parent:sha,stage:1,...result.report};
 if(independent){
   const auth=require('./3f95_short_waist_d2_prefix_manifest.cjs');
   const raw=bytes(result.coefficients),manifest=auth.record(body,expected,raw,result.report);
   auth.verify(body,raw,manifest,expected);output.manifest=manifest;
   if(save)require('node:fs').writeFileSync('waist-prefix-91.manifest.json',JSON.stringify(manifest,null,2)+'\n');
 }
 console.log(JSON.stringify(output));
 if(args.includes('--second')){
   if(result.report.coefficientSHA!==firstSHA)throw Error('different first-stage coefficient bytes');
   const next=solve(body,true,result.coefficients,args.includes('--save')?'waist-prefix-enlarged.f64le':null);
   console.log(JSON.stringify({parent:result.report.coefficientSHA,stage:2,...next.report}));
 }
}
if(require.main===module)main();
module.exports={section,mesh,solve,firstSHA};
