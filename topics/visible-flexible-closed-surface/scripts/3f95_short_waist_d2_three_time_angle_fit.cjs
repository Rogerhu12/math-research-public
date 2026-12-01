'use strict';
const fs=require('node:fs'),crypto=require('node:crypto'),path=require('node:path');
const J=require('./3f95_short_waist_d2_temporal_outer_angle.cjs');
const T=require('./3f95_short_waist_d2_independent_phase_positions.cjs');
const P=require('./3f95_short_waist_d2_marked_meridian_physical_step.cjs');
const A=require('./3f95_short_waist_d2_physical_phase_marks.cjs');
const F=require('./3f95_short_waist_d2_ninth_closed_positions.cjs');
const three='9b4b9f4598111ea926595237eb8dfba1568c75bc85faee5353de68fb8aba2a08';
const material='235212138d4118d52ebd5a16e8451cad025401c1a4245dfc244e37627de2805e';
const digest=s=>crypto.createHash('sha256').update(s).digest('hex');
function layout(d,groups,h,n,nx,off,midpoints) {
  const rows=[],angles=T.allAngles(n,off,h,true),radial=T.allKnots(d.field,d.rad,true,midpoints);
  const ps=[...d.parents,...groups.map(g=>({radial_spans:g.R,angular_order:g.M,
    coefficients:A.blend(g.controls,h),complete_meridian:true,inner_equator_free:true}))];
  let exterior=0,Q=null;
  for(let l=0;l<angles.length;l+=8) {
    const extract=o=>{
      if(Q!==null&&Q!==o.Q)throw Error('angular block changed the common meridian');Q=o.Q;
      for(let i=0;i<o.sites.length;i++){
        const site=o.sites[i],[x,y,z,w]=site.iv,p=o.X[i];
        const v=[0,1,2].map(k=>x*p[k+3]+z*p[k+6]),u=[0,1,2].map(k=>y*p[k+3]+w*p[k+6]);
        const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
        const m=[dot(v,v),dot(v,u),dot(u,u)];
        if(site.q<=.75*Q||site.q>=Q)exterior=Math.max(exterior,J.peak(m));
        else {
          // This physical part lies past the earlier clamped material chart and all four marks.
          if(site.j!==5 || site.side || x!==1 || y!==0 || z!==0 || !(w>0))
            throw Error('outer correction overlaps an earlier chart or a marked point');
          rows.push([site.q,site.u,1/w,...m]);
        }
      }
      return null;
    };
    P.run(d.field,d.cfg,nx,angles.length,0,4,1,0,null,true,true,ps,.075,[l,Math.min(l+8,angles.length)],
      0,0,true,true,{openBand:true,nativeKnots:true,radial,angles,phase:h,fullMetric:extract});
  }
  return {rows,exterior,Q};
}
function input(dir,files) {
  const groups=files.map(f=>JSON.parse(fs.readFileSync(f))),d=T.inputs(dir);
  const final=T.chain(d,groups);
  if(groups[0].sha!==three||F.id(d.cfg.c)!==material)throw Error('different physical/material family');
  return {d,groups,final};
}
function produce(dir,files,out,R=12,M=8) {
  const {d,groups,final}=input(dir,files);
  const config={origin:final,ancestry:groups.map(g=>g.sha),fields:d.tags,material,R,M,
    chart:'outer-three-quarters',phases:groups.at(-1).phases,
    sources:Object.fromEntries(Object.keys(require.cache).filter(f=>path.basename(f).startsWith('3f95_')).sort()
      .map(f=>[path.basename(f),digest(fs.readFileSync(f))]))};
  const key=digest(JSON.stringify(config));let record={key,config,controls:[],ids:[],history:[],sha:null};
  if(fs.existsSync(out)) {
    record=JSON.parse(fs.readFileSync(out));
    if(record.key!==key||digest(JSON.stringify(record.config))!==key||record.controls.length>config.phases.length||
       record.ids.length!==record.controls.length||record.controls.some((c,j)=>c.length!==(R-3)*M||F.id(c)!==record.ids[j])||
       F.id(record.controls.flat())!==record.sha)throw Error('different nodal angle checkpoint');
  }
  for(let j=record.controls.length;j<config.phases.length;j++) {
    const h=config.phases[j],train=layout(d,groups,h,73,39,.311,false);
    const c=Array((R-3)*M).fill(0),fit=J.fit(train.rows,R,M,train.Q,c,train.exterior);
    const result=J.evaluate(train.rows,R,M,train.Q,fit.controls,train.exterior);
    record.controls.push(fit.controls);record.ids.push(F.id(fit.controls));
    record.sha=F.id(record.controls.flat());record.history.push({j,h,exterior:train.exterior,sites:train.rows.length,
      fullGrid:result,passes:fit.history,du:J.monotonicity(R,M,fit.controls)});
    fs.writeFileSync(out+'.tmp',JSON.stringify(record)+'\n');fs.renameSync(out+'.tmp',out);
    console.log(JSON.stringify({j,id:record.ids[j],exterior:train.exterior,trial:result,du:record.history.at(-1).du}));
  }
  return record;
}
function observe(dir,files,pfile,out) {
  const {d,groups,final}=input(dir,files),p=JSON.parse(fs.readFileSync(pfile)),{R,M}=p.config;
  if(p.config.origin!==final||p.config.material!==material||p.config.ancestry.join()!==groups.map(g=>g.sha).join()||
     p.config.phases.join()!==groups.at(-1).phases.join()||p.controls.length!==p.config.phases.length||
     p.controls.some((c,j)=>c.length!==(R-3)*M||F.id(c)!==p.ids[j])||p.sha!==F.id(p.controls.flat()))
    throw Error('different closed reparameterization');
  const rows=[];
  for(const t of [0,.161,.309,.5,.691,.839,1]) {
    const h=t*Math.PI/2,s=layout(d,groups,h,107,52,.461,true),c=A.blend(p.controls,h);
    rows.push({t,phase:h,old:J.evaluate(s.rows,R,M,s.Q,c.map(()=>0),s.exterior),
      current:J.evaluate(s.rows,R,M,s.Q,c,s.exterior),corner:J.monotonicity(R,M,c),exterior:s.exterior});
    fs.writeFileSync(out+'.tmp',JSON.stringify({origin:final,angle:p.sha,rows})+'\n');fs.renameSync(out+'.tmp',out);
  }
}
module.exports={layout,input,produce,observe};
if(require.main===module){
  const [cmd,dir,outfile,...args]=process.argv.slice(2);
  if(cmd==='fit')produce(dir,args,outfile);
  else if(cmd==='observe'){const [chart,...fields]=args;observe(dir,fields,chart,outfile);}
  else throw Error('fit DIR OUTFILE PHYSICAL-GROUPS... or observe DIR OUTFILE ANGLE-FILE PHYSICAL-GROUPS...');
}
