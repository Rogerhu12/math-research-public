"use strict";
// Read the amplitude coefficients used by the same finite position that computes sample().
const fs = require("fs");
const path = require("path");
const crypto = require("crypto");
const source = fs.readFileSync(path.join(__dirname,"3f95_strong_unequal_packet_cooriented_polynomial.cjs"),"utf8");
const blob = crypto.createHash("sha1").update("blob "+Buffer.byteLength(source)+"\0").update(source).digest("hex");
if(blob!=="dbc32c9f821878c76c69a273ca2702a21a7c19d0") throw Error("cooriented polynomial source identity");
const needle = "return {sample,t,rawRim:rim,rawLongitudinal:Uint};";
if(source.split(needle).length!==2) throw Error("coefficient accessor");
const box = {exports:{}};
const lifted = source.replace(needle,"return {sample,t,rawRim:rim,rawLongitudinal:Uint,coeffs:y=>out.get(key(y))};");
const floor8 = process.argv[4] === "--floor-eight";
const body = floor8 ? lifted.replaceAll(".0025*v.bias",".008*v.bias").replace("angularWing,{order}","angularWing,{order,floor:.008}") : lifted;
if(floor8 && (lifted.split(".0025*v.bias").length!==3 || lifted.split("angularWing,{order}").length!==2)) throw Error("floor-eight parent identity");
Function("require","module","__dirname",body)(require,box,__dirname);
const first = require("./3f95_strong_unequal_packet_cooriented_first_moment.cjs");
function cuts(){
  const s = first.source(), g = first.materialGrid(), f = first.smoothWingFactory(s.P,g,first.angularWing,{order:5});
  return [...new Set([-.0388,.0388,3.55*.0097,...f.XX.flatMap(z=>z.force.flat().map(v=>.0097*(.5+z.dir*v)))].map(v=>Math.round(v*1e14)/1e14))].sort((x,y)=>x-y);
}
if(process.argv[2]==="--cuts") process.stdout.write(JSON.stringify(cuts()));
else {
  const cfg=JSON.parse(fs.readFileSync(process.argv[2],"utf8")), out=process.argv[3],p=box.exports.create(5)(cfg.t,cfg.y,4,5);
  const buf=new Float64Array(63*cfg.y.length);
  cfg.y.forEach((y,i)=>{
    const q=p.coeffs(y),v=[...q.p.flat(),...q.m.flat(),...q.U,...q.Uy,...q.Uyy];
    if(v.length!==63||v.some(z=>!Number.isFinite(z))) throw Error("amplitude row");
    buf.set(v,63*i);
  });
  fs.writeFileSync(out,Buffer.from(buf.buffer));
  if(cfg.test) process.stdout.write(JSON.stringify(cfg.test.map(x=>p.sample(x))));
}
