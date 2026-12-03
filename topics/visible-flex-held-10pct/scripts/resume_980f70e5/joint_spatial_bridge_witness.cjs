"use strict";
// A full original Gram point witness inside the actual tangential-position bridge.
const fs=require("node:fs"),path=require("node:path"),G=require("./joint_positive_annulus_guard.cjs"),C=require("./common_finite_collar_verify.cjs"),{hex}=require("./raw100_inward_height.cjs"),{hash}=require("./joint_positive_height.cjs"),{ids}=require("./joint_988d_positive_annulus.cjs");
const {q,fl,Q,SCALE}=G,zero=q(0),one=q(1);
function read(p,h){const b=fs.readFileSync(p);if(h&&hash(b)!==h)throw Error("Witness input "+p);return JSON.parse(b);}
function witness(field,rim,raw,geo,ports,bridge){
 if(ports.canonical!==ids.canonical||ports.outer_R!=="1283/5000"||bridge.canonical!==ids.canonical||BigInt(ports.scale)!==SCALE||!["c0a415ba0c14f4547e745039472dd44d989d8a7addc19da345c2c5fc22b569c4","cca2eedd0b9fb53a7df4981121497ea516e5945e3df9f3aed52bc45cb2447566"].includes(ports.inside))throw Error("Wrong actual bridge");
 const w0=bridge.widths.find(x=>x.d===0&&x.type==="tangent"),width=q(...w0.width),b=q(1283,5000),r=b.add(width.div(q(2))),exactR=new C.Q(1283,5000).add(new C.Q(...w0.width).div(new C.Q(2)));
 for(const x of bridge.widths)if(x!==w0&&q(...x.width).h>=width.div(q(2)).l)throw Error("Another bridge term survives at the witness");
 function radial(radius){const n=radius.num(),ix=field.knots.findIndex((x,j)=>j+1<field.knots.length&&x<=n&&n<field.knots[j+1]);if(ix<0)throw Error("Outside exact collar");const sub={...field,knots:field.knots.slice(ix),axes:field.axes.map(a=>a.slice(ix))},tr=C.exactInner(rim,sub,radius);return [0,1,2].map(k=>k===1?zero:tr.jet[k][1].reduce((s,x)=>s.add(q(...x.split("/"))),zero));}
 const V=radial(new C.Q(1283,5000)),W=radial(exactR),dot=(a,c)=>a.reduce((z,x,i)=>z.add(x.mul(c[i])),zero),norm=dot(V,V),cross=dot(V,W);
 const origin=ports.records[0].origin,delta=[0,1,2].map(k=>k===1?zero:Q.box(...origin[k].map(BigInt))),co=dot(delta,V).div(norm);
 if(V[0].l<=0n||cross.l<=0n||co.h>=0n)throw Error("The strict signed radial displacement is not enclosed");
 const E=G.metricRange(r,fl(hex(raw.R_hex)),fl(hex(raw.W_hex)),geo.coefficients_hex.map(x=>fl(hex(x))),exactR.num())[1],hp=q(-15,8).div(width),base=dot(W,W).sub(E),linear=q(2).mul(hp).mul(co).mul(cross),quadratic=hp.pow(2).mul(co.pow(2)).mul(norm),gram=base.add(linear).add(quadratic).div(E);
 if(gram.l<=G.dec(ports.inside.startsWith("c0a415ba")?".0000000008755281":".0000000012049548").h)throw Error("The complete original Gram point did not retain its proved positive lower bound");
 const show=x=>[Number(x.l)/Number(SCALE),Number(x.h)/Number(SCALE)];
 return {jet:ports.inside,radius:exactR.toString(),theta:"0",only_active_term:"the full tangential position correction",coefficient_along_outer_radial:show(co),base_rr_defect:show(base),linear_rr_change:show(linear),quadratic_rr_change:show(quadratic),relative_rr_error:show(gram),scale:SCALE.toString(),relative_rr_scaled:[gram.l.toString(),gram.h.toString()]};
}
function run(work,level="626"){
 const par=x=>path.join(__dirname,"parameters",x),raw=read(par("keep-shared-cap/raw-100.json"),ids.raw),geo=read(par("null-original-returns/keep/annulus-final.json"),ids.geo),field=read(path.join(work,"collar/collar.json"),"64c172799c2c89520ca91ea2e611dabfce906844de205349d5b01c2752c9658b"),rim=read(path.join(work,"collar/raw.json"));
 if(hash(Buffer.from(JSON.stringify(require("./joint_cap_extended_dirichlet.cjs").canonical(rim))+"\n"))!==ids.canonical)throw Error("Wrong physical collar");
 const fine=level==="1252";if(level!=="626"&&!fine)throw Error("Unknown proved level");const ports=read(path.join(work,fine?"1252-interface.json":"full-interface.json"),fine?"7361401f0b648ed6f9383ed5ae74f60fa3327535c7992917994c891bdabf792b":"fd285b59c246113b03c23f4acbc400e1d7142c4b24351a813f8cebdc03160d85"),bridge=read(path.join(work,fine?"1252-bridge.json":"outer-bridge.json"),fine?"78b523273cf62bf3679b0dfb63ea6812d5bb2bbfbacaf834aae18e8bb8e9d4bc":"ee728811140374e828e9d6d4c17eae78aea5342c9f3667c70868dde1fd4d0858"),v=witness(field,rim,raw,geo,ports,bridge);
 fs.writeFileSync(path.join(work,level+"-bridge-witness.json"),JSON.stringify(v)+"\n");console.log(JSON.stringify(v));return v;
}
module.exports={witness,run};
if(require.main===module)run(...process.argv.slice(2));
