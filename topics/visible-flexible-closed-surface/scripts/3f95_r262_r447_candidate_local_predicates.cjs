'use strict';

// Cross-check actual selected neighborhoods using the common exact six-jet
// consumer. The exhaustive cover is computed by the independent Python pass.
const fs=require('fs'),I=require('./3f95_r262_binary_interval.cjs');
const A=require('./3f95_root_complete_arc_certificate.cjs');
const D=require('./3f95_r262_r452_corrected_geometry.cjs');
const q=I.rat,field=JSON.parse(fs.readFileSync(process.argv[2],'utf8')),
  rank=JSON.parse(fs.readFileSync(process.argv[3],'utf8')),
  packets=fs.readFileSync(process.argv[4],'utf8').trim().split(/\r?\n/).map(x=>JSON.parse(x));
const arc=A.canonicalArc(A.gauss32(),I.real(field.root_outer)),shape=D.make(field,rank,arc);
const opts={tube_radius:q(367,1000),torus_major:q(69,80),normal_sign:-1};
const H=I.real(field.phase_end);
const times=[q(0),I.mul(q(1,2),H),H];
let checks=0,passes=0;
for(const p of packets)for(const h of times){
  const g=shape.active(p,h,opts).geometry;
  if(!g.normal_defined)throw Error('actual native plus correction lacks an enclosed normal');
  checks++;if(g.local_geometry_pass)passes++;
}
for(const j of [1,2,3,4]){
  const x=j===1?q(11,12):j===4?q(1,12):q(7,10);
  for(const h of times){
    const g=shape.static(j,x,q(0),h,opts);
    if(!g.normal_defined)throw Error('actual static/marked patch lacks an enclosed normal');
    checks++;if(g.local_geometry_pass)passes++;
  }
}
console.log(JSON.stringify({stage:'actual-selected-r447-six-jet-predicate-cross-check',
  field:rank.field,checks,strict_local_pass:passes,all_material_claim:false,
  source:require('crypto').createHash('sha256').update(fs.readFileSync(__filename)).digest('hex')}));
