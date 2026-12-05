"use strict";
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),{createRequire}=require("node:module");
const [src0,ctrl0,edge0,model0,out]=process.argv.slice(2),src=path.resolve(src0),req=createRequire(path.join(src,"analytic_raw_cone_derivatives.cjs")),read=f=>JSON.parse(fs.readFileSync(f));
const data=req("./common_cap_quintic_trial.cjs").load(path.join(src,"parameters/keep-shared-cap/raw-100.json"),path.join(src,"parameters/null-original-returns/keep/annulus-final.json"),path.resolve(ctrl0)),edges=read(edge0);
if(model0==="check"){
 const U=req("./analytic_raw_cone_derivatives.cjs").rightPortDirection,k=req("./raw100_inward_height.cjs");
 const u=U(data.raw,0,edges.r,null,2048,{spatial:false});
 const z=k.solve(data.raw,data.geo,{nodes:1024,modes:224,step:.000035,stop:.2566,orders:224}).records.at(-1);
 if(![...z.height,...z.radial].every(Number.isFinite)||u.base.Qmin<=0||u.base.Jmin<=0)throw Error("Actual nonlinear cone or Cauchy field");
 fs.writeFileSync(out,JSON.stringify({raw:data.identity.canonical,Qmin:u.base.Qmin,Jmin:u.base.Jmin,maximum_outer_height:Math.max(...z.height.map(Math.abs)),maximum_outer_slope:Math.max(...z.radial.map(Math.abs))})+"\n");
}else{
const model=read(model0);
const n=1024,r=edges.r,file=req.resolve("./analytic_raw_cone_derivatives.cjs"),s=fs.readFileSync(file,"utf8"),a="const row=[phi,m,n,jac];";
if(data.identity.canonical!==model.raw||edges.binding.raw!==model.raw||s.split(a).length!==2)throw Error("Different cone input");
const m={exports:{}};new Function("require","module",s.replace(a,"const row=[Q,J];"))(req,m);
const U=m.exports.rightPortDirection,R=U(data.raw,0,r,null,n,{spatial:false}),base=R.base.values,cols=[];
if(base.some(v=>v[0]<=0||v[1]<=0))throw Error("Invalid current cone");
for(const [i,label] of model.mode_order.entries()){
 const u=U(data.raw,0,r,[label[0],Number(label.slice(1))],n,{spatial:false}),unit=model.units[i];
 cols.push(u.derivative.values.map((v,j)=>v.map((x,k)=>x*unit/base[j][k])));
}
fs.writeFileSync(out,JSON.stringify({raw:model.raw,r,n,Qmin:R.base.Qmin,Jmin:R.base.Jmin,units:model.units,mode_order:model.mode_order,cols})+"\n");
}
