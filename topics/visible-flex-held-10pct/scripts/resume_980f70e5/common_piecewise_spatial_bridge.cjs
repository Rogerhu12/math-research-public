"use strict";
/* Generic bridge consumer. Only the zero-order tangent cutoff is replaced;
 * all other terms retain the frozen Hermite algebra and their own paid base. */
const G=require("./joint_positive_annulus_guard.cjs"),{q,Q,fl,dec,SCALE}=G;
const zero=q(0),one=q(1),max=(a,b)=>a.h>b.h?a:b;
const high=x=>Number(x.h)/Number(SCALE),low=x=>Number(x.l)/Number(SCALE);
const paid=x=>fl(x).mul(q(1000000000001n,1000000000000n)).add(q(1,10n**30n));
const rational=s=>q(...s.split("/"));
const packet=x=>({lo:x.l.toString(),hi:x.h.toString(),den:SCALE.toString()});

/* C2 zero-jet cutoff with a constant-slope middle segment.  The three
 * polynomials use their own local coordinate u in [0,1]. */
function zeroKernel(layer=[1,64]){
 if(!Array.isArray(layer)||layer.length!==2)throw Error("Expected rational endpoint-layer width");
 const an=BigInt(layer[0]),ad=BigInt(layer[1]);
 if(an<=0n||ad<=0n||2n*an>=ad)throw Error("Endpoint layer must lie strictly between zero and one half");
 const a=q(an,ad),m=one.sub(a),c=a.div(m),half=q(1,2);
 const pieces=[
  {left:zero,right:a,power:[one,zero,zero,c.mul(q(-1)),c.mul(half)]},
  {left:a,right:one.sub(a),power:[one.sub(c.mul(half)),one.sub(a.mul(q(2))).div(m).mul(q(-1))]},
  {left:one.sub(a),right:one,power:[c.mul(half),c.mul(q(-1)),zero,c,c.mul(q(-1,2))]}
 ];
 return {kind:"three-piece quartic C2 zero-jet cutoff",layer:[an.toString(),ad.toString()],
  bounds:[one,one.div(m),q(3).div(a.mul(m).mul(q(2)))],pieces};
}
function kernelPacket(k){
 return {kind:k.kind,layer:k.layer,bounds:k.bounds.map(packet),
  pieces:k.pieces.map(p=>({left:packet(p.left),right:packet(p.right),local_power:p.power.map(packet)}))};
}

