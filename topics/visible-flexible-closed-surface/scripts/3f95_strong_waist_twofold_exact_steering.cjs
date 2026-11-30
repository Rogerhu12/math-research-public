"use strict";
// Exact geodesic end-steering for the upper/lower D2 rim pair separated by pi/2.
const CUFF_SOURCE="13e5d4d034e4d96eda0391a9e1e3bd91ad0dd4d2bc76bbcc631b9cf4d70c48a7";
function run(cuff,K,n=4096){
  const {S,q,add,sub,times,over,sqrt,sine,atanInv}=K;
  const pi=sub(times(q(16),atanInv(5)),times(q(4),atanInv(239)));
  const one=q(1),zero=q(0);
  const neg=a=>[-a[1],-a[0]];
  const abs=a=>a[0]>=0n?a:a[1]<=0n?neg(a):[0n,-a[0]>a[1]?-a[0]:a[1]];
  const sq=a=>times(abs(a),abs(a));
  const div=(a,b)=>times(a,over(one,b));
  function power(a,m){let v=one;for(let j=0;j<m;j++)v=times(v,a);return v;}
  const sinPoint=t=>t<0n?neg(sine([-t,-t])):sine([t,t]);
  function cosPositive(t){
    const angle=sub(over(pi,q(2)),[t,t]);
    return [sinPoint(angle[0])[0],sinPoint(angle[1])[1]];
  }
  function acosLower(c){
    // A strict lower angular bound suffices. Inconclusive comparisons keep
    // the prior bracket and its valid endpoint.
    let a=0n,b=pi[1];
    for(let j=0;j<75;j++){const m=(a+b)/2n,co=cosPositive(m);
      if(co[0]>c[1])a=m;else b=m;}
    return [a,a];
  }
  const delta=q(9,200),K0=q(267,100);
  const H=times(q(5,4),add(sub(one,delta),times(q(2,7),sq(delta))));
  function speed(v,early){
    const w=sqrt(sub(q(2),sq(v))),y=times(v,w);
    const dy=div(times(q(2),sub(one,sq(v))),w);
    const dr=times(add(q(-3,4),times(q(6,5),power(y,5))),dy);
    let fp;
    if(early){
      const z=div(v,delta);
      fp=times(times(q(2),delta),times(power(z,4),add(sub(q(5,2),times(q(3),z)),sq(z))));
    }else fp=sub(times(q(2),v),delta);
    const dz=times(q(5,4),fp);
    return sqrt(add(sq(dr),sq(dz)));
  }
  let L=zero;
  for(const [start,end,early] of [[zero,delta,true],[delta,one,false]]){
    const step=div(sub(end,start),q(n));
    for(let j=0;j<n;j++){
      const left=add(start,times(q(j),step)),right=add(start,times(q(j+1),step));
      L=add(L,times(step,speed([left[0],right[1]],early)));
    }
  }
  L=times(q(2),L);
  const k=cuff.mean_k.map(BigInt),lam=cuff.lambda.map(BigInt),d=q(129,200);
  const den=times(k,sqrt(add(one,sq(d))));
  const a=div(add(one,times(lam,d)),den),b=div(sub(one,times(lam,d)),den);
  const z0=div(sub(lam,d),den),z1=div(add(lam,d),den);
  const c0=div(sub(times(q(7),a),times(q(24),z0)),q(25));
  const c1=neg(div(add(times(q(7),b),times(q(24),z1)),q(25)));
  const angles=[acosLower(c0),acosLower(c1)];
  const sines=[c0,c1].map(c=>sqrt(sub(one,sq(c))));
  const budget=sub(add(angles[0],angles[1]),add(sines[0],sines[1]));
  const dx=times(q(1,50),sub(a,b)),drop=add(times(q(2),H),times(q(1,50),add(z0,z1)));
  const projection=sub(times(q(24,25),drop),times(q(7,25),dx));
  if(times(K0,L)[0]<=times(q(2),pi)[1])throw Error("End layers may overlap");
  const slack=sub(sub(L,div(budget,K0)),projection);
  if(slack[1]>=0n)throw Error("K=2.67 not excluded");
  const upper_shift=div(slack,q(48,25));
  const curvature_lower=div(budget,sub(L,projection));
  // At r0 an upper gamma(0) and the opposite lower material marker have
  // opposite horizontal coordinates and vertical separation exactly 2H.
  const rho=[BigInt(cuff.horizontal_radius_lower),BigInt(cuff.horizontal_radius_lower)];
  const diameter=times(q(2),sqrt(add(sq(H),sq(rho))));
  const ratio=over(one,times(curvature_lower,diameter));
  if(ratio[1]>=q(1,10)[0])throw Error("No reach/D exclusion");
  const f=x=>x.map(String);
  return {scale:String(S),panels:n,inner_meridian_length:f(L),half_height:f(H),end_cosines:[c0,c1].map(f),
    angular_defect_lower:String(budget[0]),chord_projection:f(projection),
    steering_slack_at_267:f(slack),mandatory_half_height_change_upper:String(upper_shift[1]),
    necessary_curvature_lower:String(curvature_lower[0]),diameter_lower:String(diameter[0]),
    exact_reach_diameter_ratio_upper:String(ratio[1])};
}
if(typeof module!=="undefined")module.exports={run};
if(typeof require!=="undefined"&&require.main===module){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
 const raw=fs.readFileSync(path.join(__dirname,"3f95_strong_waist_twofold_material_orbit.cjs"),"utf8");
 const cuffPath=path.join(__dirname,"3f95_r262_waist_dual_harmonic_cuff.cjs");
 if(crypto.createHash("sha256").update(fs.readFileSync(cuffPath)).digest("hex")!==CUFF_SOURCE)throw Error("Changed physical D2 cuff");
 const cuff=require(cuffPath);
 if(crypto.createHash("sha256").update(raw).digest("hex")!==cuff.PARENT_SHA)throw Error("Changed arithmetic");
 const K=cuff.kernel(raw);console.log(JSON.stringify(run(cuff.run(4096,K),K,Number(process.argv[2]||4096))));
}
