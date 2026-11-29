#!/usr/bin/env node
import fs from 'node:fs';
import {createHash} from 'node:crypto';
function turn(t,eta=.05){
  const z=Math.min(t,1-t);const p=z<=eta?(z**4/(4*eta**2)-z**5/(10*eta**3))/(1-eta):
      (z*z/2-eta*z/2+.15*eta*eta)/(1-eta);
  const f=z<=eta?(z**3/eta**2-z**4/(2*eta**3))/(1-eta):(z-eta/2)/(1-eta);
  return t<=.5?[f,p]:[1-f,t-.5+p];
}
function meridianStages(cfg,delta) {
  const ratio=s=>{const [n,d=1]=s.split('/').map(Number);return n/d;};
  let stages;if(cfg.ramp_law==='flat'){
    const ep=cfg.ramp,tu=delta/(cfg.vu*(1-ep)),td=delta/(cfg.vd*(1-ep));
    stages=[[0,cfg.vu,ep*tu],[cfg.vu,cfg.vu,(1-2*ep)*tu],[cfg.vu,0,ep*tu],
      [0,-cfg.vd,ep*td],[-cfg.vd,-cfg.vd,(1-2*ep)*td],[-cfg.vd,0,ep*td]];
  }else stages=[...cfg.multistage_flat.up,...cfg.multistage_flat.down].map(z=>[ratio(z[0]),ratio(z[1]),ratio(z[2])*delta/.06]);
  let s=0,a=1;const out=stages.map(([u,v,L])=>{const row={s,a,u,v,L};s+=L;a+=L*(u+v)/2;return row;});
  return {rows:out,end:s,finalRadius:a};
}
function profile(stage,t){const [W,P]=turn(Math.min(1,Math.max(0,t)));return [stage.a+stage.L*(stage.u*t+(stage.v-stage.u)*P),stage.u+(stage.v-stage.u)*W];}
function propagate(curve,end,f0,g0,steps=96,mode=3) {
  let F=f0,G=g0;const m2=mode*mode;
  function rhs(stage,t,f,g){
    const [a,v]=profile(stage,t),b=Math.sqrt(1-v*v),z=stage.L/a;
    return [z*(-(m2-1)*v*f-m2*b*g),z*((m2-1)*v*v*f/b+m2*v*g)];
  }
  for(const stage of curve.rows){
    if(end<=stage.s)break;
    const last=Math.max(0,Math.min(1,(end-stage.s)/stage.L));
    const cuts=Array.from(new Set([0,.05,.95,1].filter(z=>z<last).concat(last))).sort((a,b)=>a-b);
    for(let l=0;l+1<cuts.length;l++){
      const t0=cuts[l],t1=cuts[l+1],n=Math.max(1,Math.ceil(steps*(t1-t0))),h=(t1-t0)/n;
      for(let i=0;i<n;i++){
        const t=t0+i*h,[af,ag]=rhs(stage,t,F,G),[bf,bg]=rhs(stage,t+h/2,F+h*af/2,G+h*ag/2);
        const [cf,cg]=rhs(stage,t+h/2,F+h*bf/2,G+h*bg/2),[df,dg]=rhs(stage,t+h,F+h*cf,G+h*cg);
        F+=h*(af+2*bf+2*cf+df)/6;G+=h*(ag+2*bg+2*cg+dg)/6;
      }
    }
  }
  return [F,G];
}
function assessSlowResonance(chart,slow,steps) {
  const fast=meridianStages(chart.reference_profile,chart.reference_profile.delta),bridgeL=1.5024539658400866-.5717616959064328,L=fast.end+bridgeL;
  const observed=[];for(let j=1;j<65;j++){
    const s=chart.knots[j]*L;if(s>=fast.end)break;
    const q=fast.rows.find(z=>s<=z.s+z.L)||fast.rows.at(-1),[a]=profile(q,(s-q.s)/q.L),x=propagate(fast,s,1,0,steps),y=propagate(fast,s,0,1,steps);
    observed.push({s,a,rhs:a*chart.values[j]-x[0],f_response_g:y[0]});
  }
  const inletG=observed.reduce((z,q)=>z+q.rhs*q.f_response_g,0)/observed.reduce((z,q)=>z+q.f_response_g**2,0);
  const discord=Math.max(...observed.map(q=>Math.abs(q.rhs-q.f_response_g*inletG)/q.a));
  const bridge=propagate(fast,fast.end,1,inletG,steps),norm=Math.hypot(...bridge),ray=bridge.map(x=>x/norm);
  function residual(d){const c=meridianStages(slow,d),p=propagate(c,c.end,1,0,steps);return p[0]*ray[1]-p[1]*ray[0];}
  const sample=[.00201,.015,.025,.035,.045,.055,.0645,.075,.09,.12,.15,.20,.25,.30].map(delta=>[delta,residual(delta)]);
  const roots=[];for(let i=1;i<sample.length;i++){let [lo,fl]=sample[i-1],[hi,fh]=sample[i];if(fl*fh>0)continue;
    for(let j=0;j<50;j++){const m=(lo+hi)/2,f=residual(m);if(f*fl<=0){hi=m;fh=f;}else{lo=m;fl=f;}}
    const delta=(lo+hi)/2,h=1e-5,curve=meridianStages(slow,delta),terminal=propagate(curve,curve.end,1,0,steps);
    roots.push({delta,residual:residual(delta),central_derivative:(residual(delta+h)-residual(delta-h))/(2*h),terminal});
  }
  return {steps,fast_reference_prefix:fast.end,reference_end:L,chart_interior_samples:observed.length,inferred_reference_inlet_height:inletG,
    max_all_interior_chart_error:discord,reference_chart_bridge_entrance_ray:ray,slow_samples:sample,slow_roots_for_reference_chart_direction:roots};
}
function realBridge(cut,profiles=64){
  const w=cut.backgroundSlope,ps=cut.backgroundSecond/(1+w*w)**1.5,pt=Math.atan2(1,w),peak=pt+.2*(Math.PI/2-pt),eps=peak-pt,L1=1.5*peak/4,L3=2*eps/(-ps);
  const N=profiles,x=new Float64Array(N),weights=new Float64Array(N);
  for(let i=0;i<N/2;i++){let z=Math.cos(Math.PI*(i+.75)/(N+.5)),deriv=0;
    for(let k=0;k<10;k++){let p=1,p0=0;for(let n=1;n<=N;n++){const next=((2*n-1)*z*p-(n-1)*p0)/n;p0=p;p=next;}
      deriv=N*(z*p-p0)/(z*z-1);const dz=p/deriv;z-=dz;if(Math.abs(dz)<1e-16)break;}
    x[i]=(1-z)/2;x[N-1-i]=(1+z)/2;weights[i]=weights[N-1-i]=1/((1-z*z)*deriv*deriv);}
  function ang(t,j){return j===0?peak*(3*t*t-2*t**3):peak-eps*t*t;}
  function integral(t,j){let r=0;for(let i=0;i<N;i++)r+=weights[i]*Math.sin(ang(t*x[i],j));return t*r;}
  const d1=L1*integral(1,0),d3=L3*integral(1,2),L2=(1-cut.radius-d1-d3)/Math.sin(peak);
  const A=1-d1-L2*Math.sin(peak),L=L1+L2+L3;
  function at(s){if(s<=L1){const t=Math.max(0,s/L1);return [1-L1*integral(t,0),-Math.sin(ang(t,0))];}
    if(s<=L1+L2)return [1-d1-(s-L1)*Math.sin(peak),-Math.sin(peak)];
    const t=Math.max(0,Math.min(1,(s-L1-L2)/L3));return [A-L3*integral(t,2),-Math.sin(ang(t,2))];}
  return {at,L,L1,L2,L3,peak};
}
function bridgeStableRay(chart,cut,steps){
  const br=realBridge(cut),fast=meridianStages(chart.reference_profile,chart.reference_profile.delta),Lref=fast.end+br.L;
  const [a,v]=br.at(br.L),b=Math.sqrt(1-v*v),f=a*chart.values.at(-1),fp=a*chart.final_derivative/Lref+v*chart.values.at(-1),g=(-a*fp-8*v*f)/(9*b);
  function back(s,F,G){const [a,v]=br.at(s),b=Math.sqrt(1-v*v);return [(-8*v*F-9*b*G)/a,(8*v*v*F/b+9*v*G)/a];}
  let F=f,G=g;
  for(const [s0,s1] of [[br.L,br.L1+br.L2],[br.L1+br.L2,br.L1],[br.L1,0]]){
    const n=Math.max(1,Math.ceil(steps*(s0-s1)/br.L)),h=(s1-s0)/n;
    for(let i=0;i<n;i++){const s=s0+i*h,[a,b]=back(s,F,G),[c,d]=back(s+h/2,F+h*a/2,G+h*b/2),[e,z]=back(s+h/2,F+h*c/2,G+h*d/2),[x,y]=back(s+h,F+h*e,G+h*z);
      F+=h*(a+2*c+2*e+x)/6;G+=h*(b+2*d+2*z+y)/6;}
  }
  const norm=Math.hypot(F,G);return {br,cut_f:f,cut_g:g,inferred_D1:(9-8*f/g/cut.backgroundSlope)/cut.radius,ray:[F/norm,G/norm]};
}
function independentlyRecoverCutRay(chart){
  const cut={radius:.3,backgroundSlope:.08000000000000027,backgroundSecond:-1.866666666666673};
  return [64,128,256,512,1024].map(steps=>{
    const out=bridgeStableRay(chart,cut,steps);
    return {steps,bridge_length:out.br.L,cut_first_mode:[out.cut_f,out.cut_g],inferred_support_mode3_port_slope:out.inferred_D1,entrance_unit_ray:out.ray};
  });
}

