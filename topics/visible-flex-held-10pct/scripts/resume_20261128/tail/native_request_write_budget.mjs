// Exact staged writes for a new owned original-native execution.
// Scientific payloads, native arithmetic and acceptance gates are unchanged.
// Existing history is already paid in observed free space. No fixed spare is
// called a total-history bound; every actual next Buffer/JSON is measured.
import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';

export const SCHEMA='original-native-request-staged-exact-write-budget-v1';
const MINIMUM_SPARE=16n*1024n*1024n;
const MAX_OBSERVATION=256n*1024n;
const hash=b=>createHash('sha256').update(b).digest('hex');
const ref=p=>({path:path.resolve(p),sha256:hash(fs.readFileSync(p))});
function assert(ok,message){if(!ok)throw Error(message);}
function numberInteger(x,label,lo=0,hi=Number.MAX_SAFE_INTEGER){
  assert(Number.isSafeInteger(x)&&x>=lo&&x<=hi,'Invalid exact write-budget integer: '+label);return x;
}
const round=(n,b)=>((n+b-1n)/b)*b;
const textBuffer=value=>Buffer.isBuffer(value)?value:Buffer.from(value,'utf8');
function checked(value){
  assert(value&&typeof value.path==='string'&&/^[a-f0-9]{64}$/.test(value.sha256??''),'Invalid native storage binding');
  assert(ref(value.path).sha256===value.sha256,'Changed native storage dependency: '+value.path);
  return path.resolve(value.path);
}

export function binaryCapacity(inputBytes,commonBytes,M,S,workers,withJac){
  numberInteger(inputBytes,'complete input',1);numberInteger(commonBytes,'common header',140);
  numberInteger(M,'M',1,64);numberInteger(S,'S',1,1048576);
  numberInteger(workers,'workers',1,4);assert(typeof withJac==='boolean','Original Boolean withJac required');
  assert(inputBytes>commonBytes,'The original whole input contains no stage bodies');
  const W=BigInt(Math.min(workers,S)),I=BigInt(inputBytes),C=BigInt(commonBytes);
  const R=72n+8n*BigInt(2*M+2)*(1n+BigInt(withJac?2*M:0));
  const O=88n+BigInt(S)*R,F=4107n,D=F>R?F-R:0n;
  const success=2n*I+(W-1n)*C+2n*O+(W-1n)*88n;
  return {workers:Number(W),ordinary_record_bytes:R.toString(),successful_output_bytes:O.toString(),
    maximum_failure_record_bytes:F.toString(),extra_per_output_for_possible_failure:D.toString(),
    successful_binary_bytes_before_original_cleanup:success.toString(),
    all_binary_upper_before_original_cleanup:(success+(W+1n)*D).toString(),
    binary_file_count:Number(2n+2n*W),
    original_child_shard_retention_policy_unchanged:true};
}

