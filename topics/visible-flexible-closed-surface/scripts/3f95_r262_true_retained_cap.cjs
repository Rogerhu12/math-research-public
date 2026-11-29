"use strict";

// Independent differential transfer onto the physical 5778 R262 position.
// The source R349 cap estimates and the earlier R262 whole-map theorems
// remain separate inputs, with an explicit cost for moving the surface.
const bindings = [
  ["scripts/3f95_short_long_r262_retained.cjs","922301c0fcbefbad82f347994af5c6ab2809b2876c910e67ee7a1c91d17b5438"],
  ["results/R262-original-G12-complete-tolerance-and-base-numerical-solution.md","baa8042b7e141eefc431b761214ddd8edfcafbcc1154a93bf9afa73b05fae006"],
  ["notes/2026-11-28-2ecf-m12-g12-full-geometry-and-closed-meshes.md","5e90bfc98cef41ae673eaaf60f727b41ed98bc1573dab6db90d5f41ab2d451e4"],
  ["scripts/2ecf-m12-local-material-two-jet-budget.py","c7e5f4c82616ed43103e234ca774a6e5e95cb46e93dc18c6b2463654911fb632"],
  ["scripts/2ecf-m12-regional-source-normal-geometry.py","0b62fcd84c7e19155197d6a2719ecd7484ecf515ca5f469fe4d56e52ea921296"]
];

function certify(api, old, radius) {
  const {q, add, sub, mul, div, cmp, sq} = api;
  function check(condition, reason) {
    if (!condition) throw Error(reason);
  }
  function lower(x, bound, reason) { check(cmp(x,bound)>0,reason); }
  function upper(x, bound, reason) { check(cmp(x,bound)<0,reason); }
  function ratio(x) { const [n,d]=q(x);return n.toString()+"/"+d.toString(); }

  const scaleLo=".98499", scaleHi="1.04501", translation=".22501";
  const delta=".0000002264", p=".00002506", d=".0000000257212", speed="1.000000013";
  const gram=q("9903518366085737341/4951760157141521099596496896");
  const displacement=mul(scaleHi,delta);
  upper(gram,".000000002","True R262 Gram");
  upper(gram,d,"Smaller true R262 Gram");
  upper(add(1,d),sq(speed),"R21 material speed");
  const normal=div(add(mul(mul(2,speed),p),sq(p)),sub(1,d));
  upper(normal,".000050121","Actual unit-normal change");
  const radiusAtScale=add(mul(scaleHi,radius),translation);
  const supportLoss=add(displacement,mul(radiusAtScale,normal));
  upper(supportLoss,".000111","True R347-field support transfer");
  upper(displacement,".000000237","Displacement after placement");
  const curvature=div("8.490840707",scaleLo);
  upper(curvature,"8.620231","Scaled actual curvature");
  upper(curvature,div(1,".115"),"Curvature tube threshold");

  const support={};
  for (const [name,key,floor] of [
    ["prefix","last_prefix_W_lower",".13086"],["cut","cut_support",".87974"],
    ["tail","tail_support",".46922"],["fixed_caps","cap_support",".70687"]]) {
    const cost=name==="fixed_caps"?q(0):supportLoss;
    const bound=sub(old[key],cost);
    lower(bound,floor,"Literal corrected support on "+name);
    support[name]=ratio(bound);
  }
  lower(sub(old.whole_upper_z_lower,displacement),".63064","s >= 1.12 upper height");
  lower(sub(old.tail_and_cap_z_lower,displacement),"1.51888","Whole tail height");
  check(old.placements.length===15,"Complete discrete placement family");
  const passed=[];
  for (const item of old.placements) {
    const change=mul(q(item.scale),delta);
    upper(item.mixed_squared_upper,sq(sub("3.707394",change)),"Full mixed distance");
    const n2=item.norm_squared_upper;
    if (item.norm_gate_1p8795) {
      upper(n2,sq(sub("1.876132",change)),"Accepted full norm budget");
      passed.push([item.scale,item.height]);
    }
  }
  check(passed.length===13,"Expected 13 original placements below the radius gate");
  return {field:"5778bee4c19c6f878e2039876a9b250e940b7b4d0d9f949b1982bf6cebf5a5b8",
    same_metric_Gram_upper:ratio(gram),normal_change_upper:ratio(normal),
    scaled_displacement_upper:ratio(displacement),R347_support_loss_upper:ratio(supportLoss),
    scaled_curvature_upper:ratio(curvature),support_lower:support,
    mixed_distance_upper_15:"3.707394",accepted_norm_upper_13:"1.876132",
    accepted_placements:passed, fixed_caps_exact:true,whole_new_bridge_verified:false};
}

function main() {
  const fs=require("node:fs"), path=require("node:path"), crypto=require("node:crypto"), vm=require("node:vm");
  const topic=path.resolve(__dirname,"..");
  function boundFile(file, hash) {
    const bytes=fs.readFileSync(path.join(topic,file));
    if(crypto.createHash("sha256").update(bytes).digest("hex")!==hash)throw Error("Input SHA "+file);
    return bytes.toString("utf8");
  }
  const sources=bindings.map(row=>boundFile(...row));
  // Expose only the frozen R349 arithmetic. Its decimal() routine is used
  // exclusively for the output display. Return those exact rationals instead.
  const exactApi="\n;({runExact(...rows){const display=decimal;try{decimal=q;return run(...rows)}finally{decimal=display}},files,q,add,sub,mul,div,cmp,sq})";
  const api=vm.runInNewContext(sources[0]+exactApi,{}, {filename:bindings[0][0]});
  const rows=api.files.map(([file,sha])=>JSON.parse(boundFile("notes/"+file,sha)));
  if(rows[1].inputs.tail_first.sha256!==api.files[0][1])throw Error("R21 closed first-jet binding");
  const old=api.runExact(...rows);
  const result=certify(api,old,api.q(rows[2].prefix_certified_radius_upper.exact));
  console.log(JSON.stringify(result));
}

if(typeof module!=="undefined" && require.main===module)main();
