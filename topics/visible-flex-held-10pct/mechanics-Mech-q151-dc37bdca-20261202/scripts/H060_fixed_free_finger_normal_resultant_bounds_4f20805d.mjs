import {readFileSync,writeFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
const file=s=>new URL('../'+s,import.meta.url)
function signed([path,n,h]){
 const v=readFileSync(file(path))
 if(v.length!==n||createHash('sha256').update(v).digest('hex')!==h)throw Error('Different input: '+path)
 return v.toString('utf8')
}

function forces(controls,finish,geometry,registration,worker,source){
 const need=z=>{if(!z)throw Error('Different grip source')}
 need(controls.physical_model===finish.physical_model&&controls.physical_model===registration.physical_model&&
      controls.completed_through_120&&finish.added_count===1&&worker.includes('p.contact_radial,p.contact_angular,p.penalty=96,3072,256.')&&
      source.includes('gd[i] -= SIGNS[i]*f[:,1].sum()')&&source.includes('load = penalty*w*overlap')&&
      source.includes('energy += .5*(load@overlap)')&&source.includes('moment += np.cross(rotated[active],f).sum(axis=0)'))
 const P=geometry.profiles.find(x=>x.h===.6),b=P.C,k=256
 need(Math.abs(b-P.p-10.3)<1.e-10)
 const rows=[...controls.added_controls,finish.actual_125]
 need(rows.length===4)
 return rows.map((r,j)=>{
   const o=r.observed,N=o.finger_N,A=o.finger_area_mm2,T=o.drive_torque_Nm
   need(r.index===22+j&&Math.abs(r.theta_deg-5*r.index)<1.e-9&&r.proper_pose&&r.constraint_residual<1.e-7&&
        r.projected_inf<=2.e-5&&r.source_rule==='g5t512'&&o.lower_drive_torque_Nm===0&&o.upper_drive_torque_Nm===T&&
        N.every(x=>x>0)&&A.every(x=>x>0)&&T<0&&r.contact_J>0)
   const a=1000*Math.abs(T)/(2*b),S=2*k*1000*r.contact_J
   const lower=Math.hypot(Math.min(...N),a)
   const ceiling=A.map((x,i)=>Math.sqrt(x*(S-N[1-i]**2/A[1-i])))
   const upper=Math.max(...ceiling)
   const avgRmsLower=Math.sqrt((N[0]**2+N[1]**2)/2+a*a)
   const avgRmsUpper=Math.sqrt(S*Math.max(...A)/2)
   need(upper>=lower&&avgRmsUpper>=avgRmsLower)
   return {degree:5*r.index,T_Nm:T,b_mm:b,open0_N:N[0],open1_N:N[1],
      area0_mm2:A[0],area1_mm2:A[1],contact_J:r.contact_J,
      side_peak_at_least_N:a,max_resultant_min_N:lower,max_resultant_max_N:upper,
      rms_resultant_min_N:avgRmsLower,rms_resultant_max_N:avgRmsUpper,
      inclination_one_at_least_deg:180/Math.PI*Math.atan(a/Math.max(...N)),
      overlap_rms_mm:Math.sqrt(S/(A[0]+A[1]))/k,tip_per_finger_10mm_N:50*Math.abs(T)}
 })
}
function asTable(a){
 return [Object.keys(a[0]),...a.map(v=>Object.values(v).map(x=>typeof x==='number'?Number(x.toPrecision(13)):x))]
    .map(row=>row.join(',')).join('\n')+'\n'
}
const refs=[["results/runs/47765862921/extension-1-read-H060-fixed-free-4131-measured-controls-from-105-toward-120/output/actual_H060_fixed_free_controls_after_105_toward_120.json",17235,"f7635bb79acc156bb4af93c801373fb8309c18c1982a3513db029bd71f05b315"],["results/runs/47798504521/extension-1-read-H060-fixed-free-125-and-the-signed-115-120-125-window/output/actual_H060_fixed_free_125_after_the_measured_120.json",23782,"5f8207392883835aca7832180b3c164cf586e40243399244f07225ecf3963899"],["results/H150_yaw_only_two_tangencies_4f20805d.json",5416,"e0425b927a89bcd612b3ffe37274d89c1373491fb5667afc233c48d2692e7216"],["parameters/contact_H060_fixed_free_4131_from_actual_105_and_pending_110_to_120_4f20805d.json",4658,"1cc69416a692edbdcafe49684da7b8c1cf9e102dc14f70901fec9d31c651d2af"],["scripts/contact_H060_first_cycle_from_measured_candidate_4f20805d.py",24007,"5a1ef38dbd0bd772dc538297e157915545c72f5cfacf1128a4946127ec7812af"],["scripts/contact_waist_4f20805d.py",8724,"f7b5d40bbe19e7ff86875152440b1d808caafa28d5771caff0cbc8519e0ec8c5"]]
const docs=refs.map(signed)
const [r,q,g,p]=docs.slice(0,4).map(v=>JSON.parse(v))
if(q.measured_120[1]!==refs[0][2]||r.registration[1]!==refs[3][2]||p.successor_implementations[refs[4][0].slice(8)]!==refs[4][2])throw Error("Different continuation")
const results=[asTable(forces(r,q,g,p,docs[4],docs[5]))]
const paths=["results/H060_fixed_free_finger_normal_resultant_bounds_4f20805d.csv"]
paths.forEach((p,i)=>{ if(process.argv.includes('--check')){ if(readFileSync(file(p),'utf8')!==results[i])throw Error('Different results '+p) }else writeFileSync(file(p),results[i]) })
