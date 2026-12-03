"use strict";
/* Exact closed-form checks for explicit jets with C0 posterior errors. */
const u=require("./uniform_shoulder_terminal_jets.cjs");
const fr=require("./common_finite_collar_frenet.cjs"),dev=require("./certified_developable_terminal_series.cjs");
const q=fr.q,SCALE=dev.SCALE,parse=u.parse;
const cf=(co,sine=false,mode=1)=>({modes:[mode],coefficients:[co],sine});
const zero=()=>cf("0/1",false,0),constant=x=>cf(x,false,0);
const series=(a,b)=>({modes:[0,1],coefficients:[a,b],sine:false});
const raw={R_hex:"0x1.0000000000000p-2",W_hex:"0x1.8000000000000p-1",odd:[1],even:[],x_odd_cos_hex:["0x1.0000000000000p+0"],y_odd_sin_hex:["0x1.0000000000000p+0"],z_even_cos_hex:[],z_mean_hex:"0x0.0000000000000p+0"};
function posteriorZero(){return Object.fromEntries(["frame","position","A","B","Au","Bu"].map(k=>[k,"0/1"]));}
function circleInput(){
 return {chart_inactive:true,rpp_exact_zero:true,radius_center:"3/8",radius_error:"0/1",radial_slope_center:"-4/5",radial_slope_error:"0/1",M:zero(),N:constant("-9/40"),body:Array.from({length:6},zero),posterior:posteriorZero(),
 cartesian:[cf("3/8"),cf("3/8",true),constant("-3/32"),cf("-4/5"),cf("-4/5",true),constant("3/5"),cf("-1/1",true),cf("1/1"),zero(),cf("3/5"),cf("3/5",true),constant("4/5")]};
}
function nonzeroInput(){
 // A_u=3T/5+4n/5, T_u=-3A/5, n_u=-4A/5.
 // These frames come from an explicit unit-speed matrix rotation.
 return {chart_inactive:true,rpp_exact_zero:true,radius_center:"5/8",radius_error:"0/1",radial_slope_center:"-4/5",radial_slope_error:"0/1",M:constant("2/7"),N:constant("-3/11"),
 body:[constant("24/55"),constant("-18/35"),constant("7/5"),zero(),constant("-9/40"),constant("8/15")],posterior:posteriorZero(),
 cartesian:[cf("2/5",true),cf("8/15",true),cf("2/3"),cf("3/5",true),cf("4/5",true),cf("1/1"),series("16/25","9/25"),series("-12/25","12/25"),cf("-3/5",true),series("-12/25","12/25"),series("9/25","16/25"),cf("-4/5",true)]};
}
function point(a,quarter){
 let n=0n;const abs=x=>x<0n?-x:x;
 for(let k=-dev.LIMIT;k<=dev.LIMIT;k++){const j=((quarter*k)%4+4)%4,c=[1n,0n,-1n,0n][j],s=[0n,1n,0n,-1n][j];n+=a.re[k+dev.LIMIT]*c-a.im[k+dev.LIMIT]*s;}
 return [q(n-a.err,SCALE),q(n+a.err,SCALE)];
}
function trigInterval(x,sine){
 let term=sine?x:q(1),sum=q(0);
 for(let j=0;j<40;j++){sum=sum.add(j%2?term.neg():term);term=term.mul(x).mul(x).div(q(sine?(2*j+2)*(2*j+3):(2*j+1)*(2*j+2)));}
 // The first omitted term is positive; these are decreasing alternating series.
 return dev.intervalScalar(sum.add(term.div(q(2))),term.div(q(2)));
}
function run(){
 let checks=0,maxExactReference=0;const requireTrue=(x,s)=>{checks++;if(!x)throw Error(s);};
 const target=dev.terminalSeries(raw,"3/8"),input=circleInput(),circle=u.posteriorSixJetBundles(input,target),proj=u.projectDifferenceBundles(circle,target);
 for(const row of proj.bounds)for(const key of ["ambient","normal_scalar","normal_vector","tangent_vector"])for(const x of row[key])requireTrue(parse(x).cmp(q(1,10n**30n))<0,"Exact circle terminal comparison");
 const nz=nonzeroInput(),nt=dev.terminalSeries(raw,"5/8"),actual=u.posteriorSixJetBundles(nz,nt);
 for(let j=0;j<3;j++)for(let d=0;d<3;d++)for(let ax=0;ax<3;ax++){
  const trace=nz.cartesian[(j===0?0:j===1?3:9)+ax],f=fr.polynomial(trace.modes,trace.coefficients.map(parse),trace.sine,d),expected=j===2?f.scale(q(-44,147)):f;
  const difference=actual.bundles[j][d][ax].sub(u.fromWeighted(expected)).bound();maxExactReference=Math.max(maxExactReference,difference.num());
  requireTrue(difference.cmp(q(1,10n**29n))<0,"Nonzero M/e/v closed rotation reference "+[j,d,ax]);
 }
 // A true constant angular shift of the circle has frame Frobenius error
 // <=sqrt(2)*delta<2delta and position error<=r*delta. Its angular derivatives
 // must be enclosed without differentiating either of those C0 constants.
 const delta=q(1,1024),shifted=circleInput();shifted.posterior.frame=delta.mul(q(2)).toString();shifted.posterior.position=delta.mul(q(3,8)).toString();
 const noisy=u.posteriorSixJetBundles(shifted,target),cos=trigInterval(delta,false),sin=trigInterval(delta,true);
 const C=fr.polynomial([1],[q(1)],false).mul(cos).sub(fr.polynomial([1],[q(1)],true).mul(sin)),T=fr.polynomial([1],[q(1)],true).mul(cos).add(fr.polynomial([1],[q(1)],false).mul(sin));
 const derivative=(cosine,d)=>d===0?(cosine?C:T):d===1?(cosine?T.neg():C):(cosine?C.neg():T.neg());
 for(let j=0;j<3;j++)for(let d=0;d<3;d++){
  let expected;
  if(j===0)expected=[derivative(true,d).scale(q(3,8)),derivative(false,d).scale(q(3,8)),dev.scalar(d?q(0):q(-3,32))];
  else if(j===1)expected=[derivative(true,d).scale(q(-4,5)),derivative(false,d).scale(q(-4,5)),dev.scalar(d?q(0):q(3,5))];
  else expected=Array.from({length:3},()=>dev.scalar(q(0)));
  for(let ax=0;ax<3;ax++)for(let k=0;k<4;k++){
   const got=point(noisy.bundles[j][d][ax].value,k),want=point(expected[ax],k);
   requireTrue(got[0].cmp(want[0])<=0&&got[1].cmp(want[1])>=0,"True shifted circle must lie in posterior enclosure "+[j,d,ax,k]);
  }
 }
 const c0=u.fromWeighted(dev.scalar(q(0))).addSup(q(1,100));let rejected=0;
 for(const act of [
  ()=>u.weightedDerivativeToUniform(c0.value,1),
  ()=>u.fromWeighted(c0.value),
  ()=>u.weightedDerivativeToUniform(dev.scalar(q(1)),3),
  ()=>u.posteriorSixJetBundles({...input,chart_inactive:false},target),
  ()=>u.posteriorSixJetBundles({...input,rpp_exact_zero:false},target),
  ()=>u.posteriorSixJetBundles({...input,posterior:{...input.posterior,B:"-1/10"}},target)
 ]){
  let bad=false;try{act();}catch{bad=true;}requireTrue(bad,"Invalid semantic or physical input was accepted");rejected++;
 }
 return {checks,exact_circle_projection_rows:3,nonzero_M_e_v_reference_components:27,maximum_exact_reference_enclosure:maxExactReference,shifted_circle_C0_only_checks:108,rejected_inputs:rejected,actual_bf5e_endpoint_certificate:false};
}
if(require.main===module)process.stdout.write(JSON.stringify(run())+"\n");
module.exports={run,circleInput,nonzeroInput,raw};
