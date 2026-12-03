"use strict";
/* Universal Hermite bridge algebra, supplied only with this field's exact base bounds. */
const G=require("./joint_positive_annulus_guard.cjs"),{q,Q,fl,dec,SCALE}=G;
const zero=q(0),one=q(1),max=(a,b)=>a.h>b.h?a:b;
const high=x=>Number(x.h)/Number(SCALE),low=x=>Number(x.l)/Number(SCALE);
const paid=x=>fl(x).mul(q(1000000000001n,1000000000000n)).add(q(1,10n**30n));
const rational=s=>q(...s.split("/"));
const packet=x=>({lo:x.l.toString(),hi:x.h.toString(),den:SCALE.toString()});
function bridge(ports,base,binding){
 if(!binding||ports.canonical!==binding.canonical||ports.inside!==binding.stored_jet)throw Error("Unbound actual Cartesian interface");
 const inner=ports.outer_R==="9/500";if(!inner&&ports.outer_R!=="1283/5000")throw Error("Unknown physical join radius");
 const b=inner?q(9,500):q(1283,5000),maxW=inner?q(1,80):q(7,250);
 const {K:baseK,eta:baseEta,spectral:baseSpec,nz:baseNZ,support:baseSup,radius:baseRad,det:baseDet,E:targetE}=base;
 if(targetE.l<one.l||baseSpec.l<0n||baseK.l<0n||baseEta.l<0n||baseEta.h>=one.l)throw Error("Unpaid base geometry");
 const C=require("./joint_spatial_interface_bridge.cjs").kernels(),n1=paid(ports.frame_normal_theta),n2=paid(ports.frame_normal_theta_theta),all=[];
 const firstFactor=one.add(baseSpec).sqrt().mul(q(2)),normalRate=baseK.mul(targetE.mul(one.add(baseSpec)).sqrt());
 for(const row of ports.records)for(const type of ["normal","tangent"]){
  const j=row.radial_derivative;if(![0,1,2].includes(j))throw Error("Not a two-jet");
  const n=type==="normal",A=paid(row[type]),At=paid(row[type+"_theta"]),Att=paid(row[type+"_theta_theta"]);let best=null;
  for(let k=0;k<=23;k++){
   const width=maxW.div(q(2**k)),rad=inner?b.sub(width):b,[f,fr,frr]=C[j].map((p,d)=>p.mul(width.pow(j-d)));
   const dr=fr.mul(A),dt=f.mul(At.add(n?A.mul(n1):zero)),dz=dr.pow(2).add(dt.div(rad).pow(2)).sqrt();
   const normalD=n?dr.pow(2).add(f.mul(At).div(rad).pow(2)).sqrt():zero;
   const tanD=n?f.mul(A).mul(n1).div(rad):dz;
   const rr=frr.mul(A),rt=fr.mul(At.add(n?A.mul(n1):zero)),tt=f.mul(Att.add(n?At.mul(n1).mul(q(2)).add(A.mul(n2)):zero));
   const hess=max(rr,tt.div(rad.pow(2)).add(dr.div(rad))).add(rt.div(rad)).add(dt.div(rad.pow(2)));
   if(hess.h>=q(1,5).l)continue;
   const first=firstFactor.mul(tanD.add(normalRate.mul(width).mul(normalD))),score=first.add(dz.pow(2).mul(q(6)));
   if(!best||score.h<best.score.h)best={type,j,k,width,first,score,dz,position:f.mul(A),hess};
  }
  if(!best)throw Error("No second-derivative budget for "+type+" "+j);all.push(best);
 }
 if(ports.records.length!==3||new Set(ports.records.map(x=>x.radial_derivative)).size!==3)throw Error("Incomplete two-jet");
 const sum=k=>all.reduce((s,a)=>s.add(a[k]),zero),p=sum("position"),d=sum("dz"),h=sum("hess");
 const spectral=baseSpec.add(sum("first")).add(d.pow(2)),sig=one.sub(baseEta).sub(d),K=baseK.add(h).div(sig.pow(2));
 const normalChange=q(2).mul(d).div(sig),nz=baseNZ.sub(normalChange),radius=baseRad.add(p),support=baseSup.sub(radius.mul(normalChange)).sub(p);
 const det=baseDet.sub(p.mul(one.add(baseEta))).sub(radius.mul(d));
 if(sig.l<=0n||nz.l<=0n||det.l<=0n||support.l<=0n)throw Error("Bridge lost its actual graph geometry");
 const values={position:p,differential:d,hessian:h,metric_spectral:spectral,horizontal_differential_lower:sig,curvature:K,normal_vertical:nz,support,radius,star_determinant:det};
 return {canonical:binding.canonical,stored_jet:binding.stored_jet,side:inner?"inner":"outer",base:Object.fromEntries(Object.entries(base).map(([k,v])=>[k,packet(v)])),normal_rate:packet(normalRate),first_factor:packet(firstFactor),
  widths:all.map(a=>({d:a.j,type:a.type,width:inner?[1,80*2**a.k]:[7,250*2**a.k],score:high(a.score),hessian:high(a.hess)})),kernel_bounds:C.map(a=>a.map(high)),
  exact:Object.fromEntries(Object.entries(values).map(([k,v])=>[k,packet(v)])),
  ...Object.fromEntries(Object.entries(values).map(([k,v])=>[k,["horizontal_differential_lower","normal_vertical","support","star_determinant"].includes(k)?low(v):high(v)]))};
}
function run(side,paidDir,annulusDir,collarDir,out){
 const fs=require("node:fs"),path=require("node:path"),kit=require("./common_5d3a_spatial_annulus.cjs"),{hex}=require("./raw100_inward_height.cjs"),{hash,words}=require("./joint_positive_height.cjs");
 const read=p=>JSON.parse(fs.readFileSync(p)),data=kit.inputs(paidDir),w=read(path.join(annulusDir,"quintic.json"));kit.validate(w);
 if(!["inner","outer"].includes(side))throw Error("Expected inner or outer");
 const p=path.join(annulusDir,side+"-interface.json"),input=fs.readFileSync(p),v=JSON.parse(input),binding={canonical:kit.ids.canonical,stored_jet:hash(words(w.jets.flat(2)))};
 if(v.canonical!==binding.canonical||v.field!==binding.stored_jet)throw Error("Different actual field");
 const R=fl(hex(data.raw.R_hex)),W=fl(hex(data.raw.W_hex)),co=data.geo.coefficients_hex.map(x=>fl(hex(x)));let base,inputs={interface_sha256:hash(input)};
 if(side==="inner"){
  if(v.contact.outer_R!=="9/500"||!v.core.metric.pass||v.core.height_origin!=="0/1")throw Error("Different physical polar placement");
  const m=v.core.macro,eta=rational(m.horizontal_error),slope=rational(m.horizontal_graph_slope),xy=rational(m.horizontal_position),rho=q(9,500).add(xy),nz=one.div(one.add(slope.pow(2)).sqrt());
  const E=G.metricRange(Q.box(0n,q(9,500).h),R,W,co,.009)[1];
  base={K:rational(m.curvature),eta,spectral:rational(m.macro_gram),nz,support:rational(m.vertical_min).sub(rho.mul(slope)).mul(nz),radius:rho.pow(2).add(rational(m.vertical_max).pow(2)).sqrt(),det:q(11,2000).mul(one.sub(eta)).sub(xy.mul(one.add(eta))),E};
 }else{
  const rb=fs.readFileSync(path.join(collarDir,"receipt.json")),c=JSON.parse(rb),fb=fs.readFileSync(path.join(collarDir,"collar.json")),field=JSON.parse(fb);
  if(c.canonical_curve!==binding.canonical||c.field!==hash(fb)||c.field!=="61415eb7f9b3630c3060640f8e7584bafd9402fcd2520df769a3c0c56e12cfa1"||!c.passes_metric||!c.passes_geometry)throw Error("Different own finite collar");
  const knot=x=>x===.28?q(7,25):x===.285?q(57,200):fl(x);let E=one;
  for(let i=0;i<field.knots.length-1;i++){const l=knot(field.knots[i]),h=knot(field.knots[i+1]),e=G.metricRange(Q.box(l.l,h.h),R,W,co,(field.knots[i]+field.knots[i+1])/2)[1];E=max(E,e);}
  base={...Object.fromEntries(Object.entries(c.geometry).map(([k,v])=>[k,rational(v)])),spectral:rational(c.gram),E};inputs={...inputs,collar_sha256:hash(fb),receipt_sha256:hash(rb)};
 }
 const result={...bridge(v.contact,base,binding),inputs};fs.writeFileSync(out,JSON.stringify(result)+"\n");
 console.log(JSON.stringify(Object.fromEntries(Object.entries(result).filter(([k])=>!["base","exact","normal_rate","first_factor"].includes(k)))));return result;
}
module.exports={bridge,run};
if(require.main===module)run(...process.argv.slice(2));
