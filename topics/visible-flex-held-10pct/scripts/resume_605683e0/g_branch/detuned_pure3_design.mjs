import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';

const here=path.dirname(fileURLToPath(import.meta.url)),scripts=path.resolve(here,'../..');
const [portPath,destination]=process.argv.slice(2);
if(!destination)throw Error('Use the original M24 linear-port JSON and a new output path');
function checked(file,sha){
 const bytes=fs.readFileSync(file);
 assert.equal(createHash('sha256').update(bytes).digest('hex'),sha);
 return bytes.toString('utf8');
}
const cfg=JSON.parse(checked(path.join(here,'detuned-pure3-profile.json'),'ceb9fc0f128afc53ace0569a5837c905a7116bf6019a9cb0ea6d0ee2b4d7c987'));
const port=JSON.parse(checked(portPath,'55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2'));
const src=checked(path.join(scripts,'geometry_f9f458c8_cubic_branch.mjs'),'754f6b9462e9022333c7f5ea65dd4628952f5c1e0cbb837391e35b78f7b9f31a');
const mixed=checked(path.join(scripts,'geometry_f9f458c8_mixed_cubic_selection.mjs'),'2fcdf726762281c4ae05c66c686170c34d5406087eb13febabaa3b07ad3faeaa');
const cubic=Function(src.slice(0,src.indexOf('function branchTrials'))+'return cubicBranch')();
const {backwardRay,resonance}=Function(mixed.slice(0,mixed.indexOf('function doubleDown'))+'return {backwardRay,resonance}')();
const levels=[];
for(const N of [960,1920,3840,7680,15360]){
 const delta=resonance(cfg,port.cut,port.linearSlope[0],.06614339005,N);
 const rays=[3,6,9].map((k,j)=>backwardRay(cfg,port.cut,port.linearSlope[j],delta,k,N).ratio);
 const result=cubic(cfg,port.cut,port.linearSlope,delta,N);
 if(!(rays.every(Number.isFinite)&&result.alpha<0&&result.beta>0))throw Error('Invalid fixed-profile transfer');
 levels.push({N,delta,physical_inlet_ratios:rays,alpha:result.alpha,beta:result.beta,
    delta2:result.delta2,cubic_forced_mode9:result.cubic_forced_terminal_9,cubic_homogeneous_mode9:result.cubic_homogeneous_terminal_9,
    original_physical_terminal:result.terminal});
}
fs.writeFileSync(destination,JSON.stringify({scope:'Original Taylor transfer on an independent frozen radial profile',levels},null,2)+'\n',{flag:'wx'});
