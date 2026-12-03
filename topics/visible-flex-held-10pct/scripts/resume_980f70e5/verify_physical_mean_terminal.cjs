"use strict";
/* Independent physical-u mean checks, including a nonzero Jacobian weight.
 * The tested finite circles are not the actual bf5e shoulder certificate. */
const fr=require("./common_finite_collar_frenet.cjs"),dev=require("./certified_developable_terminal_series.cjs");
const u=require("./uniform_shoulder_terminal_jets.cjs"),v=require("./structured_uniform_terminal_jets.cjs"),seed=require("./verify_uniform_shoulder_terminal_jets.cjs");
const q=fr.q,parse=u.parse;
function run(){
 let checks=0,rejected=0;
 const phase=fr.polynomial([2],[q(1,8)],true),a=u.fromWeighted(fr.polynomial([2],[q(1)],false));
 const mean=u.physicalMean(a,phase),center=q(mean.value.re[dev.LIMIT],dev.SCALE),truth=q(1,8);
 if(center.sub(truth).abs().cmp(mean.error())>0)throw Error("Physical Jacobian weight was omitted");checks++;
 if(center.abs().cmp(q(1,16))<=0)throw Error("Raw-theta mean was substituted");checks++;
 const shifted=a.add(u.constant(q(7,9))),shiftedMean=u.physicalMean(shifted,phase);
 if(q(shiftedMean.value.re[dev.LIMIT],dev.SCALE).sub(q(7,9).add(truth)).abs().cmp(shiftedMean.error())>0)throw Error("Physical mean failed an exact translation");checks++;
 const uncertain=a.addSup(q(1,1000)),uncertainMean=u.physicalMean(uncertain,phase);
 if(uncertainMean.error().cmp(q(1,1000))<0)throw Error("Mean discarded a C0 error");checks++;
 const input=seed.circleInput();input.cartesian[2]={modes:[0],coefficients:[q(-3,32).add(q(6,5)).toString()],sine:false};
 const target=dev.terminalSeries(seed.raw,"3/8"),shoulder=v.posteriorSixJetBundles(input,target);
 shoulder.position_posterior_is_physically_centered=true;
 const result=u.projectDifferenceBundles(shoulder,target,q(0),{center_physical_vertical_mean:true});
 for(const row of result.bounds)for(const x of row.ambient){if(parse(x).cmp(q(1,10n**28n))>0)throw Error("A free vertical constant changed the exact joined jets");checks++;}
 const recorded=parse(result.finite_vertical_mean.center),recordedError=parse(result.finite_vertical_mean.error);
 if(recorded.sub(q(6,5)).abs().cmp(recordedError)>0)throw Error("Finite mean placement not recorded");checks++;
 if(result.physical_vertical_mean_centered!==true)throw Error("Mean placement lost its type");checks++;
 for(const f of [
  ()=>u.projectDifferenceBundles(shoulder,target,q(1,10),{center_physical_vertical_mean:true}),
  ()=>u.projectDifferenceBundles({...shoulder,position_posterior_is_physically_centered:false},target,q(0),{center_physical_vertical_mean:true})
 ]){let bad=false;try{f();}catch{bad=true;}if(!bad)throw Error("Ambiguous mean placement accepted");rejected++;}
 return {checks,invalid_mean_placement_rejected:rejected,nonzero_physical_angle_weight_verified:true,actual_shoulder_certificate:false};
}
module.exports={run};
if(require.main===module)process.stdout.write(JSON.stringify(run())+"\n");
