"use strict";
/* Composition of a known finite physical trace with a real angular map.
 * Only the low finite polynomial is composed in the weighted algebra.
 * Every original high coefficient is charged in the C0 norm after taking
 * the requested derivative of the ORIGINAL finite trace. No coefficient is
 * discarded from the enclosed function and no C0 error is differentiated.
 */
const fr=require("./common_finite_collar_frenet.cjs"),dev=require("./certified_developable_terminal_series.cjs");
const u=require("./uniform_shoulder_terminal_jets.cjs");
function splitFinite(trace,order=0,cutoff=96){
 if(!Number.isInteger(cutoff)||cutoff<0||cutoff>dev.LIMIT)throw Error("Invalid exact finite cutoff");
 if(trace.modes.length!==trace.coefficients.length||new Set(trace.modes).size!==trace.modes.length||trace.modes.some(k=>!Number.isSafeInteger(k)||k<0||k>4096))throw Error("Invalid known original finite trace");
 if(trace.sine&&trace.modes.includes(0)&&u.parse(trace.coefficients[trace.modes.indexOf(0)]).n!==0n)throw Error("Nonzero sine constant");
 const differentiated=u.finiteDerivative(trace,order),low={modes:[],coefficients:[],sine:differentiated.sine};
 let tail=fr.q(0);const high=[];
 for(let j=0;j<differentiated.modes.length;j++){
  const k=differentiated.modes[j],coefficient=differentiated.coefficients[j];
  if(differentiated.sine&&k===0){if(coefficient.n)throw Error("Invalid differentiated sine constant");continue;}
  if(k<=cutoff){low.modes.push(k);low.coefficients.push(coefficient);}
  else{tail=tail.add(coefficient.abs());high.push(k);}
 }
 return {low,tail,high,order,cutoff};
}
function composeUniform(trace,phase,order=0,options={}){
 if(options.real_physical_angle!==true)throw Error("The composed physical angular map must be real");
 const split=splitFinite(trace,order,options.cutoff??96);
 const result=dev.composeFinite(split.low.modes,split.low.coefficients,split.low.sine,phase);
 const value=u.fromWeighted(result.value).addSup(split.tail);
 return {value,tail_exact:split.tail.toString(),low_weighted_error:fr.q(result.value.err,dev.SCALE).toString(),
  original_derivative:order,cutoff:split.cutoff,high_original_modes:split.high,
  semantics:"C0 enclosure of the complete original finite trace after real composition",
  complete_original_finite_function:true,weighted_C2_remainder:false};
}
module.exports={splitFinite,composeUniform};
