'use strict';
const fs=require('node:fs'), crypto=require('node:crypto');
const p=JSON.parse(fs.readFileSync('parameters/H150_soft_rigid_rotation_and_spring_energy_4f20805d.json','utf8'));
const [support,coarse,fine,tail]=p.sources.map(([path,signature])=>{
  const raw=fs.readFileSync(path);
  if(crypto.createHash('sha256').update(raw).digest('hex')!==signature)
    throw new Error('Different reference: '+path);
  return raw.toString('utf8');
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

function compare(g,coarse,fine,spectrum,p) {
  if(!g.ready||g.n.length!==20||g.n.some((n,j)=>n!==2*j+2)||g.height<=0||
      p.radius_mm!==10||p.k_N_per_mm!==1||p.H_mm!==150||10.4>=4*150/g.height/13)
    throw Error('Changed geometry, spring or contact radius');
  const coeff=s=>s.trim().split('\n').slice(1).map(x=>x.split(',').map(Number));
  const tab=[coeff(coarse),coeff(fine)];
  if(tab.some(t=>t.length!==18||t.some(([n,c],i)=>n!==i*2||(n&&!(c<0)))))
    throw Error('Different harmonic reference');
  let lines=[],intersections=[];
  const lam=150/g.height;
  const short=lam*g.c.reduce((v,c,j)=>v+c*(-1)**(j+1),1);
  const delta=lam*g.c.reduce((v,c,j)=>v+c*(-1)**j*g.n[j]**2,0);
  const tail=spectrum.m36_to_256_weighted_penalty_Nm;
  for(const h of p.h_mm) {
    const C=short+10+h/2;
    const D2=C*delta/(2*(C+delta));
    let roots=[],rows=[];
    for(let level=0;level<2;level++) {
      const [step,n]=p.grid[level];
      function sample(a) {
        const shape=trial(g,h,a,n);
        const rad=a*Math.PI/180;
        const ef=tab[level].reduce((r,[m,c])=>r-2000*c*Math.sin(m*rad/2)**2,0)*(h/0.6)**3;
        return {a,...shape,phase_mJ:ef,diff_mJ:shape.spring_mJ-ef};
      }
      const crossings=[];
      let prev=null,last=null,max_gap=0,largest_ratio=0,below=0;
      for(let i=1;i<=Math.round(90/step);i++) {
        const a=i*step;
        const s=sample(a);
        max_gap=Math.max(max_gap,s.gap_x_error_mm);
        largest_ratio=Math.max(largest_ratio,s.spring_mJ/s.phase_mJ);
        if(s.diff_mJ<0)below++;
        if(prev!==null&&(prev.diff_mJ<0)!==(s.diff_mJ<0)){
          let l=prev.a,r=a;
          for(let j=0;j<p.root_iterations[level];j++){
            const m=(l+r)/2;
            if((sample(m).diff_mJ<0)===(prev.diff_mJ<0))l=m;else r=m;
          }
          crossings.push({grid_bracket:[prev.a,a],root_deg:(l+r)/2});
        }
        if(i===1)last=s.d_mm/(a*Math.PI/180)**2;
        prev=s;
      }
      roots.push({step_deg:step,bisections:n,crossings,nonzero_angles:Math.round(90/step),
        lower_on_samples:below,max_x_residual_mm:max_gap,max_ratio:largest_ratio,
        small_angle_coefficient:last,relative_to_local_limit:Math.abs(last/D2-1)});
      rows.push(p.output_angles.map(sample));
    }
    if(roots[0].crossings.length!==roots[1].crossings.length)throw Error('Different crossing counts');
    const relative=(a,b)=>Math.abs(a/b-1);
    const comparison=roots[0].crossings.map((r,i)=>relative(r.root_deg,roots[1].crossings[i].root_deg));
    intersections.push({h,C_mm:C,local_d_mm_per_rad2:D2,roots,relative_roots:comparison,
      relative_spring_max:Math.max(...rows[0].map((x,i)=>relative(x.spring_mJ,rows[1][i].spring_mJ))),
      relative_phase_max:Math.max(...rows[0].map((x,i)=>relative(x.phase_mJ,rows[1][i].phase_mJ))),
      max_projected_energy_tail_mJ:1000*tail*(h/.6)**3});
    lines.push(...rows[1].map(x=>({h,...x})));
  }
  return {type:'admissible competitors only',short,delta,intersections,lines};
}

const report=compare(JSON.parse(support),coarse,fine,JSON.parse(tail),p);
process.stdout.write(JSON.stringify(report,null,2)+'\n');
