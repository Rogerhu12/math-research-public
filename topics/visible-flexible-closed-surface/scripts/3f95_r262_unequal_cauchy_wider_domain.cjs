"use strict";
function run(original,core){
 const replacements=[["rx=q(1,2000),ry=q(1,5000)","rx=q(1,32000),ry=q(1,1250)"],
                     ["const hReal=q(1,10000000)","const hReal=q(3,1000000)"]];
 for(const [before,after] of replacements){if(core.split(before).length!==2)throw Error("Cauchy budget source");core=core.replace(before,after);}
 const m={};Function("module","require",core)(m,undefined);return m.exports.run(original);
}
if(typeof module!=="undefined")module.exports={run};
if(typeof require!=="undefined"&&require.main===module){
 const fs=require("fs"),path=require("path"),crypto=require("crypto");
 function read(n,h){const s=fs.readFileSync(path.join(__dirname,n),"utf8");if(crypto.createHash("sha256").update(s).digest("hex")!==h)throw Error(n);return s;}
 console.log(JSON.stringify(run(read("3f95_r262_unequal_grip_preserved_strip.cjs","8308e824f65ebc3bf832f5955208636a70de37f2440aa239c47965c46524e8b5"),read("3f95_r262_unequal_cauchy_quantitative_width.cjs","4778fc0ec2f42c78c37b656c2e4dab3ccc1ed46ea770813a4654edc8dd476cef"))));
}
