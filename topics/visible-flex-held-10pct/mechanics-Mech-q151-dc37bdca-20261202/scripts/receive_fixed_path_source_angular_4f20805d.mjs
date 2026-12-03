import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync} from 'node:fs';
import {join,resolve} from 'node:path';
import {pathToFileURL} from 'node:url';

export function receive(p,read,sha) {
 const need=(ok,msg)=>{if(!ok)throw Error(msg)};
 const src=(k,h)=>{const raw=read(k);need(sha(raw)===h,'Different signed file '+k);return raw};
 const manifest=JSON.parse(src(p.path+'/run.json',p.manifest_sha256));
 const out=n=>src(p.path+'/output/'+n,manifest.outputs[n].sha256);
 const d=JSON.parse(out('angular_path_summary.json')),identity=JSON.parse(out('angular_source.json'));
 const table=out('angular_path_fields.csv'),lines=table.trimEnd().split(/\r?\n/),keys=lines.shift().split(',');
 need(manifest.solver_step==='success'&&manifest.source_sha===p.source_revision&&manifest.script_sha256===p.script_sha256&&
      manifest.case===p.case&&String(manifest.run_id)===String(p.run)&&d.contract===identity.contract&&
      identity.first_variation_at_same_field&&identity.original_even_source_blocks_reintegrated===0&&
      d.new_equilibria===0&&d.new_deformed_hessians===0&&sha(table)===d.fields_csv_sha256,'Different physical producer');
 const i=manifest.job.args.indexOf('--plan'),j=manifest.job.args.indexOf('--plan-sha');
 const inputs=JSON.parse(src(manifest.job.args[i+1],manifest.job.args[j+1]));
 const metrics=Object.keys(d.numerical_comparisons),counts={},failed=[],stationarityFailed=[],nearZeroMoment=[];
 for(const k of metrics)counts[k]={nonzero:0,within_2pct:0,maximum_relative:0,maximum_absolute:0};
 let passes=0,maxFull=0,maxRetained=0;
 const same=(a,b)=>Math.abs(a-b)<=1e-12*Math.max(1e-30,Math.abs(a),Math.abs(b));
 for(const line of lines){
   const parts=line.split(',');need(parts.length===keys.length,'Malformed physical table');
   const v=Object.fromEntries(keys.map((k,i)=>[k,parts[i]])),num=k=>{need(v[k]!==''&&Number.isFinite(Number(v[k])),'Missing '+k);return Number(v[k])};
   need(inputs.point_receipts[v.point]===v.original_point_sha256&&/^[0-9a-f]{64}$/.test(v.x_sha256)&&
        /^[0-9a-f]{64}$/.test(v.combined_gradient_sha256)&&v.original_signed_stationary==='True'&&v.even_replay_stationary==='True',
        'Different actual equilibrium or source point');
   const full=num('combined_full_grad_inf'),old=num('combined_retained_grad_inf');
   const passed=v.combined_stationary==='True';
   need(!passed||(full<=2e-5&&old<=2e-5),'Claimed stationary field exceeds original gate');
   if(passed)passes++;else stationarityFailed.push({point:v.point,combined_full_inf:full,combined_retained_inf:old});
   maxFull=Math.max(maxFull,full);maxRetained=Math.max(maxRetained,old);
   for(const k of metrics){
     const lo=num(k+'_128'),hi=num(k+'_256'),gap=Math.abs(hi-lo);
     need(same(gap,num(k+'_absdiff')),'Incorrect absolute difference');
     const r=counts[k];r.maximum_absolute=Math.max(r.maximum_absolute,gap);
     if(hi===0){need(v[k+'_relative_to_256']==='','Unreported zero denominator');continue}
     const delta=gap/Math.abs(hi);
     need(same(delta,num(k+'_relative_to_256')),'Wrong fine denominator');
     r.nonzero++;r.maximum_relative=Math.max(r.maximum_relative,delta);
     if(delta<=.02)r.within_2pct++;
     else {
       const rec={point:v.point,h_mm:num('h_mm'),angle_deg:num('alpha_deg'),index:num('index'),metric:k,
                  value_128:lo,value_256:hi,absolute_difference:gap,relative_to_abs_256:delta,
                  x_sha256:v.x_sha256,source_point_sha256:v.original_point_sha256};
       failed.push(rec);
       if(k==='torque_Nm'&&num('alpha_deg')===0)nearZeroMoment.push(rec);
     }
   }
 }
 need(passes===d.passing_combined_stationarity&&lines.length===d.points&&d.points===p.expected_points,
      'Wrong coverage or stationarity count');
 for(const k of metrics){
   const got=counts[k],v=d.numerical_comparisons[k];
   need(got.nonzero===v.fine_nonzero&&got.within_2pct===v.passed_2pct&&
        same(got.maximum_relative,v.maximum_relative_to_abs_256??0),'Wrong comparison summary '+k);
 }
 return JSON.stringify({producer:p,original_48_ring_G5_fixed_amplitude:true,observed_fields:d.points,
   complete_and_retained_stationary:passes,maximum_full_inf:maxFull,maximum_retained_inf:maxRetained,
   comparisons:counts,actual_failed_comparisons:failed,unqualified_fields:stationarityFailed,
   raw_axis_zero_angle_moment_failures:nearZeroMoment.length,
   signed_fields_csv_sha256:sha(table),source_metric:d.source_natural_coordinate_metric.identity,
   source_rules:[identity.even_rule,identity.odd_rule],new_equilibria:0,new_deformed_tangents:0,
   reopened_binary_fields_in_small_receipt:false,displacement_or_global_peak_certified:false},null,2)+'\n';
}

if(process.argv[1]&&pathToFileURL(resolve(process.argv[1])).href===import.meta.url){
 const [spec,base,destination]=process.argv.slice(2),p=JSON.parse(readFileSync(spec,'utf8'));
 writeFileSync(destination,receive(p,key=>readFileSync(join(base,key),'utf8'),raw=>createHash('sha256').update(raw).digest('hex')));
}
