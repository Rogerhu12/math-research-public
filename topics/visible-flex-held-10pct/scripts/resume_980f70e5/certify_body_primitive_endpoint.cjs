"use strict";
// A complete endpoint posterior assembled from independent original cells.
// The original field, finite trial, true partition and metric certificate are
// immutable inputs. A and B use independent minima of two valid local bounds.
const fs=require("node:fs"),path=require("node:path");
const I=require("./paid_body_primitive_inputs.cjs"),{p,k,sha,fileSHA,files,exactFile,q,pair,upQ,output,ZERO,TWO}=I;
const angular=require("./certified_signed_angular_boxes.cjs");
const ANGULAR_SHA="ffdbde1acbd6c9bcb13e23e1b3e711eaf1d582bd16940d0dbb7e53ae0eb2687d";
if(fileSHA(require.resolve("./certified_signed_angular_boxes.cjs"))!==ANGULAR_SHA)throw Error("The paid angular core changed");
const NAMES=["certify_body_primitive_endpoint.cjs","paid_body_primitive_inputs.cjs","body_radial_primitive_budget.cjs",
 "certified_signed_angular_boxes.cjs","certified_signed_polynomial.cjs","certify_signed_polynomial_trial.cjs","scaled_chart_body_residual.cjs",
 "keep_macro_variable_anisotropy.cjs","joint_positive_annulus_guard.cjs"];
