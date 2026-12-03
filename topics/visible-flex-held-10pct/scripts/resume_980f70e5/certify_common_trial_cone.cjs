"use strict";
// Apply the existing exact rational cone proof to explicitly bound new words.
// This leaves the old fixed-receipt CLI and its accepted-input table unchanged.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
function main(argv){
 const [sourceDir,rawFile,capFile,expected,out]=argv;
 if(!out||!/^[0-9a-f]{64}$/.test(expected))throw Error('source-directory raw100 cap-control expected-canonical output');
 const src=path.resolve(sourceDir),read=p=>JSON.parse(fs.readFileSync(p));
 const cap=read(capFile),jointFile=path.resolve(path.dirname(capFile),cap.shared_definition.file),joint=read(jointFile);
 if(sha(fs.readFileSync(rawFile))!=='9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7'||cap.base_raw!==sha(fs.readFileSync(rawFile))||cap.shared_definition.sha256!==sha(fs.readFileSync(jointFile))||joint.canonical_sha256!==expected||cap.complete_cartesian_words_sha256!==expected)throw Error('Unbound trial inputs');
 const {install,canonical}=require(path.join(src,'joint_cap_extended_dirichlet.cjs'));
 const raw=install(read(rawFile),cap,joint),identity=sha(JSON.stringify(canonical(raw))+'\n');
 if(identity!==expected)throw Error('Different complete Cartesian curve');
 const {bounds,fixedSection}=require(path.join(src,'common_finite_outer_cone.cjs'));
 const result={canonical_curve:identity,controls:sha(fs.readFileSync(capFile)),shared_definition:sha(fs.readFileSync(jointFile)),base:sha(fs.readFileSync(rawFile)),full:bounds(raw),exact_fixed_section:fixedSection(raw),source:sha(fs.readFileSync(__filename)),core_sources:Object.fromEntries(['common_finite_outer_cone.cjs','common_finite_collar_frenet.cjs'].map(f=>[f,sha(fs.readFileSync(path.join(src,f)))]))};
 fs.writeFileSync(out+'.partial',JSON.stringify(result)+'\n');fs.renameSync(out+'.partial',out);
 console.log(JSON.stringify({canonical_curve:identity,sha256:sha(fs.readFileSync(out)),display:result.full.display}));
}
if(require.main===module)main(process.argv.slice(2));
module.exports={main};
