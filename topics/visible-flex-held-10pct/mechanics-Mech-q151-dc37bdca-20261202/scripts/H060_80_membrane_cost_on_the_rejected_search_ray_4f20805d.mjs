// t multiplies one fixed-angle correction. It is not a twist angle or a lobe amplitude.
import {readFileSync,writeFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
const file=s=>new URL('../'+s,import.meta.url)
function signed([path,n,h]){
 const v=readFileSync(file(path))
 if(v.length!==n||createHash('sha256').update(v).digest('hex')!==h)throw Error('Different input: '+path)
 return v.toString('utf8')
}

function diagnose(parent,choice){
 function require(check){if(!check)throw Error('Unmatched paired trial')}
 const {current:q}=parent
 const a=q.actual,[full,half]=choice.responses
 require(a.source_rule==='g5t8192'&&q.accepted_new_steps===0&&choice.owner.index===0&&
         choice.owner.parent===q.source[2]&&choice.selected==null&&full.alpha===1&&half.alpha===.5&&
         choice.owner.operator===a.operator_identity&&full.armijo_Nmm===2*half.armijo_Nmm)
 const slope=full.armijo_Nmm/1e-4
 const Emin=1000*a.membrane_J
 const normE=y=>Math.sqrt(Emin+y.work_components_Nmm[0])
 const [Z,V,U]=[Math.sqrt(Emin),normE(half),normE(full)]
 const dmin=Math.abs(4*V-U), dmax=4*V+U
 // For fixed D=||u-4v||, the only unknown linear term is
 // <z,10u-32v>. Its minimum follows by Cauchy-Schwarz.
 const limit=D=>Math.sqrt(20*U*U-256*V*V+80*D*D)
 const minnorm=Math.abs(10*U-32*V)
 require(Math.abs(limit(dmin)-minnorm)<1.e-6&&minnorm>40*Z)
 const Qlower=dmin*dmin+13*Z*Z-Z*minnorm
 const Qupper=dmax*dmax+13*Z*Z+Z*(10*U+32*V)
 const fits=choice.responses.map((v,i)=>{
    require(v.alpha===choice.owner.alphas[i]&&!v.eligible&&v.proper_pose&&v.work_Nmm>0&&
            v.endpoint.join()===choice.owner.points[i].join()&&
            Math.abs(v.work_components_Nmm.reduce((x,y)=>x+y)-v.work_Nmm)<1.e-8&&
            Math.abs(v.ordinary_difference_Nmm-v.work_Nmm)<1.e-8)
    return -slope*v.alpha**2/(2*(v.work_Nmm-v.alpha*slope))
 })
 const proposed=Math.max(1.e-7,Math.min(.25,...fits))
 const R=Math.sqrt(1000*a.total_potential_J),B=4*V-U+3*Z,A=2*U-4*V-2*Z
 const threshold=2*(Z+R)/(B+Math.sqrt(B*B+4*A*(Z+R)))
 require(proposed===choice.next_alpha&&B>0&&A>0&&threshold>0&&threshold<.5&&Qlower>0)
 return {half_and_full_membrane_norms:[V,U],parent_membrane_norm:Z,
   slope_Nmm:slope,scalar_estimates_full_then_half:fits,proposed_pair:[proposed,.5*proposed],
   norm_minimum:minnorm,derivative_check:40*Z,
   membrane_quadratic_coefficient_Nmm:[Qlower,Qupper],
   lower_norm_quadratic:[-Z,B,A],intersection_with_sqrt_total:threshold,
   lower_membrane_J_at_tenth:(-Z+B*.1+A*.01)**2/1000,
   original_potential_J:a.total_potential_J}
}
const result=diagnose(...[["results/runs/48506522938/extension-1-read-H060-F51-615-committed-paired-work-and-spline-observations/output/actual_H060_mobile_F51_accepted_fields_and_compensated_material_work.json",35157,"5162be1947c4e136f9b5fc3b5f352d9431eaa285a8d0e96da162b0e28c52e2cf"],["results/runs/48562492346/extension-1-H060-free80-F51-continue-the-original-4436-tile-material-pair/output/search/step_0000/group_000/decision.json",3767,"6befc850fee59f4118f3f567ec675fa6c0085b093235133e10f6896287397091"]].map(r=>JSON.parse(signed(r))))
const output=file("results/H060_80_membrane_cost_on_the_rejected_search_ray_4f20805d.json")
if(process.argv.includes("--check")){
 const old=JSON.parse(readFileSync(output))
 for(const [k,value] of Object.entries(result)){
    const expected=[].concat(old[k]), observed=[].concat(value)
    if(expected.length!==observed.length||observed.some((v,j)=>!(Math.abs(v-expected[j])<=1.e-12*Math.abs(v))))throw Error(k)
 }
}else writeFileSync(output,JSON.stringify(result,null,2)+"\n")
