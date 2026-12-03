"use strict";
/* The bf82 field pays its own complete annular geometry; no old numeric bounds. */
const fs=require("node:fs"),path=require("node:path"),{load,validate}=require("./common_cap_quintic_trial.cjs"),domain=require("./common_bf82_geometry_domain.cjs"),{hash}=require("./joint_positive_height.cjs");
const frozen="29858a6d04a487084dc667e2b018828b2a5ac19b6bcbb138103acede2232ac5f",encode=x=>JSON.stringify(x)+"\n",read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>hash(fs.readFileSync(p));
function ownKernel(identity){
 const file=require.resolve("./certify_5d3a_annular_geometry.cjs"),source=fs.readFileSync(file,"utf8");if(hash(source)!==frozen)throw Error("Changed complete annular geometry algebra");
 const first=' const {validate,ids}=require("./common_5d3a_spatial_annulus.cjs");validate(w);\n const fine="c31794ac66c276209e93315f195014906073f153c83cfa09a6a9a9c8dec2d49e";\n if(hash(words(w.jets.flat(2)))!==fine||receipt.jet_sha256!==fine||receipt.row_sha256!=="3bfe0f9616440097440bcfc60bc5bf0affcebd0fd2088da64822f77f48492a60"||receipt.canonical!==ids.canonical)throw Error("Different paid 5d3a continuous field");';
 const replace=' validate(w,identity);const fine=binding.stored_jet;\n if(hash(words(w.jets.flat(2)))!==fine||receipt.jet_sha256!==fine||receipt.row_sha256!==binding.row_sha256||receipt.canonical!==binding.canonical)throw Error("Different own paid continuous field");';
 const cut=source.indexOf("module.exports=");if(cut<0||source.slice(0,cut).split(first).length!==2)throw Error("Changed annular identity insertion point");
 const binding={canonical:domain.ids.canonical,stored_jet:domain.ids.jet,row_sha256:"2b3a28345ab821c6a71dd0c6e613482fe6a6617db557cad7c2c0d61d5a188169"};
 return new Function("require","validate","identity","binding",source.slice(0,cut).replace(first,replace)+"\nreturn geometry;")(require,validate,identity,binding);
}
function run(rawPath,geoPath,controlPath,annulus,out){
 const d=load(rawPath,geoPath,controlPath),w=read(path.join(annulus,"quintic.json"));domain.run(rawPath,geoPath,controlPath,annulus);validate(w,d.identity);
 if(d.identity.canonical!==domain.ids.canonical||sha(path.join(annulus,"quintic.json"))!==domain.ids.quintic)throw Error("Different actual bf82 field");
 const receipt=read(path.join(annulus,"continuous-spatial.json")),geometry=ownKernel(d.identity)(w,d.raw,d.geo,receipt),result={...geometry,identity:d.identity,inputs:{quintic:domain.ids.quintic,spatial:domain.ids.spatial,domain:sha(path.join(annulus,"domain-certificate.json"))},sources:{driver:sha(__filename),geometry_kernel:frozen}};
 fs.writeFileSync(out,encode(result));console.log(JSON.stringify({stage:"own_bf82_annular_geometry",sha256:hash(encode(result)),result}));return result;
}
module.exports={ownKernel,run};
if(require.main===module)run(...process.argv.slice(2));
