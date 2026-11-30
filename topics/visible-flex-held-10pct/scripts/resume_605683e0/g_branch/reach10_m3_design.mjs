import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';

const [tail, destination] = process.argv.slice(2);
if (!destination) throw Error('Usage: node reach10_m3_design.mjs NEW_TAIL_DIRECTORY OUTPUT_JSON');
const here = path.dirname(fileURLToPath(import.meta.url));
const scripts = path.resolve(here, '../..');
function checked(file, sha) {
  const bytes = fs.readFileSync(file);
  assert.equal(createHash('sha256').update(bytes).digest('hex'), sha, file);
  return bytes.toString('utf8');
}
const cfg = JSON.parse(checked(path.join(here, 'reach10-m3-profile.json'),
  '7f54c415fd4ef49004d437fb5e9431f32794764f811b3cddd1d6ac1877e94720'));
const port = JSON.parse(fs.readFileSync(path.join(tail, 'linear-port.json')));
const stats = JSON.parse(fs.readFileSync(path.join(tail, 'summary.json'))).stats;
assert.equal(stats.curvatureBound, 3.2);
assert.equal(stats.wCut, .04);
assert.equal(port.linearSlope.length, 24);
for (const [j, ref] of [16.428711148916904, 5.5393969053330885, -41.50208820456063].entries())
  assert(Math.abs(port.linearSlope[j] - ref) < 5e-9);
function physicalSource(name, sha, end) {
  let src = checked(path.join(scripts, name), sha).split(end)[0];
  assert.equal(src.split('L1=1.5*peak/4').length, 2);
  src = src.replace('L1=1.5*peak/4', 'L1=1.5*peak/' + cfg.prefix_bridge.curvature);
  // Some RK stages request the identical physical arclength several times.
  const ret = 'return F;';
  assert.equal(src.split(ret).length, 2);
  return src.replace(ret, 'for(const p of F){const at=p.at,cached=new Map();'+
    'p.at=s=>{if(!cached.has(s))cached.set(s,at(s));return cached.get(s);};}return F;');
}
const pure = physicalSource('geometry_f9f458c8_cubic_branch.mjs',
  '754f6b9462e9022333c7f5ea65dd4628952f5c1e0cbb837391e35b78f7b9f31a', 'function branchTrials');
const mixed = physicalSource('geometry_f9f458c8_mixed_cubic_selection.mjs',
  '2fcdf726762281c4ae05c66c686170c34d5406087eb13febabaa3b07ad3faeaa', 'function doubleDown');
const {resonance, backwardRay} = Function(mixed + 'return {resonance,backwardRay}')();
const {cubicBranch, linearPhysicalPieces, meridianStages} =
  Function(pure + 'return {cubicBranch,linearPhysicalPieces,meridianStages}')();
function reference(delta, N) {
  let z=0, radius=1, where=null, sampledKs=0, sampledKtheta=0;
  for (const segment of linearPhysicalPieces(delta, cfg, port.cut)) {
    const n=Math.ceil((segment.hi-segment.lo)*N), h=(segment.hi-segment.lo)/n;
    for (let i=0; i<n; i++) {
      const left=segment.lo+i*h, right=left+h;
      const triples=[left,left+h/2,right].map(s=>segment.at(s));
      const speeds=triples.map(([r,v,dv])=>{
        const b=Math.sqrt(1-v*v);
        sampledKs=Math.max(sampledKs,Math.abs(dv/b));
        sampledKtheta=Math.max(sampledKtheta,b/r);
        return b;
      });
      z+=h*(speeds[0]+4*speeds[1]+speeds[2])/6;
      const r=triples[2][0];
      if (Math.hypot(r,z)>radius) {radius=Math.hypot(r,z);where={s:right,r,z};}
    }
  }
  const bound=Math.max(...meridianStages(cfg,delta).rows.map(({u,v,L})=>
    Math.abs(v-u)/(.95*L*Math.sqrt(1-Math.max(u*u,v*v)))));
  return {rotational_radius:radius, diameter_before_tail:2*radius, maximum_location:where,
    cut_height:z, shoulder_meridian_bound:bound, sampledKs, sampledKtheta,
    tail_enclosure_diameter:2*Math.hypot(port.cut.radius,z+stats.heightSpan)};
}
const levels=[];
for (const N of [960,2400,4800,9600,15360]) {
  const delta=resonance(cfg,port.cut,port.linearSlope[0],.069068991,N);
  const rays=[3,6,9].map((m,j)=>backwardRay(cfg,port.cut,port.linearSlope[j],delta,m,N).ratio);
  const r=cubicBranch(cfg,port.cut,port.linearSlope,delta,N);
  levels.push({N,delta,rays,alpha:r.alpha,beta:r.beta,delta2:r.delta2,
    cubic_terminal:r.terminal,reference:reference(delta,Math.min(N,9600))});
}
fs.writeFileSync(destination, JSON.stringify({scope:'New M3 finite-order shoulder on the original 24-mode cut',levels},null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify(levels.at(-1).reference));
