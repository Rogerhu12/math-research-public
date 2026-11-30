"use strict";
// Same physical closure and R407 target as the constrained shear producer.
// A C2 flat return redistributes the signed horizontal derivative along the two wings.
const fs = require("fs");
const path = require("path");
const crypto = require("crypto");

function main(nx=9, nt=7, ng=3, dx=.000012) {
  if (ng < 3) throw Error("the degree-five return requires at least three Gauss nodes");
  const source = fs.readFileSync(path.join(__dirname,"3f95_r262_unequal_full_wing_marked_shear.cjs"),"utf8");
  if (crypto.createHash("sha256").update(source).digest("hex") !== "ad7989f13fcb2f489ddfd72d30e9d7feaf5f9eea3b2973e5590799ddd8eeae57") throw Error("different physical producer");
  let current=source;
  for (const [old,fresh] of [
    ["push(-4);push(4);","push(-4);push(4);push(-3.6);push(3.6);"],
    ["lim=.0003/","lim=.000438/"],
    ["return d/Math.sqrt(1+(d/lim)**2);","return d/(1+(d/lim)**8)**.125;"],
    ["slope[i]-=avg*30*y*y*(1-y)**2;","const r=Math.min(1,20*y,20*(1-y)),b=r**3*(10+r*(-15+6*r))*20/19;slope[i]-=avg*b;"]
  ]) {
    if (current.split(old).length!==2) throw Error("non-unique physical source splice");
    current=current.replace(old,fresh);
  }
  // For a<=1, |a'|<5.387, |Mcap|<=limit, mean beta=1, max beta=20/19,
  // the true horizontal slope satisfies |chi_y| < .0009 a.
  if (438n*39n >= 900n*19n) throw Error("lost exact transverse-closure budget");
  const run=Function("require","module","__dirname",current+"\nreturn start;")(require,{},__dirname);
  return run(nx,nt,ng,dx);
}
if(require.main===module) console.log(JSON.stringify(main(...process.argv.slice(2).map(Number))));
module.exports={main};
