// A real rotation about the protected straight section fixes its entire line pointwise.
function priceSectionalRotations(base,circumference,n,times,widths){
  const dot=(u,v)=>u[0]*v[0]+u[1]*v[1]+u[2]*v[2];
  const minus=(x,y)=>x.map((v,i)=>v-y[i]),scale=(x,k)=>x.map(v=>v*k),plus=(x,y)=>x.map((v,i)=>v+y[i]);
  const K=x=>[-x[1],x[0],0];
  const cross=(x,y)=>[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]];
  const reports=widths.map(s=>({s,gram:0,focal:0,minimumJacobian:Infinity}));
  const coefficients=[.284,-.770,.495];
  const origin=circumference(base,n,times,widths,p=>{
    const report=reports[widths.indexOf(p.s)],x=p.s/.4;
    let angle=0,rate=0,accel=0;
    for(const [j,c] of coefficients.entries()){
      const m=5+2*j;
      angle+=p.t*c*x**m;rate+=p.t*c*m*x**(m-1)/.4;accel+=p.t*c*m*(m-1)*x**(m-2)/.16;
    }
    const cs=Math.cos(angle),sn=Math.sin(angle),inverseR=x=>[cs*x[0]+sn*x[1],-sn*x[0]+cs*x[1],x[2]];
    const d=minus(p.p,p.axis),ds=minus(p.hs,p.as),kv=K(d),hu=scale(p.hv,1/p.m);
    const hs=plus(plus(inverseR(p.as),ds),scale(kv,rate));
    const hss=plus(plus(inverseR(p.ass),minus(p.hss,p.ass)),plus(scale(K(ds),2*rate),plus(scale(kv,accel),scale(K(kv),rate*rate))));
    const hsv=plus(p.hsv,scale(K(p.hv),rate)),xs=minus(hs,scale(hu,p.arcS));
    const e=dot(xs,xs)/(p.J*p.J)-1,f=dot(xs,hu)/p.J;
    report.gram=Math.max(report.gram,(Math.abs(e)+Math.hypot(e,2*f))/2);
    const N=cross(hs,p.hv),area=Math.hypot(...N),det=area*area;
    report.minimumJacobian=Math.min(report.minimumJacobian,area/(p.m*p.J));
    if(!(area>0))throw Error("singular rotated surface");
    const normal=scale(N,1/area),L=dot(hss,normal),M=dot(hsv,normal),N2=dot(p.hvv,normal);
    const tr=(L*dot(p.hv,p.hv)+N2*dot(hs,hs)-2*M*dot(hs,p.hv))/det,kg=(L*N2-M*M)/det;
    report.focal=Math.max(report.focal,.270259*(Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-4*kg)))/2);
  });
  return {coefficients,original:origin,rotated:reports};
}
if(typeof module!=="undefined")module.exports=priceSectionalRotations;
if(typeof module!=="undefined"&&require.main===module){
 const base=require('./r940_bend_a_complete_closed_section_of_the_Hu_groove_through_its_true_material_axial_sliding_and_price_every_spatial_jet.js');
 const circumference=require('./r940_normalize_the_real_circumference_of_each_Hu_groove_section_and_pull_back_its_complete_material_metric.js');
 const s=[.001,.004,...Array.from({length:16},(_,i)=>(i+1)*.025)];
 console.log(JSON.stringify(priceSectionalRotations(base,circumference,90,Array.from({length:21},(_,i)=>i/20),s),null,2));
}