function directActualRoot(slow,cut,D,steps){
 const phi=realBridge(cut),c=-cut.backgroundSlope*(cut.radius*D-9)/8,initial=[c,1],F0=initial[0],G0=initial[1];
 const at=(s,f,g)=>{const [a,v]=phi.at(s),b=Math.sqrt(1-v*v);return [(-8*v*f-9*b*g)/a,(8*v*v*f/b+9*v*g)/a];};
 let F=F0,G=G0;
 for(const [s0,s1] of [[phi.L,phi.L1+phi.L2],[phi.L1+phi.L2,phi.L1],[phi.L1,0]]){
   const n=Math.max(1,Math.ceil(steps*(s0-s1)/phi.L)),h=(s1-s0)/n;
   for(let i=0;i<n;i++){const s=s0+i*h,[a,b]=at(s,F,G),[c,d]=at(s+h/2,F+h*a/2,G+h*b/2),[e,z]=at(s+h/2,F+h*c/2,G+h*d/2),[x,y]=at(s+h,F+h*e,G+h*z);
    F+=h*(a+2*c+2*e+x)/6;G+=h*(b+2*d+2*z+y)/6;
   }
 }
 const ray=[F,G],norm=Math.hypot(F,G);ray[0]/=norm;ray[1]/=norm;
 const residual=d=>{const v=meridianStages(slow,d),y=propagate(v,v.end,1,0,steps);return y[0]*ray[1]-y[1]*ray[0];};
 let lo=.074,hi=.076;for(let i=0;i<52;i++){const m=(lo+hi)/2;if(residual(m)>0)lo=m;else hi=m;}
 const root=(lo+hi)/2,h=1e-5;
 return {steps,ray,physical_D3:D,root,previous_seed_delta:.07491260457701587,
   previous_determinant:residual(.07491260457701587),new_determinant:residual(root),slope:(residual(root+h)-residual(root-h))/(2*h)};
}
function runSlowResonance(chart,cfg){
  if(chart.values.length!==65||chart.reference_profile.delta!==.06105743211811398||cfg.delta!==.0645)throw Error('The original reference and slow36 inputs are required');
  return {scope:'Finite m3 transfer on slow36. The reference-chart-inferred D3 and the directly recorded native low-G D3 are distinct. No nonlinear solution asserted.',design_base_delta:cfg.delta,
    normalized_first_mode_inlet:[1,0],reference_chart_terminal_reconstruction:independentlyRecoverCutRay(chart),actual_low_g_port_job:141409831471,actual_low_g_port_sha256:'55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2',actual_low_g_port_D3:21.398688018893054,actual_low_g_roots:[128,256,512,1024].map(n=>directActualRoot(cfg,{radius:.3,backgroundSlope:.08000000000000027,backgroundSecond:-1.866666666666673},21.398688018893054,n)),levels:[32,64,128,256,512].map(n=>assessSlowResonance(chart,cfg,n))};
}
const [chartPath,profilePath]=process.argv.slice(2);if(!profilePath)throw Error('Usage: node geometry_f9f458c8_slow36_linear_resonance.mjs ORIGINAL_CHART_JSON SLOW36_PROFILE_JSON');
const c=fs.readFileSync(chartPath);if(createHash('sha256').update(c).digest('hex')!=='dc85dda524e03896b4afa552bd1f859b73cf96f88033565ff910e227034f2f93')throw Error('Different numerical angle chart');
console.log(JSON.stringify(runSlowResonance(JSON.parse(c),JSON.parse(fs.readFileSync(profilePath))),null,2));
