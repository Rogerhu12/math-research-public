/* Read actual component bytes, exercise their finite assembled evaluator,
   and retain a small preview table. This is not a complete closed mesh. */
"use strict";
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const hash=b=>crypto.createHash("sha256").update(b).digest("hex");
function run(assets,primitive,out){
 const p=require("./registered_cap_preview_evaluator.cjs"),Q=require("./sample_registered_shoulder_trial.cjs").rationalHelpers(),cap=p.createCapEvaluator(assets,primitive);
 let assertions=0;function check(x,label){assertions++;if(!x)throw Error(label);}
 const expectedInner=[["1/327680","1/80"],["1/671088640","1/671088640"],["1/671088640","1/671088640"]],expectedOuter=[["7/16000","7/250"],["7/2097152000","7/2097152000"],["7/2097152000","7/2097152000"]];
 for(const [side,rows,expected]of[["inner",cap.innerWidths,expectedInner],["outer",cap.outerWidths,expectedOuter]])for(let j=0;j<3;j++)for(const [k,name]of["normal","tangent"].entries())check(Q.cmp(Q.rat(rows[j][name+"_exact"]),Q.rat(expected[j][k]))===0,"Original adopted "+side+" width");
 for(const H of[p.HLEFT,p.HRIGHT])for(let j=0;j<3;j++)for(let d=0;d<3;d++)for(let t=0;t<=1;t++)check(p.polynomial(H[j],t,d)===(H===p.HLEFT?(t===0&&d===j?1:0):(t===1&&d===j?1:0)),"Hermite endpoint");
 for(let i=1;i<=71;i++){
  const n=[3/13,4/13,12/13],delta=Array.from({length:3},(_,j)=>[Math.sin(i+j),Math.cos(i-j),(i-j)/79]),widths=Array.from({length:3},(_,j)=>({normal:.11+(i+j)/173,tangent:.07+(i-j)/179}));
  for(const sign of[-1,1])for(let d=0;d<3;d++){const v=p.bridgeCorrection(delta,n,0,widths,sign,d);check(Math.hypot(...v.map((x,k)=>x-delta[d][k]))<1e-14,"Physical two-jet endpoint");
   const end=1+Math.max(...widths.flatMap(q=>[q.normal,q.tangent]));check(!p.bridgeCorrection(delta,n,sign*end,widths,sign,d).some(Boolean),"True compact radial support");}
  for(const v of delta){const q=p.splitNormal(v,n);check(Math.abs(q.normal.reduce((z,x,k)=>z+x*q.tangent[k],0))<2e-15,"Reference normal projection");}
 }
 const labels=cap.data.primitive.rows.map(r=>Q.rat(r.radius_exact)),R=Q.hex(cap.data.raw.R_hex),a=Q.rat("9/500"),b=Q.rat("1283/5000");
 for(const r of["1/1000","1/500","1/100","3/10","2/5","1/2","3/5"])labels.push(Q.rat(r));
 for(const [end,widths,sign]of[[a,cap.innerWidths,-1],[b,cap.outerWidths,1]])for(const row of widths)for(const kind of["normal","tangent"]){const w=Q.rat(row[kind+"_exact"]);for(const f of[[1n,1n],[1n,2n]])labels.push(Q.add(end,Q.mul(w,[BigInt(sign)*f[0],f[1]])));}
 for(const r of cap.data.chart.points.filter(p=>p.theta===0))labels.push(Q.rat(r.radius_exact));
 for(let i=9;i<cap.data.collar.knots.length;i+=9)labels.push(Q.binary(cap.data.collar.knots[i]));
 for(const w of["1/100","1/500","1/2500"])for(const f of[[1n,1n],[1n,2n]])labels.push(Q.sub(R,Q.mul(Q.rat(w),f)));
 labels.push(a,b,R,Q.rat(cap.data.primitive.radial_zero_macro));
 // Distinct exact cuts that round to the same plotting radius remain in the
 // analytic provenance, but one finite preview ring is sufficient for the PLY.
 const unique=[...new Map(labels.map(r=>[String(Q.num(r)),r])).values()].sort(Q.cmp),rows=[],angles=64;
 for(const r of unique){const exact=Q.word(r),points=Array.from({length:angles},(_,j)=>cap.point(exact,j*2*Math.PI/angles));check(points.every(v=>v.length===3&&v.every(Number.isFinite)),"Finite whole-component points");rows.push({radius_exact:exact,points});}
 for(const u of[0,Math.PI/4,Math.PI/2])for(const [r,side]of[["9/500","inner"],["1283/5000","outer"]])check(JSON.stringify(cap.point(r,u))===JSON.stringify(cap.cartan(u).sample[side].base[0]),"Same saved cap endpoint");
 for(const r of["0","1/4000000000000000000000000000000000000","1/50000000000000000000000000000000000"]){const v=cap.point(r,.23);check(v[2]===cap.poleHeight,"True cuff preview common height");}
 const offset=-0.000004567419627697633,result={schema:"HELD10-REGISTERED-CAP-COMPONENT-PREVIEW-v1",identity:cap.identity,assertions,angle_count:angles,radial_ring_count:rows.length,
  unshifted_pole_height:cap.poleHeight,registered_exterior_shift_exact:"-658234538667/144115188075855872",placed_pole_height:cap.poleHeight+offset,
  actual_adopted_inner_widths:cap.innerWidths,actual_adopted_outer_widths:cap.outerWidths,rows,
  source_sha256:hash(fs.readFileSync(__filename)),evaluator_source_sha256:hash(fs.readFileSync(require.resolve("./registered_cap_preview_evaluator.cjs"))),
  scope:"Only finite samples of this paid cap, both adopted internal bridges, the finite collar and three-width lift, and the original cone. The stored rows are before the common exterior translation. They do not contain a shoulder, shoulder-cone seam, final marked closed mesh, or total floating vertex-error enclosure."};
 fs.mkdirSync(path.dirname(out),{recursive:true});fs.writeFileSync(out,JSON.stringify(result)+"\n");console.log(JSON.stringify({complete_component_preview:true,assertions,radial_ring_count:rows.length,angle_count:angles,unshifted_pole_height:cap.poleHeight,placed_pole_height:cap.poleHeight+offset,sha256:hash(fs.readFileSync(out)),inner_widths:cap.innerWidths,outer_widths:cap.outerWidths}));return result;
}
if(require.main===module)run(...process.argv.slice(2));module.exports={run};
