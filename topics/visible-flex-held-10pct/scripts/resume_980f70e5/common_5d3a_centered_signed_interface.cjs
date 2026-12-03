"use strict";
// Same R281 whole chart, with signed phase and spatial integrals retained as centers.
const g=require("./joint_positive_annulus_guard.cjs"),{algebra}=require("./joint_interface_wiener.cjs"),{hex}=require("./raw100_inward_height.cjs");
function signedEndpointSeries(p,H){
 const {K}=H,abs=n=>n<0n?-n:n,ceil=(a,b)=>(a+b-1n)/b;
 function fromSigned(p){
  if(BigInt(p.error)<0n||p.degree!==0||p.parity!==0||p.a.length!==2*p.order+1||2*p.order>2*K)throw Error("Wrong signed endpoint spectrum");
  const weight=[H.P];for(let j=1;j<=2*p.order;j++)weight.push(ceil(weight[j-1]*1025n,1024n));
  const r=H.newA(0);let rem=BigInt(p.error)*weight[2*p.order];
  for(let j=-p.order;j<=p.order;j++){const v=BigInt(p.a[j+p.order]),freq=2*j;
   if(abs(BigInt(freq))>BigInt(K))rem+=abs(v)*weight[Math.abs(freq)];
   else{const c=v/H.B;r.c[K+freq]=c;rem+=abs(v-c*H.B)*weight[Math.abs(freq)];}
  }
  r.e=ceil(rem,H.B*H.P);return r;
 }
 return fromSigned(p);
}
function verify(inside,outer,raw,geo,receipt,options={}){
 const {ids}=require("./common_5d3a_spatial_annulus.cjs"),original=ids.canonical,field="c31794ac66c276209e93315f195014906073f153c83cfa09a6a9a9c8dec2d49e";
 if(inside.jet!==field||inside.canonical!==original||receipt.jet_sha256!==field||receipt.canonical!==original||outer.canonical_curve!==original||outer.exact_radius!==(options.inner?"9/500":"1283/5000"))throw Error("Different actual 5d3a material port");
 if(!(receipt.gradient_upper<.083&&receipt.target_E_upper<1.005&&receipt.maximum_connection_error<1e-9&&receipt.maximum_normalized_tangent_error<2e-11))throw Error("Unpaid radial development hypotheses");
 const paidUpper=x=>g.fl(x).mul(g.q(1000000000001n,1000000000000n)).add(g.q(1,10n**40n));
 const K=options.order||384,H=algebra(K,g),{unit,add,mul,sc,inverse,upper,sup,dsup,d2sup,primitive}=H,{q,Q,fl,dec,SCALE}=g;
 const neg=a=>sc(a,q(-1)),sub=(a,b)=>add(a,b,-1n),sum=xs=>xs.slice(1).reduce((a,b)=>add(a,b),xs[0]);
 const transport=options.signed;
 if(!options.inner&&(!transport||transport.canonical!==original||transport.jet!==field))throw Error("Different complete signed transport");
 const signedQ=k=>{const n=BigInt(transport.bounds[k]);if(n<0n)throw Error("Negative directed bound");return Q.box(n,n);};
 const radius=options.inner?q(9,500):q(1283,5000),R=fl(hex(raw.R_hex)),W=fl(hex(raw.W_hex)),co=geo.coefficients_hex.map(w=>fl(hex(w))),metric=g.metricRange(radius,R,W,co,options.inner ? .0179 : .2565),E=metric[1],Ep=metric[2].mul(q(2)).div(radius);
 const cv=a=>typeof a==="string"?q(...a.split("/")):typeof a==="number"?fl(a):a;
 function wave(a,axis,d){const sine=axis===1,ks=a.map((_,i)=>2*i+(axis<2?1:0)),toSin=(sine+d)%2,negate=(sine?(d%4>=2):(d%4===1||d%4===2));
  return H.series(a.map((v,i)=>cv(v).mul(q(ks[i]).pow(d)).mul(q(negate?-1:1))),ks,toSin);}
 const C=(i,b,d=0)=>wave(outer.jet[i][b],i,d),w=(options.inner?inside.first:inside.last).map(a=>a.map(cv)),height=w[0].slice();height[0]=height[0].add(cv(inside.base));
 const Z=wave(height,2,0),s=wave(w[1],2,0),sr=wave(w[2],2,0),sTheta=wave(w[1],2,1),t=sc(wave(height,2,1),q(1).div(radius)),u=sc(wave(height,2,2),q(1).div(radius)),tr=sc(sub(sTheta,t),q(1).div(radius));
 const l2=sub(unit,mul(t,t)),il2=inverse(l2,false),il=inverse(l2,true),l=mul(l2,il),D=sub(l2,sc(mul(s,s),q(1).div(E))),iS=sc(inverse(D,false),q(1).div(E)),iRootS=sc(inverse(D,true),q(1).div(E.sqrt())),rootS=mul(sc(D,E),iRootS);
 const L=sc(l,radius),iL=sc(il,q(1).div(radius)),A=neg(mul(mul(s,t),il)),B=mul(rootS,il),om=mul(add(unit,mul(mul(s,u),il2)),iRootS);
 const bt=mul(B,add(mul(neg(add(mul(s,sTheta),sc(mul(t,u),E))),iS),mul(mul(t,u),il2)));
 const c=mul(sub(mul(A,om),bt),iL);
 const Ar=neg(add(mul(mul(sr,t),il),mul(mul(s,tr),mul(il,il2))));
 const halfSr=sub(sc(l2,Ep.div(q(2))),add(mul(s,sr),sc(mul(t,tr),E)));
 const Br=mul(B,add(mul(halfSr,iS),mul(mul(t,tr),il2)));
 const centers=options.centers;if(options.inner||!centers)throw Error("This centered driver requires the complete outer signed state");
 const endJ=signedEndpointSeries(centers.J,H),endDouble=signedEndpointSeries(centers.double,H),sigma=Q.box(...centers.sigma.map(BigInt));
 const scalarBound=i=>{const p=centers.scalars[i].map(BigInt);if(p[0]<0n||p[1]<p[0])throw Error("Invalid signed remainder");return Q.box(0n,p[1]);};
 const E1=scalarBound(0),Etheta=scalarBound(1),E2=scalarBound(2),absoluteVIntegral=scalarBound(3);
 const spaceCenter=sub(endDouble,H.series([sigma.mul(radius.sub(q(9,500)))],[0],false));
 const phaseLocal=primitive(om),phaseCorrection=primitive(endJ),phase=add(phaseLocal,phaseCorrection);
 const ct=H.series([q(1)],[1],false),st=H.series([q(1)],[1],true),materialT=[neg(st),ct];
 function frame(angle){const [sp,cp]=H.sincos(angle),real=sub(mul(ct,cp),mul(st,sp)),imag=add(mul(st,cp),mul(ct,sp));return {T:[neg(imag),real],N:[real,imag]};}
 const localFrame=frame(phaseLocal),{T,N}=frame(phase);
 const vec=(a,b)=>T.map((x,j)=>add(mul(a,x),mul(b,N[j])));
 const Xs=vec(A,B),Xss=vec(add(Ar,mul(B,c)),sub(Br,mul(A,c)));
 const D0t=T.map((x,j)=>sub(add(mul(L,x),mul(spaceCenter,materialT[j])),C(j,0,1))),D0=D0t.map(primitive),D1=Xs.map((x,j)=>sub(x,C(j,1))),D2=Xss.map((x,j)=>sub(x,C(j,2)));
 D0.push(sub(Z,C(2,0)));D1.push(sub(s,C(2,1)));D2.push(sub(sr,C(2,2)));
 const cr=[0,1,2].map(i=>C(i,1)),cth=[0,1,2].map(i=>sc(C(i,0,1),q(1).div(radius))),dot=(a,b)=>sum(a.map((v,i)=>mul(v,b[i])));
 const normal=[0,1,2].map(i=>sub(mul(cr[(i+1)%3],cth[(i+2)%3]),mul(cr[(i+2)%3],cth[(i+1)%3])));
 const invN=inverse(dot(normal,normal),true),nh=normal.map(a=>mul(a,invN));
 const length=(a,fun)=>a.reduce((z,v)=>z.add(fun(v).pow(2)),q(0)).sqrt(),nTheta=length(nh,dsup),nThetaTheta=length(nh,d2sup),vmax=options.inner?q(0):signedQ("v_global"),xmax=options.inner?q(0):signedQ("x_outer");
 const previousPhase=signedQ("phase_outer"),previousDerivative=signedQ("phase_theta_outer"),previousVtheta=signedQ("vtheta_global");
 const phaseError=q(355,226).mul(E1),phaseDerivative=q(2).mul(E1),vtheta=Etheta,spaceRemainder=E2.add(q(1,40).mul(absoluteVIntegral)),deltaT=radius.mul(phaseError).add(spaceRemainder);
 const localTangent=localFrame.T.map(a=>mul(L,a)),centerChange=T.map((a,j)=>add(mul(L,sub(a,localFrame.T[j])),mul(spaceCenter,materialT[j])));
 // The old complete first angular derivative bound remains available. Adding
 // the explicitly retained change of center gives a valid second position jet.
 const oldStep=length(localTangent,dsup).mul(previousPhase).add(radius.mul(previousDerivative)).add(radius.sub(q(9,500)).mul(dec("1.003").mul(previousVtheta).add(q(20).mul(vmax))));
 const step=oldStep.add(length(centerChange,dsup));
 const err=[[deltaT.mul(q(355,226)),deltaT,step],...[Xs,Xss].map(v=>[length(v,sup).mul(phaseError),length(v,dsup).mul(phaseError).add(length(v,sup).mul(phaseDerivative)),length(v,d2sup).mul(phaseError).add(length(v,dsup).mul(phaseDerivative).mul(q(2))).add(length(v,sup).mul(vtheta.add(phaseDerivative.pow(2))))])];
 const number=x=>Number(x.h)/Number(SCALE),records=[];
 for(const [i,d]of [D0,D1,D2].entries()){
  const a=dot(d,nh),tan=d.map((z,k)=>sub(z,mul(a,nh[k]))),[e,et,ett]=err[i],theta=length(d,dsup).add(et);
  const nn2=d2sup(a).add(ett).add(nTheta.mul(et).mul(q(2))).add(nThetaTheta.mul(e));
  const tt2=length(tan,d2sup).add(ett).add(nTheta.mul(et).mul(q(4))).add(nThetaTheta.add(nTheta.pow(2)).mul(e).mul(q(2)));
  const at=d.map(z=>{const value=z.ph?0n:z.c.reduce((a,b)=>a+b,0n);const exact=g.Q.box((value-z.e)*H.B-e.h,(value+z.e)*H.B+e.h);return [exact.l.toString(),exact.h.toString()];});
  records.push({radial_derivative:i,vector:number(length(d,sup).add(e)),theta:number(theta),normal:number(sup(a).add(e)),normal_theta_theta:number(nn2),tangent_theta_theta:number(tt2),normal_theta:number(dsup(a).add(et).add(nTheta.mul(e))),tangent:number(length(tan,sup).add(e)),tangent_theta:number(length(tan,dsup).add(et).add(nTheta.mul(e).mul(q(2)))),components:d.map(z=>number(sup(z).add(e))),origin:at});
 }
 return {canonical:inside.canonical,inside:inside.jet,outer_R:outer.exact_radius,order:K,centered_transport:true,phase_error:number(phaseError),previous_phase_error:number(previousPhase),phase_correction:number(sup(phaseCorrection)),space_correction:number(sup(spaceCenter)),space_remainder:number(spaceRemainder),frame_normal_theta:number(nTheta),frame_normal_theta_theta:number(nThetaTheta),metric_E:[Number(E.l)/Number(SCALE),number(E)],scale:SCALE.toString(),origin_enclosures:"directed integer endpoints divided by scale",records};
}
function run(action,paid,annulus,collar,out){
 const fs=require("node:fs"),path=require("node:path"),kit=require("./common_5d3a_spatial_annulus.cjs"),{hash,words}=require("./joint_positive_height.cjs"),read=p=>JSON.parse(fs.readFileSync(p)),encode=x=>JSON.stringify(x)+"\n";
 const data=kit.inputs(paid),w=read(path.join(annulus,"quintic.json"));kit.validate(w);
 const signedBytes=fs.readFileSync(path.join(annulus,"signed-transport-first-order.json")),signed=JSON.parse(signedBytes),state=read(path.join(annulus,"signed-transport-first-order.json.state.json"));
 const jet=hash(words(w.jets.flat(2))),source="1cb79369f664b4c00a4e8c296eb7ec487d2a129a2bf6d0a787cb4e21e51a17c4";
 if(signed.denominator_order!==1||signed.radial_center_degree!==18||!signed.complete||signed.completed_cells!==626||signed.expected_cells!==626||signed.records.length!==626||signed.canonical!==kit.ids.canonical||signed.jet_sha256!==jet||state.source!==source||state.jet!==jet||state.completed!==626)throw Error("Incomplete or different signed field");
 for(let i=0;i<626;i++)if(signed.records[i].index!==i||signed.records[i].scale!==g.SCALE.toString()||JSON.stringify(signed.records[i].radii)!==JSON.stringify(w.radial.slice(i,i+2)))throw Error("Changed exact signed cell grid");
 const max=k=>signed.records.reduce((s,r)=>{const n=BigInt(r.exact[k]);if(n<0n)throw Error("Negative bound");return n>s?n:s;},0n).toString(),end=signed.records.at(-1).exact;
 const transport={canonical:kit.ids.canonical,jet,source_sha256:source,file_sha256:hash(signedBytes),bounds:{v_global:max("v"),vtheta_global:max("vtheta"),x_outer:end.x,phase_outer:end.phase,phase_theta_outer:end.phase_theta}};
 // Weaker strict domain bounds already proved for this identical stored jet by
 // R281. This is a theorem reference, not a reconstruction of its old JSON.
 const receipt={canonical:kit.ids.canonical,jet_sha256:jet,gradient_upper:.082,target_E_upper:1.0045,maximum_connection_error:Number(BigInt(transport.bounds.v_global))/Number(g.SCALE),maximum_normalized_tangent_error:Number(BigInt(max("x")))/Number(g.SCALE)};
 const edge=kit.boundary(w);let target,core=null;
 if(action==="outer"){
  const f=fs.readFileSync(path.join(collar,"collar.json"));if(hash(f)!=="61415eb7f9b3630c3060640f8e7584bafd9402fcd2520df769a3c0c56e12cfa1")throw Error("Different actual 5d3a finite outer map");
  target=require("./common_finite_collar_verify.cjs").exactInner(data.rim,JSON.parse(f));target.canonical_curve=kit.ids.canonical;target.field_sha256=hash(f);
  if(encode(target)!==encode(read(path.join(collar,"inner-rational.json"))))throw Error("Changed exact physical inner restriction");
 }else if(action==="inner"){
  const P=require("./keep_extended_taylor_port.cjs"),scales=data.control.polar_delta_hex.map(hex),mean=w.jets[0][0][0];if(mean!==0)throw Error("Changed single physical core placement");
  target=P.exactCartesianTrace(scales,undefined,mean);target.canonical_curve=kit.ids.canonical;
  const pay=P.inner(scales,true);if(!pay.pass)throw Error("This actual six-pole core lost its metric bound");
  core={macro:target.macro,deep:P.deepGeometry(scales,mean),metric:pay,height_origin:target.physical_shift};
 }else throw Error("Expected inner or outer");
 const spinBytes=fs.readFileSync(path.join(annulus,"continuous-spins.json"));if(hash(spinBytes)!=="34d22b112c3f57fe5076e9be062ebb62347e621b6c5283af2e92522b42131599")throw Error("Different original angular packet");
 const sigma=JSON.parse(spinBytes)[0];
 transport.centered_state_sha256=hash(fs.readFileSync(path.join(annulus,"signed-transport-first-order.json.state.json")));
 const contact=verify(edge,target,data.raw,data.geo,receipt,{inner:action==="inner",signed:transport,centers:{J:state.J,double:state.double,scalars:state.scalars,sigma:[sigma.scaled_lower,sigma.scaled_upper]}});
 const output={canonical:kit.ids.canonical,field:hash(words(w.jets.flat(2))),signed_transport:transport,domain_reference:"R281, same c317 field; gradient < .082 and E < 1.0045",contact,...(core?{core}:{})};fs.writeFileSync(out,encode(output));console.log(JSON.stringify({side:action,contact,...(core?{metric:core.metric}:{} )}));return output;
}
module.exports={signedEndpointSeries,verify,run};
if(require.main===module)run(...process.argv.slice(2));
