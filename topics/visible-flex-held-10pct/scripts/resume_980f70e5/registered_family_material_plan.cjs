/* Fixed material labels for the authenticated bf5e preview.
   Sampling positions may depend on an adopted width; the actual bridge width
   and exact physical cut are never changed by this finite mesh plan. */
"use strict";
const CUT="7182982917234425/4503599627370496";

function coalesceFiniteRings(northRings,protectedRadii=[]){
 const f=require("./registered_closed_family.cjs"),protectedSet=new Set(protectedRadii.map(x=>f.word(...f.rational(x))));
 protectedSet.add("1/"+String(4n*10n**36n));
 const key=x=>f.word(...f.rational(x.coordinate_exact)),priority=x=>(x.chart==="ell"&&f.same(x.coordinate_exact,CUT))||(x.chart==="r"&&protectedSet.has(key(x)))?1:0;
 const groups=[];
 for(const ring of northRings){const group=groups.at(-1),first=group?.[0],a=first?f.number(first.coordinate_exact):0,b=f.number(ring.coordinate_exact);
  if(first&&first.chart===ring.chart&&Math.abs(a-b)<=32*Number.EPSILON*Math.max(Math.abs(a),Math.abs(b)))group.push(ring);
  else groups.push([ring]);
 }
 const kept=[],removed=[];
 for(const group of groups){
  const chosen=group.reduce((a,b)=>priority(a)>priority(b)?a:b);
  kept.push(chosen);
  for(const old of group)if(old!==chosen)removed.push({omitted:old,retained:chosen,numerical_gap:Math.abs(f.number(old.coordinate_exact)-f.number(chosen.coordinate_exact)),reason:"Adjacent finite plotting radii or arclength labels within 32 relative binary64 ulps; exact branch definitions and geometry are not changed."});
 }
 return {north_rings:kept,removed,relative_threshold:32*Number.EPSILON};
}

