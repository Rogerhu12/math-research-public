// Resource-only ownership for one original complete native tail worker.
// No state, root, ODE, Jacobian, predictor, audit, or response is recomputed.
import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
import {pointCacheStatistics} from './held10-bounded-point-cache.mjs';

export const SCHEMA='original-native-full-shooting-typed-coo-response-lifetime-v1';
const digest=b=>createHash('sha256').update(b).digest('hex');
const reference=p=>({path:path.resolve(p),sha256:digest(fs.readFileSync(p))});
const same=(a,b)=>a?.path===b?.path&&a?.sha256===b?.sha256;

export function createTailMemoryPolicy(cfg,trace){
  const name=process.env.VISIBLE_FLEX_NATIVE_MEMORY_MANIFEST,
    expected=process.env.VISIBLE_FLEX_NATIVE_MEMORY_MANIFEST_SHA256;
  if(!name||!/^[a-f0-9]{64}$/.test(expected??''))throw Error('Explicit complete tail memory manifest required');
  const binding=reference(name);
  if(binding.sha256!==expected)throw Error('Complete tail memory manifest changed');
  const record=JSON.parse(fs.readFileSync(name,'utf8'));
  if(record.schema!==SCHEMA||record.status!=='original_complete_native_memory_source_prepared')
    throw Error('Unsupported complete tail memory source');
  const native=process.env.VISIBLE_FLEX_NATIVE_MANIFEST;
  if(!native||!same(record.native_manifest,reference(native))||
     process.env.VISIBLE_FLEX_NATIVE_MANIFEST_SHA256!==record.native_manifest.sha256)
    throw Error('Complete memory and original staged native sources differ');
  const worker=reference(process.argv[1]);
  if(!same(worker,record.installed_worker)||
     !same(reference(fileURLToPath(import.meta.url)),record.installed_worker_policy))
    throw Error('The actual complete worker/policy identity differs');
  const helper=process.env.VISIBLE_FLEX_SPARSE_LINEAR_HELPER;
  if(!helper||!same(reference(helper),record.linear_helper))
    throw Error('The original full linear system has another storage helper');
  if(typeof cfg.traceFile!=='string'||!cfg.traceFile||
     process.env.VISIBLE_FLEX_SPARSE_TRACE!==path.join(path.dirname(path.resolve(cfg.traceFile)),'tail-complete-linear.jsonl'))
    throw Error('The complete linear execution trace is not explicitly owned');
  if(process.env.VISIBLE_FLEX_POINT_CACHE_REPORT)
    throw Error('This DN records its bounded point cache in the existing worker trace');
  const counts={serialized_responses:0,compact_last_replacements:0,
    released_full_J_responses:0,released_full_J_scalar_entries:0,
    latest_retained_state_rows:0,latest_retained_state_width:0};
  trace({event:'complete_tail_memory_start',schema:SCHEMA,manifest:binding,
    worker,linear_helper:record.linear_helper,
    sparse_trace:path.resolve(process.env.VISIBLE_FLEX_SPARSE_TRACE)});
  return {
    // Called only after the original console.log(JSON.stringify(response))
    // has completed. No reference to `sol` is captured by this policy.
    afterSerializedResponse(sol){
      counts.serialized_responses++;
      if(sol.linearizedFlowJacobians){
        counts.released_full_J_responses++;
        for(const row of sol.linearizedFlowJacobians)
          counts.released_full_J_scalar_entries+=row.length;
      }
      if(!sol.converged)return null;
      counts.compact_last_replacements++;
      counts.latest_retained_state_rows=sol.states.length;
      counts.latest_retained_state_width=sol.states[0].length;
      return {states:sol.states,jets:{height:sol.jets.height}};
    },
    finish(requests){
      trace({event:'complete_tail_memory_terminal',schema:SCHEMA,manifest:binding,
        actual_requests:requests,...counts,
        cross_request_full_stage_J_retained:false,
        original_complete_response_serialization_before_release:true,
        original_complete_states_and_cut_height_retained:true,
        original_native4_chord3_outer8_gates_changed:false,
        point_cache:pointCacheStatistics()});
    }
  };
}
