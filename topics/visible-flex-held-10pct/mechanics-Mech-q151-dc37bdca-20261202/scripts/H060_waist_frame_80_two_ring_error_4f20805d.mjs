// From the registered two-ring material coefficient, not an additional shell solve.
import { readFileSync } from 'node:fs'
import { createHash } from 'node:crypto'

function compare(record){
  const [c,s]=record.two_ring_mm, c0=record.natural_from_ratio_mm, t=-record.target_deg
  const theta=t*Math.PI/180, co=Math.cos(2*theta),si=Math.sin(2*theta)
  const C=Math.hypot(c,s), x=c*co-s*si, y=c*si+s*co
  const delta=Math.atan2(y,x)/2
  const err=Math.hypot(x-c0,y), radial=(C-c0)**2, angle=4*C*c0*Math.sin(delta)**2
  if(!(c0>0&&t===80&&Math.abs(Math.hypot(x,y)-C)<1e-11&&
       Math.abs(delta*180/Math.PI-record.offset_mod_180_deg)<1e-9&&
       Math.abs(err**2-radial-angle)<1e-10))throw Error('Hand axis convention or harmonic identity failed')
  const q=j=>Number(j.toPrecision(11))
  return {theta_deg:t,registered_field:record.same_physical_point.old,
    waist_axes_mm:[q(x),q(y)],target_mm:[q(c0),0],offset_deg:q(delta*180/Math.PI),
    mismatch_as_fraction_of_initial:q(err/c0),harmonic_rms_error_mm:q(err/Math.SQRT2),
    magnitude_component_mm2:q(radial),angle_component_mm2:q(angle),
    angular_fraction_of_squared_error:q(angle/(radial+angle)),
    shape_fit_rms:null,energy_partition:null,new_equilibria:0}
}

function checkRing(record,result){
  const [c,s]=record.two_ring_mm, t=-record.target_deg*Math.PI/180
  for(const count of [32,64,128,256]){
    let sum=0,abs=0,w=0
    for(let i=0;i<count;i++){
      const u=i*2*Math.PI/count
      const e=c*Math.cos(2*u)+s*Math.sin(2*u)-record.natural_from_ratio_mm*Math.cos(2*(u+t))
      sum+=e*e
      const z=e*e-w,d=abs+z;w=(d-abs)-z;abs=d
    }
    if(Math.abs(Math.sqrt(sum/count)-result.harmonic_rms_error_mm)>1e-9||
       Math.abs(sum-abs)>1e-12*abs)throw Error('Independent harmonic check failed')
  }
}

const source=["results/source_receipts/H060_80_three_sources_and_same_state_4f20805d.json","70831eda9623eb46f97b47c68357e7a27a3504960bb18a58d6ba651d89fae688"]
const bytes=readFileSync(new URL('../'+source[0],import.meta.url))
if(createHash('sha256').update(bytes).digest('hex')!==source[1])throw Error('Different measured field')
const record=JSON.parse(bytes), result=compare(record)
checkRing(record,result)
console.log(JSON.stringify({source,result},null,2))