function bridge(ports,base,binding,options={}){
 const special=zeroKernel(options.layer||[1,64]);
 if(!binding||ports.canonical!==binding.canonical||ports.inside!==binding.stored_jet)throw Error("Unbound actual Cartesian interface");
 const inner=ports.outer_R==="9/500";if(!inner&&ports.outer_R!=="1283/5000")throw Error("Unknown physical join radius");
 const b=inner?q(9,500):q(1283,5000),maxW=inner?q(1,80):q(7,250);
 const {K:baseK,eta:baseEta,spectral:baseSpec,nz:baseNZ,support:baseSup,radius:baseRad,det:baseDet,E:targetE}=base;
 if(targetE.l<one.l||baseSpec.l<0n||baseK.l<0n||baseEta.l<0n||baseEta.h>=one.l)throw Error("Unpaid base geometry");
 const C=require("./joint_spatial_interface_bridge.cjs").kernels(),n1=paid(ports.frame_normal_theta),n2=paid(ports.frame_normal_theta_theta),all=[];
 const firstFactor=one.add(baseSpec).sqrt().mul(q(2)),normalRate=baseK.mul(targetE.mul(one.add(baseSpec)).sqrt());
 for(const row of ports.records)for(const type of ["normal","tangent"]){
  const j=row.radial_derivative;if(![0,1,2].includes(j))throw Error("Not a two-jet");
  const n=type==="normal";
  for(const key of [type,type+"_theta",type+"_theta_theta"])if(!Number.isFinite(row[key])||row[key]<0)throw Error("Unpaid interface norm "+key);
  const A=paid(row[type]),At=paid(row[type+"_theta"]),Att=paid(row[type+"_theta_theta"]),bounds=j===0&&!n?special.bounds:C[j];let best=null;
  for(let k=0;k<=23;k++){
   const width=maxW.div(q(2**k)),rad=inner?b.sub(width):b,[f,fr,frr]=bounds.map((p,d)=>p.mul(width.pow(j-d)));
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
 return {canonical:binding.canonical,stored_jet:binding.stored_jet,side:inner?"inner":"outer",zero_tangent_kernel:kernelPacket(special),base:Object.fromEntries(Object.entries(base).map(([k,v])=>[k,packet(v)])),normal_rate:packet(normalRate),first_factor:packet(firstFactor),
  widths:all.map(a=>({d:a.j,type:a.type,width:inner?[1,80*2**a.k]:[7,250*2**a.k],score:high(a.score),hessian:high(a.hess)})),kernel_bounds:C.map(a=>a.map(high)),
  exact:Object.fromEntries(Object.entries(values).map(([k,v])=>[k,packet(v)])),
  ...Object.fromEntries(Object.entries(values).map(([k,v])=>[k,["horizontal_differential_lower","normal_vertical","support","star_determinant"].includes(k)?low(v):high(v)]))};
}

function fromPacket(p){
 if(!p||p.den!==SCALE.toString()||BigInt(p.lo)>BigInt(p.hi))throw Error("Invalid exact base packet");
 return Q.box(BigInt(p.lo),BigInt(p.hi));
}
function refine(contact,baseline,binding,options={}){
 if(!binding||baseline.canonical!==binding.canonical||baseline.stored_jet!==binding.stored_jet)
  throw Error("Different baseline bridge");
 const expected=contact.outer_R==="9/500"?"inner":contact.outer_R==="1283/5000"?"outer":null;
 if(expected!==baseline.side)throw Error("Different side");
 const keys=["K","eta","spectral","nz","support","radius","det","E"];
 if(!baseline.base||keys.some(k=>!baseline.base[k]))throw Error("Incomplete paid base");
 const base=Object.fromEntries(keys.map(k=>[k,fromPacket(baseline.base[k])]));
 return bridge(contact,base,binding,options);
}
function run(interfacePath,baselinePath,bindingPath,out){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
 const hash=b=>crypto.createHash("sha256").update(b).digest("hex");
 const pin=(name,sha)=>{if(hash(fs.readFileSync(path.join(__dirname,name)))!==sha)throw Error("Changed frozen dependency "+name);};
 pin("joint_positive_annulus_guard.cjs","e60cab5f5e3a8995c33c3976748f6da9b5c5e630c85d6c80294c70c2b480b48a");
 pin("joint_spatial_interface_bridge.cjs","fe944fb099783d634ac16209d1d7a8fd5db38e0971eba8eae2fdee32c9db16b4");
 const ib=fs.readFileSync(interfacePath),bb=fs.readFileSync(baselinePath),bindb=fs.readFileSync(bindingPath);
 const binding=JSON.parse(bindb),p=JSON.parse(ib),old=JSON.parse(bb);
 for(const [value,key]of [[ib,"interface_file_sha256"],[bb,"baseline_bridge_file_sha256"]])
  if(!/^[0-9a-f]{64}$/.test(binding[key]||"")||hash(value)!==binding[key])throw Error("Changed "+key);
 if(old.inputs?.interface_sha256!==binding.interface_file_sha256)throw Error("Baseline consumed a different complete interface");
 const result=refine(p.contact||p,old,binding,{layer:binding.layer||[1,64]});
 result.inputs={interface_sha256:hash(ib),baseline_bridge_sha256:hash(bb),binding_sha256:hash(bindb),source_sha256:hash(fs.readFileSync(__filename))};
 fs.writeFileSync(out,JSON.stringify(result)+"\n");
 console.log(JSON.stringify(Object.fromEntries(Object.entries(result).filter(([k])=>!["base","exact","normal_rate","first_factor","zero_tangent_kernel"].includes(k)))));
 return result;
}
module.exports={zeroKernel,kernelPacket,bridge,refine,run};
if(require.main===module)run(...process.argv.slice(2));