function plan(component,shoulder,definition,raw,angularCount=64){
 const f=require("./registered_closed_family.cjs"),writer=require("./registered_family_mesh.cjs"),Q=require("./sample_registered_shoulder_trial.cjs").rationalHelpers();
 if(component.schema!=="HELD10-REGISTERED-CAP-COMPONENT-PREVIEW-v1"||component.identity.canonical!==writer.EXPECTED.canonical_curve||
    shoulder.schema!=="HELD10-PAID-SHOULDER-PREVIEW-v1"||shoulder.identity.canonical!==writer.EXPECTED.canonical_curve||shoulder.identity.field!==writer.EXPECTED.shoulder_field_sha256||
    definition.schema!=="HELD10-REGISTERED-SHOULDER-CONE-DEFINITION-v1"||definition.canonical_curve!==writer.EXPECTED.canonical_curve||
    definition.shoulder_field_sha256!==writer.EXPECTED.shoulder_field_sha256||!f.same(definition.cut_s_exact,CUT)||
    !f.same(shoulder.physical_end_exact,CUT)||definition.W_hex!==raw.W_hex)throw Error("Different actual component, physical cut, or adopted seam");
 if(!Number.isInteger(angularCount)||angularCount<16||angularCount%16)throw Error("Use a common material count divisible by sixteen");
 const zero=[0n,1n],cut=Q.rat(CUT),R=Q.hex(raw.R_hex),W=Q.hex(raw.W_hex),E=Q.add([1n,1n],Q.mul(W,W)),
  low=Q.rat(definition.original_radius_at_cut.bounds[0]),high=Q.rat(definition.original_radius_at_cut.bounds[1]),dr=Q.sub(low,R);
 if(Q.cmp(high,low)<0||Q.cmp(dr,zero)<=0)throw Error("No original cone beyond the exact physical cut");
 const available2=Q.mul(E,Q.mul(dr,dr)),sn=Math.sqrt(Q.num(E)),safeAvailable=sn*Q.num(dr);
 // The r-ring identities are copied from the paid component packet.  Exact
 // mathematical branch points remain in the component definitions even when
 // two of them have identical finite plotting coordinates.
 const rmap=new Map();
 for(const row of component.rows){const q=Q.rat(row.radius_exact);if(Q.cmp(q,zero)>0&&Q.cmp(q,R)<=0)rmap.set(String(Q.num(q)),q);}
 for(const q of[Q.rat("1/"+String(4n*10n**36n)),R])rmap.set(String(Q.num(q)),q);
 const radial=[...rmap.values()].sort(Q.cmp);
 if(!radial.length||Q.cmp(radial.at(-1),R))throw Error("The original r=R cap/cone circle is required");
 const emap=new Map(),samples=[];
 function arc(q,why){
  if(Q.cmp(q,cut)<0)return;
  const ds=Q.sub(q,cut);if(Q.cmp(Q.mul(ds,ds),available2)>0)throw Error("A chosen material ring leaves the original cone");
  // The cut label has priority whenever a plotting coordinate coincides.
  const key=String(Q.num(q));if(!emap.has(key))emap.set(key,q);
  samples.push({ell_exact:Q.word(q),reason:why});
 }
 arc(cut,"original_exact_cut");
 for(const fraction of[1/8,1/4,1/2,3/4,7/8])arc(Q.add(cut,Q.binary(safeAvailable*fraction)),"fixed_fraction_of_proved_available_cone");
 const widthRecords=[];
 for(let j=0;j<3;j++)for(const kind of["normal","tangent"]){
  const key="j"+j+"_"+kind,value=definition.widths_exact[key];
  if(!writer.positiveExactArcWidth(value,{W_hex:raw.W_hex}))throw Error("Positive adopted s-width required");
  let width;
  if(typeof value==="string"){
   const q=Q.rat(value);if(Q.cmp(Q.mul(q,q),available2)>0)throw Error("Adopted s-width leaves original cone");width=Q.num(q);
  }else{
   const q=Q.rat(value.factor_exact);if(Q.cmp(q,dr)>0)throw Error("Adopted S-times-rational width leaves original cone");width=sn*Q.num(q);
  }
  widthRecords.push({name:key,actual_exact_width:value,kernel:definition.kernels?.[key]||"quintic Hermite"});
  if(typeof value==="string"){
   const w=Q.rat(value);arc(Q.add(cut,w),key+"_actual_boundary");
   if(definition.kernels?.[key]==="three-piece quartic layer 1/64")
    for(const ratio of["1/64","63/64"])arc(Q.add(cut,Q.mul(w,Q.rat(ratio))),key+"_actual_kernel_knot_"+ratio);
  }
  // Dyadic interior samples are genuine fixed s-labels.  They need not be an
  // endpoint of the bridge and do not redefine an irrational adopted width.
  for(const fraction of[1/4,1/2,3/4])arc(Q.add(cut,Q.binary(width*fraction)),key+"_interior");
 }
 for(const ring of shoulder.rings){
  const q=Q.rat(ring.ell_exact);if(Q.cmp(q,zero)<0||Q.cmp(q,cut)>0)throw Error("Another paid shoulder domain");
  if(Q.cmp(q,zero)>0)emap.set(String(Q.num(q)),q);
 }
 const arcs=[...emap.values()].sort((a,b)=>Q.cmp(b,a)),rawRings=radial.map(q=>({chart:"r",coordinate_exact:Q.word(q)})).concat(arcs.map(q=>({chart:"ell",coordinate_exact:Q.word(q)}))),sampling=coalesceFiniteRings(rawRings,[Q.word(R)]),north_rings=sampling.north_rings;
 const layout=f.materialLabels(north_rings,angularCount);
 return {schema:"HELD10-REGISTERED-MATERIAL-PLAN-v1",canonical_curve:writer.EXPECTED.canonical_curve,shoulder_field_sha256:writer.EXPECTED.shoulder_field_sha256,
  exact_cut_s:CUT,adopted_seam_certificate:definition.certificate_id,angular_count:angularCount,north_rings,
  expected_vertices:layout.labels.length,expected_triangles:layout.faces.length,cone_sample_provenance:samples,adopted_widths:widthRecords,finite_ring_coalescing:sampling.removed,
  scope:"Only a finite material point plan. The original physical cut and actual bridge widths are unchanged; dyadic interior sample labels do not assert a rational bridge width. No complete surface or total floating vertex-error certificate is created."};
}
function run(componentPath,shoulderPath,definitionPath,rawPath,out,angles="64"){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),sha=p=>crypto.createHash("sha256").update(fs.readFileSync(p)).digest("hex"),read=p=>JSON.parse(fs.readFileSync(p));
 const q=plan(read(componentPath),read(shoulderPath),read(definitionPath),read(rawPath),+angles);
 q.input_sha256={component:sha(componentPath),shoulder:sha(shoulderPath),definition:sha(definitionPath),raw:sha(rawPath)};q.source_sha256=sha(__filename);
 fs.mkdirSync(path.dirname(out),{recursive:true});fs.writeFileSync(out,JSON.stringify(q,null,2)+"\n");
 console.log(JSON.stringify({canonical:q.canonical_curve,north_rings:q.north_rings.length,vertices:q.expected_vertices,triangles:q.expected_triangles,sha256:sha(out)}));return q;
}
module.exports={CUT,coalesceFiniteRings,plan,run};if(require.main===module)run(...process.argv.slice(2));
