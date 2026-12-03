/* Inspect every material vertex of the delivered five-time meshes against
   both the original and the adopted larger marker supports. This action
   creates no new PLY, field, or continuous proof. */
"use strict";
const IDS={delivery:"dbd8f9b92a4e0ac87fd1d21c28ab76be10d3e88d6ceba2392afa482f5b58c7fb",
 recipe:"7ed28d6217fe73cb40310b6829e218a580010119df7ce3a168330e656c97f42f",
 ledger:"3114c111b083b12b0b76b5b6c0d4a821e1e43fdb97f419dcd3bd37a3a79605c3",
 variant_source:"76cd97df0171cd756db7b110be3578f261e5ceee749e9b2c6aee652584e48da8",
 family_source:"869f000edaa0c57b502420da75fbcce136f42438504c5c01eb088cb42c56145e"};
function run(parentRoot,outDir){
 const fs=require("node:fs"),path=require("node:path"),zlib=require("node:zlib"),crypto=require("node:crypto"),family=require("./registered_closed_family.cjs"),
 variant=require("./fixed_height_marker_variant.cjs"),hash=b=>crypto.createHash("sha256").update(b).digest("hex"),sha=p=>hash(fs.readFileSync(p));
 function walk(d){return fs.readdirSync(d,{withFileTypes:true}).flatMap(e=>e.isDirectory()?walk(path.join(d,e.name)):[path.join(d,e.name)]);}
 const matches=walk(path.resolve(parentRoot)).filter(p=>path.basename(p)==="delivery.json"&&sha(p)===IDS.delivery);
 if(matches.length!==1)throw Error("One authenticated original five-mesh delivery is required");
 const root=path.dirname(matches[0]),out=path.resolve(outDir),delivery=JSON.parse(fs.readFileSync(matches[0]));
 if(sha(require.resolve("./fixed_height_marker_variant.cjs"))!==IDS.variant_source||sha(require.resolve("./registered_closed_family.cjs"))!==IDS.family_source)throw Error("Changed fixed variant or original material evaluator");
 const recipePath=path.join(root,"mesh/family-recipe.json"),ledgerPath=path.join(root,"closure-ledger.json");
 if(sha(recipePath)!==IDS.recipe||sha(ledgerPath)!==IDS.ledger)throw Error("Changed old recipe or its complete original certificate");
 const recipe=JSON.parse(fs.readFileSync(recipePath)),d=variant.definition(),definitionPath=path.join(__dirname,"parameters/bf5e-fixed-height-marker-variant/definition.json");
 if(sha(definitionPath)!==variant.DEFINITION_FILE_SHA||variant.canonical(JSON.parse(fs.readFileSync(definitionPath)))!==variant.canonical(d)||
 hash(variant.canonical(d))!==variant.METRIC_ID||hash(variant.canonical(family.markerDefinition()))!==family.MARKED_METRIC)throw Error("Metric canonical definitions changed");
 const parameters=variant.exactParameterChecks(),layout=family.materialLabels(recipe.north_rings,64),kernel=variant.supportKernel(),old=family.markerDefinition();
 if(layout.labels.length!==14018||delivery.files.length!==5||recipe.marked_metric_sha256!==family.MARKED_METRIC)throw Error("Different parent material grid or metric");
 const oldCounts=[0,0,0,0],newCounts=[0,0,0,0],gained=[],active=[],offsets=[],oldOffsets=[],sourceColumns=[];
 for(const label of layout.labels){
  const previous=kernel.evaluate(label,old),next=kernel.evaluate(label,d),a=previous.entries.filter(x=>x.status==="inside").map(x=>x.marker),b=next.entries.filter(x=>x.status==="inside").map(x=>x.marker);
  for(const j of a)oldCounts[j-1]++;for(const j of b)newCounts[j-1]++;
  if(a.some(j=>!b.includes(j)))throw Error("An enlarged support lost a material point");
  if(b.some(j=>!a.includes(j)))gained.push(label.material_id);
  const inCuff=label.chart==="r"&&label.side!=="equator"&&family.compare(label.coordinate_exact,variant.CUFF)<=0,
   xy=inCuff?(label.angular_index<0?[0,0]:family.materialXY(label.coordinate_exact,label.angular_index,64)):null,
   oldFloat=xy?family.bump(old,label.side,xy):0;
  if(label.marker_id&&next.finite_offset!==oldFloat)throw Error("An original marked peak changed its finite height word");
  oldOffsets.push(oldFloat);offsets.push(next.finite_offset);
  if(a.length||b.length)active.push({material_id:label.material_id,label,old_support_markers:a,new_support_markers:b,
   old_finite_offset:oldFloat,new_finite_offset:next.finite_offset,height_fraction_interval:next.fraction_ticks,
   normalized_support_enclosures:{old:previous.entries,new:next.entries}});
 }
 const originalSources=[],words=x=>Object.is(x,-0)?"0":x.toPrecision(17);let changed=0,changedOutsidePeaks=0,mergedChanges=0;
 for(let i=0;i<offsets.length;i++){if(offsets[i]!==oldOffsets[i]){changed++;if(layout.labels[i].marker_id===0)changedOutsidePeaks++;}}
 for(let t=0;t<5;t++){
  const info=delivery.files[t],file=path.resolve(root,info.file),bytes=fs.readFileSync(file);if(hash(bytes)!==info.sha256||bytes.length!==info.bytes)throw Error("Changed parent PLY");
  const lines=bytes.toString("ascii").trimEnd().split("\n"),at=lines.indexOf("end_header");
  if(at<0||!lines.includes("comment finite registered material samples; t="+t+"/4"))throw Error("Different PLY time");
  for(let i=0;i<layout.labels.length;i++){
   const a=lines[at+1+i].split(" ").map(Number),l=layout.labels[i];
   if(a.length!==11||a.some(x=>!Number.isFinite(x))||a[5]!==i||a[4]!==oldOffsets[i])throw Error("Original split height differs from its actual fixed material definition");
   if(l.chart==="r"&&l.side!=="equator"&&family.compare(l.coordinate_exact,variant.CUFF)<=0){
    const xy=l.angular_index<0?[0,0]:family.materialXY(l.coordinate_exact,l.angular_index,64);
    if(a[0]!==xy[0]||a[1]!==xy[1])throw Error("A true fixed cuff vertex changed with time");
   }
   if(words(a[3]+offsets[i])!==words(a[2]))mergedChanges++;
  }
  originalSources.push({file:info.file,sha256:info.sha256,time_exact:t+"/4"});
 }
 const body={schema:"HELD10-FIXED-HEIGHT-MARKER-OFFSETS-v1",old_delivery_sha256:IDS.delivery,old_recipe_sha256:IDS.recipe,
  old_fixed_marked_metric:family.MARKED_METRIC,new_fixed_marked_metric:variant.METRIC_ID,definition_file_sha256:variant.DEFINITION_FILE_SHA,
  material_count:layout.labels.length,offsets,original_offsets:oldOffsets,shared_by_all_five_times:true};
 const bodyBytes=Buffer.from(JSON.stringify(body)+"\n"),report={
  schema:"HELD10-FIXED-HEIGHT-MARKER-SUPPORT-INSPECTION-v1",parent_run:47087820888,parent_artifact:15708387991,parent_delivery_sha256:IDS.delivery,parent_ledger_sha256:IDS.ledger,parent_recipe_sha256:IDS.recipe,
  source_sha256:sha(__filename),variant_source_sha256:IDS.variant_source,definition_file_sha256:variant.DEFINITION_FILE_SHA,
  old_fixed_marked_metric:family.MARKED_METRIC,new_fixed_marked_metric:variant.METRIC_ID,parameters,
  exact_angle_arithmetic:kernel.source_sha256,normalized_material_unit:"1/"+String(variant.UNIT),scale_bits:240,
  inspected_material_vertices:layout.labels.length,inspected_time_vertices:5*layout.labels.length,
  old_support_counts:oldCounts,new_support_counts:newCounts,newly_entering_material_ids:gained,
  active_material_vertices:active.length,changed_offset_material_vertices:changed,changed_nonpeak_offsets:changedOutsidePeaks,
  merged_z_changed_time_vertices:mergedChanges,original_marker_centers_and_heights_unchanged:true,all_old_offsets_byte_value_checked:true,
  same_material_labels_and_base_coordinates:true,original_ply:originalSources,offsets_sha256:hash(bodyBytes),
  exact_support_membership_for_all_material_labels:true,unresolved_support_memberships:0,new_ply_generated:false,original_fields_recomputed:false,original_unmarked_points_reevaluated:false,
  scope:"Support membership is enclosed at the exact rational radial labels and the dyadic material angles using the original directed 2^-240 angular kernel after scaling by 10^-36. Offset values are separate finite displays of the exact h times quartic profile; the continuous definition and new fixed metric are independent of this material mesh."
 };
 fs.mkdirSync(out,{recursive:true});fs.writeFileSync(path.join(out,"marker-offsets.json.gz"),zlib.gzipSync(bodyBytes));
 fs.writeFileSync(path.join(out,"active-material-supports.json"),JSON.stringify(active,null,2)+"\n");
 fs.copyFileSync(definitionPath,path.join(out,"definition.json"));
 fs.writeFileSync(path.join(out,"support-inspection.json"),JSON.stringify({...report,active_supports_sha256:sha(path.join(out,"active-material-supports.json"))},null,2)+"\n");
 console.log(JSON.stringify({...report,report_sha256:sha(path.join(out,"support-inspection.json")),offset_gzip_sha256:sha(path.join(out,"marker-offsets.json.gz")),active_supports_sha256:sha(path.join(out,"active-material-supports.json"))}));return report;
}
module.exports={IDS,run};if(require.main===module)run(...process.argv.slice(2));
