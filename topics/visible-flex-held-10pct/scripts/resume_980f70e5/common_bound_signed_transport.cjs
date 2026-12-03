"use strict";
// Generic identity-bound driver: all numerical cells come from the frozen proved first-order kernel.
const path=require("node:path"),fs=require("node:fs");
const src=process.env.HELD10_SOURCE||__dirname;
const P=require(path.join(src,"certified_signed_polynomial.cjs"));
const G=require(path.join(src,"joint_positive_annulus_guard.cjs")),{q,Q,fl,SCALE}=G;
const {cell,integrate,bound,primitiveAngle,meanFree,angular}=require(path.join(src,"common_annular_signed_transport_first_order.cjs"));
const z=q(0),one=q(1),neg=q(-1),two=q(2),pr=P.rational,piup=q(355,113);
const plus=(...v)=>v.reduce(P.add,P.zero()),times=(...v)=>v.reduce(P.mul,P.integer(1));
const pow=(p,n)=>{let a=P.integer(1);for(let j=0;j<n;j++)a=P.mul(a,p);return a;};
const frac=x=>[BigInt(x[0]),BigInt(x[1])],subFrac=(a,b)=>[a[0]*b[1]-b[0]*a[1],a[1]*b[1]];
const scalar=x=>P.fromRationals(0,0,0,[[x.l+x.h,2n*SCALE]],[(x.h-x.l+1n)/2n]);
const upper=n=>Q.box(n,n),display=x=>Number(x.h)/Number(SCALE);
function fromQ(rows,parity=0){
 const n=rows.length-1,m=(rows[0].length-1)/2,words=[],errors=[];
 for(const row of rows)for(const x of row){words.push([x.l+x.h,2n*SCALE]);errors.push((x.h-x.l+1n)/2n);}
 return P.fromRationals(n,m,parity,words,errors);
}
function main(wFile,rawFile,geoFile,spinFile,out,bindingFile,limitWord){
 const read=p=>JSON.parse(fs.readFileSync(p)),w=read(wFile),raw=read(rawFile),geo=read(geoFile),spin=read(spinFile)[0],binding=read(bindingFile),{hash,words}=require(path.join(src,"joint_positive_height.cjs"));
 const shaWord=s=>typeof s==="string"&&/^[0-9a-f]{64}$/.test(s);
 for(const k of ["canonical","jet_sha256","quintic_file_sha256","raw_file_sha256","geometry_file_sha256","spin_file_sha256"])if(!shaWord(binding[k]))throw Error("Missing explicit scientific binding "+k);
 if(!Number.isInteger(binding.expected_cells)||binding.expected_cells<1||binding.expected_cells!==w.radial.length-1||typeof binding.domain_certificate!=="string"||!binding.domain_certificate.trim()||!Array.isArray(binding.direction_remainder)||binding.direction_remainder.length!==2)throw Error("Missing own full-domain hypotheses");
 const rho=q(...binding.direction_remainder);if(rho.l<0n)throw Error("Negative direction remainder");
 const kernelSource=hash(fs.readFileSync(path.join(src,"common_annular_signed_transport_first_order.cjs"))),bindingHash=hash(fs.readFileSync(bindingFile));
 if(kernelSource!=="1cb79369f664b4c00a4e8c296eb7ec487d2a129a2bf6d0a787cb4e21e51a17c4")throw Error("Changed proved first-order kernel");

 const boundFiles=[[wFile,binding.quintic_file_sha256],[rawFile,binding.raw_file_sha256],[geoFile,binding.geometry_file_sha256],[spinFile,binding.spin_file_sha256]];
 for(const [file,expected]of boundFiles)if(hash(fs.readFileSync(file))!==expected)throw Error("Different explicitly bound scientific input "+file);
 const jet=hash(words(w.jets.flat(2)));if(jet!==binding.jet_sha256||w.canonical!==binding.canonical)throw Error("Different actual finite input");

 const n=limitWord?Number(limitWord):w.radial.length-1,records=[],sourceHash=hash(fs.readFileSync(__filename)),sigma=Q.box(BigInt(spin.scaled_lower),BigInt(spin.scaled_upper)),origin=q(...w.radial[0]);
 if(!Number.isInteger(n)||n<1||n>binding.expected_cells)throw Error("Invalid whole-cell prefix limit");
 let J=P.zero(),double=P.zero(),err=z,errTheta=z,doubleErr=z,absoluteVIntegral=z,maxV=z,maxX=z,maxPhase=z,maxPhaseTheta=z,maxVtheta=z;
 const worse=(a,b)=>a.h>b.h?a:b;
 const packQ=x=>[x.l.toString(),x.h.toString()],unpackQ=a=>Q.box(...a.map(BigInt));
 const packP=p=>({degree:p.degree,order:p.order,parity:p.parity,a:p.a.map(String),error:p.error.toString()}),unpackP=p=>new P.Poly(p.degree,p.order,p.parity,p.a.map(BigInt),BigInt(p.error));
 let start=0;
 if(fs.existsSync(out+".state.json")){
  const saved=read(out+".state.json");if(saved.source!==sourceHash||saved.kernel_source!==kernelSource||saved.binding_sha256!==bindingHash||saved.jet!==jet)throw Error("Changed signed-integration checkpoint identity");
  start=saved.completed;J=unpackP(saved.J);double=unpackP(saved.double);
  [err,errTheta,doubleErr,absoluteVIntegral,maxV,maxX,maxPhase,maxPhaseTheta,maxVtheta]=saved.scalars.map(unpackQ);
  records.push(...read(out).records);if(records.length!==start)throw Error("Interrupted checkpoint pair");
 }
 for(let i=start;i<n;i++){
  if(globalThis.gc)globalThis.gc();
  const c=cell(w,i,raw,geo),JP=P.add(J,integrate(c.K,c.hh)),DP=P.add(double,integrate(JP,c.hh));
  const radiusMinusOrigin=fromQ([[c.l.sub(origin)],[c.h]]),VP=P.sub(JP,scalar(sigma)),DV=P.sub(DP,times(radiusMinusOrigin,scalar(sigma)));
  const nextErr=err.add(c.error.mul(c.h)),nextTheta=errTheta.add(c.errorTheta.mul(c.h));
  const nextDouble=doubleErr.add(err.mul(c.h)).add(c.error.mul(c.h.pow(2)).div(two));
  const V=upper(bound(VP)).add(nextErr),phase=upper(bound(primitiveAngle(JP))).add(piup.div(two).mul(nextErr));
  const phaseTheta=upper(bound(meanFree(JP))).add(nextErr.mul(two)),vtheta=upper(bound(angular(JP))).add(nextTheta);
  absoluteVIntegral=absoluteVIntegral.add(V.mul(c.h));
  const e=upper(bound(DV)).add(nextDouble).add(rho.mul(absoluteVIntegral)),x=e.div(c.l);
  const rec={index:i,radii:w.radial.slice(i,i+2),ED_error:display(c.ED_error),signed_connection:display(V),phase:display(phase),phase_theta:display(phaseTheta),connection_theta:display(vtheta),tangent_error_normalized:display(x),denominator_error:display(nextErr),signed_connection_primitive:display(upper(bound(JP))),scale:SCALE.toString(),exact:{v:V.h.toString(),phase:phase.h.toString(),phase_theta:phaseTheta.h.toString(),vtheta:vtheta.h.toString(),x:x.h.toString()}};
  records.push(rec);if(i%10===0||i===n-1)console.log(JSON.stringify({...rec,exact:undefined,scale:undefined}));
  J=P.endpoint(JP,1);double=P.endpoint(DP,1);err=nextErr;errTheta=nextTheta;doubleErr=nextDouble;
  maxV=worse(maxV,V);maxX=worse(maxX,x);maxPhase=worse(maxPhase,phase);maxPhaseTheta=worse(maxPhaseTheta,phaseTheta);maxVtheta=worse(maxVtheta,vtheta);
  fs.writeFileSync(out+".state.json",JSON.stringify({source:sourceHash,kernel_source:kernelSource,binding_sha256:bindingHash,jet,completed:i+1,J:packP(J),double:packP(double),scalars:[err,errTheta,doubleErr,absoluteVIntegral,maxV,maxX,maxPhase,maxPhaseTheta,maxVtheta].map(packQ)})+"\n");
  fs.writeFileSync(out,JSON.stringify({canonical:w.canonical,jet_sha256:jet,source_sha256:sourceHash,kernel_source_sha256:kernelSource,binding_sha256:bindingHash,domain_certificate:binding.domain_certificate,direction_remainder:binding.direction_remainder,denominator_order:1,radial_center_degree:18,complete:n===w.radial.length-1&&i===n-1,completed_cells:i+1,expected_cells:w.radial.length-1,maximum_connection_error:display(maxV),maximum_phase_error:display(maxPhase),maximum_phase_derivative_error:display(maxPhaseTheta),maximum_connection_angle_derivative:display(maxVtheta),maximum_normalized_tangent_error:display(maxX),maximum_relative_spectral_gram:display(q(3).mul(maxX).add(maxX.pow(2))),records})+"\n");
 }
}
module.exports={main};
if(require.main===module)main(...process.argv.slice(2));
