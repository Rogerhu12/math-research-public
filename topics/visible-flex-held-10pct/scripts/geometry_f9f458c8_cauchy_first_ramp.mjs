function curvatureCauchyProbe(a,N,delta=.06810713680087467,end=.02,speedScale=1) {
  const L=Math.PI/3,period=2*L,du=period/N,eta=.05,span=(10/57)*delta/.06/speedScale;
  const peak=.45*speedScale;
  function metric(s) {
    const t=s/span;
    if(t>1+1e-12)throw Error("First-ramp diagnostic range exceeded");
    let F,dF,P;
    if(t<=eta||t>=1-eta){
      const reverse=t>.5,x=reverse?Math.max(0,1-t):t;
      F=(x**3/eta**2-x**4/(2*eta**3))/(1-eta);
      dF=(3*x**2/eta**2-2*x**3/eta**3)/(1-eta);
      P=(x**4/(4*eta**2)-x**5/(10*eta**3))/(1-eta);
      if(reverse){F=1-F;P=t-.5+P;}
    } else {F=(t-eta/2)/(1-eta);dF=1/(1-eta);P=(3*eta**2/20-eta*t/2+t**2/2)/(1-eta);}
    return [1+peak*span*P,peak*F,peak*dF/span];
  }
  const d=a.map((v,i)=>(1-9*(i+1)**2)*v);
  let C=new Float64Array(N),U=new Float64Array(N); // C=II_uu/a, U=a II_su
  function density(phi) {
    let u=phi,r=1;
    for(let j=1;j<=d.length;j++){const m=3*j;u+=d[j-1]*Math.sin(m*phi)/m;r+=d[j-1]*Math.cos(m*phi);}
    return [u,r];
  }
  let invErr=0;
  for(let i=0;i<N;i++){
    const u=i*du;let phi=u,lo=0,hi=period;
    for(let j=0;j<75;j++){
      const [v,r]=density(phi);const e=v-u;
      if(Math.abs(e)<2e-15)break;
      if(e>0)hi=phi;else lo=phi;
      const candidate=phi-e/r;phi=candidate>lo&&candidate<hi?candidate:(lo+hi)/2;
    }
    const [v,r]=density(phi);if(!(r>0))throw Error("Nonpositive initial curvature radius");
    C[i]=1/r;invErr=Math.max(invErr,Math.abs(v-u));
  }
  const coef=1/(12*du), Lss=new Float64Array(N);
  function rhs(s,C,U,dC,dU) {
    const [rad,v,acc]=metric(s),ia2=1/(rad*rad);
    for(let j=0;j<N;j++)Lss[j]=(U[j]*U[j]*ia2-rad*acc)/(rad*C[j]);
    for(let i=0;i<N;i++){
      const m=(i+N-1)%N,mm=(i+N-2)%N,p=(i+1)%N,pp=(i+2)%N;
      dC[i]=ia2*coef*(U[mm]-8*U[m]+8*U[p]-U[pp])+v*Lss[i];
      dU[i]=rad*coef*(Lss[mm]-8*Lss[m]+8*Lss[p]-Lss[pp]);
    }
  }
  function row(s) {
    const [rad,v,acc]=metric(s);let K=0,hit=-1,low=Infinity,margin=1;
    for(let j=0;j<N;j++) {
      const ls=(U[j]**2/(rad*rad)-rad*acc)/(rad*C[j]),k=C[j]/rad,uv=U[j]/(rad*rad);
      const curv=(Math.abs(ls+k)+Math.hypot(ls-k,2*uv))/2;
      if(curv>K){K=curv;hit=j;}low=Math.min(low,C[j]);margin=Math.min(margin,C[j]**2/(C[j]**2+v**2));
    }
    const a=N/2,ax=(U[a]**2/(rad*rad)-rad*acc)/(rad*C[a]);
    return {s,min_C:low,axis_circumferential:C[a]/rad,axis_meridional:ax,
       axis_mixed:U[a]/(rad*rad),max_abs_principal:K,where_u:hit*du,min_frenet_margin:margin};
  }
  const cs=new Float64Array(N),us=new Float64Array(N);
  const ks=Array.from({length:8},()=>new Float64Array(N));const rows=[row(0)];
  const stop=[.004,.007,.009,span*eta,.012,.015,...[.1,.15,.2,.25,.30,.35,.4,.45,.5,.55,.60,.65,.7,.75,.8,.85,.9,.94].map(t=>t*span),end].filter((v,i,b)=>v>0&&v<=end&&b.indexOf(v)===i).sort((a,b)=>a-b);
  let s=0,steps=0;
  let microPeak=rows[0],firstLost=null;
  outer:
  for(const next of stop){
    const total=Math.ceil((next-s)/(du*.02)),dt=(next-s)/total,base=s;
    for(let k=0;k<total;k++){
      s=base+k*dt;rhs(s,C,U,ks[0],ks[1]);
      for(let i=0;i<N;i++){cs[i]=C[i]+.5*dt*ks[0][i];us[i]=U[i]+.5*dt*ks[1][i];}
      rhs(s+.5*dt,cs,us,ks[2],ks[3]);
      for(let i=0;i<N;i++){cs[i]=C[i]+.5*dt*ks[2][i];us[i]=U[i]+.5*dt*ks[3][i];}
      rhs(s+.5*dt,cs,us,ks[4],ks[5]);
      for(let i=0;i<N;i++){cs[i]=C[i]+dt*ks[4][i];us[i]=U[i]+dt*ks[5][i];}
      rhs(s+dt,cs,us,ks[6],ks[7]);
      for(let i=0;i<N;i++){C[i]+=dt*(ks[0][i]+2*ks[2][i]+2*ks[4][i]+ks[6][i])/6;
                            U[i]+=dt*(ks[1][i]+2*ks[3][i]+2*ks[5][i]+ks[7][i])/6;}
      steps++;
      const checked=row(s+dt);
      if(!(checked.min_C>.02) || !Number.isFinite(checked.max_abs_principal)) {firstLost=checked;break outer;}
      if(checked.max_abs_principal>microPeak.max_abs_principal)microPeak=checked;
    }
    s=next;rows.push(row(s));
    if(!(rows[rows.length-1].min_C>.02 && rows[rows.length-1].max_abs_principal<200))break;
  }
  return {N,steps,delta,speed_scale:speedScale,micro_peak:microPeak,first_unresolved:firstLost,first_ramp_length:span,max_inverse_residual:invErr,rows};
}
function compactRun(name,run) {
  const first=run.rows.find(r=>Math.abs(r.s-run.first_ramp_length*.05)<1e-12);
  const end=run.rows.at(-1),peak=run.micro_peak;
  return {core:name,angular_nodes:run.N,delta:run.delta,up_velocity_scale:run.speed_scale,
    radial_steps:run.steps,first_ramp_length:run.first_ramp_length,
    attained_last_output_s:end.s,native_BVP:false,
    first_plateau_s:first.s,first_plateau_meridian_at_reflection:first.axis_meridional,
    first_plateau_max_two_principal_curvatures:first.max_abs_principal,
    final_max_two_principal_curvatures:end.max_abs_principal,
    final_min_frenet_margin:end.min_frenet_margin,
    over_all_computed_steps_max_two_principal_curvatures:peak.max_abs_principal,
    s_of_maximum:peak.s,u_of_maximum:peak.where_u,
    first_small_C_or_nonfinite:run.first_unresolved,
    initial_arclength_inverse_residual:run.max_inverse_residual};
}

import fs from 'node:fs';
const json=name=>JSON.parse(fs.readFileSync(new URL("../notes/"+name,import.meta.url)));
const old=json("2026-11-29-f9f458c8-math-cap-held-q1235.json");
const news=json("2026-11-29-f9f458c8-math-compact-gap-cores.json").exact_inputs;
const get=c=>c.integer_normal_support_numerators.map(s=>Number(s)/Number(c.common_denominator));
const all=[{name:"R116",a:get(old)},...news.map(c=>({name:c.name,a:get(c)}))],delta=.06810713680087467;
const take=process.argv[2]||"original";
let rows=[];
if(take==="original"){
 for(const c of all)for(const N of [512,1024,2048])
  rows.push(compactRun(c.name,curvatureCauchyProbe(c.a,N,delta,.02,1)));
}else if(take==="slower"){
 for(const N of [1024,2048,4096])for(const c of all.slice(2))
  rows.push(compactRun(c.name,curvatureCauchyProbe(c.a,N,delta,10/57*delta/.06/.8,.8)));
}else throw Error("Choose original or slower");
console.log(JSON.stringify({scope:"Finite Cauchy diagnostics; independent of original radial BVP and full surface",rows},null,2));
