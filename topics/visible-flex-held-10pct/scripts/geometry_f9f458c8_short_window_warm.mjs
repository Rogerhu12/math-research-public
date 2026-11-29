// Numerical warm start for the R107 short window using the entire accepted R87 core.
// The source is the public 48-coefficient seed next to this script.
// Normal angle x is measured from the R53 reflection axis. Only the endpoint
// inverse formula is exact; the finite coefficient extraction and diagnostics are numerical.
function compute(seed, n, listCoefficients, modes=48) {
  if (!(n >= 32 && n % 2 === 0)) throw Error("Require a positive even mesh");
  const a = seed.seed_normal_support_coefficients, L = Math.PI / 3, dx = L/n;
  const oldS=.675, S=.58, b=.3, k=.5, lam0=.256, q=a[0], M=modes;
  const grid = f => Float64Array.from({length:n+1}, (_, i)=>f(i));
  const integrate = f => {
    let sum=f[0]+f[n];
    for(let i=1;i<n;i++) sum+=(i%2 ? 4 : 2)*f[i];
    return sum*dx/3;
  };
  const primitive = f => {
    const p=new Float64Array(n+1);
    for(let i=0;i<n;i+=2) {
      p[i+1]=p[i]+dx*(5*f[i]+8*f[i+1]-f[i+2])/12;
      p[i+2]=p[i]+dx*(f[i]+4*f[i+1]+f[i+2])/3;
    }
    return p;
  };
  const win = (u,s) => {
    if(u<=s) return 0;
    if(u>=s+b) return 1;
    let t=(u-s)/b;
    const reflected=t>.5;
    if(reflected) t=1-t;
    const y=t**5*(126+t*(-420+t*(540+t*(-315+70*t))));
    return reflected ? 1-y : y;
  };
  function supportField(coef,x) {
    let u=x,r=1;
    const sa=Math.sin(3*x), ca=Math.cos(3*x);
    let sj=sa,cj=ca;
    for(let j=1;j<=coef.length;j++){
      const w=3*j, z=(j%2?-1:1)*(1-w*w)*coef[j-1];
      u+=z*sj/w;
      r+=z*cj;
      const nextSin=sj*ca+cj*sa;
      cj=cj*ca-sj*sa;
      sj=nextSin;
    }
    return [u,r];
  }
  const u=new Float64Array(n+1), rho=new Float64Array(n+1);
  for(let i=0;i<=n;i++) [u[i],rho[i]]=supportField(a,L*i/n);
  u[0]=0;u[n]=L;
  const oldChi=grid(i=>1-win(u[i],oldS)), m0=oldS+b/2;
  const beta0=(integrate(oldChi)-k*m0)/(L-m0);
  const target=grid(i=>1+lam0*(oldChi[i]*(k*rho[i]-1)+beta0*(1-oldChi[i])*rho[i]));
  const chi=grid(i=>1-win(u[i],S));
  function invert(lambda) {
    const d=grid(i=>1-lambda*chi[i]);
    const constant=grid(i=>(target[i]-lambda*k*chi[i]*rho[i])/d[i]);
    const linear=grid(i=>(1-chi[i])*rho[i]/d[i]);
    const beta=(integrate(constant)-L)/(lambda*integrate(linear));
    const deriv=grid(i=>constant[i]-lambda*beta*linear[i]);
    const phi=primitive(deriv);
    const qNew=integrate(grid(i=>rho[i]*Math.cos(3*phi[i])))/(4*L);
    return {lambda,beta,deriv,phi,qNew};
  }
  let low=.256, high=.35;
  const qa=invert(low).qNew,qb=invert(high).qNew;
  if(!(qa>q && qb<q)) throw Error("Expected the actual support gauge to cross");
  for(let j=0;j<48;j++){
    const mid=(low+high)/2;
    if(invert(mid).qNew>q) low=mid; else high=mid;
  }
  const f=invert((low+high)/2), coeff=[];
  for(let j=1;j<=M;j++){
    const weight=2*(j%2?-1:1)/((1-9*j*j)*L);
    coeff.push(weight*integrate(grid(i=>rho[i]*Math.cos(3*j*f.phi[i]))));
  }
  const extractedQ=coeff[0]; coeff[0]=q;
  const A=coeff.reduce((sum,v,i)=>sum+(9*(i+1)**2-1)*Math.abs(v),0);
  if(!(A<1)) throw Error("Truncated base lacks the tested monotonicity bound");
  const kTr=new Float64Array(n+1);
  let inverseU=0, minCurv=Infinity,maxCurv=0;
  for(let i=0;i<=n;i++) {
    let y=f.phi[i];
    for(let j=0;j<4;j++) {
      const [length,r]=supportField(coeff,y);
      y-=(length-u[i])/r;
    }
    const [length,r]=supportField(coeff,y);
    inverseU=Math.max(inverseU,Math.abs(length-u[i]));
    kTr[i]=1/r;
    const v=f.deriv[i]/rho[i];
    minCurv=Math.min(minCurv,v);maxCurv=Math.max(maxCurv,v);
  }
  const m=S+b/2;
  const betaTr=(integrate(grid(i=>chi[i]*kTr[i]*rho[i]))-k*m)/(L-m);
  const tr=grid(i=>rho[i]*((1-f.lambda*chi[i])*kTr[i]+f.lambda*(k*chi[i]+betaTr*(1-chi[i]))));
  function curve(flux){
     const phi=primitive(flux);
     const h=integrate(grid(i=>rho[i]*Math.cos(L-phi[i])))/Math.sin(L);
     const real=primitive(grid(i=>-rho[i]*Math.sin(phi[i]))),imag=primitive(grid(i=>rho[i]*Math.cos(phi[i])));
     for(let i=0;i<=n;i++) real[i]+=h;
     return {h,phi,real,imag};
  }
  const before=curve(target), after=curve(tr);
  let curvature=0, angle=0, position=0, second=0;
  for(let i=0;i<=n;i++) {
     const delta=after.phi[i]-before.phi[i], oldK=target[i]/rho[i], newK=tr[i]/rho[i];
     curvature=Math.max(curvature,Math.abs(newK-oldK));
     angle=Math.max(angle,Math.abs(delta));
     position=Math.max(position,Math.hypot(before.real[i]-after.real[i],before.imag[i]-after.imag[i]));
     second=Math.max(second,Math.hypot((newK-oldK)-2*newK*Math.sin(delta/2)**2,newK*Math.sin(delta)));
  }
  const out={normal_intervals:n,output_modes:M,old_lambda:lam0,new_lambda:f.lambda,
    reference_q:q,gauge_at_bracket:[qa,qb],unrounded_extracted_primary:extractedQ,
    old_compensation:beta0,inverse_base_compensation:f.beta,truncated_compensation:betaTr,
    inverse_base_sampled_curvature:[minCurv,maxCurv],truncated_support_weighted_l1:A,
    max_sampled_material_inverse_residual:inverseU,max_sampled_new_core_curvature_difference:curvature,
    max_sampled_new_core_tangent_angle_difference:angle,max_sampled_new_core_position_difference:position,
    max_sampled_new_core_second_material_jet_difference:second};
  if(listCoefficients) out.normal_support_coefficients=coeff;
  return out;
}

import fs from "node:fs";
import { fileURLToPath } from "node:url";
const seedPath = fileURLToPath(new URL("geometry_f9f458c8_short_endpoint_seed.json", import.meta.url));
const seed = JSON.parse(fs.readFileSync(seedPath,"utf8"));
const studies = [1024,2048,4096,8192].map(n=>compute(seed,n,n===8192,48));
const spectral = [32,64,96].map(m=>compute(seed,8192,false,m));
console.log(JSON.stringify({scope:"New short-window seed only; sampled diagnostics, no new BVP or finite-gate acceptance.",studies,spectral},null,2));
