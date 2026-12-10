// H150 0.6 mm/80 degrees: sensitivity of an old force projection to its
// natural-metric column length. No new trial evaluation, stopping rule or acceptance.
// Execute inside the engineering checkout (node scripts/...mjs --check).
// If historical results have been compacted, make the source revisions below
// locally available with git fetch --filter=blob:none --no-tags --depth=1 origin <revision>.
import {execFileSync} from 'node:child_process'
import {readFileSync,writeFileSync} from 'node:fs'
import {fileURLToPath} from 'node:url'
import {createHash} from 'node:crypto'

const root=fileURLToPath(new URL('..',import.meta.url))
const inputs=[
  [
    "8f5372094832171cf06ffc9a766fb140a5dbba0c",
    "results/runs/47213375578/extension-1-contact-H060-fixed-free-80-K24-M24-to-M28/output/ritz_summary.json",
    72515,
    "d3835f8e6703f3e4db3ab60a1b1fd89f6f401de5b96d2726f66a61dbaa1bd36e"
  ],
  [
    "8f5372094832171cf06ffc9a766fb140a5dbba0c",
    "results/runs/47200813531/extension-1-contact-H060-fixed-free-80-K24-M20-to-M24/output/ritz_summary.json",
    69239,
    "3539ebf525833918e04798f3d8e84bccb50ebb340b0209e8c044d652b4602af1"
  ],
  [
    "8f5372094832171cf06ffc9a766fb140a5dbba0c",
    "results/runs/47168598134/extension-1-contact-F15-outgoing80-K24-M16-to-M20/output/ritz_summary.json",
    66427,
    "ff58c37d91220d087774ccbbf33eaf40bc4322a0f38ad3c45c31566f637034fe"
  ],
  [
    "8f5372094832171cf06ffc9a766fb140a5dbba0c",
    "results/runs/47149935428/extension-1-contact-F15-outgoing80-K24-M12-to-M16/output/ritz_summary.json",
    57273,
    "ad049e28ad04706cb95350933bf4d398de12d0beec213d5b17bf397f6aa66e33"
  ],
  [
    "8f5372094832171cf06ffc9a766fb140a5dbba0c",
    "results/runs/47133821200/extension-1-contact-F15-outgoing80-K24-M8-to-M12/output/ritz_summary.json",
    55520,
    "9a0d3fea635b7d9cf72a95f4d364533498e77d4daff1bc02eeda8ba04d6cff3c"
  ],
  [
    "8f5372094832171cf06ffc9a766fb140a5dbba0c",
    "results/runs/47116264978/extension-1-contact-F15-outgoing80-kp256-K20-to-K24-plus-h080-archive/output/ritz_summary.json",
    39779,
    "fa10d0d3f6696f88291567e9c73a1d5801d6b8fd2d323cfa419dc167057ffde1"
  ],
  [
    "8f5372094832171cf06ffc9a766fb140a5dbba0c",
    "results/runs/47106720222/extension-1-contact-F15-outgoing80-kp256-K16-to-K20/output/ritz_summary.json",
    36301,
    "819dc9b5f39c5edc7d1635fbe40ff3c1eec867cd0cda10731c4fb801382c2b17"
  ],
  [
    "8f5372094832171cf06ffc9a766fb140a5dbba0c",
    "results/runs/47096280639/extension-1-contact-F15-outgoing80-kp256-K12-to-K16/output/ritz_summary.json",
    35225,
    "7cd106d8d9f531f4db380babd93858736ed7b9675832733ae38c444f93b2bb55"
  ],
  [
    "a53239e860d34142015cd9a4937b4af1321b3389",
    "results/runs/48563401793/extension-1-H060-recovered-M28-metric-on-the-embedded-physical-TOTAL/output/actual_H060_original_m28_metric_bounds_on_a_saved_F51_field.json",
    11786,
    "5f07180be1245cffb7f645c8a216d713c80567a039a44e57604dcc2f3f51701c"
  ]
]
function read([revision,path,n,h]){
 let data
 const same=v=>v.length===n&&createHash('sha256').update(v).digest('hex')===h
 try{data=readFileSync(new URL('../'+path,import.meta.url))}catch(e){if(e.code!=='ENOENT')throw e}
 if(!data||!same(data)){
    const prefix=execFileSync('git',['rev-parse','--show-prefix'],{cwd:root,encoding:'utf8'}).trim()
    data=execFileSync('git',['show',revision+':'+prefix+path],{cwd:root})
 }
 if(!same(data))throw Error('Different original '+path)
 return JSON.parse(data.toString('utf8'))
}

