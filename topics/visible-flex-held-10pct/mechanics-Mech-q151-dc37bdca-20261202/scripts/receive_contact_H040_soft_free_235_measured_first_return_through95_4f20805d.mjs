import {receive as receiveChronological} from './receive_contact_H040_fixed_free_232_measured_first_return_through80_4f20805d.mjs';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {readFileSync} from 'node:fs';
import {dirname,resolve} from 'node:path';
import {fileURLToPath} from 'node:url';

export function receive(plan,raw,hash){
  const check=(ok,message)=>{if(!ok)throw Error(message)};
  const name=plan.cases[0].case;
  function source(label) {
    const key=name+'/'+label, spec=plan.sources[key], bytes=raw[key];
    check(bytes.length===spec.bytes && hash(bytes)===spec.sha256,'Different original '+label);
    return JSON.parse(bytes);
  }
  const older=source('incoming'), resolved=source('resolved'), pointer=source('pointer');
  const run=source('manifest'), reg=source('continuation'), previous={};
  check(older.archive_id===resolved.archive_id && older.archive_sha256===resolved.archive_sha256 &&
        older.pointer_sha256===resolved.pointer_sha256 && older.nodes.length===resolved.accepted_count &&
        run.outputs['actual_original_chronological_prefix_from_archive.json'].sha256===plan.sources[name+'/incoming'].sha256 &&
        run.outputs['resolved_223_original_chronological_registration.json'].sha256===plan.sources[name+'/resolved'].sha256,
        'Different original incoming archive or recorded handoff');
  let endpoint=null;
  for(const [i,row] of older.nodes.entries()){
    const node=pointer.nodes[i], c=pointer.candidates[i+'/'+node.selected];
    const gradient=run.outputs['materials/saved_g5_'+c.x_sha256+'.npz'].npy_raw_payload_sha256['gradient.npy'];
    check(c.completed && row.index===i && node.summary===row.source_step_sha256+'.json' &&
          node.detail===row.detail_sha256+'.json' && row.x_sha256===c.x_sha256 && row.d_sha256===c.d_sha256 &&
          row.G5_gradient_sha256===gradient && row.endpoint==='path_objects/'+c.state &&
          (i===0 || row.source_predecessor===endpoint),'Different accepted incoming material state');
    previous[i]=node;
    endpoint=row.endpoint;
  }
  const key=name+'/continuation';
  const normalized=JSON.stringify({...reg,previous_nodes:previous});
  const sources={...plan.sources,[key]:{...plan.sources[key],bytes:normalized.length,sha256:hash(normalized)}};
  return receiveChronological({...plan,sources},{...raw,[key]:normalized},hash);
}
if(process.argv[1] && resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const dir=resolve(dirname(fileURLToPath(import.meta.url)),'..');
  const plan=JSON.parse(readFileSync(resolve(dir,'parameters/contact_H040_soft_free_235_measured_first_return_through95_4f20805d.json')));
  const hash=body=>createHash('sha256').update(body).digest('hex'),raw={};
  for(const [key,ref] of Object.entries(plan.sources)){
    let data;
    try {data=readFileSync(resolve(dir,ref.path),'utf8');} catch(error){if(error.code!=='ENOENT')throw error;}
    if(!data||data.length!==ref.bytes||hash(data)!==ref.sha256) {
      data=execFileSync('git',['show',ref.publication+':./'+ref.path],{cwd:dir,encoding:'utf8',maxBuffer:100000});
    }
    raw[key]=data;
  }
  process.stdout.write(JSON.stringify(receive(plan,raw,hash),null,2)+'\n');
}
