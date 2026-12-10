import {readFileSync,writeFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
const file=s=>new URL('../'+s,import.meta.url)
function signed([path,n,h]){
 const v=readFileSync(file(path))
 if(v.length!==n||createHash('sha256').update(v).digest('hex')!==h)throw Error('Different input: '+path)
 return v.toString('utf8')
}

function openings(peaks,free,sync,geometry){
 const read=csv=>{
   const [names,...rows]=csv.trim().split(/\r?\n/).map(l=>l.split(','))
   return rows.map(row=>Object.fromEntries(names.map((k,j)=>[k,row[j]])))
 }
 const need=x=>{if(!x)throw Error('Unexpected hand geometry or history')}
 const data=read(peaks).filter(r=>r.waist==='compliant')
 need(data.length===8&&geometry.profiles.length===4)
 const k=1,R=10
 return data.map(r=>{
   const h=+r.thickness_mm,n=+r.accepted_controls,mode=r.lower_pole
   const {C,p}=geometry.profiles.find(u=>u.h===h)
   const gap0=2*(C-R)
   need(Math.abs(gap0-(2*p+h))<1.e-10)
   let j=+r.plus_open_N_first_index,u=+r.plus_open_N_signed_first_value,v=+r.minus_open_N_signed_first_value
   need(u>0&&v>0&&u===+r.plus_open_N_absolute_load&&v===+r.minus_open_N_absolute_load)
   if(h===.8){
     const rows=read(mode==='free_yaw'?free:sync)
     need(n===145&&rows.length===n)
     const width=x=>+x.opening_0_N+(+x.opening_1_N)
     const best=rows.reduce((a,b)=>width(b)>width(a)?b:a)
     j=+best.index;u=+best.opening_0_N;v=+best.opening_1_N
     need(Math.max(...rows.map(x=>+x.opening_0_N))===+r.plus_open_N_absolute_load&&
          Math.max(...rows.map(x=>+x.opening_1_N))===+r.minus_open_N_absolute_load)
   }else need(j===+r.minus_open_N_first_index&&n<73)
   const theta=5*Math.min(j,144-j),gap=(u+v)/k
   return {h_mm:h,end:mode,n,complete:+(n===145),index:j,theta_deg:theta,force0_N:u,force1_N:v,
     initial_gap_mm:gap0,opening_est_mm:gap,largest_gap_est_mm:gap0+gap,
     opening_pct:100*gap/gap0,spring_est_mJ:(u*u+v*v)/(2*k)}
 })
}
function asTable(a){
 return [Object.keys(a[0]),...a.map(v=>Object.values(v).map(x=>typeof x==='number'?Number(x.toPrecision(13)):x))]
    .map(row=>row.join(',')).join('\n')+'\n'
}
const [a,b,c,d]=[["results/held_loads_604_4f20805d/sixteen_grip_paths_opening_and_upper_torque_604_controls.csv",14759,"bafa24fba5a9ab4d63d1751e718446ec63810b7aa7cd84cf4fe996d095465e59"],["results/runs/47639361083/extension-1-plot-H080-both-measured-soft-finger-cycles/output/H080_soft_free_145_actual_held_controls.csv",43658,"3d46da13e28e035eeb81e390440216b46d48236f4349c43b419f5482c4ee92b4"],["results/runs/47634156030/extension-1-plot-H080-soft-sync-first-measured-complete-held-cycle/output/H080_soft_sync_145_actual_held_controls.csv",46100,"0e2a21c19aa5a153b5c4ebac30f7b1ffbc6d5c4c219aa8f4f142a6464a8b432e"],["results/H150_yaw_only_two_tangencies_4f20805d.json",5416,"e0425b927a89bcd612b3ffe37274d89c1373491fb5667afc233c48d2692e7216"]].map(signed)
const results=[asTable(openings(a,b,c,JSON.parse(d)))]
const paths=["results/H150_compliant_grip_clearance_on_shared_controls_4f20805d.csv"]
paths.forEach((p,i)=>{ if(process.argv.includes('--check')){ if(readFileSync(file(p),'utf8')!==results[i])throw Error('Different results '+p) }else writeFileSync(file(p),results[i]) })
