import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
import assert from 'node:assert/strict';

const here=path.dirname(fileURLToPath(import.meta.url));
const scripts=path.resolve(here,'../..');
const original=fs.readFileSync(path.join(scripts,'geometry_f9f458c8_mixed_cubic_selection.mjs'),'utf8');
const sha=x=>createHash('sha256').update(x).digest('hex');
assert.equal(sha(original),'2fcdf726762281c4ae05c66c686170c34d5406087eb13febabaa3b07ad3faeaa');
const [portFile,out]=process.argv.slice(2);
if(!out)throw Error('Usage: node mixed14_design.mjs ACTUAL-M24-PORT.json NEW-OUTPUT.json');
const portBytes=fs.readFileSync(portFile);
assert.equal(sha(portBytes),'55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2');
const profile=fs.readFileSync(path.join(here,'mixed14-profile.json'));
assert.equal(sha(profile),'143664c58cec621f0d85495e6a15075a25d60ba828b9903a1c1d382935108ddd');
const port=JSON.parse(portBytes),cfg=JSON.parse(profile);
const start=original.indexOf('function solveShape('),end=original.indexOf('function cubicSelectionOutputs(');
assert.ok(start>0 && end>start);
function once(input,before,after){
  assert.equal(input.split(before).length,2);
  return input.replace(before,after);
}
let solver=original.slice(start,end);
solver=once(solver,'delta,N,.15)','delta,N,7/50)');
solver=once(solver,'[.85,.15][i]','[43/50,7/50][i]');
const {tuneLength,skewedUp,backwardRay,mixedCubicProjection,fullSecond}=Function(
  original.slice(0,start)+solver+'return {tuneLength,skewedUp,backwardRay,mixedCubicProjection,fullSecond};')();
const root=[];
let previous={L:.07218405752,v:.03747915659,delta:.0729763134};
for(const N of [1200,2400,4800,9600,19200]){
  previous=tuneLength(cfg,port.cut,port.linearSlope,N,previous.L,previous.v,previous.delta);
  const {L,v,delta,d2,v2,at15}=previous,shape=skewedUp(cfg,L,v);
  const inlet=[3,9].map(k=>backwardRay(shape,port.cut,port.linearSlope[k/3-1],delta,k,N).ratio);
  root.push({N,L,v,delta,d2,v2,compatibility:at15,inlet});
}
const fixed=[],fraction=7/50,delta=.07295596444;
for(const N of [4800,9600,19200]){
  const cubic=mixedCubicProjection(cfg,port.cut,port.linearSlope,delta,N,fraction);
  const second=fullSecond(cfg,port.cut,port.linearSlope,delta,N,fraction);
  fixed.push({N,inlet:second.linear_inlet_height_ratios,compatibility:cubic.compatibility,
    primary_d2:cubic.delta2_from_primary,secondary_d2:cubic.delta2_from_secondary,
    even_coefficients:second.even_modes.map(x=>[x.mode,x.alpha])});
}
const report={fraction,physical_profile_sha256:sha(profile),fixed_delta:delta,root,fixed,
  original_source_sha256:sha(original),full_BVP_accepted:false};
fs.writeFileSync(out,JSON.stringify(report,null,2)+'\n',{flag:'wx'});
