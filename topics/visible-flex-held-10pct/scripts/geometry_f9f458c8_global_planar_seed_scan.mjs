#!/usr/bin/env node
import fs from 'node:fs';
undefined
function initializeLiftJets(coef,modes,Ncheck) {
  function azimuth(theta) {
    const per=2*Math.PI/3,base=per*Math.floor(theta/per),tar=theta-base;
    let lo=0,hi=per,phi=tar;
    function evalAt(q){let a=q,r=1,H=1,Hp=0;
      for(let j=0;j<coef.length;j++){const m=3*(j+1),c=Math.cos(m*q),z=Math.sin(m*q),v=coef[j],d=(1-m*m)*v;
        a+=d*z/m;r+=d*c;H+=v*c;Hp-=m*v*z;}return {a,r,H,Hp};}
    for(let l=0;l<72;l++){const p=evalAt(phi),err=p.a-tar;if(Math.abs(err)<3e-15)break;
      if(err>0)hi=phi;else lo=phi;const trial=phi-err/p.r;
      phi=l<12&&lo<trial&&trial<hi?trial:(lo+hi)/2;}
    const row=evalAt(phi);if(Math.abs(row.a-tar)>5e-13)throw Error("Angle inversion residual");return {p:base+phi,...row};
  }
  function base(psi) {
    const u=psi-.096*Math.sin(3*psi)/3,r=1-.096*Math.cos(3*psi),d=.288*Math.sin(3*psi);
    const p=azimuth(u),c=Math.cos(p.p),s=Math.sin(p.p),x=Math.cos(u),y=Math.sin(u);
    return [p.H*c-p.Hp*s-x,p.H*s+p.Hp*c-y,-s*r+y*r,c*r-x*r,
      -c*r*r/p.r-s*d+x*r*r+y*d,-s*r*r/p.r+c*d+y*r*r-x*d];
  }
  const cr=new Float64Array(modes+1),ct=new Float64Array(modes+1),N=3072;
  for(let i=0;i<N;i++){const psi=2*Math.PI*i/N,c=Math.cos(psi),s=Math.sin(psi),z=base(psi);
    const r=z[0]*c+z[1]*s,t=-z[0]*s+z[1]*c;cr[0]+=r/N;
    for(let j=1;j<=modes;j++){cr[j]+=2*r*Math.cos(3*j*psi)/N;ct[j]+=2*t*Math.sin(3*j*psi)/N;}}
  const out=[];
  for(let i=0;i<Ncheck;i++){const psi=2*Math.PI*i/Ncheck,c=Math.cos(psi),s=Math.sin(psi),z=base(psi);
    let r=cr[0],t=0,r1=0,t1=0,r2=0,t2=0;
    for(let j=1;j<=modes;j++){const m=3*j,cj=Math.cos(m*psi),sj=Math.sin(m*psi);
      r+=cr[j]*cj;t+=ct[j]*sj;r1-=m*cr[j]*sj;t1+=m*ct[j]*cj;r2-=m*m*cr[j]*cj;t2-=m*m*ct[j]*sj;}
    const x1=r1-t,y1=t1+r,x2=r2-r-2*t1,y2=t2-t+2*r1;
    const low=[c*x1-s*y1,s*x1+c*y1,c*x2-s*y2,s*x2+c*y2];
    const high=low.map((x,k)=>z[k+2]-x);
    out.push({psi,c3:Math.cos(3*psi),s3:Math.sin(3*psi),low,high});
  }
  return out;
}
function slowSpeed(s,cfg) {
  const q=s/(cfg.delta/.06),eta=.05,parse=x=>{const [a,b=1]=x.split('/').map(Number);return a/b;};
  let st=0;
  for(const row of [...cfg.multistage_flat.up,...cfg.multistage_flat.down]){
    const [u,v,h]=row.map(parse);if(q<=st+h+1e-14){const t=Math.max(0,Math.min(1,(q-st)/h));
      let w;if(t<=eta||t>=1-eta){const z=t>.5?1-t:t;w=(z**3/eta**2-z**4/(2*eta**3))/(1-eta);if(t>.5)w=1-w;}
      else w=(t-eta/2)/(1-eta);return u+(v-u)*w;}st+=h;
  }return 0;
}
function radialLiftMargins(jets,e,v,chi,b) {
  let minK=Infinity,mint=Infinity,minSpeed=Infinity;
  for(const j of jets){const u=j.psi-e*j.s3/3,c=Math.cos(u),s=Math.sin(u),r=1-e*j.c3,dr=3*e*j.s3;
    const cx=-s*r+chi*j.high[0]+b*j.low[0],cy=c*r+chi*j.high[1]+b*j.low[1];
    const dx=-c*r*r-s*dr+chi*j.high[2]+b*j.low[2],dy=-s*r*r+c*dr+chi*j.high[3]+b*j.low[3];
    const speed=Math.hypot(cx,cy),k=(cx*dy-cy*dx)/(speed**3);minK=Math.min(minK,k);mint=Math.min(mint,Math.abs(k));minSpeed=Math.min(minSpeed,speed);
  }return {signed_minimum_unit_curve_curvature:minK,minimum_absolute_unit_curve_curvature:mint,
    minimum_chart_speed_over_a:minSpeed,minimum_frenet_margin:1-(v/mint)**2};
}
function rampWeight(s,start,end){const t=Math.max(0,Math.min(1,(s-start)/(end-start)));return 1-t**3*(10-15*t+6*t*t);}

