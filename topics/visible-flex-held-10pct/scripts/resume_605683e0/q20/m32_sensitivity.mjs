// Compare original stage tangents and actual one-ULP source changes on the saved M32 plateau.
import fs from 'node:fs';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
import {gzipSync,gunzipSync} from 'node:zlib';
import assert from 'node:assert/strict';
const [recovered,run,dir]=process.argv.slice(2);
const cfg=JSON.parse(fs.readFileSync(path.join(run,'config.json')));
const read=f=>JSON.parse(gunzipSync(fs.readFileSync(path.join(dir,f))));
const points=read('top-physical.json.gz').points;
const src=path.resolve(recovered,'bundle/topics/visible-flexible-closed-surface/scripts');
const root=path.join(src,'../repro/source-root'),cache=path.join(root,'topics/large-amplitude-twist-flex/scripts');
process.env.VISIBLE_FLEX_SOURCE_ROOT=root;process.env.CLOSING_TAIL_CACHE=cache;
const load=(p,f)=>import(pathToFileURL(path.join(p,f)));
const {createRecalibrationFactory}=await load(src,'closing_weighted_tail.mjs');
const {subdividePhysical}=await load(src,'950f-tail-subdivision.mjs');
const {createFastSplitFluxMomentumTailEngine}=await load(cache,'f6tail_fast_split_flux_engine.mjs');
const {createFourierProductVariationalEngine}=await load(src,'78718-tail-fourier-product-flow.mjs');
const physical=createRecalibrationFactory(cfg).assemble(),full=subdividePhysical(physical,cfg.depth,16),split=subdividePhysical(physical,cfg.depth,32);
const buffer=new ArrayBuffer(8),float=new Float64Array(buffer),bits=new BigUint64Array(buffer);
function next(x,d){if(x===0)return d*Number.MIN_VALUE;float[0]=x;bits[0]+=BigInt(Math.sign(x)*d);return float[0];}
const result=[];
for(const P of points){
 const c=full.cells[P.n],o={modes:32,spacing:2,quadrature:384,mu:c.mu,orientation:1,projectionFloor:cfg.projectionFloor};
 const e=createFourierProductVariationalEngine(o,createFastSplitFluxMomentumTailEngine(o));
 const shape=Float64Array.from([...P.source,0,0]),J=(v,cell,steps)=>e.flowStateWithJacobian(v,cell.profiles,{stepsPerSegment:steps});
 const f=J(shape,c,4),s1=split.cells[2*P.n+1],s2=split.cells[2*P.n],h1=J(shape,s1,2),h2=J(h1.state,s2,2);
 for(let j=0;j<64;j++)assert.equal((j<32?f.state[j]:f.state[j]/c.portRatio)-P.target[j],P.native_residue[j]);
 function derivatives(flow,input,ratio){const a=[];for(let j=0;j<64;j++){const ulp=next(input[j],1)-input[j],d=flow.tangent[61*64+j]/ratio;a.push({j,d,ulp,normal:Math.abs(d*ulp/P.scale)});}return a.toSorted((a,b)=>b.normal-a.normal);}
 const fullD=derivatives(f,shape,c.portRatio),innerD=derivatives(h1,shape,s1.portRatio),outerD=derivatives(h2,h1.state,s2.portRatio);
 const columnTests=[];
 function stateFlow(input){let s=Float64Array.from(input);for(let k=0;k<P.grid.length-1;k++)s=e.rk4(s,c.profiles[0],P.grid[k],P.grid[k+1]-P.grid[k]);return s[61]/c.portRatio;}
 for(const v of fullD.slice(0,4)){const tests=[];for(const d of [-1,1]){
  const q=Float64Array.from(shape);q[v.j]=next(q[v.j],d);tests.push((stateFlow(q)-f.state[61]/c.portRatio)/P.scale);
 }columnTests.push({...v,observed:tests});}
 const splitChange=Math.max(...Array.from(f.state.slice(0,64),(v,j)=>Math.abs((v-h2.state[j])/(j>=32?c.portRatio:1)/P.scale)));
 const row={stage:P.n,splitChange,fullSum:fullD.reduce((a,b)=>a+b.normal,0),innerSum:innerD.reduce((a,b)=>a+b.normal,0),outerSum:outerD.reduce((a,b)=>a+b.normal,0),columnTests};
 result.push(row);console.log(JSON.stringify(row));
}
fs.writeFileSync(path.join(dir,'local-sensitivity.json'),JSON.stringify(result,null,2)+'\n');
