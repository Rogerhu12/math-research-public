// H150, h=0.8 mm, soft fingers / lower free. Local unloading from 270° to 265°.
// Two paired decisions from run 48520144653. tensor_work returns membrane then bending.
// Compare the signed paired change and the ordinary difference with the recorded Armijo bound.
import {createHash} from 'node:crypto'
import {readFileSync,writeFileSync} from 'node:fs'

function decide(groups){
 const result=['parent,trial_fraction,membrane_nJ,bending_nJ,contact_nJ,springs_nJ,total_work_nJ,direct_change_nJ,limit_nJ,eligible,selected,potential_mJ,stationary']
 for(let [i,r] of groups.entries()){
  const o=r.owner
  if(o.index!==i+3||o.alphas.length!==2||r.responses.length!==2)throw Error('Different actual pair')
  for(const [k,v] of r.responses.entries()){
   const z=v.work_components_Nmm
   if(z.length!==4||v.endpoint.join()!=o.points[k].join()||v.alpha!==o.alphas[k]||
      Math.abs(z.reduce((x,y)=>x+y,0)-v.work_Nmm)>1e-16||
      v.eligible!==(v.work_Nmm<=v.armijo_Nmm&&v.armijo_Nmm<0)||
      v.eligible!==(v.ordinary_difference_Nmm<=v.armijo_Nmm&&v.armijo_Nmm<0)||
      v.eligible!==(k===r.selected))throw Error('Changed trial or selection')
   const values=[...z,v.work_Nmm,v.ordinary_difference_Nmm,v.armijo_Nmm]
   result.push([o.index,v.alpha,...values.map(x=>(1e6*x).toFixed(10)),+v.eligible,+(r.selected===k),v.energy_Nmm.toFixed(12),+v.original_scale_stationary].join(','))
  }
 }
 return result.join('\n')+'\n'
}

const files=[
  [
    "results/runs/48520144653/extension-1-H080-free265-1937-tiles-at-the-signed-step-0003-finger-pairs/output/search/step_0003/group_000/decision.json",
    "55b460068189194663c6fe1aae38ca9f2ebb92e20605fc541f35d34b6e7fafce"
  ],
  [
    "results/runs/48520144653/extension-1-H080-free265-1937-tiles-at-the-signed-step-0003-finger-pairs/output/search/step_0004/group_000/decision.json",
    "32720bca387c3363dbe19626c7bcf8dd33235bc7765a6d8c9d62d12aeb98af31"
  ]
]
const rows=files.map(([path,hash])=>{
 const raw=readFileSync(new URL('../'+path,import.meta.url))
 if(createHash('sha256').update(raw).digest('hex')!==hash)throw Error(path)
 return JSON.parse(raw.toString('utf8'))
})
const csv=decide(rows)
const output=new URL('../results/H080_free265_work_at_parents_3_and_4_4f20805d.csv',import.meta.url)
if(process.argv.includes('--check')){
 if(readFileSync(output,'utf8')!==csv)throw Error('Different trial table')
}else writeFileSync(output,csv)
