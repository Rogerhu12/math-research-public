#!/usr/bin/env node
import fs from "node:fs"

function plane(theta, coefficients) {
  const modes = coefficients.map((_, i) => 3*(i+1))
  function at(phi) {
    let support=1, slope=0, radius=1, radiusPhi=0, arc=phi
    const cos=[], sin=[]
    for (let j=0; j<modes.length; j++) {
      const m=modes[j], a=coefficients[j], w=1-m*m
      const c=Math.cos(m*phi), s=Math.sin(m*phi)
      cos.push(c)
      sin.push(s)
      support+=a*c
      slope-=m*a*s
      radius+=w*a*c
      radiusPhi-=m*w*a*s
      arc+=w*a*s/m
    }
    return {support,slope,radius,radiusPhi,arc,cos,sin}
  }
  const sector=2*Math.PI/3
  let lo=Math.floor(theta/sector)*sector, hi=lo+sector, phi=theta
  for (let k=0; k<80; k++) {
    const r=at(phi), error=r.arc-theta
    if (Math.abs(error)<8*Number.EPSILON*Math.max(1,Math.abs(theta))) break
    if (error>0) hi=phi
    else lo=phi
    const next=phi-error/r.radius
    phi=next>lo && next<hi ? next : (lo+hi)/2
  }
  const r=at(phi), normal=[Math.cos(phi),Math.sin(phi)], tangent=[-normal[1],normal[0]]
  return {...r,normal,tangent,arcError:Math.abs(r.arc-theta),
          jets:[normal.map((n,k)=>r.support*n+r.slope*tangent[k]),tangent,normal.map(n=>-n/r.radius)]}
}

function physicalColumn(s,j) {
  const m=3*(j+1), w=1-m*m, a= -w*s.sin[j]/(m*s.radius)
  const dr=w*s.cos[j]+s.radiusPhi*a
  return [s.normal.map((n,k)=>s.cos[j]*n-s.sin[j]*s.tangent[k]/m),
          s.normal.map(n=>-a*n),
          s.normal.map((n,k)=>-a*s.tangent[k]/s.radius+dr*n/s.radius**2)]
}

function coefficientVector(qarg, corrections, design, qscale) {
  let higherOdd=0
  for (let j=1; j<corrections.length; j+=2) higherOdd+=corrections[j]
  return [design*(qarg/qscale)-higherOdd,...corrections]
}

function check(seed) {
  const a=seed.physical_normal_support_coefficients, q=seed.state_normalization
  const G=seed.levels.filter(r=>r.mode_count===a.length).sort((x,y)=>y.nodes-x.nodes)[0].odd_sum
  const angles=Array.from({length:41},(_,i)=>(i+.37)*(2*Math.PI/3)/41)
  const values=angles.map(theta=>plane(theta,coefficientVector(q,a.slice(1),G,q)))
  let maxArc=0
  const columns=[]
  for (let j=0;j<a.length;j++) {
    const best=[Infinity,Infinity,Infinity], bestStep=[0,0,0]
    const steps=j===0 ? [2e-7,6e-7,2e-6,6e-6] : [3e-5,1e-4,3e-4,1e-3].map(h=>h/(3*(j+1))**2)
    for (const h of steps) {
      const plus=a.slice(1),minus=a.slice(1)
      let qp=q,qm=q
      if (j===0) {qp+=h;qm-=h}
      else {plus[j-1]+=h;minus[j-1]-=h}
      const ap=coefficientVector(qp,plus,G,q),am=coefficientVector(qm,minus,G,q)
      const worst=[0,0,0]
      for (let i=0;i<angles.length;i++) {
        const base=values[i],high=plane(angles[i],ap),low=plane(angles[i],am)
        maxArc=Math.max(maxArc,base.arcError,high.arcError,low.arcError)
        const first=physicalColumn(base,0), col=physicalColumn(base,j)
        for (let k=0;k<3;k++) {
          const target=j===0 ? first[k].map(v=>G*v/q) :
            col[k].map((v,r)=>v-(j%2===0 ? first[k][r] : 0))
          const err=target.map((v,r)=>(high.jets[k][r]-low.jets[k][r])/(2*h)-v)
          worst[k]=Math.max(worst[k],Math.hypot(...err)/Math.max(1,Math.hypot(...target)))
        }
      }
      for (let k=0;k<3;k++) {
        if (worst[k]<best[k]) {best[k]=worst[k];bestStep[k]=h}
      }
    }
    columns.push({coordinate:j,maximum_scaled_error_at_best_step:best,step:bestStep})
  }
  return {gauge_design:G,state_scale:q,material_angles:angles.length,parameter_columns:a.length,
          step_sizes_per_column:4,max_arc_residual:maxArc,
          maximum_scaled_errors:["F","Ft","Ftt"].map((name,k)=>({jet:name,
            error:Math.max(...columns.map(c=>c.maximum_scaled_error_at_best_step[k]))})),
          columns,full_BVP_checked:false}
}

const data=JSON.parse(fs.readFileSync(process.argv[2],"utf8"))
console.log(JSON.stringify(check(data),null,2))
