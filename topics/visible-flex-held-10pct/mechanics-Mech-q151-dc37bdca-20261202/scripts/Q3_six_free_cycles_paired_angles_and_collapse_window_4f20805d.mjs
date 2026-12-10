// Analyze the six signed 145-point angle histories; no energy minimization.
import {readFileSync,writeFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
const file=s=>new URL('../'+s,import.meta.url)
function signed([path,n,h]){
 const v=readFileSync(file(path))
 if(v.length!==n||createHash('sha256').update(v).digest('hex')!==h)throw Error('Different input: '+path)
 return v.toString('utf8')
}

function cycles(source,tables){
 const check=x=>{if(!x)throw Error('Inconsistent branch record')}
 const output=[],pairs=[]
 const best=(rows,k)=>rows.reduce((r,v)=>Math.abs(v[k])>Math.abs(r[k])?v:r)
 for(const [j,input] of tables.entries()){
   const meta=source.cases[j]
   const lines=input.trim().split(/\r?\n/)
   const headers=lines.shift().split(',')
   check(lines.length===meta.actual_controls&&lines.length===145)
   const C0=Number(meta.natural_C0_mm_original_token)
   const path=lines.map((line,i)=>{
      const values=line.split(',')
      check(values.length===headers.length)
      const row=Object.fromEntries(headers.map((col,j)=>[col,values[j]]))
      const angle=+row.degree,C=+row.C_mm,r=C/C0,E=+row.total_J,T=+row.torque_Nm
      check(+row.index===i&&row.leg===(i<=72?'out':'return')&&angle===2.5*Math.min(i,144-i)&&
            row.source_stationarity_both==='True'&&Math.abs(r-Number(row.C_over_C0))<1.e-13&&
            Math.abs(E-row.membrane_J-row.bending_J)<2.e-12&&Number.isFinite(T))
      return {angle,i,C,r,E,T,M:+row.membrane_J,B:+row.bending_J}
   })
   const U=path[36].E
   const near=path.filter(x=>x.angle>=45&&x.angle<=135)
   check(near.length===74&&U>0)
   const stats={body:meta.body,h_mm:meta.h_mm,key:meta.key,C0_mm:C0,
    out_C30_mm:path[12].C,out_C42_5_mm:path[17].C,out_C137_5_mm:path[55].C,
    out_C180_mm:path[72].C,return_C0_mm:path[144].C,
    plateau_abs_C_max_mm:Math.abs(best(near,'C').C),plateau_abs_T_max_Nm:Math.abs(best(near,'T').T),
    U90_J:U,Um90_J:path[36].M,Ub90_J:path[36].B}
   for(const x of path){
      const a=x.angle*Math.PI/180,z=Math.max(0,Math.cos(2*a))
      x.errC=x.r-z
      x.errE=x.E/U-1+z*z
      x.errT=x.T/(2*U)-2*z*Math.sin(2*a)
   }
   const same=path.slice(0,72).map((x,i)=>{
      const y=path[144-i]
      const w={angle:x.angle,dC_mm:y.C-x.C,dE_J:y.E-x.E,dT_Nm:y.T-x.T}
      pairs.push([meta.key,x.angle,x.r,y.r,x.E,y.E,x.T,y.T,w.dC_mm,w.dE_J,w.dT_Nm])
      return w
   })
   const delta=path.slice(1).map((x,i)=>({angle:x.angle,dstep_mm:x.C-path[i].C}))
   for(const [list,keys] of [[path,['errC','errE','errT']],[same,['dC_mm','dE_J','dT_Nm']],[delta,['dstep_mm']]]){
      for(const k of keys){
         const row=best(list,k)
         stats[k+'_max_abs']=Math.abs(row[k]);stats[k+'_at_deg']=row.angle
      }
   }
   const high=best(path,'T')
   stats.peak_abs_Nm=Math.abs(high.T);stats.peak_at_deg=high.angle
   let work=0
   for(let i=0;i<144;i++){
      const x=path[i],y=path[i+1]
      work+=(x.T+y.T)*(y.angle-x.angle)*Math.PI/360
   }
   stats.W_loop_J=work
   stats.terminal_minus_initial_J=path.at(-1).E-path[0].E
   output.push(stats)
 }
 return {output,pairs}
}
function render(data){
 const cols=['case','angle_deg','out_C_over_C0','back_C_over_C0','out_U_J','back_U_J','out_T_Nm','back_T_Nm','back_minus_out_C_mm','back_minus_out_U_J','back_minus_out_T_Nm']
 const fmt=x=>typeof x==='string'?x:Number(x.toPrecision(12))
 const pairs=[cols,...data.pairs.map(r=>[r[0],r[1],...r.slice(-3)])]
 pairs[0]=[...cols.slice(0,2),...cols.slice(-3)]
 const lines=[Object.keys(data.output[0]),...data.output.map(v=>Object.values(v))]
 return [lines,pairs].map(rows=>rows.map(r=>r.map(fmt).join(',')).join('\n')+'\n')
}
const source=JSON.parse(signed(["results/runs/48357331095/extension-1-plot-six-complete-Q3-C-alpha-histories/output/six_complete_C_alpha_sources.json",4748,"da9d1af6edd24731abd8f87cb3acc4ad458f3b17c116fca964e43cbbdd845156"]))
const tables=source.cases.map(({original_csv:{path,bytes,sha256}})=>signed([path,bytes,sha256]))
const results=render(cycles(source,tables))
const paths=["results/Q3_six_free_cycles_paired_angles_and_collapse_window_4f20805d.csv","results/Q3_six_free_cycles_paired_angles_and_collapse_window_4f20805d_pairs.csv"]
paths.forEach((p,i)=>{ if(process.argv.includes('--check')){ if(readFileSync(file(p),'utf8')!==results[i])throw Error('Different results '+p) }else writeFileSync(file(p),results[i]) })
