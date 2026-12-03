/* Finite adapter of an actually certified original s-coordinate bridge.
   No width or continuous certificate is inferred from these finite observations. */
"use strict";
const CUT="7182982917234425/4503599627370496",SHIFT="-658234538667/144115188075855872";
const TERMINAL="12721c143ba689461dd713b5ffe34ed8c8ee2f68c753f8fe9808c3320f31fb60";
const KEYS=["j0_normal","j0_tangent","j1_normal","j1_tangent","j2_normal","j2_tangent"];
const KERNEL_SOURCE="139daf7921927efe045f41188acf01579dd71eb528ed5b1b8c113e77f51a53cb";
const KERNELS={j0_normal:"quintic Hermite",j0_tangent:"three-piece quartic layer 1/64",j1_normal:"quintic Hermite",j1_tangent:"quintic Hermite",j2_normal:"quintic Hermite",j2_tangent:"quintic Hermite"};
function materialInterpolator(edge,fft){
 const {makeSeries}=require("./registered_cap_preview_evaluator.cjs"),N=edge.u.length;
 if(N<8||!Number.isInteger(Math.log2(N))||edge.final.length!==N||edge.final.some(q=>q.length!==6||q.some(v=>v.length!==3)))throw Error("Complete original physical six-jet table required");
 const phase=makeSeries(edge.u.map((u,j)=>u-2*Math.PI*j/N),fft),v=Array.from({length:6},(_,k)=>Array.from({length:3},(_,c)=>makeSeries(edge.final.map(q=>q[k][c]),fft)));
 const cache=new Map();let residual=0;
 function at(u){
  const key=String(u);if(cache.has(key))return cache.get(key);let theta=u,lo=u-phase.size,hi=u+phase.size;
  for(let i=0;i<60;i++){
   const f=theta+phase.value(theta)-u,J=1+phase.value(theta,1);if(!(J>0))throw Error("Finite physical material interpolation lost monotonicity");
   if(Math.abs(f)<=16*Number.EPSILON*(1+Math.abs(u))){residual=Math.max(residual,Math.abs(f));const result=v.map(row=>row.map(a=>a.value(theta)));cache.set(key,result);return result;}
   if(f<0)lo=theta;else hi=theta;const q=theta-f/J;theta=q>lo&&q<hi?q:(lo+hi)/2;
  }throw Error("Finite material inverse did not converge");
 }
 return {at,maximumResidual:()=>residual,angular_nodes:N,retained_angular_order:N/2};
}
function createSeam({definition,recipe,paths,closure,cap,shoulder}){
 const fs=require("node:fs"),crypto=require("node:crypto"),hash=b=>crypto.createHash("sha256").update(b).digest("hex"),
  family=require("./registered_closed_family.cjs"),writer=require("./registered_family_mesh.cjs"),
  {rationalHelpers}=require("./sample_registered_shoulder_trial.cjs"),Q=rationalHelpers(),P=require("./registered_cap_preview_evaluator.cjs"),kernel=require("./raw100_inward_height.cjs");
 const placement=require("./registered_family_vertical_placement.cjs").bind(recipe.placement,recipe,paths,closure),samePlacement=definition.placement?JSON.stringify(definition.placement)===JSON.stringify(recipe.placement):(placement.kind==="fixed_rational"&&family.same(definition.exterior_z_shift_exact,placement.exact_value));
 if(definition.schema!=="HELD10-REGISTERED-SHOULDER-CONE-DEFINITION-v1"||definition.canonical_curve!==writer.EXPECTED.canonical_curve||definition.shoulder_field_sha256!==writer.EXPECTED.shoulder_field_sha256||
    definition.certificate_id!==recipe.shoulder_cone_seam.certificate_id||definition.coordinate!=="s"||!family.same(definition.cut_s_exact,CUT)||!samePlacement||
    definition.W_hex!==cap.data.raw.W_hex||JSON.stringify(definition.widths_exact)!==JSON.stringify(recipe.shoulder_cone_seam.widths_exact)||JSON.stringify(Object.keys(definition.widths_exact).sort())!==JSON.stringify(KEYS))throw Error("Different original s-coordinate bridge definition");
 const parameters=recipe.shoulder_cone_seam.parameters;
 if(definition.kernel_source_sha256!==KERNEL_SOURCE||parameters.kernel_source_sha256!==KERNEL_SOURCE||
    JSON.stringify(definition.kernels)!==JSON.stringify(KERNELS)||JSON.stringify(parameters.kernels)!==JSON.stringify(KERNELS)||
    parameters.coordinate!=="s"||!family.same(parameters.cut_s_exact,CUT))throw Error("Different actually certified six-kernel bridge");
 const kernelFile=require.resolve("./segmented_cone_bridge.cjs");
 if(hash(fs.readFileSync(kernelFile))!==KERNEL_SOURCE)throw Error("Changed actual segmented kernel source");
 const exactKernel=require(kernelFile).exactKernelValues;
 const proofKey=definition.bridge_certificate_input;
 if(!proofKey||!paths[proofKey]||!recipe.inputs[proofKey]||recipe.inputs[proofKey].sha256!==definition.bridge_certificate_sha256||
    !closure.proof_files.some(p=>p.input===proofKey&&p.sha256===definition.bridge_certificate_sha256)||
    hash(fs.readFileSync(paths[proofKey]))!==definition.bridge_certificate_sha256)throw Error("The exact six-kernel bridge requires its paid certificate bytes");
 const radius=definition.original_radius_at_cut;
 if(!radius||!Array.isArray(radius.bounds)||radius.bounds.length!==2||!recipe.inputs[radius.proof_input]||recipe.inputs[radius.proof_input].sha256!==radius.proof_sha256||
    !closure.proof_files.some(p=>p.input===radius.proof_input&&p.sha256===radius.proof_sha256))throw Error("The original exact-cut radius requires its actual proof input");
 if(radius.center_field!=="radius_center"||radius.error_field!=="radius_error"||!paths[radius.proof_input])throw Error("Bind the true cut-radius fields from the original packet");
 const radiusBytes=fs.readFileSync(paths[radius.proof_input]);
 if(hash(radiusBytes)!==radius.proof_sha256)throw Error("Changed original radius packet");
 const radiusPacket=JSON.parse(radiusBytes),radiusCenter=Q.rat(radiusPacket.radius_center),radiusError=Q.rat(radiusPacket.radius_error);
 if(Q.cmp(radiusError,[0n,1n])<0||radiusPacket.chart_inactive!==true||radiusPacket.rpp_exact_zero!==true||
    !family.same(radius.bounds[0],Q.word(Q.sub(radiusCenter,radiusError)))||
    !family.same(radius.bounds[1],Q.word(Q.add(radiusCenter,radiusError))))throw Error("The interval is not the actual true radius at the fixed cut");
 const low=Q.rat(radius.bounds[0]),high=Q.rat(radius.bounds[1]),R=Q.hex(cap.data.raw.R_hex),W=Q.hex(cap.data.raw.W_hex),E=Q.add([1n,1n],Q.mul(W,W)),distance=Q.sub(low,R);
 if(Q.cmp(high,low)<0||Q.cmp(distance,[0n,1n])<=0)throw Error("No certified original cone domain beyond the fixed cut");
 const sn=Math.sqrt(Q.num(E)),zshift=placement.finite_preview_value,center=Q.div(Q.add(low,high),[2n,1n]),rcenter=Q.num(center),widths=[];
 for(let j=0;j<3;j++){const row={};for(const type of["normal","tangent"]){
  const exact=definition.widths_exact["j"+j+"_"+type];if(!writer.positiveExactArcWidth(exact,{W_hex:definition.W_hex}))throw Error("Nonpositive actual s-width");
  if(typeof exact==="string"){
   const w=Q.rat(exact);if(Q.cmp(Q.mul(w,w),Q.mul(E,Q.mul(distance,distance)))>0)throw Error("The true s-bridge extends past the original cone");
   row[type]=Q.num(w);
  }else{
   const factor=Q.rat(exact.factor_exact);if(Q.cmp(factor,distance)>0)throw Error("The true radial-scaled bridge extends past the original cone");
   row[type]=sn*Q.num(factor);
  }
 }widths.push(row);}
 const input=definition.preview_terminal_input;
 if(!input||!paths[input]||recipe.inputs[input].sha256!==TERMINAL)throw Error("The same paid direct terminal observation is required");
 const terminalBytes=fs.readFileSync(paths[input]);if(hash(terminalBytes)!==TERMINAL)throw Error("Changed original direct terminal bytes");const edge=JSON.parse(terminalBytes);
 if(edge.field_sha256!==writer.EXPECTED.shoulder_field_sha256||edge.curve!==writer.EXPECTED.canonical_curve||edge.u.length!==1024||
    edge.position_fourier_derivative_order!==0||edge.body_fourier_derivative_order!==1||edge.physical_angle_chart_inactive!==true||
    JSON.stringify(edge.jets)!=='["X","X_s","X_u","X_ss","X_su","X_uu"]'||!family.same(Q.word(Q.binary(edge.s_m)),CUT))throw Error("Different full physical terminal definition");
 const actual=materialInterpolator(edge,kernel.lattice(edge.u.length).fft),deltaCache=new Map();
 function boundary(u){
  const key=String(u);if(deltaCache.has(key))return deltaCache.get(key);
  const rad=cap.coneAt(rcenter,u),target=[rad[0],rad[1].map(x=>-x/sn),rad[2],rad[3].map(x=>x/Q.num(E)),rad[4].map(x=>-x/sn),rad[5]],
   values=actual.at(u),delta=[0,1,3].map((k,j)=>values[k].map((x,d)=>x-target[k][d]-(j===0&&d===2?zshift:0))),normal=P.unitNormal(target),record={delta,normal};
  deltaCache.set(key,record);return record;
 }
 const kernelCache=new Map();
 function correction(ds,u){
  // Kernel evaluation uses the registered exact rational widths. For an
  // explicitly algebraic width, only its finite display word is used here;
  // that approximation does not change the continuous definition in the proof.
  const distance=typeof ds==="string"?ds:Q.word(Q.binary(ds));
  let weights=kernelCache.get(distance);
  if(!weights){
   weights=[];
   for(let j=0;j<3;j++)for(const type of["normal","tangent"]){
    const key="j"+j+"_"+type,registered=definition.widths_exact[key];
    const w=typeof registered==="string"?registered:Q.word(Q.binary(widths[j][type]));
    weights.push(exactKernel(j,distance,w,j===0&&type==="tangent")[0].num());
   }
   kernelCache.set(distance,weights);
  }
  const b=boundary(u),parts=b.delta.map(v=>P.splitNormal(v,b.normal)),answer=[0,0,0];let index=0;
  for(let j=0;j<3;j++)for(const type of["normal","tangent"]){
   const weight=weights[index++];for(let c=0;c<3;c++)answer[c]+=parts[j][type][c]*weight;
  }
  return answer;
 }
 function pointFromRadius(exact,u){
  const r=Q.rat(exact);if(Q.cmp(r,R)<0||Q.cmp(r,low)>0)throw Error("A radial material label is outside the certified original cone domain");
  const ds=sn*Q.num(Q.sub(center,r)),base=cap.coneAt(Q.num(r),u)[0],q=correction(ds,u);return base.map((x,k)=>x+q[k]);
 }
 function pointFromArc(exact,u){
  const ds=Q.sub(Q.rat(exact),Q.rat(CUT));if(ds[0]<0n||Q.cmp(Q.mul(ds,ds),Q.mul(E,Q.mul(distance,distance)))>0)throw Error("An s-label is outside the certified original cone domain");
  const delta=Q.num(ds),r=rcenter-delta/sn,base=cap.coneAt(r,u)[0],q=correction(Q.word(ds),u);return base.map((x,k)=>x+q[k]);
 }
 return {schema:"HELD10-ACTUAL-SHOULDER-CONE-PREVIEW-v1",canonical:writer.EXPECTED.canonical_curve,shoulder_field_sha256:writer.EXPECTED.shoulder_field_sha256,
  certificate_id:definition.certificate_id,exact_cut_s:CUT,widths_exact:definition.widths_exact,kernels:definition.kernels,kernel_source_sha256:KERNEL_SOURCE,exterior_shift_application:"assembler_once",exterior_shift_definition:recipe.placement,exterior_shift_exact:placement.exact_value,
  delta_definition:"actual_shoulder_s_jets_minus_original_cone_s_jets_and_registered_position_shift",pointFromRadius,pointFromArc,
  previewErrorLedger(){return {vertical_placement:placement,legacy_reference_shift_exact:SHIFT,kernels:definition.kernels,kernel_source_sha256:KERNEL_SOURCE,bridge_certificate_sha256:definition.bridge_certificate_sha256,original_radius_at_cut:radius,finite_radius_evaluation_center:Q.word(center),old_finite_terminal_radius:edge.r,terminal_sha256:TERMINAL,
   original_terminal_angular_nodes:actual.angular_nodes,retained_finite_interpolation_order:actual.retained_angular_order,maximum_finite_material_inverse_residual:actual.maximumResidual(),
   total_floating_vertex_error_bound:null,scope:"The physical cut is the original exact s, with the same certified r(s). The radius interval midpoint is used only to evaluate finite preview coordinates, not to define a new cut. The paid finite endpoint and all resolved interpolation modes are retained; the actual continuous bridge certificate is supplied separately."};}};
}
module.exports={CUT,SHIFT,TERMINAL,KEYS,KERNEL_SOURCE,KERNELS,materialInterpolator,createSeam};
