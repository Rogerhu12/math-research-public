"use strict";
const {q,fl,dec,SCALE}=require("./joint_positive_annulus_guard.cjs");
const fs=require("node:fs"),common=require("./joint_common_positive_annulus.cjs"),physical=require("./joint_cbb_positive_annulus.cjs");
const {hash,words}=require("./joint_positive_height.cjs"),{solve}=require("./raw100_inward_height.cjs");
const {install}=require("./joint_cap_extended_dirichlet.cjs"),eq=require("./joint_quintic_equation.cjs");
const ids={...common.ids,ctrl:"99715af786646094924286209c8bd1cd12a2e6015d902e6bd100d9962137f60f",signed:"d50c4f20a83f4becd083486ebcafd9d4051b4281d613a12cbb58a1e865a7f463",canonical:"988d24cabff99e833bb21c13587717870cfa550e5e0aa07bce9caf83c18ba278",outer:"1629f4ae88d3884f9751ff3431eaf62c49a5057445baed515899ab4ccf8b2e04",inner:"52a5a4a7a3472206d60fa802fe24c76abfede2414877015bcca320e38888ba87"};
const fullEdge="e424ea2ff644cb51684458c1078e203e50aaf358db8cddde01d59f845a3ec7e0";
function generate(raw,geo,ctrl,signed,cached){
 const changed=install(raw,ctrl,signed),full=cached||solve(changed,geo,{nodes:1024,modes:224,step:.000035,stop:.2566,orders:224}).records.at(-1);
 if(full.height.length!==113||full.radial.length!==113||hash(words([...full.height,...full.radial]))!==fullEdge)throw Error("Different original frequency-224 transport");
 const right={...full,height:full.height.slice(0,97),radial:full.radial.slice(0,97)};
 const base=common.generate(raw,geo,ctrl,signed,1,right,ids);
 return eq.refine(base,raw,geo,96,18,256);
}
function verify(w,raw,geo){
 const z=physical.verify(w,raw,geo,ids,"-.000000025",".0000000008");
 const a=z.comparison.forward[0].final[1],b=z.comparison.forward[1].final[1];
 const width=fl(a).add(fl(b)).add(dec(".0000000000000000000001")).mul(q(200000,314159)),coefficients=[];
 for(let j=1;j<w.outer.radial.length;j++){
  const d=fl(w.jets.at(-1)[1][j]).sub(fl(w.outer.radial[j]));
  coefficients.push([2*j,(d.l-width.h).toString(),(d.h+width.h).toString()]);
 }
 return {...z,full_edge:fullEdge,coefficient_scale:SCALE.toString(),true_outer_nonconstant_coefficients:coefficients};
}
module.exports={generate,verify,ids,fullEdge};
if(require.main===module){const [mode,base,geom,ctrl,sig,w,out,cached]=process.argv.slice(2),read=(p,id)=>{const bytes=fs.readFileSync(p);if(id&&hash(bytes)!==id)throw Error("Wrong input "+p);return JSON.parse(bytes);};
 const raw=read(base,ids.raw),geo=read(geom,ids.geo),co=read(ctrl,ids.ctrl),s=read(sig,ids.signed);
 if(mode==="generate")fs.writeFileSync(w,JSON.stringify(generate(raw,geo,co,s,cached?read(cached):undefined))+"\n");
 else if(mode==="verify")fs.writeFileSync(out,JSON.stringify(verify(read(w),raw,geo))+"\n");
 else throw Error("Expected generate or verify");}
