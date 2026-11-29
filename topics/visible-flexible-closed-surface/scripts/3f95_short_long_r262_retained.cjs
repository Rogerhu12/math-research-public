"use strict";

// Exact rational consumers of the R21 first jets, R25 position boxes and R21
// closed-budget height. All input JSON decimal numbers used as binary64 in the
// old proofs are converted back to their exact binary rational values.
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){const c=a%b;a=b;b=c;}return a||1n}
function pair(a,b=1n){if(b<0n){a=-a;b=-b}const g=gcd(a,b);return [a/g,b/g]}
function q(x){
  if(Array.isArray(x))return x;
  if(typeof x==="number"){
    if(!Number.isFinite(x))throw Error("nonfinite");
    if(!x)return [0n,1n];
    const buf=new DataView(new ArrayBuffer(8));buf.setFloat64(0,x);
    const a=buf.getBigUint64(0),sign=(a>>63n)?-1n:1n,e=Number((a>>52n)&2047n),
      n=(a&((1n<<52n)-1n))+(e?(1n<<52n):0n),p=(e||1)-1023-52;
    return p>=0?pair((sign*n)<<BigInt(p)):pair(sign*n,1n<<BigInt(-p))
  }
  const s=String(x);
  if(s.includes("/")){const [a,b]=s.split("/").map(BigInt);return pair(a,b)}
  const [a,b=""]=s.split(".");return pair(BigInt(a+b),10n**BigInt(b.length))
}
function add(x,y){const [a,b]=q(x),[c,d]=q(y);return pair(a*d+c*b,b*d)}
function sub(x,y){const [a,b]=q(x),[c,d]=q(y);return pair(a*d-c*b,b*d)}
function mul(x,y){const [a,b]=q(x),[c,d]=q(y);return pair(a*c,b*d)}
function div(x,y){const [a,b]=q(x),[c,d]=q(y);return pair(a*d,b*c)}
function cmp(x,y){const [a,b]=q(x),[c,d]=q(y);return a*d>b*c?1:a*d<b*c?-1:0}
function sq(x){return mul(x,x)}
function small(a,b){return cmp(a,b)<0?a:b}
function big(a,b){return cmp(a,b)>0?a:b}
function requireTrue(test,label){if(!test)throw Error(label)}
function decimal(a){return Number(q(a)[0]*10n**14n/q(a)[1])/1e14}
function field(x){return q(x.exact)}
function run(jets,budget,box,meta,bridge){
  requireTrue(jets.entireTail.planarJacobianPositive&&jets.entireTail.allCrossSectionsSimple,"old tail");
  const a=".98499",A="1.04501",h="-.22501",H="-.05499",waist=".781",c=".6";
  const max=k=>big(q(jets.finite[k]),q(jets.collar[k])),
    J=small(q(jets.finite.planarRadialJacobianOverRLower),q(jets.collar.planarRadialJacobianOverRLower)),
    U=max("r0theta0Planar"),V=max("r0theta0Height"),Vr=max("r1theta0Planar"),
    Zr=max("r1theta0Height"),Va=max("relativePlanarAngularDerivativeUpper"),
    Za=div(max("r0theta1Height"),".1499"),z=field(budget.tail_height_lower);
  requireTrue(cmp(q(.14999999999999997),".1499")>0,"frozen true cuff");
  function support(w,radialGain,denom){
    const err=add(mul(w,Va),add(mul(Zr,add(1,Va)),mul(Za,add(1,Vr))));
    const jmax=mul(add(1,Va),add(1,Vr)),normalH=add(w,err);
    requireTrue(cmp(add(sq(jmax),sq(normalH)),sq(denom))<0,"normal denominator");
    const az=sub(add(mul(a,z),h),waist);
    const loss=mul(A,add(mul(w,U),mul(add(c,U),err)));
    return div(sub(add(mul(az,J),mul(a,radialGain)),loss),denom)
  }
  const tail=support("16/15",0,"1.5");
  const cut=support(".5",mul(q(.6),".5"),"1.14");
  const cap=div(sub(sub(add(mul(a,field(box.cut_height_lower)),h),waist),mul(A,".015")),"1.01");
  const k=div("8.462560",a);
  const zfloor=add(mul(a,z),h);
  requireTrue(cmp(tail,".478")>0&&cmp(cut,".888")>0&&cmp(cap,".715")>0,"shifted support");
  requireTrue(cmp(k,"8.592")<0&&cmp(zfloor,"1.518")>0,"curvature and height");
  const points=box.cell_zero_segment_boxes.map(b=>[field(b.planar_radius_upper),field(b.absolute_height_upper)]);
  const zmax=add(field(box.cut_height_upper),field(box.complete_background_height_upper));
  points.push([add(sub(c,field(box.cell_zero_length_lower)),U),add(zmax,V)],
              [q(".15"),add(zmax,".0005")]);
  const cfg=meta.frozen_profile, up=div(cfg.delta,mul(cfg.vu,sub(1,cfg.ramp))),
    dn=div(cfg.delta,mul(cfg.vd,sub(1,cfg.ramp))),
    end=add(add(up,dn),q(bridge.exact_L.hi));
  requireTrue(cmp(end,"2.022")<0,"physical cut length");
  requireTrue(cmp(sq("1.000000013"),add(1,".0000000257212"))>0,"uniform material speed");
  const prefz=sub(z,mul(sub(end,q(1.12)),"1.000000013"));
  const prefixZ=add(mul(a,prefz),h);
  requireTrue(cmp(prefixZ,".63")>0,"whole retained prefix old-arm height separation");
  // The final .186 of the true physical prefix is reached from the actual
  // cut. Compare N at the cut with .5 er+ez, then transport the normal cone.
  const k0=q("5.547266"),l=q(".186"),g=q("1.000000013");
  const err=add(mul(".5",Va),add(mul(Zr,add(1,Va)),mul(Za,add(1,Vr))));
  const jmax=mul(add(1,Va),add(1,Vr)),je=big(sub(jmax,1),sub(1,J));
  requireTrue(cmp(add(sq(err),sq(je)),sq(".027"))<0,"cut conormal");
  const sin035=sub(".035",div(mul(sq(".035"),".035"),6));
  requireTrue(cmp(div(".027",sub("1.118",".027")),sin035)<0,"cut normal angle");
  const rlo=mul(a,q(.6)),rhi=mul(A,q(.6)),zlo=sub(add(mul(a,z),h),waist),
        zhi=sub(add(mul(A,add(field(box.cut_height_upper),V)),H),waist);
  const axial=sub(div(add(rlo,mul(2,zlo)),"2.237"),mul(A,U));
  const perp=add(div(big(sub(mul(2,rhi),zlo),sub(zhi,mul(2,rlo))),"2.236"),mul(A,U));
  requireTrue(cmp(axial,".922")>0&&cmp(perp,".234")<0,"cut normal cone coordinates");
  const arc=mul(l,g),beta=add(".035",mul(k0,arc)),b2=sq(beta),
        cosB=sub(add(sub(1,div(b2,2)),div(sq(b2),24)),div(mul(b2,sq(b2)),720)),
        sinB=mul(beta,add(sub(1,div(b2,6)),div(sq(b2),120)));
  requireTrue(cmp(beta,"1.067")<0,"original normal turning");
  const margin=sub(sub(mul(".922",cosB),mul(".234",sinB)),div(mul(A,mul(k0,sq(arc))),2));
  requireTrue(cmp(margin,".139")>0,"true last prefix W support");
  const nearz=sub(z,arc),nearr=add(add(c,U),arc),oldR=field(box.prefix_certified_radius_upper);
  const placements=[];
  for(const scale of [.985,1.015,1.045])for(const height of [-.225,-.175,-.125,-.085,-.055]){
    let n2=q(0),m2=q(0);
    for(const [r,z0] of points){
      const rr=mul(scale,r),zz=add(mul(scale,z0),height);
      requireTrue(cmp(zz,0)>0,"upper hemisphere");
      n2=big(n2,add(sq(rr),sq(zz)));
      m2=big(m2,add(sq(add("2.194",rr)),sq(add(".233",zz))));
    }
    requireTrue(cmp(m2,sq("3.487"))<0,"complete tail vs R317 arms");
    const npre=add(add(sq(mul(scale,oldR)),mul(mul(2,scale),mul(height,nearz))),sq(height));
    const mpre=add(sq(add("2.194",mul(scale,nearr))),sq(add(add(".233",height),mul(scale,oldR))));
    requireTrue(cmp(mpre,sq("3.708"))<0,"whole final .186 vs arms");
    n2=big(n2,npre); m2=big(m2,mpre);
    placements.push({scale,height,norm_squared_upper:decimal(n2),mixed_squared_upper:decimal(m2),
      norm_gate_1p8795:cmp(n2,sq("1.8795"))<0});
  }
  requireTrue(placements.filter(x=>x.norm_gate_1p8795).length===13,"correct placements");
  // The auxiliary high-side field was z-.781. The literal C1 R347 field
  // is z-.79 throughout this final prefix, tail and cap (all z>.8).
  const cost=".009";
  requireTrue(cmp(sub(margin,cost),".130")>0&&cmp(sub(tail,cost),".469")>0&&
    cmp(sub(cut,cost),".879")>0&&cmp(sub(cap,cost),".706")>0,"literal R347 field");
  return {tail_support:decimal(sub(tail,cost)),cut_support:decimal(sub(cut,cost)),
    cap_support:decimal(sub(cap,cost)),literal_R347_offset_cost:.009,
    curvature_upper_display:decimal(k),tail_and_cap_z_lower:decimal(zfloor),whole_upper_z_lower:decimal(prefixZ),last_prefix_width:.186,last_prefix_W_lower:decimal(sub(margin,cost)),placements,
    compare:"All assertions use exact integers; decimals display the exact rational comparisons."}
}
const files=[
 ["2026-11-09-db6f-tail-first-flat17-m12-critical-r01.json","5c2ddbfc230416cf7805bf84ea5686ed9db1427c2df2b8f1b3a8379b453e848d"],
 ["2026-11-09-db6f-root-closed-budget-m12-critical-r01.json","50410a4e57b8a21937dd3a99c25942b36cebd5c5819f1e10982584412ae601a7"],
 ["2026-11-09-db6f-prefix-m12-segment-ball-budget.json","f08875b25cc46328e0c04171fdbf7f50b802dac6951381e4fb2c64d5839c483c"],
 ["2026-11-09-db6f-root-flat17-common-cut-m12-critical-r01.json","253179d585d4ac0e59206d4e579de5663943f126473668c45a3bbda665c9c8f2"],
 ["2026-11-09-db6f-root-exact-bridge-m12.json","1389cf1a339b0a0d749beb666b6def24a31e766eff0abf63289217728ceacdaa"]];
if(typeof module!=="undefined"&&require.main===module){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
 const input=files.map(([p,hash])=>{
   const bytes=fs.readFileSync(path.join(__dirname,"..","notes",p));
   const h=crypto.createHash("sha256").update(bytes).digest("hex");
   if(hash&&h!==hash)throw Error("Old input identity "+p);
   return JSON.parse(bytes);
 });
 if(input[1].inputs.tail_first.sha256!==files[0][1])throw Error("Old closed ledger linkage");
 console.log(JSON.stringify(run(...input)));
}
