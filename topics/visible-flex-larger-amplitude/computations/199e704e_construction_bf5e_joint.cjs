"use strict";
// New shared-boundary and polar response on the actual 6749 cap.
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const [src0,control,annulus,out0,shard]=process.argv.slice(2),src=path.resolve(src0),base=path.resolve(annulus),out=path.resolve(out0);
const req=n=>require(path.join(src,n)),read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>crypto.createHash("sha256").update(fs.readFileSync(p)).digest("hex");
const core=req("common_cap_quintic_trial.cjs"),p=path.join(src,"parameters"),data=core.load(path.join(p,"keep-shared-cap/raw-100.json"),path.join(p,"null-original-returns/keep/annulus-final.json"),path.resolve(control));
const name="6749ecb8fdc11d6ca96612ab825f48f7d6cb53218ae0f4f1e653a00589d9def4",field="05fa13dbf8626848e16113bca49afa1e1721e3f8fc5477f1d60b5a4208b429f8",file=path.join(base,"quintic.json"),w=read(file);
core.validate(w,data.identity);if(data.identity.canonical!==name||sha(file)!==field)throw Error("Wrong continuation point");
const old=read(path.join(base,"cartesian.json")),edge=read(path.join(base,"height-edge.json")).edge,faces=[0,1,2].map(j=>read(path.join(base,"cartesian-edge-"+j+".json")).edge),bd=core.boundary(w);
if(old.identity.field!==field||old.quarter_nodes!==257)throw Error("Unused cap chart");
const kr=req("raw100_inward_height.cjs"),dev=req("common_cap_cartesian_development.cjs"),steps=data.control.polar_delta_hex.map(kr.hex),polar=req("common_cap_polar_tangent.cjs").polarTangent;
const native=req("common_cap_quintic_tangent.cjs").prepare({rat:w.radial,jets:w.jets},data.raw,data.geo,{angles:512});
const ids=Array.from({length:33},(_,i)=>i*8),r=w.radial[0][0]/w.radial[0][1],zero=()=>Array.from({length:6},()=>[0,0,0]),modes=Array.from({length:64},(_,i)=>2*i+2);
const columns=[...Array.from({length:6},(_,i)=>["polar",i]),...modes.map(m=>["z",m]),...modes.map(m=>["p",m])],units=[.03,.008,.008,.008,.008,.00015,...columns.slice(6).map(([t,m])=>(t==="z"?.002:.00016)/(m/2)**3.5)],baseline={};
for(const side of ["inner","outer"]){for(let j=0;j<6;j++)baseline[side+j]=ids.flatMap(i=>old.sides[side].baseline[i][j]);baseline[side+"dn"]=bd[side+"_slope_difference"];}
fs.mkdirSync(out,{recursive:true});
const part=Number(shard);if(!Number.isInteger(part)||part<0||part>16)throw Error("Invalid shard");
const add=(a,b)=>Math.max(...a.map((x,i)=>Math.abs(x-b[i])));
for(let i=8*part;i<Math.min(columns.length,8*part+8);i++){
 const col=columns[i],unit=units[i];let lo=[],hi=[],dlo=[],dhi=[],innerRef=zero,outerRef=zero,baseNoise=0;
 if(i<6){
  const a=polar(steps,i,unit);if(JSON.stringify(a.base)!==JSON.stringify(w.inner))throw Error("Original polar chart changed");
  [lo,dlo]=a.derivative;innerRef=t=>dev.polynomialTrace(a.dterms,r,t);
 }else{
  const z=req("common_cap_cartesian_tangent.cjs").solve(data.raw,data.geo,col,{nodes:1024,modes:224,step:.000035,stop:.2566,orders:224,unit});
  const bb=z.base.records.at(-1),dd=z.derivative.records.at(-1),{faces:bfaces,...be}=bb;
  // Check every physical right-port word before consuming its tangent.
  for(const k of ["height","radial"])baseNoise=Math.max(baseNoise,add(be[k],edge[k]));
  for(let ax=0;ax<3;ax++)for(let j=0;j<3;j++)baseNoise=Math.max(baseNoise,add(bfaces[ax].data[j],faces[ax].data[j]));
  if(!(baseNoise<2e-10)||JSON.stringify(bfaces.map(v=>v.ks))!==JSON.stringify(faces.map(v=>v.ks)))throw Error("Original Cauchy base changed "+baseNoise);
  hi=dd.height.slice(0,97);dhi=dd.radial.slice(0,97);outerRef=t=>dev.fourierTrace(dd.faces,t);
 }
 const u=native.solve(lo,hi,{restart:18,cycles:8,tolerance:2e-10});
 const crit=Number.isFinite(u.relative)&&u.relative<1e-6;
 const c=req("common_cap_cartan_full_jet.cjs").fullChart(w,data.raw,data.geo,u,{angles:1024,indices:ids,splits:2}),D={innerdn:u.jets[0][1].map((x,k)=>x-(dlo[k]||0)),outerdn:u.jets.at(-1)[1].map((x,k)=>x-(dhi[k]||0))};
 const refs={inner:c.samples.map(s=>innerRef(s.theta)),outer:c.samples.map(s=>outerRef(s.theta))};
 for(const side of ["inner","outer"])for(let j=0;j<6;j++)D[side+j]=c.samples.flatMap((s,r)=>s[side].derivative[j].map((x,k)=>x-refs[side][r][j][k]));
 const val={i,col,unit,raw:name,field,control:data.identity.control,baseline,D,baseNoise,relative:u.relative,full_angular:u.full_angular_linear_residual,projected:u.max_projected_linear_residual};
 fs.writeFileSync(path.join(out,"column-"+i+".json"),JSON.stringify(val)+"\n");console.log(JSON.stringify({i,col,unit,baseNoise,relative:u.relative,projected:u.max_projected_linear_residual}));
 if(!crit||Object.values(D).some(a=>a.some(v=>!Number.isFinite(v))))throw Error("Unresolved native column "+i);
 if(typeof globalThis.gc==="function")globalThis.gc();
}
