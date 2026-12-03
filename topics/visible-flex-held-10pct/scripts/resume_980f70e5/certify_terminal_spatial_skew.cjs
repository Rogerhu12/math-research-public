"use strict";
/*
 * Direction-preserving terminal posterior for D=F_true Fhat^T.
 * All identities are exact. The old operator bound only pays quadratic
 * remainders. No actual frame or surface is rotated or changed.
 */
const p=require("./certified_signed_polynomial.cjs"),bvp=require("./certify_terminal_angular_bvp.cjs"),old=require("./refine_terminal_angular_bvp.cjs"),{Q}=require("./keep_macro_variable_anisotropy.cjs");
const S=p.SCALE,q=(n,d=1n)=>new Q(BigInt(n),BigInt(d)),parse=x=>x instanceof Q?x:new Q(...String(x).split("/")),L=q(11,7),ZERO=q(0),ONE=q(1),HALF=q(1,2);
const up=x=>{x=parse(x);if(x.n<0n)throw Error("Negative error");return p.ceil(x.n*S,x.d);},prod=p.productUp,mulq=(a,b)=>p.ceil(a*b.n,b.d),max=(a,b)=>a>b?a:b,min=(a,b)=>a<b?a:b;
function sqrtUp(n){if(n<0n)throw Error("Negative square");if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)/2n;if(y>=x)return x*x===n?x:x+1n;x=y;}}
const vecAdd=(a,b)=>a.map((x,i)=>p.add(x,b[i])),vecSub=(a,b)=>a.map((x,i)=>p.sub(x,b[i])),scale=(a,v)=>v.map(x=>p.mul(a,x));
const cross=(a,b)=>[p.sub(p.mul(a[1],b[2]),p.mul(a[2],b[1])),p.sub(p.mul(a[2],b[0]),p.mul(a[0],b[2])),p.sub(p.mul(a[0],b[1]),p.mul(a[1],b[0]))];
function norm(v){const independent=p.normUp(v.map(p.bound)),squared=v.map(x=>p.mul(x,x)).reduce(p.add),r=p.range(squared)[1];return min(independent,sqrtUp(max(0n,r)*S));}
const out=x=>({integer:x.toString(),scale_bits:240,decimal_upper:p.decimalUp(x,24)});
function interval(center,error){center=parse(center);error=parse(error);const z=p.rational(center.n,center.d);return new p.Poly(0,0,0,z.a,z.error+up(error));}
function inverse(center,error){center=parse(center);error=parse(error);const lo=center.sub(error),hi=center.add(error);if(lo.n<=0n)throw Error("Nonpositive original radius");const a=ONE.div(hi),b=ONE.div(lo);return interval(a.add(b).mul(HALF),b.sub(a).mul(HALF));}
function spatialPrimitive(a,coordinate){
 if(a.degree!==0||coordinate<2&&a.a[a.order]!==0n)throw Error("Unexpected spatial skew mean");
 const parity=1-a.parity,wanted=coordinate===2?0:1,words=Array.from({length:2*a.order+1},()=>ZERO);
 for(let k=-a.order;k<=a.order;k++)if(k)words[k+a.order]=q(BigInt(a.parity?1:-1)*a.a[k+a.order],S*BigInt(k));
 if(parity!==(coordinate===1?0:1)||words.some((x,i)=>Math.abs(i-a.order)%2!==wanted&&x.n!==0n))throw Error("Spatial skew reflection changed");
 // Only the z constant is absent from this primitive. Its exact cancellation
 // follows from both actual endpoint conditions w_z(0)=w_z(pi/2)=0.
 return p.fromRationals(0,a.order,parity,words.map(x=>[x.n,x.d]));
}
function evaluate(packet,paidBvp,paidRefined){
 if(packet.chart_inactive!==true||packet.rpp_exact_zero!==true||paidBvp.frame_order!==paidRefined.frame_order||paidBvp.position_order!==256)throw Error("Different original endpoint validation");
 const order=paidBvp.frame_order,sel=packet.cartesian.map((t,i)=>bvp.restriction(t,i<3?256:order,i%3));
 const values=sel.map(x=>bvp.toPoly(x.trace)),du=sel.map(x=>bvp.toPoly(bvp.differentiated(x.trace)));
 const body=packet.body.map(bvp.toPoly),r=interval(packet.radius_center,packet.radius_error),ri=inverse(packet.radius_center,packet.radius_error),rp=interval(packet.radial_slope_center,packet.radial_slope_error),M=bvp.toPoly(packet.M),N=bvp.toPoly(packet.N);
 const alpha=p.add(rp,body[2]),beta=p.sub(M,body[1]),gamma=p.add(p.mul(N,ri),body[0]),AA=values.slice(3,6),TT=values.slice(6,9),NN=values.slice(9,12);
 const rhoColumns=[
  vecSub(du.slice(3,6),vecAdd(scale(alpha,TT),scale(beta,NN))),
  vecSub(du.slice(6,9),vecAdd(scale(p.negate(alpha),AA),scale(gamma,NN))),
  vecSub(du.slice(9,12),vecAdd(scale(p.negate(beta),AA),scale(p.negate(gamma),TT)))
 ];
 const rhoF=p.normUp(rhoColumns.flat().map(p.bound));
 if(rhoF.toString()!==paidBvp.residual_frobenius.integer)throw Error("Original finite frame residual changed");
 const F=[0,1,2].map(i=>[AA[i],TT[i],NN[i]]),rho=[0,1,2].map(i=>rhoColumns.map(v=>v[i]));
 const dot=(a,b)=>a.map((x,i)=>p.mul(x,b[i])).reduce(p.add);
 const G=F.map((row,i)=>F.map((other,j)=>p.sub(dot(row,other),p.integer(i===j?1:0))));
 const gram=p.normUp(G.flat().map(p.bound));
 const J=F.map(row=>rho.map(other=>dot(row,other)));
 const half=p.rational(1n,2n),k=[p.mul(half,p.sub(J[2][1],J[1][2])),p.mul(half,p.sub(J[0][2],J[2][0])),p.mul(half,p.sub(J[1][0],J[0][1]))];
 const K=k.map(spatialPrimitive),kRemainder=p.normUp(k.map(x=>x.error)),knownSkew=norm(K);
 const E=BigInt(paidRefined.validation_frame_operator_bound.integer),A=up(packet.posterior.A),B=up(packet.posterior.B),H=S+E;
 if(E>=S)throw Error("Old actual operator bound does not prove invertibility");
 if(A.toString()!==paidBvp.body_frame_posterior.integer||B.toString()!==paidBvp.body_position_posterior.integer)throw Error("Different body posterior");
 const forcing=prod(prod(H,H),A)+prod(E,prod(H,A)+rhoF)+kRemainder;
 const meanZ=p.abs(k[2].a[k[2].order]);
 if(meanZ>forcing)throw Error("The exact two-axis z compatibility is not paid");
 const w=knownSkew+mulq(forcing,L),inv=p.quotientUp(S,S-E),quadratic=prod(E,E),symmetric=p.ceil(gram+quadratic,2n);
 const newCut=prod(w+symmetric,inv),bestCut=min(E,newCut),removed=p.normUp(sel.slice(3).map(x=>x.removed)),newOriginal=newCut+removed,bestOriginal=bestCut+removed;
 const vv=[body[3],p.add(r,body[4]),body[5]],velocity=p.normUp(vv.map(p.bound));
 const U=vecAdd(vecAdd(scale(vv[0],AA),scale(vv[1],TT)),scale(vv[2],NN)),rhoX=vecSub(du.slice(0,3),U);
 if(p.normUp(rhoX.map(p.bound)).toString()!==paidBvp.position_residual.integer)throw Error("Original finite position residual changed");
 const knownDerivative=vecSub(cross(K,U),rhoX),positionPrimitive=knownDerivative.map(old.finitePrimitive);
 const knownXY=norm(positionPrimitive.slice(0,2)),knownZ=p.bound(positionPrimitive[2]),finiteRemainder=p.normUp(knownDerivative.map(x=>x.error));
 const geometryRemainder=prod(prod(prod(w,gram)+symmetric,inv),velocity),rest=B+geometryRemainder+finiteRemainder;
 const speedXY=norm(U.slice(0,2)),speedZ=p.bound(U[2]),L2=L.mul(L);
 const horizontalShape=mulq(prod(forcing,p.ceil(speedXY,3n)+speedZ),L2),verticalShape=p.ceil(mulq(prod(forcing,speedXY),L2),2n);
 const deletedXY=p.normUp(sel.slice(0,2).map(x=>x.removed)),deletedZ=sel[2].removed;
 const horizontal=knownXY+horizontalShape+mulq(rest,L)+deletedXY,vertical=knownZ+verticalShape+p.ceil(mulq(rest,L),2n)+deletedZ,position=p.normUp([horizontal,vertical]);
 const t0=bvp.atQuarter(sel[7].trace,0).sub(ONE),tq=bvp.atQuarter(sel[6].trace,1).add(ONE);
 return {
  kind:"HELD10-SPATIAL-SKEW-TWO-AXIS-v1",frame_order:order,position_order:256,body_frequency_max:paidBvp.body_frequency_max,all_body_words_retained:true,
  original_frame_residual_reconstructed_and_equal:true,old_validation_frame_operator_bound:paidRefined.validation_frame_operator_bound,
  finite_frame_gram_frobenius:out(gram),finite_axis_tangent_normalization_defects:[out(up(t0.n<0n?t0.neg():t0)),out(up(tq.n<0n?tq.neg():tq))],
  exact_skew_axis_zero_conditions:["w_x(0)=0","w_z(0)=0","w_y(pi/2)=0","w_z(pi/2)=0"],
  known_spatial_skew_primitive:out(knownSkew),spatial_skew_primitive_max_frequency:Math.max(...K.map(x=>x.order)),known_z_forcing_mean_absolute:out(meanZ),unknown_spatial_skew_forcing:out(forcing),
  actual_spatial_skew_vector:out(w),symmetric_D_minus_Gram_bound:out(symmetric),new_validation_frame_operator_bound:out(newCut),
  original_frame_operator_bound:out(newOriginal),best_original_frame_operator_bound:out(bestOriginal),
  exact_position_primitive_horizontal:out(knownXY),exact_position_primitive_vertical:out(knownZ),horizontal_velocity:out(speedXY),vertical_velocity:out(speedZ),
  position_quadratic_and_gram_remainder:out(geometryRemainder),position_finite_arithmetic_remainder:out(finiteRemainder),
  horizontal_directional_skew_fee:out(horizontalShape),vertical_directional_skew_fee:out(verticalShape),
  original_centered_horizontal_position_bound:out(horizontal),original_centered_vertical_position_bound:out(vertical),original_centered_position_bound:out(position),
  finite_physical_vertical_mean:paidRefined.finite_physical_vertical_mean,true_physical_vertical_mean_interval:paidRefined.true_physical_vertical_mean_interval,
  centered_position_definition:paidRefined.centered_position_definition,position_has_an_unfixed_vertical_mean:true,uniform_errors_are_C0_only:true,
  finite_reference_projection_paid:true,actual_surface_was_not_rotated:true,original_true_surface_unchanged:true,new_primal_solved:false,whole_shoulder_recomputed:false,closed_surface_complete:false
 };
}
function run(args){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),hash=b=>crypto.createHash("sha256").update(b).digest("hex");
 if(args.length!==7)throw Error("Expected PACKET SHA BVP SHA REFINED SHA OUT");
 const [packetFile,packetSHA,bvpFile,bvpSHA,refinedFile,refinedSHA,outfile]=args,bytes=[packetFile,bvpFile,refinedFile].map(f=>fs.readFileSync(f));
 if(bytes.some((b,i)=>hash(b)!==[packetSHA,bvpSHA,refinedSHA][i]))throw Error("Changed paid original terminal inputs");
 const [packet,paid,refined]=bytes.map(b=>JSON.parse(b));
 if(packetSHA!=="7d1b961ce1f08d5494f16c961d19121a7f1e15a074b183ac360c8676fbbdc0cc"||paid.packet_sha256!==packetSHA||refined.packet_sha256!==packetSHA||refined.paid_bvp_sha256!==bvpSHA||JSON.stringify(paid.identity)!==JSON.stringify(packet.identity)||JSON.stringify(refined.identity)!==JSON.stringify(packet.identity))throw Error("Different same-field posterior identities");
 const sources={"certify_terminal_angular_bvp.cjs":"7f88ae453886dbf056b8f568c968273d1425a222c0a8e38c69ce002a4cf51a9b","refine_terminal_angular_bvp.cjs":"142850ac958dc8cc414414d69c26975edbbaf7e2ce7b5583265b52ea0f7380a4","certified_signed_polynomial.cjs":"4461444a24cdcf6a2287c87144de30785e86302a47167714c3eec92dee38bb88","keep_macro_variable_anisotropy.cjs":"b6f37d71a83d829f3ec43900162c9ec7e4fef87608695bc6f51f639247553c0e"};
 for(const [name,want]of Object.entries(sources))if(hash(fs.readFileSync(path.join(__dirname,name)))!==want)throw Error("Different scientific source: "+name);
 if(paid.source_sha256!==sources["certify_terminal_angular_bvp.cjs"]||refined.source_sha256!==sources["refine_terminal_angular_bvp.cjs"])throw Error("Changed parent posterior source");
 const result={packet_sha256:packetSHA,paid_bvp_sha256:bvpSHA,paid_refinement_sha256:refinedSHA,identity:packet.identity,sources,source_sha256:hash(fs.readFileSync(__filename)),
  results:paid.results.map(x=>{const r=refined.results.find(z=>z.frame_order===x.frame_order);if(!r)throw Error("Missing paired validation");return evaluate(packet,x,r);})};
 if(fs.existsSync(outfile))throw Error("Preserve existing skew result");fs.writeFileSync(outfile,JSON.stringify(result,null,2)+"\n");console.log(JSON.stringify(result));return result;
}
if(require.main===module)run(process.argv.slice(2));
module.exports={evaluate,spatialPrimitive,cross,norm,run};
