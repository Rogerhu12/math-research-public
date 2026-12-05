import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
import {resolve} from 'node:path';

function collect(v,read){
 const check=b=>{if(!b)throw Error('Different chronological field, history or numerical checkpoint')};
 const csv=read('phase_history.csv'),lines=csv.trimEnd().split(/\r?\n/),keys=lines.shift().split(',');
 const rows=lines.map(s=>Object.fromEntries(s.split(',').map((x,i)=>[keys[i],x])));
 const previous=read(v.previous),progress=read(v.progress),cache=read(v.cache);
 const identity=read('history_identity.json'),driver=read('cache_driver.json'),stop=read('incomplete.json');
 check(rows.length===v.index&&rows.every((r,i)=>Number(r.index)===i&&r.source_stationarity_both==='True'&&Number(r.degree)===identity.expected_degrees[i]));
 check(identity.h_mm===previous.h_mm&&previous.source_stationarity_both&&previous.field.x_sha256===progress.actual_previous_parent.field.x_sha256&&rows.at(-1).document_sha256===v.documents[v.previous][1]);
 check(progress.field.x_sha256===cache.owner.physical_state_sha256&&cache.owner.node_contract===progress.contract&&cache.iteration===progress.field.iteration&&cache.has_BFGS_inverse&&progress.original.physical_degree===v.degree);
 check(driver.execution_entry_sha256===cache.execution.execution_entry_sha256&&driver.execution_parameter_sha256===cache.execution.execution_parameter_sha256&&stop.status==='time_budget');
 const row=(r)=>Object.fromEntries(Object.entries(r).map(([k,x])=>[k,['leg','document','document_sha256'].includes(k)?x:k==='source_stationarity_both'?x==='True':Number(x)]));
 const turn=rows.find(r=>Number(r.degree)===180);check(!!turn);
 return {producer:v.producer,job_id:v.job,archive_bytes:v.zipbytes,source_commit:'5ca6614e8193528628cf5217c00e64645574f2e2',manifest_bytes:v.manifest[0],manifest_git_blob:v.manifest[1],registered_documents:v.documents,
 h_mm:identity.h_mm,history_contract:identity.contract,actual_source_qualified_prefix_count:rows.length,leg_count:{out:rows.filter(r=>r.leg==='out').length,return:rows.filter(r=>r.leg==='return').length},
 turn:row(turn),last_accepted:row(rows.at(-1)),last_accepted_G3_inf:previous.G3.projected_inf,last_accepted_G5_inf:previous.G5.projected_inf,
 incomplete:{index:v.index,degree:v.degree,leg:'return',status:stop.status,reason:stop.reason,actual_previous_parent:progress.actual_previous_parent,field:progress.field,actual_G3_iteration:progress.history.at(-1),G3_cache:cache.array,source_layout:cache.owner.source_layout,reduced_dimension:cache.owner.reduced_dimension,source_stationarity_both:false},full_cycle_completed:false};
}
const base=fileURLToPath(new URL('../',import.meta.url)),config=JSON.parse(readFileSync(resolve(base,'parameters/receive_H020_H080_actual_return_progress_157_4f20805d.json')));
const results=config.cases.map(v=>collect(v,n=>{const raw=readFileSync(resolve(base,v.r,'output',n));const [size,h]=v.documents[n];if(raw.length!==size||createHash('sha256').update(raw).digest('hex')!==h)throw Error('Changed registered input '+n);return n.endsWith('.csv')?raw.toString('utf8'):JSON.parse(raw)}));
writeFileSync(resolve(base,config.output),JSON.stringify({histories:results},null,2)+'\n');
