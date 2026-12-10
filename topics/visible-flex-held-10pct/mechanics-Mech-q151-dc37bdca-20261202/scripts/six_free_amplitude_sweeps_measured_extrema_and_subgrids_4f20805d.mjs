// Read 6 x 125 published F15 points. No equilibrium calculation.
import {readFileSync,writeFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
const file=s=>new URL('../'+s,import.meta.url)
function signed([path,n,h]){
 const v=readFileSync(file(path))
 if(v.length!==n||createHash('sha256').update(v).digest('hex')!==h)throw Error('Different input: '+path)
 return v.toString('utf8')
}

function summarise(direct,inputs){
 const iso=Math.max(...direct.map(v=>v.Ub_Nmm))*.001
 const test=x=>{if(!x)throw Error('Different path controls')}
 test(direct.find(v=>v.alpha_deg===90).Ub_Nmm===1000*iso&&inputs.length===6)
 const read=s=>{
    const [header,...lines]=s.trim().split(/\r?\n/).map(line=>line.split(','))
    test(lines.length===125)
    return lines.map(v=>{
      test(v.length===header.length)
      const a=Object.fromEntries(header.map((k,i)=>[k,v[i]]))
      const get=(x,y)=>{const z=a[x]??a[y];test(z!==''&&Number.isFinite(+z));return +z}
      const pass=(...ks)=>{const code=ks.map(k=>a[k]).find(x=>x!==undefined)
          return ['1','true','True'].includes(code)?1:code===''||code===undefined?null:0}
      const row={deg:get('degree','angle_deg'),i:get('i','i_from_full'),frac:get('C_over_C0'),
        E:get('U_J','total_J'),M:get('Um_J','membrane_J'),B:get('Ub_J','bending_J'),
        mid:get('mid_abs','quadrature_mid_abs'),skin:get('surface_max_abs','maximum_surface_abs'),
        outer:get('exterior_abs','quadrature_exterior_abs'),inner:get('interior_abs','quadrature_interior_abs'),
        energy_check:pass('energy_force_2pct','G3_G5_energy_force_2pct'),
        strain_check:pass('mid_and_each_face_2pct','G3_G5_each_face_2pct','mid_and_faces_2pct')}
      test(Math.abs(row.E-row.M-row.B)<2e-12&&Math.abs(Math.max(row.outer,row.inner)-row.skin)<1e-11)
      return row
    })
 }
 const all=[]
 const top=(rows,k)=>rows.reduce((w,t)=>t[k]>w[k]?t:w)
 const part=(rows,k)=>rows.reduce((w,t)=>t[k]<w[k]?t:w)
 for(const [body,h,s] of inputs){
   const source=read(s)
   for(const angle of [0,30,45,60,90]){
     const arr=source.filter(v=>v.deg===angle).sort((a,b)=>a.i-b.i)
     test(arr.length===25&&arr.every((t,i)=>t.i===i&&Math.abs(t.frac-(1-i/24))<1.e-12))
     const Eiso=iso*(h/.6)**3,first=arr[0],last=arr.at(-1)
     const peak=top(arr,'E'),min=part(arr,'E'),rise=peak.E-first.E
     const stats={body,h_mm:h,alpha_deg:angle,iso_peak_J:Eiso}
     for(const [k,item] of [['full',first],['zero',last],['minimum',min]]){
        stats[k+'_frac']=item.frac
        for(const c of ['E','M','B'])stats[k+'_'+c+'_J']=item[c]
     }
     Object.assign(stats,{peak_frac:peak.frac,sampled_rise_J:rise,
         M_to_peak_J:peak.M-first.M,B_to_peak_J:peak.B-first.B,sampled_rise_over_iso:rise/Eiso,
         last_minus_first_J:last.E-first.E})
     for(const key of ['mid','skin','outer','inner']){
         const v=top(arr,key)
         stats[key+'_max_abs']=v[key]
         stats[key+'_peak_frac']=v.frac
     }
     for(const k of ['energy_check','strain_check']){
        stats[k+'_true']=arr.filter(v=>v[k]===1).length
        stats[k+'_false']=arr.filter(v=>v[k]===0).length
        stats[k+'_missing']=arr.filter(v=>v[k]==null).length
     }
     for(const stride of [4,2,1]){
        const sub=arr.filter(v=>v.i%stride===0),lo=part(sub,'E'),hi=top(sub,'E')
        stats['rise_J_'+sub.length]=hi.E-first.E
        stats['min_frac_'+sub.length]=lo.frac
        stats['min_J_'+sub.length]=lo.E
        stats['interior_minima_'+sub.length]=sub.filter((v,i)=>i>0&&i<sub.length-1&&
               v.E<sub[i-1].E&&v.E<sub[i+1].E).length
     }
     for(const k of ['E','M','B']){
        for(const stride of [2,1]){
          const mid=arr.filter(v=>v.i%(2*stride)===stride)
          const error=Math.max(...mid.map(v=>Math.abs(v[k]-.5*(arr[v.i-stride][k]+arr[v.i+stride][k]))))
          stats[k+'_midpoint_max_abs_J_'+(1+24/stride)]=error
          stats[k+'_midpoint_over_range_'+(1+24/stride)]=error/(top(arr,k)[k]-part(arr,k)[k])
        }
     }
     const differences=arr.slice(1).map((v,i)=>v.E-arr[i].E)
     stats.up_steps=differences.filter(y=>y>0).length
     stats.down_steps=differences.filter(y=>y<0).length
     all.push(stats)
   }
 }
 return all
}

function table(rows){
 const first=Object.keys(rows[0])
 return [first.join(','),...rows.map(row=>first.map(k=>{
    const x=row[k]
    if(typeof x==='string'||Number.isInteger(x))return x
    if(!Number.isFinite(x))throw Error(k)
    return Number(x.toPrecision(12))
 }).join(','))].join('\n')+'\n'
}
const source=JSON.parse(signed(["parameters/six_free_amplitude_sweeps_measured_extrema_and_subgrids_4f20805d.json",1518,"5e7a54e6c7cdf229b6e28a95cf9f63231672be12ae5d36edaf610f3b701c2440"]))
const rows=summarise(JSON.parse(signed(source.phase)),source.paths.map(([n,h,v])=>[n,h,signed(v)]))
const output=file("results/six_free_amplitude_sweeps_measured_extrema_and_subgrids_4f20805d.csv")
if(process.argv.includes('--check')){
 if(readFileSync(output,'utf8')!==table(rows))throw Error('Changed table')
}else writeFileSync(output,table(rows))
