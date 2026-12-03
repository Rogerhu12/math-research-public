"use strict";
const fs=require("node:fs"),path=require("node:path"),{hash,words}=require("./joint_positive_height.cjs"),{ids}=require("./joint_988d_positive_annulus.cjs"),{hex}=require("./raw100_inward_height.cjs");
const oldJet="c0a415ba0c14f4547e745039472dd44d989d8a7addc19da345c2c5fc22b569c4",fineJet="cca2eedd0b9fb53a7df4981121497ea516e5945e3df9f3aed52bc45cb2447566";
function read(p,h){const b=fs.readFileSync(p);if(h&&hash(b)!==h)throw Error("Wrong original object "+p);return JSON.parse(b);}
function run(work){
 const par=k=>path.join(__dirname,"parameters",k),save=(k,v)=>fs.writeFileSync(path.join(work,k+".json"),JSON.stringify(v)+"\n");
 const raw=read(par("keep-shared-cap/raw-100.json"),ids.raw),geo=read(par("null-original-returns/keep/annulus-final.json"),ids.geo),ctrl=read(par("keep-shared-cap/joint-988d-free-equator-axes-cap.json"),ids.ctrl);
 const old=read(path.join(work,"626.json")),w=read(path.join(work,"1252.json")),cert=read(path.join(work,"1252-spatial.json"),"3a696d54f3ae22fa50b836dce1313e0ef868912b55b1221290a2ef5265d6754b");
 if(hash(words(old.jets.flat(2)))!==oldJet||hash(words(w.jets.flat(2)))!==fineJet||w.bisection.source!==oldJet||cert.jet_sha256!==fineJet||cert.row_sha256!=="f2cb3a20f28e2c8f1ed9fb54b9e2e340cbc3240bc15cd1b2241945004c3648be")throw Error("Different full field or verified certificate");
 if(w.canonical!==ids.canonical||w.raw!==ids.raw||w.geometry!==ids.geo||w.control!==ids.ctrl||JSON.stringify(w.radial)!==JSON.stringify(require("./joint_common_positive_annulus.cjs").nested(4)))throw Error("Changed fixed physical problem");
 for(const j of [0,-1])if(!w.jets.at(j)[0].every((v,k)=>Object.is(v,old.jets.at(j)[0][k])))throw Error("Changed literal boundary height");
 if(hash(words(w.inner.flat()))!==ids.inner||hash(words([...w.outer.height,...w.outer.radial]))!==ids.outer||w.base!==old.base||w.jets[0][0][0]!==-4.199151577721339e-11)throw Error("Different original ports or single mean");
 const field=read(path.join(work,"collar/collar.json"),"64c172799c2c89520ca91ea2e611dabfce906844de205349d5b01c2752c9658b"),rim=read(path.join(work,"collar/raw.json"));
 if(hash(Buffer.from(JSON.stringify(require("./joint_cap_extended_dirichlet.cjs").canonical(rim))+"\n"))!==ids.canonical)throw Error("Different full collar curve");
 const outer=require("./common_finite_collar_verify.cjs").exactInner(rim,field);outer.canonical_curve=ids.canonical;
 const edge={jet:fineJet,canonical:ids.canonical,base:w.base,first:w.jets[0],last:w.jets.at(-1)};
 const compare=require("./joint_spatial_interface.cjs").verify,bridge=require("./joint_spatial_interface_bridge.cjs").bridge;
 const out=compare(edge,outer,raw,geo,{refined:true});save("1252-interface",out);const ob=bridge(out);save("1252-bridge",ob);
 const polar=require("./keep_extended_taylor_port.cjs").exactCartesianTrace(ctrl.polar_delta_hex.map(hex),undefined,w.jets[0][0][0]);polar.canonical_curve=ids.canonical;
 const inside=compare(edge,polar,raw,geo,{inner:true,refined:true});save("1252-polar-interface",{contact:inside,bridge:bridge(inside)});
 const geom=require("./joint_radial_spatial_geometry.cjs").geometry(w,raw,geo,true);save("1252-geometry",geom);
 console.log(JSON.stringify({jet:fineJet,outer:out.records,outer_bridge:ob,inner:inside.records,geometry:geom}));
}
module.exports={run};
if(require.main===module)run(process.argv[2]);
