// In the engineering checkout: node scripts/hand_forces_from_the_604_sampled_controls_4f20805d.mjs --check
// H150. Peak-to-peak comparison on saved controls, not a simultaneous load case.
import {readFileSync,writeFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
const file=s=>new URL('../'+s,import.meta.url)
function signed([path,n,h]){
 const v=readFileSync(file(path))
 if(v.length!==n||createHash('sha256').update(v).digest('hex')!==h)throw Error('Different input: '+path)
 return v.toString('utf8')
}

function reduce(source,authority) {
 const [header,...lines]=source.trim().split(/\r?\n/).map(l=>l.split(','))
 const check=x=>{if(!x)throw Error('Unexpected sampled peak inputs')}
 const table=['h_mm,gap,end,n,outgoing_deg,loop_completed,waist_max_per_side_N,waist_side,waist_deg,waist_leg,upper_per_tip_N,upper_deg,upper_leg,lower_per_tip_N,lower_deg,lower_leg,total_equivalent_per_tip_N,total_deg,total_leg,total_first_signed_Nm,adding_separate_maxima_excess_pct']
 let seen=new Set(),full=[],n=0
 const dec=x=>x.toFixed(9),R=0.010
 for(const parts of lines) {
  check(parts.length===header.length)
  const v=Object.fromEntries(header.map((s,i)=>[s,parts[i]]))
  const key=[v.thickness_mm,v.waist,v.lower_pole].join('/')
  check(!seen.has(key)&&['0.2','0.4','0.6','0.8'].includes(v.thickness_mm))
  seen.add(key)
  n+=+v.accepted_controls
  if(v.complete_first_return==='True') full.push(key)
  const peak=k=>{
    let a=+v[k+'_absolute_load'],s=+v[k+'_signed_first_value'],q=+v[k+'_first_angle_deg'],leg=v[k+'_first_leg']
    check(a===Math.abs(s)&&Number.isFinite(a)&&q>=0&&q<=360&&leg&&v[k+'_first_index']<+v.accepted_controls)
    return {a,s,q:Math.round(q),leg}
  }
  let [plus,minus,u,l,t]=['plus_open_N','minus_open_N','upper_torque_Nm','lower_torque_Nm','total_torque_Nm'].map(peak)
  const w=plus.a>=minus.a?plus:minus
  check(Math.abs(+v.upper_tangential_per_finger_N-u.a/(2*R))<1e-11)
  check(t.a>0&&t.a<=u.a+l.a+1e-13)
  if(v.lower_pole==='free_yaw')check(l.a===0&&t.a===u.a)
  const values=x=>[dec(x.a/(2*R)),x.a?x.q:'',x.a?x.leg:'']
  const ratio=100*((u.a+l.a)/t.a-1)
  table.push([v.thickness_mm,v.waist,v.lower_pole,v.accepted_controls,Math.round(+v.through_outgoing_deg),v.complete_first_return,
              dec(w.a),plus.a===minus.a?'both':w===plus?'plus':'minus',w.q,w.leg,
              ...values(u),...values(l),...values(t),dec(t.s),dec(Math.max(0,ratio))].join(','))
 }
 check(seen.size===16&&n===604&&n===authority.accepted_case_control_pairs&&
       full.length===2&&full.sort().join()===authority.coverage.complete_first_return_cases.slice().sort().join())
 return table.join('\n')+'\n'
}
const table=reduce(signed(["results/held_loads_604_4f20805d/sixteen_grip_paths_opening_and_upper_torque_604_controls.csv",14759,"bafa24fba5a9ab4d63d1751e718446ec63810b7aa7cd84cf4fe996d095465e59"]),JSON.parse(signed(["results/source_receipts/sixteen_grip_load_bounds_with_actual_604_controls_4f20805d.json",9343,"f1344bd5481d78b5f11e750df8db3a9af61ee5d415b1cb9ecfa7520e71da7295"])))
const out=file("results/hand_forces_from_the_604_sampled_controls_4f20805d.csv")
if(process.argv.includes('--check')){
 if(readFileSync(out,'utf8')!==table)throw Error('Unexpected derived forces')
}else writeFileSync(out,table)