const max=(x,y)=>x>y?x:y,min=(x,y)=>x<y?x:y;
function sourceIdentity(){return Object.fromEntries(NAMES.map(n=>[n,fileSHA(path.join(__dirname,n))]));}
function plan(input,boxes,count){
 const source_sha256=sourceIdentity(),identity={...input.identity,source_sha256,boxes,frequency:2,shard_count:count,
  selection_rule:"Independent minima for A increment and the local e contribution to B; all inherited eps_v are unchanged",
  knot_rule:"Keep the exact paid scalar row for every nonordinary or multiple-branch profile cell"};
 return {identity,key:sha(JSON.stringify(identity)+"\n")};
}
function angularEndpoint(P,D,boxes,knownPositiveLower){
 const rr=P.map(f=>angular.enclose(p.endpoint(f,1),{boxes,frequency:2})),dd=angular.enclose(p.endpoint(D,1),{boxes,frequency:2});
 let bound=0n,minimum=null;
 for(let i=0;i<boxes;i++){
  // Both are valid on this same box. The old positive product lower bound
  // also guards boxes where a direct product enclosure alone is too wide.
  const denominator=max(dd.ranges[i][0],knownPositiveLower);
  if(denominator<=0n)throw Error("Lost an originally paid positive denominator");
  minimum=minimum===null?denominator:min(minimum,denominator);
  const numerator=p.normUp(rr.map(r=>max(p.abs(r.ranges[i][0]),p.abs(r.ranges[i][1]))));
  bound=max(bound,p.quotientUp(numerator,denominator));
 }
 return {bound,minimum_denominator:minimum,boxes,frequency:2,all_closed_angles:true,common_box_quotient:true};
}
function atomic(file,value){
 const temporary=file+".tmp";fs.writeFileSync(temporary,JSON.stringify(value,null,2)+"\n");
 const fd=fs.openSync(temporary,"r");fs.fsyncSync(fd);fs.closeSync(fd);fs.renameSync(temporary,file);
}
function rowFile(out,i){return path.join(out,"row-"+String(i).padStart(4,"0")+".json");}
function compute(input,i,identityKey,boxes){
 const paid=input.rows[i],h=q(paid.right).sub(q(paid.left)),h2=h.mul(h).div(TWO),ee=BigInt(paid.eps_e);
 const oldA=upQ(ee,h),oldB=upQ(ee,h2),z=input.get(i);
 const row={schema:"HELD10-PAID-BODY-PRIMITIVE-ROW-v1",identity_key:identityKey,cell:i,original_cell:paid.original_cell,
  left:paid.left,right:paid.right,width:pair(h),scale_bits:240,paid_row_value_sha256:sha(JSON.stringify(paid)+"\n"),
  paid_eps_e:paid.eps_e,paid_eps_v:paid.eps_v,old_A_increment:oldA.toString(),old_B_local_from_e:oldB.toString()};
 if(z.kind==="inherited_original_row"){
  return {...row,method:"inherited_original_row",reason:z.reason,A_increment:oldA.toString(),B_local_from_e:oldB.toString(),
   A_uses_primitive:false,B_uses_primitive:false};
 }
 const b=k.budget(z.data);
 if(!b.exact_primitive_left_zero)throw Error("A reset correction changed the entire initial side");
 const angle=angularEndpoint(b.primitive_centers,z.data.D,boxes,z.data.denominator_lower);
 const endpoint=min(b.primitive_right,angle.bound),candidateA=endpoint+upQ(b.residual,h),candidateB=upQ(b.primitive_sup,h)+upQ(b.residual,h2);
 const A=min(oldA,candidateA),B=min(oldB,candidateB);
 const names=["primitive_sup","primitive_right","direct_remainder","rotation","advection","denominator_change","residual","omega","relative_denominator_derivative"];
 return {...row,method:"original_or_material_primitive_independent_min",provenance:z.provenance,
  A_increment:A.toString(),B_local_from_e:B.toString(),A_uses_primitive:candidateA<oldA,B_uses_primitive:candidateB<oldB,
  candidate_A_increment:candidateA.toString(),candidate_B_local_from_e:candidateB.toString(),
  original_factorized_denominator_lower:z.data.denominator_lower.toString(),angular_endpoint:angle.bound.toString(),
  angular_endpoint_denominator_lower:angle.minimum_denominator.toString(),chosen_primitive_endpoint:endpoint.toString(),
  angular_boxes:boxes,angular_frequency:2,full_closed_angular_domain:true,shared_box_quotient:true,
  correction:Object.fromEntries(names.map(n=>[n,b[n].toString()]))};
}
function validateRow(row,input,i,key,boxes){
 const paid=input.rows[i],h=q(paid.right).sub(q(paid.left)),oldA=upQ(BigInt(paid.eps_e),h),oldB=upQ(BigInt(paid.eps_e),h.mul(h).div(TWO));
 if(row.schema!=="HELD10-PAID-BODY-PRIMITIVE-ROW-v1"||row.identity_key!==key||row.cell!==i||row.original_cell!==paid.original_cell||
    row.paid_row_value_sha256!==sha(JSON.stringify(paid)+"\n")||JSON.stringify(row.left)!==JSON.stringify(paid.left)||JSON.stringify(row.right)!==JSON.stringify(paid.right)||
    row.paid_eps_e!==paid.eps_e||row.paid_eps_v!==paid.eps_v||row.scale_bits!==240||row.old_A_increment!==oldA.toString()||row.old_B_local_from_e!==oldB.toString())throw Error("Different cached paid row "+i);
 if(BigInt(row.A_increment)<0n||BigInt(row.B_local_from_e)<0n||BigInt(row.A_increment)>oldA||BigInt(row.B_local_from_e)>oldB)throw Error("Invalid independent local minimum");
 if(row.method!=="inherited_original_row"){
  if(row.angular_boxes!==boxes||row.angular_frequency!==2||!row.full_closed_angular_domain||!row.shared_box_quotient)throw Error("Incomplete saved angle domain");
  const R=BigInt(row.correction.residual),X=BigInt(row.correction.primitive_sup),XR=min(BigInt(row.correction.primitive_right),BigInt(row.angular_endpoint));
  const ca=XR+upQ(R,h),cb=upQ(X,h)+upQ(R,h.mul(h).div(TWO));
  if(row.chosen_primitive_endpoint!==XR.toString()||row.candidate_A_increment!==ca.toString()||row.candidate_B_local_from_e!==cb.toString()||
    row.A_increment!==min(oldA,ca).toString()||row.B_local_from_e!==min(oldB,cb).toString())throw Error("Cached local posterior arithmetic differs");
 }else if(row.A_increment!==oldA.toString()||row.B_local_from_e!==oldB.toString())throw Error("Changed inherited knot row");
}
function shard(paidRoot,out,shardArg,countArg,importedRoot,boxesArg="512",batchArg="80"){
 const shard=Number(shardArg),count=Number(countArg),boxes=Number(boxesArg),batch=Number(batchArg);
 if(!Number.isInteger(count)||count<1||!Number.isInteger(shard)||shard<0||shard>=count||!Number.isInteger(batch)||batch<1)throw Error("Invalid disjoint shard");
 const input=new I.PaidInputs(paidRoot,importedRoot==="-"?null:importedRoot),binding=plan(input,boxes,count);
 fs.mkdirSync(out,{recursive:true});const indices=input.rows.map((_,i)=>i).filter(i=>i%count===shard);
 let completed=0,newlyComputed=0,reused=0;
 for(const i of indices){
  const file=rowFile(out,i);let row;
  if(fs.existsSync(file)){row=JSON.parse(fs.readFileSync(file));validateRow(row,input,i,binding.key,boxes);reused++;}
  else{
   if(newlyComputed>=batch)continue;
   row=compute(input,i,binding.key,boxes);validateRow(row,input,i,binding.key,boxes);atomic(file,row);newlyComputed++;
  }
  completed++;
  if(newlyComputed&&newlyComputed%10===0)console.log(JSON.stringify({shard,completed,assigned:indices.length,last_cell:i,
   A_ratio:Number(BigInt(row.A_increment))/Math.max(1,Number(BigInt(row.old_A_increment))),
   primitive_A:row.A_uses_primitive,primitive_B:row.B_uses_primitive}));
 }
 const records=indices.filter(i=>fs.existsSync(rowFile(out,i))).map(i=>({cell:i,sha256:fileSHA(rowFile(out,i))}));
 const summary={schema:"HELD10-PAID-BODY-ENDPOINT-SHARD-v1",identity:binding.identity,identity_key:binding.key,shard,count,boxes,
  assigned_indices:indices,completed:records.length,complete:records.length===indices.length,records,newly_computed:newlyComputed,reused_in_this_batch:reused,
  original_primal_recomputed:false,whole_shoulder_metric_recomputed:false};
 atomic(path.join(out,"shard-summary.json"),summary);input.close();
 console.log(JSON.stringify({shard_batch_complete:true,shard,completed:records.length,assigned:indices.length,complete:summary.complete,
  newly_computed:newlyComputed,reused,summary_sha256:fileSHA(path.join(out,"shard-summary.json"))}));
 return summary;
}
function merge(paidRoot,shardsRoot,out,boxesArg="512",countArg="4"){
 const boxes=Number(boxesArg),count=Number(countArg),input=new I.PaidInputs(paidRoot),binding=plan(input,boxes,count);
 const all=files(path.resolve(shardsRoot)),summaries=all.filter(f=>path.basename(f)==="shard-summary.json");
 if(summaries.length!==count)throw Error("Every disjoint final shard is required exactly once");
 const maps=new Map(),seenShards=new Set(),parents=[];
 for(const file of summaries){
  const s=JSON.parse(fs.readFileSync(file));
  if(s.schema!=="HELD10-PAID-BODY-ENDPOINT-SHARD-v1"||s.identity_key!==binding.key||JSON.stringify(s.identity)!==JSON.stringify(binding.identity)||
   s.count!==count||s.boxes!==boxes||!s.complete||seenShards.has(s.shard)||s.completed!==s.assigned_indices.length||s.records.length!==s.assigned_indices.length)throw Error("Different or incomplete final shard");
  seenShards.add(s.shard);
  const expected=input.rows.map((_,i)=>i).filter(i=>i%count===s.shard);
  if(JSON.stringify(expected)!==JSON.stringify(s.assigned_indices)||JSON.stringify(s.records.map(x=>x.cell))!==JSON.stringify(expected))throw Error("Shard coverage changed");
  for(const rec of s.records){
   if(maps.has(rec.cell))throw Error("Overlapping shard cells");
   const rowPath=rowFile(path.dirname(file),rec.cell);
   if(fileSHA(rowPath)!==rec.sha256)throw Error("Changed final cached row");
   const row=JSON.parse(fs.readFileSync(rowPath));validateRow(row,input,rec.cell,binding.key,boxes);maps.set(rec.cell,row);
  }
  parents.push({shard:s.shard,summary_sha256:fileSHA(file),completed:s.completed});
 }
 if(maps.size!==1182)throw Error("Incomplete original physical domain");
 fs.mkdirSync(out,{recursive:true});const ledger=fs.openSync(path.join(out,"endpoint-rows.jsonl"),"wx");
 let A=BigInt(input.metric.initial.A),B=BigInt(input.metric.initial.B),left=ZERO,counts={primitive_A:0,primitive_B:0,inherited_knots:0,imported_packets:0};
 for(let i=0;i<input.rows.length;i++){
  const paid=input.rows[i],row=maps.get(i),l=q(row.left),r=q(row.right),h=r.sub(l);
  if(l.cmp(left))throw Error("Gap in merged exact physical domain");
  B+=upQ(BigInt(paid.eps_v)+A,h)+BigInt(row.B_local_from_e);A+=BigInt(row.A_increment);left=r;
  if(A>BigInt(paid.A)||B>BigInt(paid.B))throw Error("The independent minima exceeded the original proven endpoint bound");
  if(row.A_uses_primitive)counts.primitive_A++;if(row.B_uses_primitive)counts.primitive_B++;
  if(row.method==="inherited_original_row")counts.inherited_knots++;if(row.provenance?.kind==="already_paid_exact_packet")counts.imported_packets++;
  fs.writeSync(ledger,JSON.stringify({cell:i,original_cell:paid.original_cell,left:row.left,right:row.right,A:A.toString(),B:B.toString(),
   A_increment:row.A_increment,B_local_from_e:row.B_local_from_e,paid_eps_v:paid.eps_v,scale_bits:240,source_row_sha256:sha(JSON.stringify(row,null,2)+"\n")})+"\n");
 }
 fs.fsyncSync(ledger);fs.closeSync(ledger);
 if(left.cmp(input.end))throw Error("Different covered exact physical cut");
 const result={schema:"HELD10-COMPLETE-PAID-BODY-PRIMITIVE-ENDPOINT-v1",
  identity:{field_sha256:binding.identity.field_sha256,trial_sha256:binding.identity.trial_sha256,partition_sha256:binding.identity.partition_sha256,
   source_sha256:binding.identity.source_sha256,plan_key:binding.key},
  initial:input.metric.initial,completed_cells:1182,complete_original_domain:true,physical_end:pair(input.end),covered_end:pair(left),scale_bits:240,
  frame_error_upper:A.toString(),body_error_upper:B.toString(),display:{A:Number(A)/Number(p.SCALE),B:Number(B)/Number(p.SCALE)},
  meaning:{frame_error_upper:"Original six-body e=(a,b,c) error, not the separate Cartesian-frame E",body_error_upper:"Original six-body v=(P,Q,S_b) error"},
  original_endpoint:{A:input.metric.frame_error_upper,B:input.metric.body_error_upper},
  original_metric_unchanged:true,original_primal_recomputed:false,whole_shoulder_metric_recomputed:false,
  whole_shoulder_metric_certificate:false,complete_body_endpoint_certificate:true,closed_surface_complete:false,
  parent_metric_sha256:binding.identity.paid_metric_sha256,parent_rows_sha256:binding.identity.paid_rows_sha256,
  certificate_manifest_sha256:binding.identity.certificate_manifest_sha256,context_sha256:binding.identity.context_sha256,
  rows_sha256:fileSHA(path.join(out,"endpoint-rows.jsonl")),shards:parents.sort((a,b)=>a.shard-b.shard),counts,
  angular_boxes:boxes,angular_frequency:2,all_material_angles:true,
  proof:"The exact paid original scalar bounds and the material primitive bounds independently bound the same A endpoint and B cell integral. Their two minima are therefore valid independently. Full shared angle boxes only sharpen the exact primitive endpoint; interior, chart advection, skew, denominator changes and C0 residual remainders remain paid."};
 atomic(path.join(out,"endpoint.json"),result);input.close();
 console.log(JSON.stringify({complete_original_body_endpoint:true,completed_cells:1182,display:result.display,counts,
  endpoint_sha256:fileSHA(path.join(out,"endpoint.json")),rows_sha256:result.rows_sha256,source_sha256:result.identity.source_sha256}));
 return result;
}
module.exports={shard,merge,compute,validateRow,angularEndpoint,sourceIdentity,plan};
if(require.main===module){
 const [action,...args]=process.argv.slice(2);
 if(action==="shard")shard(...args);else if(action==="merge")merge(...args);else throw Error("Use shard or merge");
}