function compare(summaries,field) {
 const need=(x,msg)=>{if(!x)throw Error(msg)}
 const {sqrt,max,abs}=Math
 const o=field.original_scale_numerical_estimate,ob=o.diagnostics,metric=ob.base_metric
 const cd=ob.constraint_decomposition,origin=ob.original_metric,terms=o.details
 need(o.supported&&ob.old_high_rows_recovered&&ob.pose_row_difference_operator_upper===0&&
     !ob.old_base_W_recovered&&metric.dimension===4113&&origin.numerical_Gram_upper===1024,
     'Not the registered saved TOTAL and control rows')
 const K=metric.K_inf+metric.assembly_allowance,mu=metric.positive_lower_estimate,
     beta=metric.beta_upper_estimate,m=metric.normal_block_norm,
     R=cd.right_inverse_norm,eta=metric.original_constraint_roundoff_coefficient,
     zeta=metric.new_Z_constraint_norm,orth=metric.new_Z_orthogonality_norm_upper,
     d=metric.constraint_right_inverse_min_singular
 const zn=sqrt(1+orth),zinv=1/sqrt(1-orth)
 // For unit x = Z z + R a, normalized A has norm at most sqrt(6).
 // ||z|| <= zinv*(1+||R||*||a||),  d*||a|| <= sqrt(6) + zeta*||z||.
 const denom=d-zeta*zinv*R
 need(denom>0&&mu>0&&cd.denominator>0,'No positive control/metric estimate')
 const aa=(sqrt(6)+zeta*zinv)/denom,zz=zinv*(1+R*aa)
 const inv=sqrt(aa*aa+zz*zz)
 need(inv<5,'Coordinate decomposition exceeds its rounded allowance')
 // B=Z' H R; the archived beta bounds || K^(-1/2) B ||.
 const frobenius=sqrt(4119)*25*(K+2*sqrt(K)*beta+m)
 need(frobenius<5.1e9,'Insufficient natural-matrix envelope')
 const E=sqrt(6)*origin.measured_normalized_constraint_inf/cd.denominator
 const b=(zeta+eta*zn)/(cd.denominator*sqrt(mu))
 const root=Gamma=>{
    const quadratic=1-2*beta*b-m*b*b,linear=2*(beta+m*b)*E
    need(quadratic>0,'Control decomposition does not bound a column')
    return (linear+sqrt(linear*linear+4*quadratic*(Gamma+m*E*E)))/(2*quadratic)
 }
 const T=root(1024),rho=terms.base_dual_K_norm_upper
 const normUpper=zn*T/sqrt(mu)+R*(E+b*T)
 need(abs(T-metric.original_base_column_K_norm_upper)<1e-10&&
      abs(normUpper-metric.original_base_column_euclidean_upper)<1e-7&&normUpper<675,
      'Different archived quadratic root')
 // Sign-independent control leakage and final dot-product allowances are increasing in T.
 // Freeze the old (larger) ones and add one extra unit of 1e-12 for this subtraction.
 const remainder=o.groups.base-rho*T+1e-12
 need(remainder>0&&rho>0,'Nonpositive dual-norm data')
 const gate=field.threshold
 need(gate===2e-5&&remainder<gate,'No positive budget')
 let lo=0,hi=1024
 for(let i=0;i<60;i++){
    const trial=.5*(lo+hi)
    if(root(trial)*rho+remainder<=gate)lo=trial
    else hi=trial
 }
 need(lo>4&&hi<1024,'Unexpected interval')
 let upper=5.1e9,shift=0,tail=4113,last=null,rows=[]
 for(const doc of summaries){
   const z=doc.inclusion,old=z.old_allowed
   need(z.fine_allowed===tail&&old+(doc.target_M?576:204)===tail&&z.old_columns_retained_exact&&
       (!doc.target_frame_identity||z.fine_W_sha256===doc.target_frame_identity.W_sha256)&&z.old_W_sha256===doc.parent.registered_control.W_sha256&&(!last||z.fine_W_sha256===last)&&
       z.new_metric_floor_count===0&&z.new_metric_min>z.new_metric_floor&&z.new_metric_floor>0,
       'Different inclusion or missing metric normalization')
   // Exact-arithmetic norm squared is one in the metric at birth. Use 2 as
   // a stated finite-precision sensitivity assumption, not as a measured defect.
   const gamma=2+shift*675*675
   need(gamma<4,'Propagation used more than the assumed margin')
   rows.push([old+1,tail,doc.target_K||(doc.target_M?24:doc.parent.registered_control.K+4),doc.target_M||8,z.new_metric_min,z.new_metric_floor,
              z.relative_H0_restriction,shift*675*675,gamma,root(gamma)*rho+remainder,lo-shift*675*675])
   const relative=z.relative_H0_restriction
   need(relative>=0&&relative<1e-13,'Changed relative restriction')
   upper/=1-relative
   shift+=relative*upper
   last=z.old_W_sha256;tail=old
 }
 need(tail===621&&rows.length===8,'Different angular stages')
 return {rows,inverse_norm:inv,metric_frobenius:frobenius,old_root:T,
         remainder,limiting_norm_squared_in_M28:lo,whole_4113_unchanged:o.groups.base,
         if_metric_at_birth_le_2:rho*root(4)+remainder}
}

function table(v){
 const header="first_one_based,last_one_based,radial_K,angular_M,new_eigenvalue_min,metric_floor,relative_restriction_at_insertion,later_metric_allowance,Gamma_if_birth_le_2,residual_if_birth_le_2,limiting_birth_metric_squared"
 return [header,...v.rows.map(row=>row.map((x,i)=>i<4?x:x.toExponential(9)).join(','))].join('\n')+'\n'
}
const docs=inputs.map(read),saved=docs.pop()
if(docs.slice(0,-1).some((v,i)=>v.parent.summary_sha256!==inputs[i+1][3]))
    throw Error('Different M28/M24 parents')
const sensitivity=compare(docs,saved)
const output=new URL('../results/H060_angular_block_sensitivity_at_the_embedded_field_4f20805d.csv',import.meta.url)
if(process.argv.includes('--check')){
   if(readFileSync(output,'utf8')!==table(sensitivity))throw Error('Different force sensitivity table')
}else writeFileSync(output,table(sensitivity))
console.log(JSON.stringify(sensitivity))
