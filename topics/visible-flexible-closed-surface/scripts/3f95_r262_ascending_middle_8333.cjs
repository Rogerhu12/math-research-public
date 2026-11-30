'use strict';
// Rebind the two genuine 8333 curvature coverages to the existing complete
// 0.92/0.82-arm material target. Inputs are the two original job stdout files.
const OLD='3db2f384edf220a3949ca032193994729961b63b47442660aa02998b0abc4590';
const LATE='650c432a62ee390d0c5721b22f28275f90083e4ac34fc5a111ac118c1dfe1357';
const TARGET='bc8beff33e4549bba29b3be65fcb972a8833611acdcb30966dbd42e11b744708';
const FIELD='8333366613f6b9b4ffdd6b7effcf2aafea75a77fb979e1650b071aaefe554dec';
const COEF='4465d6609e10d66ef1934dbfe9658969fa2c43d2ceb707fb4945609913773ea0';
function rows(log){
 return log.split('\n').flatMap(line=>{
  const i=line.indexOf('{');if(i<0)return [];
  try{return [{raw:line.slice(i),v:JSON.parse(line.slice(i))}]}catch{return []}
 });
}
function receipt(lines,id,stage,hash){
 const hit=lines.filter(q=>q.v.receipt===id&&(!stage||q.v.stage===stage));
 if(hit.length!==1)throw Error('Missing unique original printed receipt '+id);
 let raw=hit[0].raw.replace(/,\s*"receipt"\s*:\s*"[0-9a-f]{64}"\s*}\s*$/,'}');
 if(stage)raw=raw.replace(/^\{\s*"stage"\s*:\s*"separate_8333_two_terminal_spans_real_curvature"\s*,\s*/,'{');
 if(hash(raw+'\n')!==id)throw Error('Literal numerical receipt bytes differ '+id);
 return hit[0].v;
}
function build(prior,originalLog,laterLog,hash){
 const old=rows(originalLog),newer=rows(laterLog),q=receipt(old,OLD,null,hash);
 const a=receipt(newer,LATE,'separate_8333_two_terminal_spans_real_curvature',hash);
 const segments=old.map(z=>z.v).filter(z=>z.stage==='directed_crown_child_segment');
 const certified=prior.actual_family;
 if(prior.complete_metric_sha256!==TARGET||prior.actual_family_sha256!=='a21b18a614d3a5a5aae82236d2a5a1c2f21728bf9b12aeb39921dec1f40958d0'||
   prior.prospective_radius!==.107||prior.prospective_curvature_cap!==9.34||
   q.field!==FIELD||q.coefficient!==COEF||a.physical!==FIELD||a.coefficient!==COEF||
   a.base!==certified.base||q.additive_position.field!==a.base||a.actual_spline_authentication.coefficient!==certified.base_coefficient||
   q.frame!==a.frame||q.observer_target!==a.metric||q.observer_target!==prior.complete_metric.numerical_observer||
   q.source_span!==344||a.original_R358_span!==344||q.reference_frame==null||
   a.original_full_receipt!==OLD||q.summary.boxes!==5832704||q.summary.leaves!==1424||
   q.summary.metric_failed!==0||q.summary.geometry_failed!==27||q.halfsector_angular!==4096||
   a.threshold!==9.34||a.minimum_sylvester<=0||a.failed!==0||a.depth14_units!==512||
   a.cells!==86016||a.leaves!==21||a.angular_halfsector!==4096||a.actual_root_spans.join(',')!=='62,63')
  throw Error('Different parent, genuine physical proof, phase, curvature or full metric');
 if(segments.length!==64||segments.some((s,i)=>s.segment!==i||s.leaves<=(i?segments[i-1].leaves:0)||
   s.failures!==(i<62?0:i===62?16:27))||segments[61].leaves!==1350||segments[63].leaves!==q.summary.leaves)
  throw Error('Original unresolved cells are not confined to the two repaid radial spans');
 const b=q.summary;
 if(!(b.area>0&&b.W>.115001&&b.rho>.415001&&b.z>.348001&&
      b.norm<1.78068&&b.mixed<3.634859&&b.gram<q.nested_parent.witness&&
      q.nested_parent.field===certified.increment))
  throw Error('The original full physical bounds do not fit the actual middle arms');
 const family={schema:'R366-middle-arms-actual-additive-position-v2',complete_metric:TARGET,
   base:certified.base,base_coefficient:certified.base_coefficient,increment:FIELD,coefficient:COEF};
 return {complete_metric:TARGET,actual_family:family,family_sha256:hash(JSON.stringify(family)),
  old_long_arm_numerical_observer:q.observer_target,same_complete_target_parent:prior.actual_family_sha256,
  nonarm_field:FIELD,old_root_spans_at_8_69:62,old_paid_inside_leaves:segments[61].leaves,
  repaid_root_spans:[62,63],terminal_9_34_sylvester:a.minimum_sylvester,own_gram_upper:b.gram,
  true_parent_point_lower:q.nested_parent.witness,geometry_radius:.107,absolute_curvature_gate:9.34,
  diameter_upper:prior.geometry.arms.D_upper,reach_over_D:prior.geometry.arms.future_reach_over_D,
  held_over_D:prior.geometry.arms.held_over_D,quotient_over_D:prior.geometry.arms.quotient_over_D,
  H_over_D:prior.geometry.arms.H_over_D,receipts:[OLD,LATE]};
}
module.exports={build};
if(typeof require!=='undefined'&&require.main===module){
 const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
 const h=s=>crypto.createHash('sha256').update(s).digest('hex');
 const scripts=n=>fs.readFileSync(path.join(__dirname,n),'utf8');
 const prior=require('./3f95_r262_ascending_real_middle_arms.cjs').build(scripts('2ecf-adjacent-low-ports-directed-geometry.cjs'),
      scripts('3f95_short_r351_reduced_torus_arms.cjs'),h);
 if(process.argv.length!==4)throw Error('Provide job141638739034.log and job141656059866.log');
 console.log(JSON.stringify(build(prior,fs.readFileSync(process.argv[2],'utf8'),fs.readFileSync(process.argv[3],'utf8'),h)));
}
