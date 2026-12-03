"use strict";
function axisJacobian(original,dset,radii,nr,nt,metric){
 const value=[0,0];for(let j=0;j<=nr;j++){const weight=j===0||j===nr?1:j%2?4:2;
   for(let k=0;k<2;k++){const i=j*nt+k*nt/2,s=original[i];value[k]-=weight*s*dset[i]/Math.sqrt(metric[j][0]-s*s);}}
 return value.map(v=>v*(radii[nr]-radii[0])/(3*nr));
}
function endpointAxisChange(r,E,height,slope,dh,ds,lattice,N=4096){
 const h=2*Math.PI/N,n=N/4,o=new Float64Array(N),v=new Float64Array(N),z=new Float64Array(N),w=new Float64Array(N);
 for(let j=0;j<N;j++){const theta=h*j;let s=0,ds0=0,t=0,dt=0,p=0,dp=0;
  for(let k=0;k<Math.max(height.length,slope.length,dh.length,ds.length);k++){
   const f=2*k,co=Math.cos(f*theta),si=Math.sin(f*theta),a=height[k]||0,b=dh[k]||0;s+=(slope[k]||0)*co;ds0+=(ds[k]||0)*co;
   t-=f*a*si/r;dt-=f*b*si/r;p-=f*f*a*co/r;dp-=f*f*b*co/r;}
  const D=1-t*t,L=Math.sqrt(E*D-s*s),T=1+s*p/D;o[j]=(s*s+E*t*t-(E-1))/(L*(1+L))+s*p/(D*L);
  v[j]=(ds0*p+s*dp)/(D*L)+2*s*p*t*dt/(D*D*L)+T*(E*t*dt+s*ds0)/(L**3);z[j]=Math.sqrt(D);w[j]=-t*dt/z[j];
 }
 const mo=o.reduce((p,q)=>p+q,0)/N,mv=v.reduce((p,q)=>p+q,0)/N,p=lattice(N).antiderivative(o.map(x=>x-mo)),q=lattice(N).antiderivative(v.map(x=>x-mv));let a=0,b=0;
 for(let j=0;j<=n;j++){const angle=(1+mo)*h*j+p[j],delta=mv*h*j+q[j],c=Math.cos(angle),s=Math.sin(angle),f=j===0||j===n?1:j%2?4:2;a+=f*(w[j]*s+z[j]*c*delta);b+=f*(w[j]*c-z[j]*s*delta);}
 return {axis:[a*r*h/3,b*r*h/3],meanTurn:mv,oldMeanTurn:mo,quarterAngle:mv*Math.PI/2+q[n]};
}

const {calculate}=require("./joint_cap_fine_response.cjs");
const {polynomialTrace,capTerms}=require("./common_cap_cartesian_development.cjs");
const {hex,radial,lattice}=require("./raw100_inward_height.cjs");
function measure(curve,geo,c,measured,modes,nt=256,modelReader=null,options={}){
 const nr=measured.nr;if(measured.nt!==nt||nr%2)throw Error("Different original grid");
 const co=geo.coefficients_hex.map(hex),E=radial(.2566,hex(curve.R_hex),hex(curve.W_hex),co)[0],step=c.polar_delta_hex.map(hex),sc=[2e-5,5e-5,5e-5,5e-5,5e-5,1e-8];let inputs,edge;
 const model=calculate(curve,geo,c,modes,{...options,nr,nt,observeVariation:d=>axisJacobian(d.base,d.radial,d.radii,d.nr,d.nt,d.metric),collectBoundaryData:(v,r)=>{inputs=v;edge=r;}});
 const variables=model.actual.variations;if(variables.some(v=>!Array.isArray(v.observation)))throw Error("Original radial tangent observer is required");
 const rawRows=variables.map((state,j)=>{
    if(j<6){const h=step.slice(),l=step.slice();h[j]+=.0625*sc[j];l[j]-=.0625*sc[j];const hi=capTerms(h),lo=capTerms(l);
      const change=[0,1].map(k=>(polynomialTrace(hi,.018,k*Math.PI/2)[0][k]-polynomialTrace(lo,.018,k*Math.PI/2)[0][k])/.125);
      return change.map((v,k)=>v+state.observation[k]);
    }
    const v=inputs[j],end=endpointAxisChange(.2566,E,edge.height,edge.radial,v.outer_height,v.outer_radial,lattice);
    return state.observation.map((s,k)=>s-end.axis[k]);
 });
 const truth=measured.results.outer,B=[truth.range_axisX-truth.ref_axisX,truth.range_axisY-truth.ref_axisY],polar=rawRows.slice(0,6),shape=rawRows.slice(6),comp=model.polar_compensation;
 const effective=[B,...shape].map((r,j)=>r.map((x,k)=>x+comp[j].reduce((a,v,i)=>a+v*polar[i][k],0)));
 const added=modelReader?modelReader({model,inputs,edge,measured,E,lattice}):{};
 return {...added,shape_rms:model.original_center_RMS,qr_microunits:model.qr_microunits,shape_modes:modes,units:model.relative_units,polar_compensation:comp,axis_baseline_frozen:B,axis_polar:polar,axis_shape:shape,axis_after_polar_projection:effective,linear_max:Math.max(...variables.map(v=>v.max_linear_residual))};
}
if(require.main===module){
 const f=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),read=p=>JSON.parse(f.readFileSync(p)),sha=p=>crypto.createHash("sha256").update(f.readFileSync(p)).digest("hex");
 const [r,g,p,development,modeList,out]=process.argv.slice(2),c=read(p),meas=read(development),sf=path.resolve(path.dirname(p),c.shared_definition.file),ms=modeList.split(",").map(Number);
 if(sha(r)!==c.base_raw||sha(r)!=="9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7"||sha(g)!=="acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5"||sha(sf)!==c.shared_definition.sha256||!ms.length||ms.some((k,j)=>!Number.isInteger(k)||k<2||k>174||k%2||(j&&k<=ms[j-1])))throw Error("Wrong physical inputs");
 const {install,canonical}=require("./joint_cap_extended_dirichlet.cjs"),curve=install(read(r),c,read(sf)),id=crypto.createHash("sha256").update(JSON.stringify(canonical(curve))+"\n").digest("hex");
 if(id!==c.complete_cartesian_words_sha256||id!==meas.canonical_curve||meas.controls!==sha(p)||meas.fineTheta!==4096)throw Error("Wrong Cartesian baseline");
 const v=measure(curve,read(g),c,meas,ms,meas.nt);Object.assign(v,{canonical_curve:id,development:sha(development),controls:sha(p),source:sha(__filename)});f.writeFileSync(out,JSON.stringify(v)+"\n");
}
module.exports={axisJacobian,endpointAxisChange,measure};
