'use strict';

// A separate geometric conclusion: the four distinct non-Lipschitz curvature
// marks remain identifiable after the COMPLETE Cartesian correction. The
// integral arc convention is the canonical one enclosed by the arc consumer.
// This file does not certify the numerical parent ODE or any normal tube.
const I=require('./3f95_r262_binary_interval.cjs');
const A=require('./3f95_root_complete_arc_certificate.cjs');
const C=require('./3f95_root_complete_correction_interval.cjs');
const Z=I.rat(0),O=I.rat(1),T=I.rat(2);
const hull=(a,b)=>[a[0]<b[0]?a[0]:b[0],a[1]>b[1]?a[1]:b[1]];
const original=(p,q,x)=>hull(I.rat(p,q),I.real(x));
const flat=original(3,25,.12),rc=original(101,100,1.01),rf=original(28,25,1.12);
const width=original(9,200,.045);
const height=hull(I.mul(I.rat(5,4),I.add(I.sub(O,width),I.div(I.mul(T,I.sq(width)),I.rat(7)))),
  I.real(1.25*(1-.045+2*.045**2/7)));
const movement=original(33,32000000,33/32000000);
function cross(a,b){return [
  I.sub(I.mul(a[1],b[2]),I.mul(a[2],b[1])),
  I.sub(I.mul(a[2],b[0]),I.mul(a[0],b[2])),
  I.sub(I.mul(a[0],b[1]),I.mul(a[1],b[0]))];}
const positive=a=>a[0]>0n;
const excludesZero=a=>a[0]>0n||a[1]<0n;
const signedDivide=(a,b,negative)=>{const v=I.div(a,b);return negative?I.neg(v):v;};
const decimal=a=>a.map(v=>Number(v)/Number(I.S));

function certify(field,phaseCells=8,providedCorrection=null){
  if(field.rotation_rate!==1||field.phase_end!==Math.PI/3)
    throw Error('R447 requires the literal original time endpoint and rotation rate one');
  if(!Number.isInteger(phaseCells)||phaseCells<1||phaseCells>256)
    throw Error('invalid complete time partition');
  const arc=A.canonicalArc(A.gauss32(),I.real(field.root_outer)),correction=providedCorrection===null?C.make(field):providedCorrection;
  const end=I.real(field.phase_end),marks=[],ends=[[],[]];
  const at=k=>I.mul(end,I.rat(k,phaseCells));
  for(const [j,k,n] of [[1,0,1],[1,1,2],[1,2,3],[4,0,4]]){
    const u=hull(I.mul(C.PI,I.rat(2*k,3)),I.real(k*2*Math.PI/3));
    const x=j===4?I.div(I.sub(rc,O),flat):I.div(I.sub(rf,rc),flat);
    const q=arc.jets(j,x),[sn,cs]=C.sincos(u);
    const er=[cs,sn,Z],et=[I.neg(sn),cs,Z];
    let minDet=null,minProjection=null,unresolved=0;
    for(let a=0;a<phaseCells;a++){
      const h=[at(a)[0],at(a+1)[1]],v=correction.six(q,u,h).world;
      const dr=v[1].map(y=>signedDivide(y,flat,j===1));
      const du=v[2].map(y=>I.div(y,rc));
      const cr=cross(I.plus(er,dr),I.plus(et,du));
      const determinant=cr[2];
      const size=I.sqrt(I.norm(cr));
      if(!excludesZero(determinant)||!positive(size)){unresolved++;continue;}
      const absdet=determinant[0]>0n?determinant:I.neg(determinant);
      const projection=I.div(absdet,size);
      if(minDet===null||absdet[0]<minDet)minDet=absdet[0];
      if(minProjection===null||projection[0]<minProjection)minProjection=projection[0];
    }
    for(let a=0;a<2;a++){
      const h=a?end:Z,v=correction.six(q,u,h).world;
      let z=I.add(height,I.mul(movement,I.div(h,end)));
      if(j===4)z=I.neg(z);
      ends[a].push(I.plus([I.mul(rc,cs),I.mul(rc,sn),z],v[0]));
    }
    marks.push({chart:j,index:k,curvature_holder_exponent:n+'/6',
      closed_time_cells:phaseCells,unresolved_time_cells:unresolved,
      projected_determinant_abs_lower_numerator:minDet===null?null:String(minDet),
      normal_projection_abs_lower_numerator:minProjection===null?null:String(minProjection)});
  }
  const pairs=[];
  for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
    const lengths=ends.map(e=>I.sqrt(I.norm(I.minus(e[i],e[j]))));
    const change=I.sub(lengths[1],lengths[0]);
    pairs.push({marks:[i+1,j+1],initial_length:lengths[0].map(String),
      final_length:lengths[1].map(String),change:change.map(String),
      change_decimal_for_display:decimal(change),separated:excludesZero(change)});
  }
  const regular=marks.every(m=>m.unresolved_time_cells===0);
  return {stage:'directed-complete-R447-mark-identification-and-endpoint-chords',
    interval_denominator:String(I.S),all_four_marks:marks,all_six_identified_chords:pairs,
    all_mark_normal_projections_nonzero:regular,
    some_identified_chord_changes:pairs.some(p=>p.separated),
    positive_delta_E_if_complete_endpoint_images_embedded:
      regular&&pairs.some(p=>p.separated),
    endpoint_embedding_proved_here:false,complete_normal_tube_proved_here:false,
    interpretation:'R447 analytic native centers plus literal tensor on canonical exact-integral material arc',
    numerical_parent_ODE_or_float_Arc_roundoff_certified:false};
}
module.exports={certify,cross};

if(require.main===module){
  const fs=require('fs'),crypto=require('crypto');
  const field=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
  const report=JSON.parse(fs.readFileSync(process.argv[3],'utf8'));
  const rank=report.rank||report;
  const data=Buffer.alloc(field.coefficients.length*8);
  field.coefficients.forEach((x,i)=>data.writeDoubleLE(x,i*8));
  const hash=x=>crypto.createHash('sha256').update(x).digest('hex');
  if(hash(data)!==rank.field||field.archive!==rank.discovery_archive||
     rank.old_metric!=='b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db'||
     !rank.initial_form_positive||!rank.all_six_charts)
    throw Error('unbound actual R447 archive or complete initial form');
  const result=certify(field);
  result.field=rank.field;result.discovery_archive=rank.discovery_archive;
  result.native_physical=rank.native_physical;result.frozen_metric=rank.frozen_metric;
  result.source=hash(fs.readFileSync(__filename));
  result.correction_source=hash(fs.readFileSync(require.resolve('./3f95_root_complete_correction_interval.cjs')));
  result.arc_source=hash(fs.readFileSync(require.resolve('./3f95_root_complete_arc_certificate.cjs')));
  console.log(JSON.stringify(result));
}
