#!/usr/bin/env node
import fs from "node:fs"

function axis(physical) {
  return 1+physical.reduce((sum,a,index)=>{
    const j=index+1
    return sum+(1-9*j*j)*(-1)**j*a
  },0)
}

function supportPredictor(warm,targetData) {
  const full=warm.physical_normal_support_coefficients
  const G0=warm.levels.filter(row=>row.mode_count===full.length)
    .sort((a,b)=>b.nodes-a.nodes)[0].odd_sum
  const den=BigInt(targetData.common_denominator)
  const numerators=targetData.integer_normal_support_numerators.map(BigInt)
  const G1=Number(numerators.reduce((s,z,i)=>s+(i%2===0 ? z : 0n),0n))/Number(den)
  const target=numerators.map(z=>Number(z)/Number(den))
  const steps=[]
  for (const M of [24,48]) {
    const initial=full.slice(0,M)
    const end=Array.from({length:M},(_,i)=>target[i]??0)
    // The driver holds G fixed when changing M, including the first M24 cold field.
    initial[0]=G0-initial.reduce((s,a,i)=>s+(i>=2 && i%2===0 ? a : 0),0)
    const begin=axis(initial),finish=axis(end),dr=finish-begin
    const first=8*(end[0]-initial[0]),perGauge=dr/(G1-G0)
    const proposal=.002,after=begin+proposal*perGauge
    steps.push({modes:M,warm_axis_rho:begin,target_axis_rho:finish,axis_rho_change:dr,
                primary_contribution:first,higher_contribution:dr-first,d_rho_d_gauge:perGauge,
                gauge_step:proposal,predicted_axis_rho:after,initial_axis_kappa:1/begin,
                predicted_axis_kappa:1/after,relative_axis_curvature_change:begin/after-1})
  }
  return {axis_normal_angle:"pi/3",warm_gauge:G0,target_gauge:G1,
          coefficients:"entire physical higher-coefficient segment before Newton correction",steps}
}

const [warm,target]=process.argv.slice(2).map(file=>JSON.parse(fs.readFileSync(file,"utf8")))
console.log(JSON.stringify(supportPredictor(warm,target),null,2))