function verify(chart,config,r116,r119,prefixEnd,flowEnd) {
  const chartValue=clampedOriginalChart(chart,flowEnd);
  const raw=[['B',r119.exact_inputs.find(r=>r.name==='near_G_M24'),.6],['R116',r116,.3]];
  const margins=[];
  for(const [name,input,constant] of raw){
    const coeff=input.integer_normal_support_numerators.map(x=>Number(x)/Number(input.common_denominator));
    for(const [nr,na] of [[193,1536],[385,3072],[769,6144]]){
      const jets=initializeLiftJets(coeff,24,na);
      const stations=new Set(Array.from({length:nr},(_,i)=>prefixEnd*i/(nr-1)));let end=0;
      for(const stage of [...config.multistage_flat.up,...config.multistage_flat.down]){
        const [n,d]=stage[2].split('/').map(Number),span=(n/d)*config.delta/.06;
        for(const f of [0,.05,.95,1])stations.add(end+f*span);end+=span;
      }
      const widths=[.06,.18,.24];
      const data=widths.map(t=>({name,nr,actual_stations:stations.size,na,transition_end:t,c:constant,
        min_margin:Infinity,min_signed_curvature:Infinity,min_speed:Infinity}));
      for(const s of stations){
        const e=chartValue(s)[0],v=slowSpeed(s,config),chi=rampWeight(s,.5*prefixEnd,.9*prefixEnd);
        for(let i=0;i<widths.length;i++){
          const b=chi*(constant+(1-constant)*rampWeight(s,.01,widths[i]));
          const x=radialLiftMargins(jets,e,v,chi,b),row=data[i];
          if(x.minimum_frenet_margin<row.min_margin){
            row.min_margin=x.minimum_frenet_margin;row.worst_s=s;row.worst_speed=v;row.worst_shape=b;
          }
          row.min_signed_curvature=Math.min(row.min_signed_curvature,x.signed_minimum_unit_curve_curvature);
          row.min_speed=Math.min(row.min_speed,x.minimum_chart_speed_over_a);
        }
      }
      margins.push(...data);
    }
  }
  return {scope:'Finite actual-chart section scans over the complete six-stage prefix. The remaining bridge of this seed is the exact round background. No collocation or solved surface asserted.',margins};
}
const [chartPath,configPath,originalPath,compactPath,prefixArg,flowArg]=process.argv.slice(2);
if(!flowArg)throw Error("Usage: node geometry_f9f458c8_global_planar_seed_scan.mjs chart.json slow36.json R116.json R119.json REAL_PREFIX_END REAL_FLOW_END");
const read=x=>JSON.parse(fs.readFileSync(x,'utf-8'));
console.log(JSON.stringify(verify(read(chartPath),read(configPath),read(originalPath),read(compactPath),Number(prefixArg),Number(flowArg)),null,2));
