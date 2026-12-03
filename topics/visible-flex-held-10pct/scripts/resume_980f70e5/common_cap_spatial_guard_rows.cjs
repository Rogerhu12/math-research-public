"use strict";
const {measure,endpointAxisChange}=require("./common_cap_axial_variations.cjs");
function guards({model,inputs,edge,measured,E,lattice}){
 const a=model.actual,variables=a.variations,kmax=Math.floor(a.maxOuter/2)+1;
 const height=edge.height.slice(0,kmax),slope=edge.radial.slice(0,kmax);
 const Z=a.outer.signed,physicalSlope=Z.map((x,k)=>x+(slope[k]||0));
 const gradients=variables.map((v,j)=>{
   const shape=inputs[j],dHeight=shape.outer_height.slice(0,kmax);
   const dS=v.outer.signed.map((x,k)=>x+(shape.outer_radial[k]||0));
   return endpointAxisChange(.2566,E,height,physicalSlope,dHeight,dS,lattice).quarterAngle;
 });
 const comp=model.polar_compensation;
 const outerAfter=[Z,...variables.slice(6).map(v=>v.outer.signed)].map((base,j)=>
   base.map((x,k)=>x+comp[j].reduce((s,c,h)=>s+c*variables[h].outer.signed[k],0)));
 const quarter=[measured.results.outer.quarterAngleError,...gradients.slice(6)].map((x,j)=>
   x+comp[j].reduce((s,c,h)=>s+c*gradients[h],0));
 return {outer_slope_after_polar:outerAfter,outer_turn_after_polar:quarter,
    outer_turn_unprojected:[measured.results.outer.quarterAngleError,...gradients],
    outer_angular_derivative_rms_after_polar:outerAfter.map(row=>Math.hypot(...row.map((x,k)=>2*k*x/Math.SQRT2))),
    original_residual:a.original_residual,inner_max_at_nodes:a.inner.maximum,outer_max_at_nodes:a.outer.maximum,
    labels:model.columns_reported,inner_nyquist:a.inner.nyquist,outer_nyquist:a.outer.nyquist};
}
if(require.main===module){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),read=p=>JSON.parse(fs.readFileSync(p)),digest=b=>crypto.createHash("sha256").update(b).digest("hex"),sha=p=>digest(fs.readFileSync(p));
 const [r,g,p,development,modeList,out]=process.argv.slice(2),c=read(p),meas=read(development),s=path.resolve(path.dirname(p),c.shared_definition.file);
 const modes=modeList.split(",").map(Number);
 if(sha(r)!==c.base_raw||sha(r)!=="9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7"||sha(g)!=="acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5"||sha(s)!==c.shared_definition.sha256||!modes.length||modes.some((m,i)=>m<2||m>174||m%2||(i&&m<=modes[i-1])))throw Error("Wrong primary data");
 const {install,canonical}=require("./joint_cap_extended_dirichlet.cjs"),raw=install(read(r),c,read(s)),canonicalID=digest(JSON.stringify(canonical(raw))+"\n");
 if(meas.canonical_curve!==canonicalID||canonicalID!==c.complete_cartesian_words_sha256||meas.controls!==sha(p)||meas.fineTheta!==4096)throw Error("Different developed field or reference");
 const report=measure(raw,read(g),c,meas,modes,meas.nt,guards);Object.assign(report,{canonical_curve:canonicalID,development:sha(development),controls:sha(p),source:sha(__filename),nr:meas.nr,nt:meas.nt});
 fs.writeFileSync(out,JSON.stringify(report)+"\n");
}
module.exports={guards};
