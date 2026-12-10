import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
function assess(lev20,lev24,lev28,common,jet,pol,obs) {
const ok=t=>{if(!t)throw Error("Unsupported high-band normalization input")};
const [l,m,h]=[lev20,lev24,lev28].map(v=>v.inclusion);
const [T1,T2]=common.comparison.high.map(v=>v.conditional_trace_from_H080);
const [e1,e2]=[m,h].map(v=>1/Math.sqrt(v.new_metric_min));
const [tr,r]=[jet.pose.saved,common.comparison.free_six.records[0]];
ok(l.fine_allowed===2961 && m.old_W_sha256===l.fine_W_sha256 && h.old_W_sha256===m.fine_W_sha256 &&
    [m,h].every(v=>v.old_columns_retained_exact && v.new_metric_floor_count===0 &&
    v.old_metric_floor===1e-10 && v.added===576 && v.Koiter_cross_after<1e-9 && v.control_residual<1e-13));
ok(obs.raw_A20===lev20.target_frame_identity.A_sha256 && obs.raw_H20===lev20.target_frame_identity.H0_sha256 &&
   obs.new_integrations===0 && obs.unverified_old_high_rows===1152 && obs.stationary===null &&
   r.estimated_low>0 && r.h===.6 && tr.low.every(v=>v<4e-15));
const sig=obs.diagnostic, eps=2**-53, gamma=(n)=>n*eps/(1-n*eps);
ok(sig.rank===2961 && sig.mu===r.estimated_low && obs.bands[0].first===2952 && obs.bands[1].stop===4104);
const [mnorm,hnorm]=["m21_24","m25_28"].map(k=>pol.rowsByGroup[k].norm);
const width=3537, k=1.0001; // allowance for uncapped appended columns
const hm0=obs.H20_norm_F, diff0=m.relative_H0_restriction*hm0;
const hm1=hm0+diff0+T1+2*Math.sqrt((hm0+diff0)*T1); // PSD block bound
const diff1=h.relative_H0_restriction*hm1;
const lowMetricDrift=diff0+diff1;
const mu=sig.mu-4*sig.signed_low_projection_budget-lowMetricDrift;
const rootMu=Math.sqrt(mu), C=Math.sqrt(sig.normal_matrix_norm+4*sig.signed_low_projection_budget+lowMetricDrift);
const s=sig.sigma_min-sig.qerr-1e-12;
const a=1.001*Math.sqrt(6), err=gamma(4119)*a, historicalLeak=a*h.control_residual;
const q=sig.qerr+1e-12+err;
ok(mu>0 && s>q && Math.sqrt(h.old_metric_min)>.9999);
const p=Math.sqrt(T1)*k,z=Math.sqrt(T2)*k;
const fm=1.001*mnorm+err,fh=1.001*hnorm+err;
// For any original appended column w=(Z t+R b, v, zeta), with
// B20 row-normalized and R normal to its kernel. b,t,v,zeta below are norms.
// Use triangle inequalities in the positive natural Gram matrix,
// then absorb the unknown low normal component on the left.
function low(E,v,zeta,leak) {
  const price=E+p*v+z*zeta;
  const denom=s-err-q*C/rootMu;
  ok(denom>0);
  const b=(leak+fm*v+fh*zeta+q*price/rootMu)/denom;
  const t=(price+C*b)/rootMu;
  return {v,zeta,b,t,low_metric_norm:Math.sqrt(sig.mu/mu)*(price+C*b)};
}

// W24 retained exactly in H28. H28's recorded old minimum is on this
// very Gram matrix, so no change of physical metric is needed here.
const table=low(Math.sqrt(width*1024),Math.sqrt(576)*e1*k,0,Math.sqrt(width)*historicalLeak);
const allW=table.t+table.b+table.v;
const omega=Math.sqrt(width)*historicalLeak+err*allW;
const mid=low(k,e1*k,0,a*m.control_residual);
const highZ=k*e2, intercept=(historicalLeak+fh*highZ)/s, slope=omega/s;
const gramRoot=Math.sqrt(h.old_metric_min-1e-6);
ok(gramRoot>C*slope);
const c=(k+z*highZ+C*intercept)/(gramRoot-C*slope);
const high=low(k,k*e1*c,highZ,historicalLeak);

// Report separate terms. In particular a small missing-band gradient is
// insufficient if the retained-coordinate or normal-force terms dominate.
function work(row) {
  const {v,zeta,b,t,low_metric_norm:T}=row;
  const terms={
    retained_tangent:T*sig.dual_estimate,
    retained_normal:b*sig.normal_force_norm,
    force_m21_24:v*obs.bands[0].force_l2,
    force_m25_28:zeta*obs.bands[1].force_l2,
    dot_sensitivity:2*gamma(4227)*((t+b)*sig.physical_force_norm+v*obs.bands[0].force_l2+zeta*obs.bands[1].force_l2)
  };
  const value=Object.values(terms).reduce((a,b)=>a+b,0);
  return {row,terms,conditional_sum:value,
          single_term_targets_if_other_terms_zero:{retained_dual:2e-5/T,retained_normal_l2:2e-5/b,force_m21_24:2e-5/v,
                                                   force_m25_28:zeta?2e-5/zeta:null}};
}
const rows=[work(mid),work(high)];
ok(rows.every(v=>Number.isFinite(v.conditional_sum) && v.conditional_sum>=0));
return {schema:"q151-H060-conditional-nested-stiffness-sensitivity-v1",source_field:obs.state,
 original_TOTAL:obs.full_physical_total,known108:obs.known_108_groups,
 low_observation:sig.estimated_original_2961_force_upper,
 historical:{e1,e2,retained_gram_min:h.old_metric_min,retained_trace_assumptions:[T1,T2],
             lowMetricDrift,normalized_high_row_estimates:[mnorm,hnorm]},
 assumptions:{low_spectral_allowance:4*sig.signed_low_projection_budget,mu,s,C,q,err,historicalLeak,
              appended_metric_length:k,retained_weighted_columns:width,old_gram_upper:1024,
              old_gram_lower_allowance:1e-6},
 coupled_past_chart:{allW,omega,intercept,slope,gramRoot,c},
 m21_24:rows[0],m25_28:rows[1],old_W_available:false,
 interpretation:"Sensitivity under the recorded numerical envelopes, positive natural Gram and common jet hypotheses. Not a certified upper bound or a recovered W. Not used for acceptance.",
 new_integrations:0,stationarity_decision:null};
}
const files=[
  [
    "results/runs/47168598134/extension-1-contact-F15-outgoing80-K24-M16-to-M20/output/ritz_summary.json",
    66427,
    "ff58c37d91220d087774ccbbf33eaf40bc4322a0f38ad3c45c31566f637034fe"
  ],
  [
    "results/runs/47200813531/extension-1-contact-H060-fixed-free-80-K24-M20-to-M24/output/ritz_summary.json",
    69239,
    "3539ebf525833918e04798f3d8e84bccb50ebb340b0209e8c044d652b4602af1"
  ],
  [
    "results/runs/47213375578/extension-1-contact-H060-fixed-free-80-K24-M24-to-M28/output/ritz_summary.json",
    72515,
    "d3835f8e6703f3e4db3ab60a1b1fd89f6f401de5b96d2726f66a61dbaa1bd36e"
  ],
  [
    "results/runs/48516460140/extension-1-inspect-H060-M28-H080-M20-common-matrix-and-low-patch-moments/output/H060_observed_common_M20_and_high_harmonic_budget.json",
    12630,
    "b1f84a69493b00da252e789255b96b6685d15b7da9d002218341f275f4a0b0f6"
  ],
  [
    "results/source_receipts/H060_nested_harmonic_derivative_and_cap_row_envelopes_4f20805d.json",
    7456,
    "ee3f26878b9de6cbbc383847d74343018c3d5499f6b39d5609e6220f1b0c0379"
  ],
  [
    "results/source_receipts/H060_discrete_upper_patch_signed_moment_envelopes_4f20805d.json",
    9509,
    "650b64ecc9419cb77047c27e61bdc8701a78b53605cfd19ec589702ae33cf4c1"
  ],
  [
    "results/runs/48521547449/extension-1-read-H060-recovered-M20-and-retained-force-in-2961-directions/output/H060_signed_low_six_dual_force_at_the_actual_point.json",
    4324,
    "6e2bec3a0f2fe046294076d9d189223dbc58a319f9fb3675cf330882e804e6c2"
  ]
];
const input=files.map(([path,bytes,sha])=>{
  const b=readFileSync(path);
  if(b.length!==bytes || createHash("sha256").update(b).digest("hex")!==sha)throw Error(path);
  return JSON.parse(b);
});
console.log(JSON.stringify({...assess(...input),files},null,2));
