// From the engineering directory: node scripts/H150_yaw_only_two_tangencies_4f20805d.mjs --check
// R=10 mm spherical fingertips; the two centers fixed in the equatorial plane.
// C denotes half the center spacing here (not the harmonic of the shell).
import {readFileSync,writeFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
const file=s=>new URL('../'+s,import.meta.url)
function signed([path,n,h]){
 const v=readFileSync(file(path))
 if(v.length!==n||createHash('sha256').update(v).digest('hex')!==h)throw Error('Different input: '+path)
 return v.toString('utf8')
}

function waist(doc,thickness){
 const scale=150/doc.height, offset=10+thickness/2, c=doc.c, pi=Math.PI
 const check=(q,msg)=>{if(!q)throw Error(msg)}
 check(doc.ready&&c.length===20&&doc.n.every((v,i)=>v===2*(i+1)), 'Different natural waist')
 const p=scale*(1+c.reduce((z,v,i)=>z+(i%2===0?-v:v),0)), C=p+offset
 const delta=scale*c.reduce((z,v,i)=>z+(i%2===0?1:-1)*v*4*(i+1)**2,0), D=C+delta
 const minTest=c[0]-c.slice(1).reduce((z,v,i)=>z+(i+2)**2*Math.abs(v),0)
 const radiusTest=1-c.reduce((z,v,i)=>z+Math.abs((1-4*(i+1)**2)*v),0)
 const radial=L=>Math.sqrt(Math.max(0,L))
 const slope=radial(C*delta)
 const tangent=delta+radial(delta*D)
 function position(t,theta){
    const beta=2*(t-theta),cs=Math.cos(beta),sn=Math.sin(beta)
    let v=0,u=1,h=1,d=0
    for(let j=0;j<c.length;j++){
       const co=cs*u-sn*v
       v=sn*u+cs*v;u=co
       h+=c[j]*co
       d-=2*(j+1)*c[j]*v
    }
    const n=scale*h+offset, s=scale*d
    return [Math.cos(t)*n-Math.sin(t)*s,Math.sin(t)*n+Math.cos(t)*s]
 }
 function section(deg,bits) {
   const theta=deg*pi/180
   const endpoint=(x,sgn)=>{
     let lo=0,hi=pi
     for(let k=0;k<bits+4;k++) {
       const ang=(lo+hi)/2
       if(position(sgn*ang,theta)[0]>x)lo=ang
       else hi=ang
     }
     const t=sgn*(lo+hi)/2
     return [...position(t,theta),t]
   }
   const ends=x=>[endpoint(x,1),endpoint(x,-1)]
   let l=0,r=position(0,theta)[0]
   if(deg===0){r=0}
   else {
     const [u0,b0]=ends(0)
     check(u0[1]-b0[1]>2*C,'Short central chord')
     for(let i=0;i<bits;i++){
       const mid=(l+r)/2,[u,b]=ends(mid)
       if((u[1]-b[1])>2*C)l=mid
       else r=mid
     }
   }
   const x=(l+r)/2,[u,b]=ends(x),tx=-x,ty=-.5*(u[1]+b[1])
   const mismatch=Math.max(Math.hypot(u[0]+tx,u[1]+ty-C),Math.hypot(b[0]+tx,b[1]+ty+C))
   return {deg,tx,ty,drift:Math.hypot(tx,ty),upper:u[2]*180/pi,lower:b[2]*180/pi,mismatch}
 }
 return {p,C,delta,D,slope,tangent,minTest,radiusTest,section}
}
function checkShape(doc){
 // x=cos(2*phi), support=1+sum c_j T_j(x).
 // Derivative T'_j=j U_(j-1); |U_(j-1)| <= j. Markov gives j^2 (j-1)^2 for the next derivative.
 const c=doc.c,N=16384
 const L=c.reduce((s,v,i)=>s+(i+1)**2*i*i*Math.abs(v),0)
 let min=Infinity
 for(let k=0;k<=N;k++){
  const x=2*k/N-1
  let u=1,last=0,value=0
  for(let j=0;j<c.length;j++){
    value+=(j+1)*c[j]*u
    const next=2*x*u-last
    last=u;u=next
  }
  min=Math.min(min,value)
 }
 return {intervals:N,lipschitz:L,grid_minimum:min,corrected_minimum:min-L/N}
}
function series(doc){
 const monotonicity=checkShape(doc)
 if(!(monotonicity.corrected_minimum>0))throw Error('Short-axis support test unresolved')
 const profiles=[]
 for(const h of [.2,.4,.6,.8]){
  const {section,...waistData}=waist(doc,h)
  const fine=Array.from({length:145},(_,i)=>section(i*.625,50))
  const trial=fine.filter((v,i)=>!(i%2)).map(v=>section(v.deg,34))
  const greatest=(list,k)=>list.reduce((x,y)=>Math.abs(y[k])>Math.abs(x[k])?y:x)
  const peaks=[4,2,1].map(m=>{
    const data=fine.filter((v,i)=>i%m===0)
    const p=greatest(data,'ty'),r=greatest(data,'drift')
    return {degrees:.625*m,peak_mm:r.drift,peak_angle:r.deg,max_absolute_y:Math.abs(p.ty),y_angle:p.deg}
  })
  const error=Math.max(...fine.map(v=>v.mismatch))
  const shift=Math.max(...trial.map((w,i)=>Math.hypot(w.tx-fine[2*i].tx,w.ty-fine[2*i].ty)))
  profiles.push({h,...waistData,peaks,max_mismatch_mm:error,common_absolute_change_mm:shift,
    coarse_mismatch_mm:Math.max(...trial.map(v=>v.mismatch)),points:fine.filter((r,i)=>i%8===0||i===1||i===2)})
 }
 return {monotonicity,profiles}
}
function certify(doc){
 // Encode every non-negative finite magnitude as a multiple of 2^-1074.
 function bits(x){
    if(!Number.isFinite(x))throw Error('Nonfinite coefficient')
    const v=new DataView(new ArrayBuffer(8))
    v.setFloat64(0,Math.abs(x))
    let n=v.getBigUint64(0),e=n>>52n
    let m=e===0n?n:((n&((1n<<52n)-1n))+(1n<<52n))<<(e-1n)
    return x<0?-m:m
 }
 const c=doc.c.map(bits),abs=x=>x<0n?-x:x
 let slope=c[0],radius=bits(1),delta=0n
 for(let j=1;j<=c.length;j++){
    const jj=BigInt(j*j)
    if(j>1)slope-=jj*abs(c[j-1])
    radius-=(4n*jj-1n)*abs(c[j-1])
    delta+=(j%2?4n:-4n)*jj*c[j-1]
 }
 const floor=x=>Number((x*1000000000n)>>1074n)/1e9
 return {derivative_lower_bound:floor(slope),radius_lower_bound:floor(radius),
   support_second_lower_bound_at_short_end:floor(delta)}
}
function tables(source){
 const stats=series(source),out=['h_mm,theta_deg,tx_mm,ty_mm,offset_mm,normal_plus_deg,normal_minus_deg']
 stats.exact_bounds=certify(source)
 if(!(stats.exact_bounds.support_second_lower_bound_at_short_end>0))throw Error('Flat short axis')
 const fixed=x=>Math.abs(x)<.5e-6?'0.000000':x.toFixed(6)
 for(const row of stats.profiles){
  for(const {deg,tx,ty,drift,upper,lower} of row.points){
   out.push([row.h,deg,...[tx,ty,drift,upper,lower].map(fixed)].join(','))
  }
  const secants=row.points.filter(z=>z.deg>0&&z.deg<=1.25).map(v=>-v.tx*180/Math.PI/v.deg)
  row.secants_mm_per_rad_at_0625_and_125=secants
  row.secant_errors_pct=secants.map(w=>100*Math.abs(w/row.slope-1))
  if(!(row.common_absolute_change_mm<1e-5&&row.max_mismatch_mm<1e-8&&
       row.secant_errors_pct.every(v=>v<2)))throw Error('Resolution check failed')
  delete row.points
 }
 return [out.join('\n')+'\n',JSON.stringify(stats,null,2)+'\n']
}
const output=tables(JSON.parse(signed(["results/runs/48591541087/extension-1-H150-short-axis-tangency-check-the-natural-support-against-material-jets/output/actual_H150_zero_yaw_waist_support.json",2177,"bf6d2f2ade95ecf196d5b566c667beafaab2e61a1a885d2f34038d32b69273f1"])))
const names=["results/H150_yaw_only_two_tangencies_4f20805d.csv","results/H150_yaw_only_two_tangencies_4f20805d.json"]
if(process.argv.includes('--check')){
 // The last digits of exp/log/trig and the bisection tail can change with the runtime.
 function compare(a,b,tol){
    if(typeof a==='number'&&typeof b==='number'&&Number.isFinite(a+b)&&Math.abs(a-b)<=tol)return
    if(a&&b&&typeof a==='object'&&typeof b==='object'&&Object.keys(a).join()===Object.keys(b).join()){
       for(const k in a)compare(a[k],b[k],tol)
       return
    }
    throw Error('Incompatible data: '+JSON.stringify([a,b]))
 }
 const cells=s=>s.trim().split('\n').slice(1).map(l=>l.split(',').map(Number))
 const old=readFileSync(file(names[0]),'utf8')
 if(old.split('\n')[0]!==output[0].split('\n')[0])throw Error('Different columns')
 compare(cells(old),cells(output[0]),1.1e-6)
 compare(JSON.parse(readFileSync(file(names[1]),'utf8')),JSON.parse(output[1]),1.e-8)
}else names.forEach((v,j)=>writeFileSync(file(v),output[j]))