export function makeNativeWriteBudget(manifest,binding,runDir,scope){
  assert(typeof fs.statfsSync==='function','Actual synchronous statfs is required');
  assert(manifest.staged_write_budget_schema===SCHEMA,'Explicit new native storage schema required');
  const policy=manifest.staged_write_budget;
  assert(policy&&policy.schema===SCHEMA,'Missing new per-request storage policy');
  const spare=BigInt(numberInteger(policy.minimum_spare_bytes,'explicit spare',Number(MINIMUM_SPARE)));
  assert(checked(policy.node_write_budget_source)===path.resolve(fileURLToPath(import.meta.url)),
    'Another Node storage helper was selected');
  assert(policy.every_actual_text_write_measured===true&&policy.native_binary_capacity_includes_all_children===true,
    'The declared staged complete-write policy changed');
  const root=path.resolve(runDir),waitPath=path.join(root,'native-write-budget-latest.json');
  const timer=new Int32Array(new SharedArrayBuffer(4));
  let writes=0,appends=0,waitObservations=0,lastRequest=null;
  function observation(record){
    const data=Buffer.from(JSON.stringify(record)+'\n');
    assert(BigInt(data.length)<=MAX_OBSERVATION,'The bounded latest disk observation grew');
    const fsInfo=fs.statfsSync(root,{bigint:true}),block=fsInfo.bsize;
    if(fsInfo.bavail*block<2n*round(BigInt(data.length),block)+spare)return;
    const temporary=waitPath+'.tmp';
    assert(!fs.existsSync(temporary),'Another resource observation writer is active');
    try{
      fs.writeFileSync(temporary,data,{flag:'wx'});
      fs.renameSync(temporary,waitPath);
    }finally{
      if(fs.existsSync(temporary))fs.unlinkSync(temporary);
    }
  }
  function wait(phase,neededBytes,files=1){
    assert(typeof neededBytes==='bigint'&&neededBytes>=0n,'An exact forthcoming-byte bound is required');
    numberInteger(files,'forthcoming file count',0);
    let waited=0;
    while(true){
      const fsInfo=fs.statfsSync(root,{bigint:true}),block=fsInfo.bsize;
      // At most one final partial block per forthcoming original file.
      const roundedUpper=neededBytes+BigInt(files)*(block-1n);
      const journal=2n*round(MAX_OBSERVATION,block),required=roundedUpper+spare+journal;
      const available=fsInfo.bavail*block;
      const inodes=BigInt(files+16),inodeOK=fsInfo.files===0n||fsInfo.ffree>=inodes;
      const record={schema:SCHEMA,phase,waited_seconds:waited,allowed:available>=required&&inodeOK,
        actual_available_bytes:available.toString(),required_bytes:required.toString(),
        forthcoming_data_upper_bytes:neededBytes.toString(),
        conservative_file_end_padding_bytes:(BigInt(files)*(block-1n)).toString(),
        bounded_latest_double_write_bytes:journal.toString(),explicit_spare_bytes:spare.toString(),
        observed_free_inodes:fsInfo.ffree.toString(),required_inode_spare:inodes.toString(),
        prior_history_already_in_observed_free:true,shared_future_free_guaranteed:false,
        original_scientific_gates_changed:false};
      if(waited===0||record.allowed)observation(record);
      if(record.allowed)return record;
      waitObservations++;Atomics.wait(timer,0,0,5000);waited+=5;
    }
  }
  function exclusive(file,value,phase='before_actual_complete_Buffer_or_JSON'){
    const data=textBuffer(value);
    assert(path.dirname(path.resolve(file))===root,'A native text/static write escaped its owned run directory');
    wait(phase,BigInt(data.length),1);
    fs.writeFileSync(file,data,{flag:'wx'});writes++;
    return ref(file);
  }
  function append(file,value){
    const data=textBuffer(value);
    assert(path.dirname(path.resolve(file))===root,'A native event append escaped its owned run directory');
    wait('before_actual_original_event_append',BigInt(data.length),1);
    fs.appendFileSync(file,data);appends++;
  }
  function requestInput(inputPath,input,withJac,counts){
    assert(Buffer.isBuffer(input),'Require the actual untouched full binary input');
    assert(input.subarray(0,8).toString('ascii')==='VFN4LD01','The original wire magic changed');
    const M=input.readInt32LE(12),nq=input.readInt32LE(24),halves=input.readInt32LE(32);
    const S=input.readInt32LE(36),jac=input.readInt32LE(40);
    numberInteger(nq,'independent quadrature',1,1048576);assert(halves===20,'Original halving count changed');
    assert(M===scope.M&&S===scope.stageCount&&jac===(withJac?1:0),'Actual request scope differs');
    const C=140+8*(halves+nq*(2*M+1));
    assert(counts.inputBytes===input.length&&counts.headerBytes===C&&counts.stageCount===S,'Static/request extent differs');
    const workers=manifest.execution_provider.workers;
    const cap=binaryCapacity(input.length,C,M,S,workers,withJac);
    assert(counts.stateOnlyOutputBytes===88+S*(72+8*(2*M+2))&&
      counts.fullJacOutputBytes===88+S*(72+8*(2*M+2)*(1+2*M)),'The original output capacities changed');
    const admitted=wait('before_entire_original_native_request',BigInt(cap.all_binary_upper_before_original_cleanup),
                        cap.binary_file_count);
    assert(path.dirname(path.resolve(inputPath))===root,'Another native input directory was supplied');
    fs.writeFileSync(inputPath,input,{flag:'wx'});writes++;
    const receipt={schema:SCHEMA,scope,manifest:binding,input:ref(inputPath),withJac,
      original_parallel_workers:workers,original_retention_policy:manifest.staged_write_budget.original_retention_policy,
      binary_capacity:cap,actual_prewrite_observation:admitted,
      every_later_text_Buffer_or_JSON_measured_before_write:true,
      Python_children_have_independent_staged_write_gates:true,
      complete_existing_history_in_statfs:true,native_or_mathematical_acceptance:false};
    const receiptPath=inputPath.replace(/-input\.bin$/,'-write-budget-start.json');
    assert(receiptPath!==inputPath,'Original input label required');
    lastRequest=exclusive(receiptPath,JSON.stringify(receipt,null,2)+'\n','before_exact_request_start_receipt');
    return lastRequest;
  }
  return {exclusive,append,requestInput,
    get lastRequest(){return lastRequest;},
    get statistics(){return {schema:SCHEMA,complete_writes:writes,complete_event_appends:appends,
      resource_wait_observations:waitObservations,spare_bytes:spare.toString(),
      no_text_or_scientific_payload_truncated:true,total_future_history_bound_claimed:false};}};
}
