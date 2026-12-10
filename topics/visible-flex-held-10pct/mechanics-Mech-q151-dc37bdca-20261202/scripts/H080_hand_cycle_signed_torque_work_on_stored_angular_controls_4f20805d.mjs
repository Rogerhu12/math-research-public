// In the engineering checkout: node scripts/H080_hand_cycle_signed_torque_work_on_stored_angular_controls_4f20805d.mjs --check
// H150. Signed work on saved controls. No independent equilibrations or new grip model.
import {readFileSync,writeFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
const file=s=>new URL('../'+s,import.meta.url)
function signed([path,n,h]){
 const v=readFileSync(file(path))
 if(v.length!==n||createHash('sha256').update(v).digest('hex')!==h)throw Error('Different input: '+path)
 return v.toString('utf8')
}

function parse(csv) {
 const [keys,...records]=csv.trim().split(/\r?\n/).map(v=>v.split(','))
 return records.map(v=>Object.fromEntries(keys.map((k,i)=>[k,k==='endpoint_sha256'?v[i]:+v[i]])))
}

function summarize(controls,mode) {
 const check=v=>{if(!v)throw Error('Wrong H080 cycle structure '+mode)}
 const a=parse(controls),diff=(f,i,j)=>a[j][f]-a[i][f]
 check(a.length===145)
 a.forEach((r,i)=>{
  check(r.index===i && Math.abs(r.theta_deg-Math.min(i,144-i)*5)<1e-10&&
        Math.abs(r.total_Nm-r.upper_Nm-r.lower_Nm)<1e-14&&
        /^[0-9a-f]{64}$/.test(r.endpoint_sha256)&&
        Object.entries(r).every(([k,v])=>k==='endpoint_sha256'||Number.isFinite(v)))
  if(mode==='free')check(r.lower_Nm===0)
 })
 const matched=a.slice(0,72).filter((r,i)=>r.endpoint_sha256===a[144-i].endpoint_sha256).length
 const loopMax=k=>Math.max(...a.slice(0,72).map((r,i)=>Math.abs(diff(k,i,144-i))))
 const jumps=a.slice(1).map((r,i)=>Math.abs(diff('amplitude_ratio',i,i+1)))
 const top=Math.max(...jumps),at=jumps.indexOf(top)
 const pair={paired_controls:72,identical_field_references:matched,max_dC_ratio:loopMax('amplitude_ratio'),
    max_dT_Nm:loopMax('total_Nm'),max_dPi_J:loopMax('total_potential_J'),
    max_dF_N:Math.max(loopMax('opening_0_N'),loopMax('opening_1_N')),
    largest_adjacent_amplitude_change:top,first_indices:[at,at+1],
    first_values:[a[at].amplitude_ratio,a[at+1].amplitude_ratio]}
 const trap=(i,j,n)=>{
   let work=0,abs=0,positive=0,worst=0
   for(let k=i;k<j;k+=n){
     let part=0.5*diff('theta_deg',k,k+n)*Math.PI/180*(a[k].total_Nm+a[k+n].total_Nm)
     work+=part;abs+=Math.abs(part);positive+=Math.max(0,part)
     worst=Math.max(worst,Math.abs(part-diff('total_potential_J',k,k+n)))
   }
   return {work,abs,positive,worst}
 }
 const pct=(x,y)=>100*Math.abs(x-y)/Math.abs(y)
 const pieces=[]
 for(let i=0;i<144;i+=18){
   const j=i+18,w10=trap(i,j,2),w5=trap(i,j,1),d=diff('total_potential_J',i,j)
   check(Math.abs(d)>.18)
   pieces.push({from_i:i,to_i:j,from_deg:Math.round(a[i].theta_deg),to_deg:Math.round(a[j].theta_deg),
     delta_membrane_J:diff('membrane_J',i,j),delta_bending_J:diff('bending_J',i,j),
     delta_contact_and_finger_J:d-diff('membrane_J',i,j)-diff('bending_J',i,j),
     delta_potential_J:d,work_10_J:w10.work,work_5_J:w5.work,
     difference_pct_wrt_5:pct(w10.work,w5.work),error_5_pct_wrt_potential:pct(w5.work,d),
     max_step_abs_defect_5_J:w5.worst,max_step_abs_defect_10_J:w10.worst})
 }
 return {mode,pair,pieces,cycle_10:trap(0,144,2),cycle_5:trap(0,144,1),
    max_10_5_pct:Math.max(...pieces.map(t=>t.difference_pct_wrt_5)),
    max_defect_5_pct:Math.max(...pieces.map(t=>t.error_5_pct_wrt_potential))}
}

function tables(data){
 const rows=data.flatMap(d=>d.pieces.map(v=>({end:d.mode,...v})))
 const csv=[Object.keys(rows[0]).join(','),...rows.map(v=>Object.values(v).map((x,i)=>i<5?x:x.toExponential(11)).join(','))].join('\n')+'\n'
 const brief=JSON.stringify(data.map(({pieces,...entry})=>entry),(k,v)=>typeof v==='number'?Number(v.toPrecision(11)):v,2)+'\n'
 return {csv,brief}
}
const inputs=[["results/runs/47634156030/extension-1-plot-H080-soft-sync-first-measured-complete-held-cycle/output/H080_soft_sync_145_actual_held_controls.csv",46100,"0e2a21c19aa5a153b5c4ebac30f7b1ffbc6d5c4c219aa8f4f142a6464a8b432e"],["results/runs/47639361083/extension-1-plot-H080-both-measured-soft-finger-cycles/output/H080_soft_free_145_actual_held_controls.csv",43658,"3d46da13e28e035eeb81e390440216b46d48236f4349c43b419f5482c4ee92b4"]]
const data=inputs.map((v,i)=>summarize(signed(v),i?"free":"sync"))
const {csv,brief}=tables(data)
for(const [path,contents] of [["results/H080_hand_cycle_signed_torque_work_on_stored_angular_controls_4f20805d.csv",csv],["results/H080_hand_cycle_signed_torque_work_on_stored_angular_controls_4f20805d.json",brief]]){
 if(process.argv.includes("--check")){
  if(readFileSync(file(path),"utf8")!==contents)throw Error("Different angular work comparison "+path)
 }else writeFileSync(file(path),contents)
}
