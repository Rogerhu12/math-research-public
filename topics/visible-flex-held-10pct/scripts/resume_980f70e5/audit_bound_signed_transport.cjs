"use strict";
const fs=require("node:fs"),path=require("node:path"),os=require("node:os");
const D=require("./common_bound_signed_transport.cjs"),{hash,words}=require("./joint_positive_height.cjs");
function audit(){
 const dir=fs.mkdtempSync(path.join(os.tmpdir(),"held10-bound-signed-audit-")),file=n=>path.join(dir,n+".json"),write=(n,x)=>fs.writeFileSync(file(n),JSON.stringify(x)+"\n");
 try{
  const w={canonical:hash("synthetic-flat-two-cell-contract"),radial:[[3,128],[49,2048],[25,1024]],jets:Array.from({length:3},()=>Array.from({length:3},()=>[0,0]))};
  const raw={R_hex:"0x1.0p+0",W_hex:"0x0.0p+0"},geo={coefficients_hex:Array(13).fill("0x0.0p+0")},spin=[{scaled_lower:"0",scaled_upper:"0"}];
  for(const [name,value]of Object.entries({w,raw,geo,spin}))write(name,value);
  const h=n=>hash(fs.readFileSync(file(n))),binding={canonical:w.canonical,jet_sha256:hash(words(w.jets.flat(2))),quintic_file_sha256:h("w"),raw_file_sha256:h("raw"),geometry_file_sha256:h("geo"),spin_file_sha256:h("spin"),expected_cells:2,direction_remainder:["0","1"],domain_certificate:"Synthetic Euclidean plane: E=1, Z=0, B=1, A=0, phase deviation=0."};
  write("binding",binding);D.main(file("w"),file("raw"),file("geo"),file("spin"),file("out"),file("binding"));
  const report=JSON.parse(fs.readFileSync(file("out"))),state=JSON.parse(fs.readFileSync(file("out")+".state.json"));
  if(!report.complete||report.completed_cells!==2||report.maximum_relative_spectral_gram!==0||state.kernel_source!=="1cb79369f664b4c00a4e8c296eb7ec487d2a129a2bf6d0a787cb4e21e51a17c4")throw Error("Exact Euclidean driver audit failed");
  write("bad",{...binding,quintic_file_sha256:"0".repeat(64)});let rejected=false;
  try{D.main(file("w"),file("raw"),file("geo"),file("spin"),file("badout"),file("bad"));}catch(e){rejected=/Different explicitly bound scientific input/.test(e.message);}
  if(!rejected)throw Error("Changed scientific field was not rejected");
  return {complete:true,cells:2,relative_spectral_gram:0,wrong_field_rejected:true,kernel_sha256:state.kernel_source};
 }finally{fs.rmSync(dir,{recursive:true,force:true});}
}
module.exports={audit};if(require.main===module)console.log(JSON.stringify(audit()));
