"use strict";
// Return the actual changed cap. The old endpoint-only Newton seed is superseded by the complete two-sided Hermite lift.
const fs=require("node:fs"),path=require("node:path"),{createRequire}=require("node:module");
const [src0,control,prior,out]=process.argv.slice(2),src=path.resolve(src0),coreFile=path.join(src,"common_cap_quintic_trial.cjs"),req=createRequire(coreFile);
const code=fs.readFileSync(coreFile,"utf8"),mark=' const ret=require("./joint_quintic_equation.cjs").collocationTrial({rat:seed.radial,jets:seed.jets}';
if(code.split(mark).length!==2)throw Error("Unknown original annulus seed");
const mod={exports:{}};
new Function("require","module","__filename","__dirname",code.replace(mark," return seed;\n"+mark))(req,mod,coreFile,src);
req("./common_cap_quintic_trial.cjs").trial=mod.exports.trial;
const driver=path.join(__dirname,"199e704e_construction_bf5e_ports.cjs");
process.argv=[process.argv[0],driver,"cap",src,path.resolve(control),path.resolve(prior),path.resolve(out)];
require(driver);
