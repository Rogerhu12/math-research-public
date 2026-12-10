'use strict';
const fs=require('node:fs'), crypto=require('node:crypto');
const p=JSON.parse(fs.readFileSync('parameters/H150_initial_contact_energy_4f20805d.json','utf8'));
const [g,coarse,fine,tip]=p.sources.map(([path,signature])=>{
  const raw=fs.readFileSync(path);
  if(crypto.createHash('sha256').update(raw).digest('hex')!==signature)
    throw new Error('Different reference: '+path);
  return JSON.parse(raw);
});
function trial(g,h,deg,n) {
  const sc=150/g.height, q=10+h/2, a=deg*Math.PI/180;
  function point(t) {
    let s=1, ds=0;
    for (let j=0;j<g.n.length;j++) {
      const k=g.n[j];
      s+=g.c[j]*Math.cos(k*(t-a));
      ds-=g.c[j]*k*Math.sin(k*(t-a));
    }
    const r=q+sc*s, b=sc*ds;
    return [r*Math.cos(t)-b*Math.sin(t),r*Math.sin(t)+b*Math.cos(t)];
  }
  const b=q+sc*g.c.reduce((x,c,j)=>x+(-1)**(j+1)*c,1);
  let l=0,r=Math.PI;
  for (let j=0;j<n;j++){
    const t=(l+r)/2;
    if(point(t)[0]>0)l=t;else r=t;
  }
  const [x,y]=point((l+r)/2);
  const d=Math.max(0,y-b);
  return {d_mm:d,gap_x_error_mm:Math.abs(x),spring_mJ:d*d};
}

if(!g.ready || p.h.length!==tip.intersections.length || p.H!==150 || p.R!==10 ||
   p.E!==1300 || p.nu!==.38 || p.kf!==1) throw Error('Wrong initial state');
const rho=4*p.H/(13*g.height);
const rows=[],summaries=[];
for(const h of p.h) {
  const q=p.R+h/2, K=2*q/(1-q/rho), G=K/(2*rho*rho);
  const D=tip.intersections.find(a=>a.h===h).local_d_mm_per_rad2;
  const gain=Math.PI*K/3;
  const rig6=p.kp*gain*D**3;
  const select=(deg,n,src)=>{
    const d=trial(g,h,deg,n).d_mm;
    const L=Math.sqrt(K*d);
    if(!(q<rho && L<rho && 2*L<2*rho-L**2/rho && d<q))
      throw Error('Outside the projection range');
    const B=z=>p.kp*gain*z*z*z/(1-G*z);
    const Bp=z=>p.kp*gain*z*z*(3-2*G*z)/(1-G*z)**2;
    let lo=0,hi=d;
    for(let i=0;i<n;i++){
      let z=(lo+hi)/2;
      if(Bp(z)<2*p.kf*(d-z))lo=z;else hi=z;
    }
    const z=(lo+hi)/2,w=d-z,soft=B(z)+p.kf*w*w;
    const area=src.area_mm2.q151;
    const rms=Math.sqrt(2*(1+p.nu)*soft/(p.E*h*area));
    return {d, fixed:B(d), open:p.kf*d*d, soft,
      mean_force_limit:Math.sqrt(p.kf*soft),
      rms_membrane_percent:100*rms,rms_either_face_percent:200*rms};
  };
  let maxDiff=0;
  for (const deg of p.deg) {
    const c=select(deg,p.iter[0],coarse), f=select(deg,p.iter[1],fine);
    maxDiff=Math.max(maxDiff,...Object.keys(c).map(k=>Math.abs(c[k]/f[k]-1)));
    rows.push({h,deg,...f});
  }
  const at=deg=>rows.find(s=>s.h===h&&s.deg===deg).fixed/(deg*Math.PI/180)**6;
  summaries.push({h,K,rig6,small_angle_relative:[.5,.25].map(x=>Math.abs(at(x)/rig6-1)),maxDiff});
}
process.stdout.write(JSON.stringify({
  kind:'Continuum upper estimates for the global infimum. No equilibrium forces or peaks.',
  units:{d:'mm',fixed:'mJ',open:'mJ',soft:'mJ',mean_force_limit:'N',K:'mm',rig6:'mJ/rad^6'},
  rho,summaries,rows
},null,2)+'\n');
