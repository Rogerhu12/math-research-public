/** Compare the actual fine return with the completed coarse cycle and the original fine prefix. */
import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import {dirname,join} from 'node:path';
import {fileURLToPath} from 'node:url';

function receive(p,read,hash) {
  const columns=['C_mm','total_J','membrane_J','bending_J','torque_Nm','membrane_peak_abs','exterior_peak_abs','interior_peak_abs','maximum_surface_abs'];
  const sourceFields=['C_mm','total_J','membrane_J','bending_J','torque_Nm','quadrature_mid_abs','quadrature_exterior_abs','quadrature_interior_abs','maximum_surface_abs'];
  function must(ok,why){if(!ok)throw Error(why);}
  function signed(s){const raw=read(s.path);must(hash(raw)===s.sha256,'Changed source '+s.path);return raw;}
  function rows(s){const lines=s.trimEnd().split(/\r?\n/),keys=lines.shift().split(',');
    return lines.map(l=>{const v=l.split(',');must(v.length===keys.length,'Incomplete physical row');
      return Object.fromEntries(keys.map((k,i)=>[k,['leg','document','document_sha256','source_stationarity_both'].includes(k)?v[i]:Number(v[i])]))})}
  const a=signed(p.coarse),b=signed(p.fine),old=signed(p.previous_fine),c=rows(a),f=rows(b),previous=rows(old);
  must(b.startsWith(old)&&previous.length===87&&c.length===73&&f.length===90,'Changed measured history extent');
  for(const [i,x] of f.entries()){const nominal=i*2.5;must(x.index===i&&x.degree===(nominal<=180?nominal:360-nominal)&&x.source_stationarity_both==='True','Wrong fine schedule or stationary flag');}
  const additions=f.slice(87).map(row=>{
    const doc=JSON.parse(signed({path:p.output+row.document,sha256:row.document_sha256}));
    must(doc.actual_previous_parent.document_sha256===f[row.index-1].document_sha256&&doc.actual_previous_parent.index===row.index-1&&doc.index===row.index&&doc.degree===row.degree&&doc.contract===p.contract&&doc.h_mm===.6&&doc.n_coeff===3009&&doc.source_stationarity_both,'Wrong parent, control or dictionary');
    for(const label of ['G3','G5']){const g=doc[label+'_force'];must(g.x_sha256===doc.field.x_sha256&&g.contract===doc.node_contract&&doc[label].stationarity_pass&&doc[label].constraint_pose_pass,'Unmeasured gradient or constraints');}
    must(columns.every((k,i)=>row[k]===doc.G5[sourceFields[i]]),'CSV and true source disagree');
    return {index:row.index,degree:row.degree,x:doc.field.x_sha256,G3_inf:doc.G3.projected_inf,G5_inf:doc.G5.projected_inf,values:Object.fromEntries(columns.map(k=>[k,row[k]])),
      source_2pct_exceptions:Object.entries(doc.source_quadrature.all_observables).filter(([,t])=>!t.passes_fine_2pct).map(([name,t])=>({name,coarse:t.coarse,fine:t.fine,difference:t.absolute_difference}))};});
  const stopped=JSON.parse(signed(p.stopped)),progress=JSON.parse(signed(p.progress));
  must(stopped.index===90&&stopped.degree===135&&!stopped.source_stationarity_both&&stopped.G3_status==='G3_line_search_stalled'&&stopped.actual_previous_parent.document_sha256===f.at(-1).document_sha256&&stopped.field.x_sha256===progress.field.x_sha256&&stopped.field.iteration===30&&progress.history.at(-1).stop==='source line search exhausted','Unrelated stopping point');
  const pairs=(r,lookup)=>r.map(x=>[x,lookup(x)]).filter(z=>z[1]);
  function compare(list){let failures=0,undefinedCount=0,maxRegular=0;const byQuantity={};
    for(const [x,y] of list)for(const k of columns){const d=Math.abs(x[k]-y[k]),rel=y[k]===0?null:d/Math.abs(y[k]);
      if(rel===null)undefinedCount++;if(rel===null?d!==0:rel>.02){failures++;const m=byQuantity[k]||{count:0,max_abs:0};m.count++;m.max_abs=Math.max(m.max_abs,d);byQuantity[k]=m;}else if(rel!==null)maxRegular=Math.max(maxRegular,rel);}
    return {control_pairs:list.length,observations:list.length*columns.length,outside_original_2pct:failures,
      zero_reference:undefinedCount,largest_defined_relative_among_passing:maxRegular,exceptions_by_quantity:byQuantity};}
  function largestDifferences(list){
    const result={};
    for(const key of columns){
      let largest;
      for(const [out,back] of list){
        const difference=Math.abs(back[key]-out[key]);
        if(!largest||difference>largest.absolute_difference){
          largest={degree:out.degree,loading_value:out[key],return_value:back[key],absolute_difference:difference};
        }
      }
      result[key]=largest;
    }
    return result;
  }

  function edgeResponse(){
    const zeroFields=p.zero_face_sources.map(spec=>{
      const event=JSON.parse(signed(spec));
      must(event.body_size===spec.body&&event.h_mm===spec.h_mm&&event.degree===45&&
           event.corrected_field.x_sha256===spec.x_sha256&&event.both_source_sections_positive,
           'Wrong zero field or tangent classification');
      const rules={};
      for(const rule of ['G3','G5']){
        const source=event.source[rule], tangent=event.tangents[rule];
        must(source.face_pass&&source.gradient.x_sha256===spec.x_sha256&&tangent.dimension===3002&&tangent.classification==='positive','Different measured zero-face section');
        const [rC,rS]=source.fixed.canonical_two_reactions_N;
        const k=tangent.released_C.relaxed_stiffness_N_per_mm;
        must(Number.isFinite(rC)&&Number.isFinite(rS)&&k>0,'Invalid physical reaction or stiffness');
        rules[rule]={canonical_R_C_N:rC,canonical_R_S_N:rS,relaxed_k_45_N_per_mm:k,
          gradient_sha256:source.gradient.g_payload_sha256,tangent_document_sha256:tangent.sha256,
          edge_slope_magnitude_mm_per_degree:2*Math.hypot(rC,rS)/k*Math.PI/180};
      }
      return {body:spec.body,h_mm:spec.h_mm,x_sha256:spec.x_sha256,source:spec.path,source_sha256:spec.sha256,rules};
    });
    const fineD=JSON.parse(signed(p.D_accepted_42p5)).accepted_42p5;
    must(fineD.size==='D150'&&fineD.h_mm===.6&&fineD.degree===42.5&&fineD.source_stationarity_both,'Wrong measured D field');
    const observed=f.filter(t=>t.degree===42.5||t.degree===137.5)
      .map(t=>({body:'H150',h_mm:.6,degree:t.degree,leg:t.leg,measured_C_mm:t.C_mm,source_document_sha256:t.document_sha256}));
    observed.push({body:'D150',h_mm:.6,degree:fineD.degree,leg:'out',measured_C_mm:fineD.G5.C_mm,
      source_document_sha256:p.D_accepted_42p5.sha256,x_sha256:fineD.field.x_sha256});
    const checks=observed.map(t=>{
      const row=zeroFields.find(v=>v.body===t.body&&v.h_mm===t.h_mm);
      const delta=Math.min(Math.abs(t.degree-45),Math.abs(t.degree-135));
      const predicted=row.rules.G5.edge_slope_magnitude_mm_per_degree*delta;
      return {...t,offset_from_nominal_edge_degrees:delta,linear_C_mm:predicted,
        relative_difference_to_measured:Math.abs(predicted-t.measured_C_mm)/Math.abs(t.measured_C_mm)};
    });
    return {condition:'For a smooth positive-amplitude branch meeting its measured zero face. Angles are in radians in the reduction; the reported slopes are per physical degree.',
      equation:'E=E0+C*(R_C*cos(2*alpha)+R_S*sin(2*alpha))+k*C^2/2+...; |dC/dalpha| about the numerical switching orientation is approximately 2*norm(R)/k_45.',
      zero_fields:zeroFields,measured_positive_fields:checks};
  }
  function work(r){return r.slice(1).reduce((v,t,i)=>v+(t.degree-r[i].degree)*Math.PI/180*(t.torque_Nm+r[i].torque_Nm)/2,0);}
  const turn=f.findIndex(x=>x.degree===180),ref=f.find(x=>x.leg==='out'&&x.degree===135),source=JSON.parse(signed({path:p.output+ref.document,sha256:ref.document_sha256}));
  return {schema:'q151-h060-fine-return137p5-and-stopped135-v1',producer:p.producer,publication:p.publication,source_manifest:p.manifest,
    complete_coarse_steps:72,fine_accepted_controls_including_original_A:f.length,previous_identical_rows:previous.length,new_fine_return:additions,
    coarse_return_vs_loading_largest_absolute_differences:largestDifferences(pairs(c.filter(x=>x.leg==='return'),x=>c.find(y=>y.leg==='out'&&y.degree===x.degree)).map(([back,out])=>[out,back])),
    coarse_fine_shared:compare(pairs(c,x=>f.find(y=>y.leg===x.leg&&y.degree===x.degree))),
    fine_return_vs_same_angle_loading:compare(pairs(f.filter(x=>x.leg==='return'),x=>f.find(y=>y.leg==='out'&&y.degree===x.degree))),
    signed_G5_torque_trapezoid_J:{loading_to_180:work(f.slice(0,turn+1)),partial_return_from_180_to_137p5:work(f.slice(turn)),signed_open_prefix:work(f),full_fine_cycle_complete:false},
    local_amplitude_response_at_zero_face:edgeResponse(),
    stopped_fine_return135:{status:stopped.G3_status,iteration:stopped.field.iteration,field:stopped.field,actual_parent:stopped.actual_previous_parent,C_mm:stopped.G5.C_mm,sources:Object.fromEntries(['G3','G5'].map(k=>[k,{projected_inf:stopped[k].projected_inf,retained_inf:stopped[k].old_L1_reference_projected_inf,total_J:stopped[k].total_J,C_reaction_N:stopped[k].C_reaction_N,force:stopped[k+'_force']}]))},
    available_fine_loading135_candidate:{field:source.field,source_document:ref.document_sha256,energy_difference_candidate_minus_stopped_J:Object.fromEntries(['G3','G5'].map(k=>[k,source[k].total_J-stopped[k].total_J])),candidate_not_yet_accepted_on_return:true},
    scope:'Same free-shell canonical F5 material space, H150 at 0.6 mm. At 5-degree steps the true closed cycle shows no resolved hysteresis. The fine branch comparisons cover only the measured return through 137.5 degrees. The 135-degree stop is numerical.'};}

const base=dirname(dirname(fileURLToPath(import.meta.url)));
const read=p=>readFileSync(join(base,p),'utf8'),hash=s=>createHash('sha256').update(s).digest('hex');
const req=JSON.parse(read('parameters/H060_actual_fine_return137p5_and_stopped135_4f20805d.json'));
const bytes=readFileSync(join(base,req.manifest.path));
const oid=createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
if(oid!==req.manifest.git_blob||bytes.length!==req.manifest.bytes)throw Error('Changed original manifest');
const result=receive(req,read,hash);
writeFileSync(join(base,'results/source_receipts/H060_actual_fine_return137p5_and_stopped135_4f20805d.json'),JSON.stringify(result,null,2)+'\n');
