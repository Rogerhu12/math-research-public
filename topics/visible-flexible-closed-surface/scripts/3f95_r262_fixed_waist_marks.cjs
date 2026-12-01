'use strict';

const C = require('./3f95_root_complete_correction_interval.cjs');
const I = require('./3f95_r262_binary_interval.cjs');
const M = require('./3f95_root_r447_mark_persistence.cjs');

function combined(first, second) {
  if (first.phase_end !== second.phase_end || first.rotation_rate !== 1 ||
      second.rotation_rate !== 1 || first.root_outer !== second.root_outer)
    throw Error('different meridian, material phase or registered rotation rate');
  const a = C.make(first), b = C.make(second);
  return {six(q,u,h) {
    const x = a.six(q,u,h).world, y = b.six(q,u,h).world;
    if (x.length !== 6 || y.length !== 6) throw Error('missing position jets');
    return {world:x.map((v,k) => v.map((c,j) => I.add(c,y[k][j])))};
  }};
}

function fixture() {
  const f={phase_end:Math.PI/3,rotation_rate:1,root_outer:-.38830296935,
    spans:8,modes:2,time_degree:1};
  const count=2*8*5*3;
  const first={...f,coefficients:Array.from({length:count},(_,i)=>((7*i)%11-5)/1048576)};
  const second={...f,coefficients:Array.from({length:count},(_,i)=>((5*i)%13-6)/2097152)};
  const sum={...f,coefficients:first.coefficients.map((x,i)=>x+second.coefficients[i])};
  const q=[I.rat(3,8),I.rat(1,4),I.rat(-1,6)];
  const h=I.rat(1,4),u=I.rat(3,4);
  const unpack=combined(first,second).six(q,u,h).world;
  const direct=C.make(sum).six(q,u,h).world;
  let checked=0;
  for(let k=0;k<6;k++) for(let j=0;j<3;j++) {
    if(unpack[k][j][0]>direct[k][j][1] || direct[k][j][0]>unpack[k][j][1])
      throw Error('distinct basis sums give disjoint physical jet bounds');
    checked++;
  }
  const original=M.certify(sum,8), replacement=M.certify(sum,8,C.make(sum));
  if(JSON.stringify(original)!==JSON.stringify(replacement))throw Error('default marker evaluator changed');
  return {six_jet_scalar_interval_intersections:checked,
    default_vs_explicit_mark_report_equal:true,
    all_four_test_projections:original.all_mark_normal_projections_nonzero};
}

function main(input) {
  const fs=require('fs'), hash=x=>require('crypto').createHash('sha256').update(x).digest('hex');
  const p=JSON.parse(fs.readFileSync(input,'utf8')), id=p.identity;
  if(id.native_physical!=='0d57aa078722ddc8b0f5c5e89859d3dfbf16a02efdbdd091d932ac515743f0ad' ||
     id.fixed_metric!=='03bc2d7ef056acbce66da6d86b30b187797835bc23e1ea6def54d9b08f6e43b8' ||
     id.discovery_archive!==p.discovery.archive || id.fixed_archive!==p.fixed.archive ||
     id.discovery_coefficients!==p.discovery.field || id.fixed_increment!==p.fixed.field ||
     p.discovery.root_outer!==p.fixed.root_outer || p.discovery.phase_end!==Math.PI/3 ||
     p.fixed.phase_end!==Math.PI/3 || JSON.stringify(p.discovery.roots)!==JSON.stringify(p.fixed.roots) ||
     !/^[0-9a-f]{64}$/.test(p.physical))
    throw Error('different frozen metric, physical field, or endpoint archives');
  for(const f of [p.discovery,p.fixed]) {
    if(f.coefficients.length!==(f.time_degree+1)*f.spans*(2*f.modes+1)*3)
      throw Error('incomplete Cartesian tensor');
    const bytes=Buffer.alloc(f.coefficients.length*8);
    f.coefficients.forEach((v,i)=>{if(!Number.isFinite(v))throw Error('nonfinite position');bytes.writeDoubleLE(v,8*i);});
    if(hash(bytes)!==f.field)throw Error('field does not match its registered coefficients');
  }
  const evaluator=combined(p.discovery,p.fixed);
  let r, parts;
  for(parts of [8,32,128]) {
    r=M.certify(p.discovery,parts,evaluator);
    if(r.all_mark_normal_projections_nonzero)break;
  }
  return {stage:'two-archive-fixed-complete-marked-chords',physical:p.physical,
    discovery_archive:id.discovery_archive,fixed_archive:id.fixed_archive,fixed_metric:id.fixed_metric,
    closed_phase_cells_per_mark:parts,all_four_marks:r.all_four_marks,
    all_six_identified_chords:r.all_six_identified_chords,
    positive_delta_E_if_own_endpoints_embedded:r.positive_delta_E_if_complete_endpoint_images_embedded,
    independent_full_embedding_required:true,source:hash(fs.readFileSync(__filename))};
}

module.exports={combined,fixture};
if(require.main===module)console.log(JSON.stringify(process.argv[2]==='--fixture'?fixture():main(process.argv[2])));
