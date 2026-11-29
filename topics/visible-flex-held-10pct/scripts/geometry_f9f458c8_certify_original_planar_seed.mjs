#!/usr/bin/env node
// Closed binary64 interval proof for the analytic generator of the original s18 native initial state.
import fs from 'node:fs';
import { createHash } from 'node:crypto';
const PI=3.141592653589793, P2=1.5707963267948966, trigError=2e-12;
const down=x=>x-1.5e-14*Math.max(1,Math.abs(x)),up=x=>x+1.5e-14*Math.max(1,Math.abs(x));
const iv=(lo,hi=lo)=>[down(lo),up(hi)], plus=(a,b)=>[down(a[0]+b[0]),up(a[1]+b[1])],minus=(a,b)=>[down(a[0]-b[1]),up(a[1]-b[0])];
const real=x=>[x,x], times=(a,b)=>{const t=a[0]*b[0],u=a[0]*b[1],v=a[1]*b[0],w=a[1]*b[1];return [down(Math.min(t,u,v,w)),up(Math.max(t,u,v,w))];};
const scale=(a,k)=>k>=0?[down(a[0]*k),up(a[1]*k)]:[down(a[1]*k),up(a[0]*k)];
const square=a=>[down(a[0]<=0&&a[1]>=0?0:Math.min(a[0]*a[0],a[1]*a[1])),up(Math.max(a[0]*a[0],a[1]*a[1]))];
const reciprocal=a=>{if(a[0]<=0)throw Error('Denominator crosses zero');return [down(1/a[1]),up(1/a[0])];};
const haus=a=>Math.max(Math.abs(a[0]),Math.abs(a[1])), neg=a=>[-a[1],-a[0]], mid=a=>(a[0]+a[1])/2;
function sineCosine(x){
  if(!(Math.abs(x)<=512))throw Error('Outside the proved trigonometric reduction range');
  const q=Math.round(x/P2),t=x-q*P2,z=-t*t;
  let si=t,co=1,sv=t,cv=1;
  for(let j=1;j<=8;j++){sv*=z/((2*j)*(2*j+1));cv*=z/((2*j-1)*(2*j));si+=sv;co+=cv;}
  const k=(q%4+4)%4;return k===0?[si,co]:k===1?[co,-si]:k===2?[-si,-co]:[-co,si];
}
function sc(a){
  const m=mid(a),w=up(Math.max(m-a[0],a[1]-m)+trigError),p=sineCosine(m);
  return p.map(v=>[Math.max(-1,down(v-w)),Math.min(1,up(v+w))]);
}
const widen=(x,d)=>[down(x-d),up(x+d)];
function rotate(c,s,x,y){return [minus(times(c,x),times(s,y)),plus(times(s,x),times(c,y))];}
function smooth(q) {
  if(q<=0)return real(1);if(q>=1)return real(0);
  const t=iv(q),z=plus(real(10),times(t,plus(real(-15),scale(t,6))));
  return minus(real(1),times(times(square(t),t),z));
}
function fall(S,lo,hi){const t=times(minus(S,lo),reciprocal(minus(hi,lo)));return [smooth(t[1])[0],smooth(t[0])[1]];}
function chartProvider(chart,end) {
  const n=chart.values.length,h=1/64,ys=chart.values;
  if(n!==65||chart.knots.some((x,i)=>x!==i/64))throw Error("A uniform 65-node original chart is required");
  const lhs=new Float64Array(n).fill(4),rhs=new Float64Array(n);lhs[0]=lhs[n-1]=2;
  const exact=[];
  for(let i=0;i<n;i++){
    const r=i===0?scale(minus(real(ys[1]),real(ys[0])),6/h**2):
      i===n-1?scale(minus(real(chart.final_derivative/h),scale(minus(real(ys[i]),real(ys[i-1])),1/h**2)),6):
      scale(plus(minus(real(ys[i-1]),real(2*ys[i])),real(ys[i+1])),6/h**2);
    exact.push(r);rhs[i]=mid(r);
  }
  for(let i=1;i<n;i++){const w=1/lhs[i-1];lhs[i]-=w;rhs[i]-=w*rhs[i-1];}
  rhs[n-1]/=lhs[n-1];for(let i=n-2;i>=0;i--)rhs[i]=(rhs[i]-rhs[i+1])/lhs[i];
  let error=0;
  for(let i=0;i<n;i++){const endRow=i===0||i===n-1;
    let v=real((endRow?2:4)*rhs[i]);if(i>0)v=plus(v,real(rhs[i-1]));if(i<n-1)v=plus(v,real(rhs[i+1]));
    error=Math.max(error,up(haus(minus(exact[i],v))/(endRow?1:2)));
  }
  function evalSpline(S){
    const xx=scale(times(S,reciprocal(iv(end))),64);
    let lo=Infinity,hi=-Infinity;
    for(let j=Math.max(0,Math.floor(xx[0]));j<=Math.min(63,Math.floor(xx[1]));j++){
      const z=[Math.max(0,down(xx[0]-j)),Math.min(1,up(xx[1]-j))],w=minus(real(1),z);
      const c1=times(w,minus(square(w),real(1))),c2=times(z,minus(square(z),real(1)));
      const correction=scale(plus(times(c1,widen(rhs[j],error)),times(c2,widen(rhs[j+1],error))),h*h/6);
      const value=plus(plus(real(ys[j]),times(z,minus(real(ys[j+1]),real(ys[j])))),correction);
      lo=Math.min(lo,value[0]);hi=Math.max(hi,value[1]);
    }return plus(times(iv(.096),[lo,hi]),[-1e-10,1e-10]);
  }
  return {evalSpline,error};
}
function angularProvider(coeff,cr,ct,mode,Rmin,radialError=2e-8){
  const coef=coeff.map(z=>widen(z,5e-15)),d=coef.map((z,j)=>scale(z,1-9*(j+1)**2));
  const maxDD=up(d.reduce((s,z,j)=>up(s+up(haus(z)*(3*(j+1))**2)),0));
  const rad=p=>{let y=1;for(let j=0;j<d.length;j++)y+=(1-9*(j+1)**2)*coeff[j]*Math.cos(3*(j+1)*p);return y;};
  const material=p=>{let y=p;for(let j=0;j<d.length;j++)y+=(1-9*(j+1)**2)*coeff[j]*Math.sin(3*(j+1)*p)/(3*(j+1));return y;};
  const phiCache=new Map();
  function inversePhi(psi){
    const key=psi.toPrecision(17);if(phiCache.has(key))return phiCache.get(key);
    const u=psi-.096*Math.sin(3*psi)/3;let phi=u,lo=-.01,hi=PI/3+.01;
    for(let i=0;i<70;i++){const err=material(phi)-u;if(Math.abs(err)<2e-15)break;
      if(err>0)hi=phi;else lo=phi;const z=phi-err/rad(phi);phi=i<10&&z>lo&&z<hi?z:(lo+hi)/2;}
    const S=iv(psi),uTrue=minus(S,scale(times(iv(.096),sc(scale(S,3))[0]),1/3));
    let arc=iv(phi);for(let j=0;j<d.length;j++){const m=3*(j+1);arc=plus(arc,scale(times(d[j],sc(scale(iv(phi),m))[0]),1/m));}
    const err=up(haus(minus(arc,uTrue))/Rmin),box=widen(phi,err);phiCache.set(key,box);return box;
  }
  function slice(left,right) {
    const P=[down(left),up(right)],F=[inversePhi(P[0])[0],inversePhi(P[1])[1]],fm=mid(F),fw=up(Math.max(fm-F[0],F[1]-fm));
    let radius=real(1),dr=real(0);for(let j=0;j<d.length;j++){const m=3*(j+1),[s,c]=sc(scale(iv(fm),m));
      radius=plus(radius,times(d[j],c));dr=minus(dr,scale(times(d[j],s),m));}
    const rv=up(haus(dr)*fw+maxDD*fw**2/2+1e-12);
    const R=[Math.max(Rmin,down(radius[0]-rv)),up(radius[1]+rv)],phase=minus(F,P);
    const [ns,nc]=sc(phase),[z,c]=sc(scale(P,3)),r=minus(real(1),times(iv(.096),c)),rp=scale(times(iv(.096),z),3);
    const g1=rotate(nc,ns,real(0),r),g2=rotate(nc,ns,neg(times(square(r),reciprocal(R))),rp);
    let rr=widen(cr[0],radialError),tt=real(0),drp=real(0),dt=real(0),ddr=real(0),ddt=real(0);
    for(let j=1;j<=mode;j++){const m=3*j,[sn,co]=sc(scale(P,m)),x=widen(cr[j],radialError),y=widen(ct[j],radialError);
      const a=times(x,co),b=times(y,sn);rr=plus(rr,a);tt=plus(tt,b);
      drp=minus(drp,scale(times(x,sn),m));dt=plus(dt,scale(times(y,co),m));ddr=minus(ddr,scale(a,m*m));ddt=minus(ddt,scale(b,m*m));}
    const p1=[minus(drp,tt),plus(dt,rr)],p2=[minus(minus(ddr,rr),scale(dt,2)),plus(minus(ddt,tt),scale(drp,2))];
    const origin=circle(z,c,iv(.096));
    return {z,c,one:g1.map((x,j)=>plus(minus(x,origin[0][j]),[-2e-8,2e-8])),two:g2.map((x,j)=>plus(minus(x,origin[1][j]),[-2e-8,2e-8])),p1,p2};
  }
  function circle(z,c,e){
    const [ns,nc]=sc(scale(times(e,z),-1/3)),r=minus(real(1),times(e,c)),rp=scale(times(e,z),3);
    return [rotate(nc,ns,real(0),r),rotate(nc,ns,neg(square(r)),rp)];
  }
  return {slice,circle};
}
function provePlanarDomain(chart,coeff,cr,ct,config) {
  if(config.multistage_flat.eta!=='1/20'||config.delta!==.0645)throw Error('Only the actual slow36 seed is certified');
  const prefix=.5717616959064328,end=1.5024539658400866,c=.6,modes=24,wanted=.25;
  const ar=angularProvider(coeff,cr,ct,modes,.1046),chartFn=chartProvider(chart,end);
  const ra=new Map(),an=new Map();
  function ratio(x){const [n,d=1]=x.split('/').map(Number);return times(real(n),reciprocal(real(d)));}
  let accum=real(0);
  const stages=[...config.multistage_flat.up,...config.multistage_flat.down].map(x=>{
    const lo=accum,len=times(ratio(x[2]),times(iv(.0645),reciprocal(ratio('3/50'))));
    accum=plus(accum,len);return {lo,hi:accum,len,u:ratio(x[0]),v:ratio(x[1])};
  });
  function ramp(t){
    if(t<=0)return real(0);if(t>=1)return real(1);
    const z=t>.5?1-t:t;
    let x;
    if(z<=.05){const w=iv(z),b=square(w),p=times(times(w,b),minus(real(1),scale(w,10)));x=scale(p,400/.95);}
    else x=scale(minus(iv(z),iv(.025)),1/.95);
    return t>.5?minus(real(1),x):x;
  }
  function radial(i,level) {
    const key=level+','+i;if(ra.has(key))return ra.get(key);
    const f=2**level,S=[down(prefix*i/f),up(prefix*(i+1)/f)],E=chartFn.evalSpline(S);
    const p=iv(prefix),chi=fall(S,scale(p,.5),scale(p,.9)),W=fall(S,iv(.01),iv(.18));
    const diff=plus(scale(times(chi,minus(real(1),W)),c-1),[-1e-10,1e-10]);
    let vel=0;
    for(const row of stages){
      if(S[1]<row.lo[0]||S[0]>row.hi[1])continue;
      const U=times(minus(S,row.lo),reciprocal(row.len));
      const w=[ramp(U[0])[0],ramp(U[1])[1]], sp=plus(row.u,times(minus(row.v,row.u),w));vel=Math.max(vel,haus(sp));
    }
    const out={E,chi:plus(chi,[-1e-10,1e-10]),diff:diff,vel:up(vel+1e-10)};ra.set(key,out);return out;
  }
  function angle(i,level){
    const key=level+','+i;if(an.has(key))return an.get(key);
    const f=2**level,out=ar.slice(down(PI*i/(3*f))-2e-15,up(PI*(i+1)/(3*f))+2e-15);an.set(key,out);return out;
  }
  function enclosed(i,sl,j,al){
    const {E,chi,diff,vel}=radial(i,sl),a=angle(j,al),cc=ar.circle(a.z,a.c,E);
    const d=cc[0].map((z,k)=>plus(plus(z,times(chi,a.one[k])),times(diff,a.p1[k])));
    const dd=cc[1].map((z,k)=>plus(plus(z,times(chi,a.two[k])),times(diff,a.p2[k])));
    const det=minus(times(d[0],dd[1]),times(d[1],dd[0]))[0];
    if(!(det>1e-6))return -Infinity;
    const s2=plus(square(d[0]),square(d[1]));
    const ratio=times(times(square(real(vel)),times(square(s2),s2)),reciprocal(square(real(det))));
    return down(1-ratio[1]);
  }
  const count={leaves:0,splits:0,max_angle_level:0,max_radial_level:0,minimum_margin:1,unresolved:[]};
  function visit(i,sl,j,al){
    const m=enclosed(i,sl,j,al);if(m>wanted){
      count.leaves++;count.minimum_margin=Math.min(m,count.minimum_margin);
      count.max_angle_level=Math.max(al,count.max_angle_level);count.max_radial_level=Math.max(sl,count.max_radial_level);return;
    }
    if(al>=16&&sl>=12){count.unresolved.push([i,sl,j,al,Number.isFinite(m)?m:null]);if(count.unresolved.length>10)throw Error("Unresolved source boxes: "+JSON.stringify(count.unresolved));return;}
    count.splits++;if((8*(PI/3)*2**(-al) >prefix*2**(-sl)&&al<16)||sl>=12){
      visit(i,sl,2*j,al+1);visit(i,sl,2*j+1,al+1);
    }else{visit(2*i,sl+1,j,al);visit(2*i+1,sl+1,j,al);}
  }
  for(let i=0;i<32;i++)for(let j=0;j<256;j++)visit(i,5,j,8);
  return {curve:'R119 B',target:wanted,projection_radius:2e-8,core_coefficient_radius:5e-15,
    radial_profile_end:prefix,flow_end:end,spline_second_derivative_residual_bound:chartFn.error,
    angular_intervals_cached:an.size,radial_intervals_cached:ra.size,...count};
}
function runProof(chart,cores,cfg,receipt) {
  const inp=cores.exact_inputs.find(r=>r.name==='near_G_M24');
  if(!inp||inp.exact_odd_sum_numerator!=='142200000000'||inp.common_denominator!=='1000000000000')throw Error('R119 B input is required');
  if(receipt.job!==141402470040||receipt.selected_initial_field!=='original-middle60_s18')throw Error('Different native initialization');
  const row=receipt.results.find(r=>r.label===receipt.selected_initial_field);
  if(row.raw_sha256!=='e62cf967d85d70106995ce3f20604ab1b380d4f3277ae0bf4ecba8c88eda981c')throw Error('Different selected raw');
  const p=receipt.physical_inlet_modes;
  if(p.length!==73||!p.every(Number.isFinite)||p.slice(49).some(x=>x!==0))throw Error('Wrong original projected basis');
  if(JSON.stringify(cfg.multistage_flat.up)!==JSON.stringify([['0','9/25','25/114'],['9/25','9/25','1/684'],['9/25','0','1/9']])||
     JSON.stringify(cfg.multistage_flat.down)!==JSON.stringify([['0','-1/2','2/25'],['-1/2','-1/2','1/25'],['-1/2','0','2/25']]))throw Error('The six physical stages changed');
  const coeff=inp.integer_normal_support_numerators.map(x=>Number(x)/Number(inp.common_denominator));
  const robustBox=provePlanarDomain(chart,coeff,p.slice(0,25),[0,...p.slice(25,49)],cfg);
  if(robustBox.unresolved.length)throw Error("Unresolved interval leaf");
  return {scope:"Continuous analytic nodal generator on the complete R120 six-stage prefix and original frozen chart. The noncircular native Hermite interpolants and later Newton steps are separate.",selected_raw_sha256:row.raw_sha256,
    native_job:receipt.job,actual_projection_parameters:49,extra_chart_e_radius:1e-10,extra_lift_first_second_jet_radius:2e-8,extra_radial_weight_radius:1e-10,extra_profile_speed_radius:1e-10,
    real_bridge:"original planar background, m >= cos(peak)^2 > 0 by the positive-cut source constructor, independently of the area quadrature",robustBox};
}
const [chartPath,r119Path,profilePath,receiptPath]=process.argv.slice(2);
if(!receiptPath)throw Error("Usage: node geometry_f9f458c8_certify_original_planar_seed.mjs original-chart.json R119.json slow36-profile.json native-leaves.json");
const chartBytes=fs.readFileSync(chartPath),hash=createHash('sha256').update(chartBytes).digest('hex');
if(hash!=='dc85dda524e03896b4afa552bd1f859b73cf96f88033565ff910e227034f2f93')throw Error('Chart bytes differ from the original native event');
const read=p=>JSON.parse(fs.readFileSync(p,'utf-8'));
console.log(JSON.stringify(runProof(JSON.parse(chartBytes),read(r119Path),read(profilePath),read(receiptPath)),null,2));
