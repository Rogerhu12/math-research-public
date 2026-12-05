import { createHash } from 'node:crypto';
import { readFileSync,writeFileSync } from 'node:fs';
import { dirname,join } from 'node:path';
import { fileURLToPath } from 'node:url';

function receive(plan,read,digest,size){
  function check(ok,message){if(!ok)throw Error(message);}
  function original(source){
    const text=read(source.path);
    check(size(text)===source.bytes&&digest(text)===source.sha256,'Changed receipt '+source.path);
    return JSON.parse(text);
  }
  const free=original(plan.sources.free), sync=original(plan.sources.sync);
  function checkHistory(history,directions){
    const model=history.physical_model;
    check(history.producer.allowed_shell===directions&&history.producer.springs===0,'Different polar constraint');
    check(model.source_rule==='g5t512'&&model.pad[0]===96&&model.pad[1]===3072&&model.pad[2]===256,'Different source or pads');
    check(history.producer.accepted_count===11&&history.accepted.length===11,'Incomplete accepted controls');
    history.accepted.forEach((row,i)=>{
      const predecessor=i===0?'declared-natural-A-at-zero':history.accepted[i-1].endpoint;
      check(row.source_predecessor===predecessor&&row.index===i&&Math.abs(row.theta_deg-5*i)<1e-10,'Changed chronological field');
      check(row.travel_mm.every(x=>x===0)&&row.projected_inf<=2e-5,'Gap or stationarity mismatch');
    });
  }
  checkHistory(free,633);checkHistory(sync,632);
  const a=free.physical_model,b=sync.physical_model;
  const geometry=Object.entries(a.original_source);
  check(geometry.length===4&&Object.keys(b.geometry).length===4&&geometry.every(([k,v])=>b.geometry[k]===v),'Different source geometry');
  check(a.centers===b.centers&&free.accepted[0].endpoint===sync.accepted[0].endpoint,'Different centers or natural start');
  function numbers(row){
    return {open_first_N:row.open_N[0],open_second_N:row.open_N[1],drive_Nm:row.drive_Nm,upper_Nm:row.upper_Nm,
      lower_Nm:row.lower_Nm,amplitude_ratio:row.amplitude_ratio,membrane_J:row.shell_membrane_J,
      bending_J:row.shell_bending_J,shell_J:row.shell_membrane_J+row.shell_bending_J,potential_J:row.total_potential_J};
  }
  function compare(x,y){
    check(Number.isFinite(x)&&Number.isFinite(y),'Non-finite physical value');
    const difference=x-y;
    return {free:x,sync:y,free_minus_sync:difference,absolute_difference:Math.abs(difference),
      percent_of_abs_sync:y===0?null:100*Math.abs(difference)/Math.abs(y)};
  }
  const maxima={},rows=[];
  for(let i=0;i<free.accepted.length;i++){
    const x=free.accepted[i],y=sync.accepted[i],left=numbers(x),right=numbers(y),values={};
    for(const name of Object.keys(left)){
      const item=compare(left[name],right[name]);
      values[name]=item;
      const p=item.percent_of_abs_sync;
      if(i>0&&p!==null&&(!maxima[name]||p>maxima[name].percent_of_abs_sync)){
        maxima[name]={deg:i*5,percent_of_abs_sync:p,free:item.free,sync:item.sync};
      }
    }
    rows.push({index:i,deg:i*5,free_x:x.x,sync_x:y.x,free_spectrum:x.spectrum_classification,sync_spectrum:y.spectrum_classification,
      readback_available:{free:!!x.readback,sync:!!y.readback},values});
  }
  function terminal(history){
    const x=history.accepted.at(-1);
    return {degree:x.theta_deg,spectrum:x.spectrum_classification,g_inf:x.projected_inf,
      independent_readback:x.readback||null,next_control_accepted:false};
  }
  return {model:plan.model,wall_mm:plan.wall_mm,sources:plan.sources,main_rule:a.source_rule,pad_grid:[96,3072],penalty:256,
    free_shell_directions:633,sync_shell_directions:632,same_centers_sha256:a.centers,geometry:a.original_source,
    band_weights_same_hash:a.reference_weights.map((x,i)=>x===b.reference_weights[i]),including_natural_start:rows.length,
    nonzero_control_points:10,maxima_nonzero_controls:maxima,rows,terminal_free:terminal(free),terminal_sync:terminal(sync),
    scope:'Measured outgoing states of two separate first traversals on the same angular schedule. Force and moment comparisons retain their sign and both individual end moments. Percentages use the absolute synchronous value. A zero denominator is recorded as null with an absolute difference. Both series share the initial state, source geometry and nominal pad grid. Their registered frames and most band weight hashes differ. The 50-degree free endpoint has a positive spectrum and independent readbacks. The synchronous 50-degree endpoint has a primary equilibrium result only. Each 55-degree continuation remains outside these data.'};
}

const root=dirname(dirname(fileURLToPath(import.meta.url)));
const read=p=>readFileSync(join(root,p),'utf8');
const plan=JSON.parse(read('parameters/H080_natural_A_fixed_gap_two_polar_controls_through_50_4f20805d.json'));
const result=receive(plan,read,t=>createHash('sha256').update(t).digest('hex'),t=>Buffer.byteLength(t,'utf8'));
writeFileSync(join(root,'results/source_receipts/H080_natural_A_fixed_gap_two_polar_controls_through_50_4f20805d.json'),JSON.stringify(result,null,2)+'\n');
