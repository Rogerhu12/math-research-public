"use strict";
/*
 * Full physical-angle terminal posterior. The original surface is unchanged.
 * The validation frame is a finite reflection projection/truncation of the paid
 * endpoint words. All body modes are retained. Uniform errors are never
 * differentiated. A second proof uses the exact finite residual primitive.
 */
const p=require("./certified_signed_polynomial.cjs");
const {Q}=require("./keep_macro_variable_anisotropy.cjs");
const S=p.SCALE,q=(n,d=1n)=>new Q(BigInt(n),BigInt(d));
const parse=x=>x instanceof Q?x:new Q(...String(x).split("/"));
const qa=x=>x.n<0n?x.neg():x;
const ZERO=q(0),ONE=q(1),HALF=q(1,2),L=q(11,7);
const uq=x=>{x=parse(x);if(x.n<0n)throw Error("Negative majorant");return p.ceil(x.n*S,x.d);};
const fromInt=x=>q(x,S);
const prod=(a,b)=>p.productUp(a,b),mulq=(a,b)=>p.ceil(a*b.n,b.d);
const max=(a,b)=>a>b?a:b,min=(a,b)=>a<b?a:b;
function sqrtFloor(n){if(n<0n)throw Error("Negative square root");if(n===0n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)/2n;if(y>=x)return x;x=y;}}
function normQ(values){return p.normUp(values.map(x=>uq(qa(parse(x)))));}
function checkTrace(t){
 if(!t||!Array.isArray(t.modes)||!Array.isArray(t.coefficients)||t.modes.length!==t.coefficients.length||typeof t.sine!=="boolean")throw Error("Expected exact finite trace");
 const seen=new Set();
 t.modes.forEach((m,i)=>{if(!Number.isInteger(m)||m<0||m>2048||seen.has(m))throw Error("Invalid finite frequency");seen.add(m);const a=parse(t.coefficients[i]);if(t.sine&&m===0&&a.n!==0n)throw Error("Nonzero sine constant");});
 return t;
}
function restriction(t,order,coordinate){
 checkTrace(t);let removed=ZERO;const modes=[],coefficients=[];
 const wanted=coordinate===2?0:1;
 for(let i=0;i<t.modes.length;i++){
  const m=t.modes[i],a=parse(t.coefficients[i]);
  if(m<=order&&m%2===wanted){modes.push(m);coefficients.push(a.toString());}
  else removed=removed.add(qa(a));
 }
 return {trace:{modes,coefficients,sine:t.sine},removed:uq(removed)};
}
function differentiated(t){
 checkTrace(t);
 return {modes:t.modes.slice(),coefficients:t.coefficients.map((a,i)=>parse(a).mul(q(BigInt(t.modes[i])*(t.sine?1n:-1n))).toString()),sine:!t.sine};
}
function toPoly(t){
 checkTrace(t);const order=Math.max(0,...t.modes),a=Array.from({length:2*order+1},()=>ZERO);
 for(let i=0;i<t.modes.length;i++){
  const m=t.modes[i],c=parse(t.coefficients[i]);
  if(m===0){if(!t.sine)a[order]=a[order].add(c);continue;}
  const positive=c.mul(t.sine?q(-1,2):HALF),negative=t.sine?positive.neg():positive;
  a[order+m]=a[order+m].add(positive);a[order-m]=a[order-m].add(negative);
 }
 return p.fromRationals(0,order,t.sine?1:0,a.map(x=>[x.n,x.d]));
}
function atQuarter(t,quarter){
 let a=ZERO;
 for(let i=0;i<t.modes.length;i++){
  const k=((t.modes[i]*quarter)%4+4)%4,sign=(t.sine?[0,1,0,-1]:[1,0,-1,0])[k];
  if(sign)a=a.add(parse(t.coefficients[i]).mul(q(sign)));
 }
 return a;
}
function interval(center,error){
 center=parse(center);error=parse(error);if(error.n<0n)throw Error("Negative interval radius");
 const a=p.rational(center.n,center.d);return new p.Poly(0,0,0,a.a,a.error+uq(error));
}
function reciprocalInterval(center,error){
 center=parse(center);error=parse(error);const lo=center.sub(error),hi=center.add(error);
 if(lo.n<=0n)throw Error("Radius crosses zero");
 const a=ONE.div(hi),b=ONE.div(lo);return interval(a.add(b).mul(HALF),b.sub(a).mul(HALF));
}
function primitiveBound(a){
 if(a.degree!==0)throw Error("Angular primitive requires an angular trace");
 const parity=1-a.parity,words=Array.from({length:2*a.order+1},()=>ZERO);
 let valueAtZero=ZERO;
 for(let k=-a.order;k<=a.order;k++)if(k){
  const w=q(BigInt(a.parity?1:-1)*a.a[k+a.order],S*BigInt(k));words[k+a.order]=w;
  if(parity===0)valueAtZero=valueAtZero.add(w);
 }
 if(parity===0)words[a.order]=valueAtZero.neg();
 const b=p.fromRationals(0,a.order,parity,words.map(x=>[x.n,x.d]));
 const mean=a.parity?0n:p.abs(a.a[a.order]);
 return p.bound(b)+mulq(mean+a.error,L);
}
const vadd=(a,b)=>a.map((x,i)=>p.add(x,b[i]));
const vsub=(a,b)=>a.map((x,i)=>p.sub(x,b[i]));
const vscale=(a,v)=>v.map(x=>p.mul(a,x));
const vbound=a=>p.normUp(a.map(p.bound));
function outputBound(x){return {integer:x.toString(),scale_bits:240,decimal_upper:p.decimalUp(x,24)};}
function evaluate(packet,options={}){
 if(packet.chart_inactive!==true||packet.rpp_exact_zero!==true)throw Error("A paid original cone endpoint is required");
 if(!Array.isArray(packet.cartesian)||packet.cartesian.length!==12||!Array.isArray(packet.body)||packet.body.length!==6)throw Error("Wrong endpoint dimensions");
 const frameOrder=options.frameOrder??256,positionOrder=options.positionOrder??256;
 if(!Number.isInteger(frameOrder)||frameOrder<1||frameOrder>1024||!Number.isInteger(positionOrder)||positionOrder<1||positionOrder>1024)throw Error("Invalid finite validation order");
 const parities=[false,true,false,false,true,false,true,false,true,false,true,false];
 packet.cartesian.forEach((t,i)=>{checkTrace(t);if(t.sine!==parities[i])throw Error("Cartesian reflection parity changed");});
 for(const [t,odd] of [[packet.M,true],[packet.N,false],...packet.body.map((t,i)=>[t,!!(i%2)])]){
  checkTrace(t);if(t.sine!==odd||t.modes.some((k,i)=>k%2&&parse(t.coefficients[i]).n!==0n))throw Error("Original even-frequency field parity changed");
 }
 const oldE=uq(packet.posterior.frame),oldZ=uq(packet.posterior.position),Aerr=uq(packet.posterior.A),Berr=uq(packet.posterior.B);
 const r=interval(packet.radius_center,packet.radius_error),ri=reciprocalInterval(packet.radius_center,packet.radius_error),rp=interval(packet.radial_slope_center,packet.radial_slope_error);
 const M=toPoly(packet.M),N=toPoly(packet.N),body=packet.body.map(toPoly);
 const alpha=p.add(rp,body[2]),beta=p.sub(M,body[1]),gamma=p.add(p.mul(N,ri),body[0]);
 const selected=packet.cartesian.map((t,i)=>restriction(t,i<3?positionOrder:frameOrder,i%3));
 const f=selected.map(x=>toPoly(x.trace)),du=selected.map(x=>toPoly(differentiated(x.trace)));
 const XX=f.slice(0,3),AA=f.slice(3,6),TT=f.slice(6,9),NN=f.slice(9,12);
 const rhsA=vadd(vscale(alpha,TT),vscale(beta,NN));
 const rhsT=vadd(vscale(p.negate(alpha),AA),vscale(gamma,NN));
 const rhsN=vadd(vscale(p.negate(beta),AA),vscale(p.negate(gamma),TT));
 const residual=[...vsub(du.slice(3,6),rhsA),...vsub(du.slice(6,9),rhsT),...vsub(du.slice(9,12),rhsN)];
 const rho=vbound(residual),primitive=p.normUp(residual.map(primitiveBound));
 const deletedFrame=p.normUp(selected.slice(3).map(x=>x.removed)),deletedColumns=[0,1,2].map(j=>p.normUp(selected.slice(3+3*j,6+3*j).map(x=>x.removed)));
 const operatorHat=S+oldE+deletedFrame,sqrtTwo=p.normUp([S,S]),omegaHat=p.normUp([p.bound(alpha),p.bound(beta),p.bound(gamma)]),omegaTrue=omegaHat+Aerr;
 const coefficientForcing=prod(prod(operatorHat,sqrtTwo),Aerr);
 const directResidual=mulq(rho,L),primitiveResidual=prod(S+mulq(omegaTrue,L),primitive),residualCost=min(directResidual,primitiveResidual);
 const t0=selected.map(x=>atQuarter(x.trace,0)),ax=t0[3],az=t0[5],asq=ax.mul(ax).add(az.mul(az));
 const lower=sqrtFloor(asq.n*S*S/asq.d);if(lower<=0n)throw Error("Unpaid initial meridian direction");
 const aError=qa(asq.sub(ONE)).div(ONE.add(fromInt(lower))),tError=qa(t0[7].sub(ONE));
 const nError=fromInt(normQ([t0[9].sub(az),t0[11].add(ax)])).add(aError);
 const initial=normQ([aError,tError,nError]),quarter=uq(qa(atQuarter(selected[6].trace,1).add(ONE)));
 const D=initial+residualCost+mulq(coefficientForcing,L),rotation=D+quarter;
 const columnCut=D+rotation,frobeniusCut=D+prod(sqrtTwo,rotation);
 const columnOriginal=deletedColumns.map(x=>columnCut+x),frobeniusOriginal=frobeniusCut+deletedFrame,operatorOriginal=columnCut+deletedFrame;
 const vv=[body[3],p.add(r,body[4]),body[5]],velocity=vbound(vv);
 const positionRhs=vadd(vadd(vscale(vv[0],AA),vscale(vv[1],TT)),vscale(vv[2],NN));
 const positionResidual=vsub(du.slice(0,3),positionRhs),rhoX=vbound(positionResidual);
 const derivativeError=rhoX+prod(columnCut,velocity)+Berr;
 const xy=mulq(derivativeError,L),z=p.ceil(xy,2n);
 const deletedXY=p.normUp(selected.slice(0,2).map(x=>x.removed)),deletedZ=selected[2].removed;
 const centeredXY=xy+deletedXY,centeredZ=z+deletedZ,centeredPosition=p.normUp([centeredXY,centeredZ]);
 const meanZ=packet.cartesian[2].modes.reduce((acc,m,i)=>m===0?acc.add(parse(packet.cartesian[2].coefficients[i])):acc,ZERO);
 return {
  kind:"HELD10-TWO-AXIS-TERMINAL-BVP-v1",frame_order:frameOrder,position_order:positionOrder,
  body_frequency_max:Math.max(...packet.body.flatMap(t=>t.modes)),all_body_words_retained:true,quarter_length_upper:L.toString(),
  frame_residual_component_bounds:residual.map(x=>outputBound(p.bound(x))),
  frame_residual_component_rounding:residual.map(x=>outputBound(x.error)),
  frame_residual_frequency_max:Math.max(...residual.map(x=>x.order)),
  residual_frobenius:outputBound(rho),residual_primitive:outputBound(primitive),
  residual_integral_direct:outputBound(directResidual),residual_integral_primitive:outputBound(primitiveResidual),
  selected_residual_method:primitiveResidual<directResidual?"exact finite primitive plus skew transport":"direct integral",
  coefficient_forcing:outputBound(coefficientForcing),initial_orthogonalization:outputBound(initial),quarter_tangent_defect:outputBound(quarter),
  quarter_rotated_frame_bound:outputBound(D),rotation_operator_bound:outputBound(rotation),
  validation_frame_column_bound:outputBound(columnCut),validation_frame_frobenius_bound:outputBound(frobeniusCut),
  original_frame_column_bounds:columnOriginal.map(outputBound),original_frame_frobenius_bound:outputBound(frobeniusOriginal),original_frame_operator_bound:outputBound(operatorOriginal),
  validation_frame_removed_frobenius:outputBound(deletedFrame),validation_frame_removed_columns:deletedColumns.map(outputBound),
  original_reference_velocity_error:outputBound(derivativeError),position_residual:outputBound(rhoX),
  original_centered_horizontal_position_bound:outputBound(centeredXY),original_centered_vertical_position_bound:outputBound(centeredZ),original_centered_position_bound:outputBound(centeredPosition),
  finite_physical_vertical_mean:meanZ.toString(),true_physical_vertical_mean_interval:[meanZ.sub(fromInt(oldZ)).toString(),meanZ.add(fromInt(oldZ)).toString()],
  prior_frame_bound:outputBound(oldE),prior_position_bound:outputBound(oldZ),body_frame_posterior:outputBound(Aerr),body_position_posterior:outputBound(Berr),
  centered_position_definition:"(X_x,X_y,X_z-mean_u X_z) minus the original finite Cartesian trace with its own zero vertical Fourier coefficient removed",
  position_has_an_unfixed_vertical_mean:true,uniform_errors_are_C0_only:true,
  original_true_surface_unchanged:true,new_primal_solved:false,whole_shoulder_recomputed:false,closed_surface_complete:false
 };
}
function run(args){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),hash=b=>crypto.createHash("sha256").update(b).digest("hex");
 if(args.length!==3)throw Error("Expected PACKET EXPECTED_SHA OUTPUT");
 const [file,expected,out]=args,bytes=fs.readFileSync(file);if(hash(bytes)!==expected)throw Error("Different paid terminal packet");
 const packet=JSON.parse(bytes),id=packet.identity;
 const binding={field:"6955b1f150b1e90958d6662dd9a899f49f3006dd580b0ca9fc73d1acde7d59ac",curve:"bf5e0d8d767f1eb58a012865a5642cbbc1c88d9ca7d1906af3bbf25af4d7ecb9",joint:"d9c88bfcef4adaab04587444c735d307d2731e09f6ddf5343cbaba1340982d28",meridian:"79caf94fe8eba2a67d6298e702904b3a5fc9241f39d6ce3722d238a50dbd56b0",metric_manifest_sha256:"170d754670c131ba1b9456ee396d29ed3068dca22cce389355ebd5e1f444f4ea",frame_manifest_sha256:"8a9d30b2b2524e855a9e62d5bc4c89e4ae1c5265fa77edd5a80439842cbd7deb"};
 if(packet.version!=="HELD10-PAID-TERMINAL-PACKET-v1")throw Error("Unknown terminal packet");
 for(const [key,value]of Object.entries(binding))if(id[key]!==value)throw Error("Different original packet binding: "+key);
 const sources={"certified_signed_polynomial.cjs":"4461444a24cdcf6a2287c87144de30785e86302a47167714c3eec92dee38bb88","keep_macro_variable_anisotropy.cjs":"b6f37d71a83d829f3ec43900162c9ec7e4fef87608695bc6f51f639247553c0e"};
 for(const [name,want]of Object.entries(sources))if(hash(fs.readFileSync(path.join(__dirname,name)))!==want||id.sources[name]!==want)throw Error("Paid exact arithmetic source differs: "+name);
 const result={packet_sha256:expected,identity:id,source_sha256:hash(fs.readFileSync(__filename)),sources,results:[256,128].map(frameOrder=>evaluate(packet,{frameOrder,positionOrder:256}))};
 if(fs.existsSync(out))throw Error("Preserve existing angular posterior");
 fs.writeFileSync(out,JSON.stringify(result,null,2)+"\n");console.log(JSON.stringify(result));return result;
}
if(require.main===module)run(process.argv.slice(2));
module.exports={evaluate,run,toPoly,differentiated,restriction,atQuarter,primitiveBound,normQ};
