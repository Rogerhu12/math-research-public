"use strict";
const fs=require("node:fs"),{hash,words}=require("./joint_positive_height.cjs"),{hex}=require("./raw100_inward_height.cjs"),{verify}=require("./joint_spatial_interface.cjs"),{inner,exactCartesianTrace,deepGeometry}=require("./keep_extended_taylor_port.cjs"),{ids}=require("./joint_988d_positive_annulus.cjs");
function run(w,raw,geo,ctrl){
 if(hash(words(w.jets.flat(2)))!=="c0a415ba0c14f4547e745039472dd44d989d8a7addc19da345c2c5fc22b569c4"||w.canonical!==ids.canonical||ctrl.complete_cartesian_words_sha256!==ids.canonical)throw Error("Different 626-cell annulus or core controls");
 const step=ctrl.polar_delta_hex.map(hex),m=w.jets[0][0][0];if(m!==-4.199151577721339e-11)throw Error("Wrong single relative placement");
 const trueCore=exactCartesianTrace(step,undefined,m);trueCore.canonical_curve=ids.canonical;const innerEdge={jet:hash(words(w.jets.flat(2))),canonical:w.canonical,base:w.base,first:w.jets[0]};
 const pay=inner(step,true);if(!pay.pass)throw Error("Physical polar core lost its marked metric bound");
 const contact=verify(innerEdge,trueCore,raw,geo,{inner:true}),macro=Object.fromEntries(Object.entries(trueCore.macro).map(([k,s])=>{const [n,d]=s.split("/").map(BigInt);return [k,Number(n*10n**20n/d)/1e20];}));
 const Q=require("./keep_macro_variable_anisotropy.cjs").Q,check=(k,n,d,sg)=>{if(sg*new Q(...trueCore.macro[k].split("/")).cmp(new Q(n,d))>=0)throw Error("Polar macro geometry "+k);};
 check("macro_gram",23n,1000000000000000000000n,1);check("horizontal_error",19433,1000000000,1);check("hessian",493499,1000000,1);check("curvature",493499,1000000,1);check("horizontal_position",12,100000000,1);check("vertical_min",12311,10000,-1);check("vertical_max",12314,10000,1);check("horizontal_graph_slope",15,1000,1);
 const deep=deepGeometry(step,m);if(new Q(...deep.curvature.split("/")).cmp(new Q(3283267,1000000))>=0||new Q(...deep.support.split("/")).cmp(new Q(1231248554,1000000000))<=0)throw Error("Actual deep geometry");
 return {contact,bridge:require("./joint_spatial_interface_bridge.cjs").bridge(contact),core:pay,macro,deep,height_origin:trueCore.physical_shift};
}
module.exports={run};
if(require.main===module){
 const [wi,ri,gi,ci,oi]=process.argv.slice(2),read=(p,h)=>{const b=fs.readFileSync(p);if(h&&hash(b)!==h)throw Error("Actual input "+p);return JSON.parse(b);};
 const z=run(read(wi),read(ri,ids.raw),read(gi,ids.geo),read(ci,ids.ctrl));fs.writeFileSync(oi,JSON.stringify(z)+"\n");console.log(JSON.stringify(z));}
