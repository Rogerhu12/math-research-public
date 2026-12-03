"use strict";
/* Exact synthetic checks of the new Gram consumer. No candidate certificate. */
const p=require("./certified_signed_polynomial.cjs"),G=require("./joint_positive_annulus_guard.cjs"),{Q}=require("./keep_macro_variable_anisotropy.cjs"),{algebra}=require("./joint_interface_wiener.cjs");
const B=require("./certify_signed_cartesian_bridge.cjs");
const q=(n,d=1n)=>new Q(n,d),Z=q(0),O=q(1),b=q(1283,5000),S=p.SCALE;
const abs=x=>x.abs(),sum=x=>x.reduce((s,v)=>s.add(v),Z),dot=(x,y)=>sum(x.map((v,j)=>v.mul(y[j])));
const scalarPacket=(n,d=1n)=>({lo:p.floor(BigInt(n)*S,BigInt(d)).toString(),hi:p.ceil(BigInt(n)*S,BigInt(d)).toString(),den:S.toString()});
function phase(c,s,k){let x=O,y=Z;for(let j=0;j<k;j++){const a=x.mul(c).sub(y.mul(s));y=x.mul(s).add(y.mul(c));x=a;}return [x,y];}
function exactKernel(j,type,width,layer,r){
 const t=r.sub(b).div(width);if(t.cmp(O)>=0)return [Z,Z];
 if(t.n<0n)throw Error("Outside audit bridge");
 if(j===0&&type==="tangent"){
  const a=layer,m=O.sub(a),smooth=u=>u.pow(2).mul(q(3).sub(u.mul(q(2)))),primitive=u=>u.pow(3).div(a.pow(2)).sub(u.pow(4).div(a.pow(3).mul(q(2))));
  let f,g;if(t.cmp(a)<=0){f=O.sub(primitive(t).div(m));g=smooth(t.div(a));}
  else if(t.cmp(m)>=0){f=primitive(O.sub(t)).div(m);g=smooth(O.sub(t).div(a));}
  else{f=O.sub(t.sub(a.div(q(2))).div(m));g=O;}
  return [f,g.neg().div(m.mul(width))];
 }
 let f,df;
 if(j===0){f=O.sub(t.pow(3).mul(q(10))).add(t.pow(4).mul(q(15))).sub(t.pow(5).mul(q(6)));df=t.pow(2).mul(q(-30)).add(t.pow(3).mul(q(60))).sub(t.pow(4).mul(q(30)));}
 else if(j===1){f=t.sub(t.pow(3).mul(q(6))).add(t.pow(4).mul(q(8))).sub(t.pow(5).mul(q(3)));df=O.sub(t.pow(2).mul(q(18))).add(t.pow(3).mul(q(32))).sub(t.pow(4).mul(q(15)));}
 else{f=t.pow(2).sub(t.pow(3).mul(q(3))).add(t.pow(4).mul(q(3))).sub(t.pow(5)).div(q(2));df=t.mul(q(2)).sub(t.pow(2).mul(q(9))).add(t.pow(3).mul(q(12))).sub(t.pow(4).mul(q(5))).div(q(2));}
 return [f.mul(width.pow(j)),df.mul(width.pow(j-1))];
}
function run(legacySource){
 const K=4,H=algebra(K,G),pack=z=>({K,P:H.P.toString(),ph:z.ph,c:z.c.map(String),e:z.e.toString()}),zero=ph=>H.newA(ph);
 function wave(amplitude,k,sine){
  const z=zero(sine?1:0),n=amplitude.mul(q(H.P)).div(q(k?2:1));if(n.d!==1n)throw Error("Audit wave must have exact dyadic words");
  if(k){z.c[K+k]=sine?-n.n:n.n;z.c[K-k]=n.n;}else z.c[K]=n.n;return pack(z);
 }
 const raw={R_hex:"0x1.000p+0",W_hex:"0x0.000p+0",z_mean_hex:"0x0.000p+0"},geo={metric:"c9ab14177a91a7cd49d5ba95f401032abee0d36fb0c2a9395ab4087d480a5159",coefficients_hex:Array(13).fill("0x0.000p+0")};
 const knots=[.2566,.27,.28,.285],field={knots,axes:[0,1,2].map(()=>knots.map(()=>[[0],[0],[0]]))};
 const amplitudes=[0,1,2].map(j=>({N:q(j+1,1n<<44n),X:q(j+2,1n<<45n),Y:q(2*j+1,1n<<46n)}));
 const exported={K,P:H.P.toString(),Q_scale:S.toString(),weight:["1025","1024"],normal:[pack(zero(0)),pack(zero(1)),pack(H.unit)],projections:[0,1,2].map(j=>({radial_derivative:j,a:wave(amplitudes[j].N,2,false),tan:[wave(amplitudes[j].X,3,false),wave(amplitudes[j].Y,3,true),pack(zero(0))]})),propagation_error:[0,1,2].map(()=>[0,1,2].map(()=>({lo:"0",hi:"0",scale:S.toString()})))};
 const denominators=[[32000,250],[4000,1000],[2000,500]],bridge={canonical:"exact-synthetic-only",stored_jet:"exact-synthetic-jet",side:"outer",zero_tangent_kernel:{layer:["1","64"]},widths:[0,1,2].flatMap(d=>["normal","tangent"].map((type,k)=>({d,type,width:[7,denominators[d][k]]}))),inputs:{interface_sha256:"synthetic-paid"},base:{E:scalarPacket(1),spectral:scalarPacket(0)},normal_rate:scalarPacket(0),first_factor:scalarPacket(2),exact:{differential:scalarPacket(100)}};
 const exportReport={identity:{canonical:bridge.canonical,stored_jet:bridge.stored_jet,paid_centered_interface:"synthetic-paid"},contact:{outer_R:"1283/5000"},verification:{paid_contact_identical:true,original_math_prefix_restored_bitwise:true},exported};
 const result=B.certify({raw,geo,field,exportReport,bridge},{subdivisions:1}),angles=[[q(1),Z],[q(-1),Z],[q(3,5),q(4,5)],[q(-3,5),q(4,5)],[q(5,13),q(-12,13)],[Z,q(1)]];
 let contained=0;
 for(const row of result.rows)for(const t of [Z,q(1,3),q(1,2),O])for(const [co,si]of angles){
  const left=q(...row.left),right=q(...row.right),r=left.add(right.sub(left).mul(t)),ur=[co,si,Z],ut=[r.mul(si).neg(),r.mul(co),Z];
  const [c2,s2]=phase(co,si,2),[c3,s3]=phase(co,si,3);
  for(const term of bridge.widths){
   const j=term.d,[f,fr]=exactKernel(j,term.type,q(...term.width),q(1,64),r),a=amplitudes[j];
   const d=term.type==="normal"?[Z,Z,a.N.mul(c2)]:[a.X.mul(c3),a.Y.mul(s3),Z];
   const dt=term.type==="normal"?[Z,Z,a.N.mul(s2).mul(q(-2))]:[a.X.mul(s3).mul(q(-3)),a.Y.mul(c3).mul(q(3)),Z];
   for(let axis=0;axis<3;axis++){ur[axis]=ur[axis].add(fr.mul(d[axis]));ut[axis]=ut[axis].add(f.mul(dt[axis]));}
  }
  const exact=[dot(ur,ur).sub(O),dot(ur,ut).div(r),dot(ut,ut).sub(r.pow(2)).div(r.pow(2))];
  for(let k=0;k<3;k++){if(abs(exact[k]).cmp(q(row.center_entries[k],S))>0)throw Error("Signed full Gram enclosure missed an exact point");contained++;}
 }
 const zeroReport=JSON.parse(JSON.stringify(exportReport));
 zeroReport.exported.projections=[0,1,2].map(j=>({radial_derivative:j,a:pack(zero(0)),tan:[pack(zero(0)),pack(zero(1)),pack(zero(0))]}));
 const flat=B.certify({raw,geo,field,exportReport:zeroReport,bridge},{subdivisions:1});
 if(flat.maximum>1000n)throw Error("Planar exact Gram cancellation was lost");
 if(!legacySource)legacySource=require("node:fs").readFileSync(require.resolve("./common_finite_collar_verify.cjs"),"utf8");
 const legacy={exports:{}};new Function("require","module",legacySource+"\nmodule.exports.prescribed=prescribed;\n")(require,legacy);
 const original=legacy.exports,actualRaw={R_hex:"0x1.2p-2",W_hex:"0x1.3p-4",z_mean_hex:"0x1.1p+0"};
 const perturbed={knots,axes:[0,1,2].map(axis=>knots.map((x,i)=>[0,1,2].map(d=>Array.from({length:4},(_,j)=>(axis+1)*(i+1)*(d+1)*(j+1)*2**(-30-d-2*j)))))};
 B.checkExactJoin(actualRaw,perturbed,B.collarShape(perturbed),original.exactInner(actualRaw,perturbed));
 const l=q(17,64),r=q(35,128),D=25n*(1n<<56n),ld=l.mul(q(D)),hd=r.sub(l).mul(q(D)),actualGeo={metric:geo.metric,coefficients_hex:Array.from({length:13},(_,j)=>(j%2?"-":"")+"0x"+(j+1).toString(16)+".0p-20")};
 if(ld.d!==1n||hd.d!==1n)throw Error("Exact audit grid differs");
 const prescribed=original.prescribed(actualRaw,actualGeo,ld.n,hd.n)[0].map(x=>x.div(r.sub(l).pow(2))),E=B.metric(actualRaw,actualGeo,l,r).E;
 let error=Z;for(let j=0;j<Math.max(prescribed.length,E.degree+1);j++)error=error.add((prescribed[j]||Z).sub(q(E.a[j]||0n,S)).abs());
 if(error.cmp(q(E.error,S))>0)throw Error("The exact original thirteen-window metric differs");
 let rejected=0;
 for(const change of [x=>x.bridge.stored_jet="other",x=>x.exportReport.identity.paid_centered_interface="other",x=>x.bridge.widths.pop(),x=>x.exportReport.exported.propagation_error[1][0].scale="2"]){
  const input=JSON.parse(JSON.stringify({raw,geo,field,exportReport,bridge}));change(input);
  let failed=false;try{B.prepare(input.raw,input.geo,input.field,input.exportReport,input.bridge);}catch(e){failed=true;}
  if(!failed)throw Error("Invalid binding passed");rejected++;
 }
 return {synthetic_only:true,closed_cells:result.cells,exact_signed_gram_point_containments:contained,exact_original_join_words:36,original_metric_degree:prescribed.length-1,original_metric_coefficient_tail_contained:true,planar_scaled_gram_upper:flat.maximum.toString(),scale_bits:240,invalid_inputs_rejected:rejected,candidate_certificate:false};
}
module.exports={run};
if(require.main===module)console.log(JSON.stringify(run()));
