/* Prepare and export the already proved original registered family.
   The complete closure ledger and adopted bridge definition are inputs.
   This assembler never creates either proof or solves any original field. */
"use strict";
function run(specPath,outDir){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),writer=require("./registered_family_mesh.cjs"),family=require("./registered_closed_family.cjs");
 const hash=b=>crypto.createHash("sha256").update(b).digest("hex"),specBytes=fs.readFileSync(specPath),spec=JSON.parse(specBytes),base=path.dirname(path.resolve(specPath));
 const absolute=p=>path.resolve(base,p),read=p=>JSON.parse(fs.readFileSync(p)),out=path.resolve(outDir);
 if(spec.schema!=="HELD10-ACTUAL-FAMILY-ASSEMBLY-v1"||!spec.input_paths||!spec.preview_components||!spec.shoulder_cone_seam||!spec.placement)throw Error("Actual assembly inputs required");
 const checkout=require("node:child_process").execFileSync("git",["-C",__dirname,"rev-parse","HEAD"],{encoding:"utf8"}).trim();
 if(!/^[0-9a-f]{40}$/.test(spec.source_commit||"")||checkout!==spec.source_commit)throw Error("The actual frozen generator source commit is required");
 fs.mkdirSync(out,{recursive:true});
 const ref=p=>{const name=absolute(p);return{path:path.relative(out,name),sha256:hash(fs.readFileSync(name))};},inputs={},paths={};
 for(const [key,p]of Object.entries(spec.input_paths)){if(typeof p!=="string")throw Error("An original input must have a file path");inputs[key]=ref(p);paths[key]=absolute(p);}
 const c=spec.preview_components;
 for(const key of["cap_assets_input","polar_primitive_input","shoulder_input","seam_module_input"])if(!paths[c[key]])throw Error("Missing actual preview component "+key);
 if(!paths[spec.component_preview_input]||!paths[spec.raw_input]||!paths[spec.shoulder_cone_seam.definition_input])throw Error("Missing paid point plan or actual bridge definition");
 const component=read(paths[spec.component_preview_input]),shoulder=read(paths[c.shoulder_input]),definition=read(paths[spec.shoulder_cone_seam.definition_input]),raw=read(paths[spec.raw_input]);
 const expected={
  [spec.component_preview_input]:"2fd543d39a4a1f5d358375c3dbccffae26be4a024b681ba9162cdaba056c210e",
  [c.shoulder_input]:"8da2914470e4c648dc09f570fb6d7648b0a61c8d038ccbe15e99d8951e153795",
  [c.cap_assets_input]:"13eccad9d1081df5dcd01395ef43449c7c2cede5fbb4c7f0cfcd5878f610fcbe",
  [c.polar_primitive_input]:"2ae66f1f15d978f9a77ea06d77f2cbdb37f04383121bf7650bf9746cb7d98fb9",
  [spec.raw_input]:"9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7"
 };
 if(Object.keys(expected).length!==5)throw Error("Distinct actual input keys required");
 for(const [key,digest]of Object.entries(expected))if(inputs[key].sha256!==digest)throw Error("Changed already paid original component "+key);
 const planned=require("./registered_family_material_plan.cjs").plan(component,shoulder,definition,raw,spec.angular_count||64);
 const provider=require.resolve("./registered_original_family_provider.cjs"),familySource=require.resolve("./registered_closed_family.cjs");
 const recipe={schema:"HELD10-REGISTERED-CLOSED-FAMILY-v1",...writer.EXPECTED,time_interval_exact:["0","1"],material_angle:"physical_u",alpha:"pi*t/2",
  exact_flat_radius:"1/"+String(5n*10n**34n),family_source_sha256:hash(fs.readFileSync(familySource)),
  provider:{path:path.relative(out,provider),sha256:hash(fs.readFileSync(provider))},
  marked_definition:ref(spec.marked_definition),closure_certificate:ref(spec.closure_certificate),
  inputs,preview_components:c,coverage:spec.coverage,shoulder_cone_seam:spec.shoulder_cone_seam,placement:spec.placement,
  angular_count:planned.angular_count,north_rings:planned.north_rings,
  source_repository:"Rogerhu12/math-research-public",source_commit:checkout,
  assembly_source_sha256:hash(fs.readFileSync(__filename)),material_plan_source_sha256:hash(fs.readFileSync(require.resolve("./registered_family_material_plan.cjs"))),assembly_spec_sha256:hash(specBytes)};
 writer.registryShape(recipe);writer.verifyClosure(recipe,read(absolute(spec.closure_certificate)));
 family.validateMarkers(read(absolute(spec.marked_definition)));
 const recipeFile=path.join(out,"family-recipe.json");
 fs.writeFileSync(path.join(out,"material-plan.json"),JSON.stringify({...planned,input_sha256:expected},null,2)+"\n");
 fs.writeFileSync(recipeFile,JSON.stringify(recipe,null,2)+"\n");
 const result=writer.run(recipeFile,out);
 console.log(JSON.stringify({schema:"HELD10-ACTUAL-FAMILY-EXPORT-v1",canonical:writer.EXPECTED.canonical_curve,
  vertices:result.vertices,triangles:result.triangles,files:result.files,recipe_sha256:hash(fs.readFileSync(recipeFile)),
  mesh_manifest_sha256:hash(fs.readFileSync(path.join(out,"mesh.json"))),closure_certificate_sha256:recipe.closure_certificate.sha256}));
 return result;
}
module.exports={run};if(require.main===module)run(...process.argv.slice(2));
