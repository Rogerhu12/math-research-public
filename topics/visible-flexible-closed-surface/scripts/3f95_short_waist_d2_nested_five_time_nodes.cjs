'use strict';

const fs=require('node:fs'),crypto=require('node:crypto');
const T=require('./3f95_short_waist_d2_independent_phase_positions.cjs');
const N=require('./3f95_short_waist_d2_ninth_closed_positions.cjs');
const frozen=require('./3f95_short_waist_d2_frozen_first_temporal_vertex.cjs');
const hash=x=>crypto.createHash('sha256').update(x).digest('hex');
const zeroSHA=N.id(Array(1634).fill(0));

function check(g,identity) {
  T.validate(g);
  if(JSON.stringify(g.identity)!==JSON.stringify(identity)||g.origin!==frozen.carrier||
    g.previousStatic!==frozen.parent||g.R!==44||g.M!==12||
    g.controls.length!==5||g.controls.some(a=>a.length!==1634)||
    g.done.length!==5||g.history.length!==5||g.done.some(x=>typeof x!=='boolean')) throw Error('different nested time field');
  for(const j of [0,2,4]) if(!g.done[j]||g.ids[j]!==zeroSHA)throw Error('old node was moved');
  for(const j of [1,3]) if(!g.done[j]&&g.ids[j]!==zeroSHA)throw Error('unreported physical node');
}

function run(dir,parentFile,out,limit=2) {
  if(!Number.isSafeInteger(limit)||limit<1||limit>2)throw Error('choose one or two new nodes');
  const raw=fs.readFileSync(parentFile),base=JSON.parse(raw);
  const d=T.inputs(dir);
  frozen.input(dir,parentFile);
  T.chain(d,[base]);
  const installed=Object.fromEntries(Object.keys(require.cache).sort()
    .filter(p=>require('node:path').basename(p).startsWith('3f95_'))
    .map(p=>[require('node:path').basename(p),hash(fs.readFileSync(p))]));
  const identity={parentManifest:hash(raw),parent:base.sha,parentGroups:base.ids,body:d.tags,
    material:frozen.chart,freeNodes:[1,3],time:'nested-S5-on-[0,pi/2]',sources:installed};
  let g;
  if(fs.existsSync(out))g=JSON.parse(fs.readFileSync(out));
  else {
    const controls=Array.from({length:5},()=>Array(1634).fill(0));
    g={identity,native:base.native,band:base.band,spatial:d.tags,origin:base.sha,
      previousStatic:frozen.parent,R:44,M:12,phases:[0,1,2,3,4].map(j=>j*Math.PI/8),
      controls,ids:controls.map(N.id),sha:N.id(controls.flat()),done:[true,false,true,false,true],
      history:Array(5).fill(null)};
  }
  check(g,identity);
  const saved=[];
  for(const j of [1,3]) {
    if(g.done[j]||saved.length===limit)continue;
    const z=T.node(d,j,5,44,12,'full',[base]);
    if(!z.row.accepted&&z.coeff.some(x=>x!==0))throw Error('unaccepted nonzero correction');
    g.controls[j]=z.coeff;g.ids[j]=N.id(z.coeff);g.sha=N.id(g.controls.flat());
    g.done[j]=true;g.history[j]=z.row;check(g,identity);
    const tmp=out+'.'+process.pid+'.tmp';
    fs.writeFileSync(tmp,JSON.stringify(g)+'\n');fs.renameSync(tmp,out);
    const s={j,h:g.phases[j],accepted:Boolean(z.row.accepted),group:g.ids[j],sha:g.sha,
      unknowns:z.row.unknowns,residual:z.row.residual,
      oldGram:z.row.old.G,newGram:z.row.accepted?.G??z.row.old.G};
    saved.push(s);console.log(JSON.stringify(s));
  }
  return {sha:g.sha,done:g.done,updated:saved.length};
}

module.exports={check,run};
if(require.main===module) {
  const [dir,parentFile,out,limit='2']=process.argv.slice(2);
  if(!out)throw Error('usage: FIELD-DIRECTORY THREE-VERTEX-MANIFEST OUT [1|2]');
  console.log(JSON.stringify(run(dir,parentFile,out,Number(limit))));
}
