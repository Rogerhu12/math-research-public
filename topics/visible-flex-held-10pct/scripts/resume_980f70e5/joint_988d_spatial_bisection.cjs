"use strict";
const fs=require("node:fs"),path=require("node:path");
const original=require("./joint_988d_positive_annulus.cjs"),tuned=require("./joint_tuned_relative_height.cjs"),eq=require("./joint_quintic_equation.cjs");
const spatial=require("./joint_radial_development.cjs"),kernel=require("./raw100_inward_height.cjs"),{hash,words}=require("./joint_positive_height.cjs");
const id=original.ids,old313="d73591152cb7d32f6d80f84b0a6c71625689e4d3f30bcae2376f71b07be014a9",old626="c0a415ba0c14f4547e745039472dd44d989d8a7addc19da345c2c5fc22b569c4";
function read(p,h){const b=fs.readFileSync(p);if(h&&hash(b)!==h)throw Error("Physical input identity: "+p);return JSON.parse(b);}
function save(p,w){fs.writeFileSync(p+".new",JSON.stringify(w)+"\n");fs.renameSync(p+".new",p);}
function jet(w){return hash(words(w.jets.flat(2)));}
function run(action,root,out){
 const p=x=>path.join(root,"parameters",x),f=k=>path.join(out,k+".json");
 const raw=read(p("keep-shared-cap/raw-100.json"),id.raw),geo=read(p("null-original-returns/keep/annulus-final.json"),id.geo);
 if(action==="base"){
  const c=read(p("keep-shared-cap/joint-988d-free-equator-axes-cap.json"),id.ctrl),s=read(p("keep-shared-shoulder/joint-cbb-free-equator-axes.json"),id.signed);
  const w=original.generate(raw,geo,c,s);save(f("313"),w);if(jet(w)!==old313)throw Error("Original 313 jet "+jet(w));return;
 }
 if(action==="tune"){
  const w=read(f("313"));if(jet(w)!==old313)throw Error("Wrong 313 source");
  const z=tuned.generate(w,raw,geo,"988d");save(f("626"),z);if(jet(z)!==old626)throw Error("Original 626 jet "+jet(z));
  save(f("626-edge"),{metric:id.geo,canonical:id.canonical,jet:old626,radial:z.radial.at(-1),base:z.base,inner:z.inner,outer:z.outer,first:z.jets[0],last:z.jets.at(-1)});return;
 }
 if(action==="outer"){
  const w=read(f("626"));if(jet(w)!==old626)throw Error("Different inner annulus");
  const ctrl=read(p("keep-shared-cap/joint-988d-free-equator-axes-cap.json"),id.ctrl),sig=read(p("keep-shared-shoulder/joint-cbb-free-equator-axes.json"),id.signed);
  const kit=require("./joint_cap_extended_dirichlet.cjs"),rim=kit.install(raw,ctrl,sig);if(hash(Buffer.from(JSON.stringify(kit.canonical(rim))+"\n"))!==id.canonical)throw Error("Changed outer rim");
  const dir=path.join(out,"collar");
  require("./replay_common_finite_collar.cjs").run(p("keep-shared-cap/raw-100.json"),p("null-original-returns/keep/annulus-final.json"),p("keep-shared-cap/joint-988d-free-equator-axes-cap.json"),dir);
  require("./replay_common_frenet_lift.cjs").run(dir,path.join(dir,"lift.json"));
  const field=read(path.join(dir,"collar.json"));
  const edge=require("./common_finite_collar_verify.cjs").exactInner(rim,field);edge.canonical_curve=id.canonical;edge.reference_height_sha256=hash(Buffer.from(JSON.stringify({h:w.outer.height,p:w.outer.radial})+"\n"));edge.full_height_difference=require("./common_finite_collar_inner_trace.cjs").compare(edge,w.outer);
  if(edge.reference_height_sha256!=="5a47b10b5f104652593c6794da82e0e0b3b00249155332e2093742772637eaf1")throw Error("Different 97+97 material boundary");
  save(f("outer-rational"),edge);return;
 }
 if(action==="bisect"){
  const w=read(f("626"));if(jet(w)!==old626)throw Error("Wrong marked fine field");
  const seed=tuned.bisectTrial({rat:w.radial,jets:w.jets}),next=eq.collocationTrial(seed,raw,geo,kernel,{angles:256,steps:24}),z={...w,radial:seed.rat,jets:next.jets,bisection:{source:jet(w),history:next.history}};
  if(z.radial.length!==1253||!z.jets[0][0].every((a,k)=>Object.is(a,w.jets[0][0][k]))||!z.jets.at(-1)[0].every((a,k)=>Object.is(a,w.jets.at(-1)[0][k])))throw Error("Changed heights");
  save(f("1252"),z);save(f("1252-edge"),{canonical:id.canonical,jet:jet(z),base:z.base,radial:z.radial.at(-1),first:z.jets[0],last:z.jets.at(-1),outer:z.outer});return;
 }
 if(action==="verify"){
  const z=read(f("1252"));if(z.bisection.source!==old626||z.radial.length!==1253||z.canonical!==id.canonical)throw Error("Wrong third level");const out=spatial.transfer(z,raw,geo);out.target=id.canonical;out.stages=z.bisection;save(f("1252-spatial"),out);console.log(JSON.stringify(out));return;
 }
 throw Error("Expected base, tune, bisect or verify");
}
module.exports={run};
if(require.main===module){const [action,out]=process.argv.slice(2);run(action,__dirname,out);}
