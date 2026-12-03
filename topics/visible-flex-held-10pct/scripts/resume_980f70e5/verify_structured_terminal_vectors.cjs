"use strict";
/* Independent exact matrix identities at a nonzero-M terminal point.
 * Checks local vector perturbation estimates, not an actual shoulder. */
const fr=require("./common_finite_collar_frenet.cjs"),dev=require("./certified_developable_terminal_series.cjs"),u=require("./uniform_shoulder_terminal_jets.cjs"),v=require("./structured_uniform_terminal_jets.cjs");
const seed=require("./verify_uniform_shoulder_terminal_jets.cjs"),q=fr.q,parse=u.parse;
const zero=()=>q(0),sum=a=>a.reduce((s,x)=>s.add(x),zero()),add=(a,b)=>a.map((x,i)=>x.add(b[i])),scale=(a,c)=>a.map(x=>x.mul(c));
const matvec=(M,x)=>M.map(row=>sum(row.map((a,j)=>a.mul(x[j]))));
const mm=(A,B)=>A.map(row=>B[0].map((_,j)=>sum(row.map((x,k)=>x.mul(B[k][j])))));
const ma=(A,B)=>A.map((row,i)=>add(row,B[i]));
function point(trace,derivative=0){
 return sum(trace.modes.map((k,i)=>{const c=parse(trace.coefficients[i]);if(!derivative)return trace.sine?zero():c;return trace.sine?c.mul(q(k)):zero();}));
}
function center(value){return sum(value.value.re.map(x=>q(x,dev.SCALE)));}
function run(){
 const original=seed.nonzeroInput(),target=dev.terminalSeries(seed.raw,"5/8"),Fhat=Array.from({length:3},(_,a)=>[3,6,9].map(j=>point(original.cartesian[j+a]))),Xhat=original.cartesian.slice(0,3).map(x=>point(x));
 const baseBody=original.body.map(x=>point(x)),r=q(5,8),rp=q(-4,5),M=q(2,7),N=q(-3,11),L=M.mul(M).div(N);
 const e1=[q(1),zero(),zero()],e3=[zero(),zero(),q(1)];
 let checks=0;
 for(const active of ["frame","position","A","B","Au","Bu","all"]){
  const on=k=>active==="all"||active===k;
  const t=on("frame")?q(1,10000):zero(),ct=q(1).sub(t.pow(2)).div(q(1).add(t.pow(2))),st=t.mul(q(2)).div(q(1).add(t.pow(2)));
  const rotation=[[ct,st.neg(),zero()],[st,ct,zero()],[zero(),zero(),q(1)]],F=mm(rotation,Fhat);
  const de=on("A")?[q(3,500),q(4,500),zero()]:[zero(),zero(),zero()];
  const deu=on("Au")?[zero(),q(3,250),q(4,250)]:[zero(),zero(),zero()];
  const dv=on("B")?[q(1,100),q(2,100),q(2,100)]:[zero(),zero(),zero()];
  const dvu=on("Bu")?[q(1,25),zero(),zero()]:[zero(),zero(),zero()];
  const dX=on("position")?[q(3,10000),q(4,10000),zero()]:[zero(),zero(),zero()];
  const e=add(baseBody.slice(0,3),de),w=add([baseBody[3],r.add(baseBody[4]),baseBody[5]],dv);
  const alpha=rp.add(e[2]),beta=M.sub(e[1]),gamma=N.div(r).add(e[0]);
  const O=[[zero(),alpha.neg(),beta.neg()],[alpha,zero(),gamma.neg()],[beta,gamma,zero()]];
  const Ou=[[zero(),deu[2].neg(),deu[1]],[deu[2],zero(),deu[0].neg()],[deu[1].neg(),deu[0],zero()]],Q=ma(mm(O,O),Ou);
  const truth=[
   [add(Xhat,dX),matvec(F,w),matvec(F,add(matvec(O,w),dvu))],
   [matvec(F,e1),matvec(F,matvec(O,e1)),matvec(F,matvec(Q,e1))],
   [scale(matvec(F,e3),L),scale(matvec(F,matvec(O,e3)),L),scale(matvec(F,matvec(Q,e3)),L)]
  ];
  const input={...original,posterior:{frame:t.mul(q(2)).toString(),position:(on("position")?q(1,2000):zero()).toString(),A:(on("A")?q(1,100):zero()).toString(),B:(on("B")?q(3,100):zero()).toString(),Au:(on("Au")?q(1,50):zero()).toString(),Bu:(on("Bu")?q(1,25):zero()).toString()}};
  const result=v.posteriorSixJetBundles(input,target);
  for(let j=0;j<3;j++)for(let d=0;d<3;d++){
   const row=result.bundles[j][d],difference=truth[j][d].map((x,k)=>x.sub(center(row[k]))),error=u.sqrtUp(sum(difference.map(x=>x.pow(2))));
   const paid=parse(result.posterior_vectors[j][d]).add(u.vectorError(row));
   if(error.cmp(paid)>0)throw Error("Exact matrix perturbation missed "+[active,j,d,error.toString(),paid.toString()]);
   checks++;
  }
 }
 const simple=seed.circleInput(),circle=dev.terminalSeries(seed.raw,"3/8");
 const base=v.posteriorSixJetBundles(simple,circle),projected=u.projectDifferenceBundles(base,circle);
 for(const row of projected.bounds)for(const x of row.ambient){if(parse(x).cmp(q(1,10n**29n))>0)throw Error("Exact circle was changed");checks++;}
 for(const [key,j]of [["position",0],["frame",1]]){const input={...simple,posterior:{...simple.posterior,[key]:"1/1000"}},z=v.posteriorSixJetBundles(input,circle),p=u.projectDifferenceBundles(z,circle);if(parse(p.bounds[j].ambient[0]).cmp(q(1,1000))<0)throw Error("Ambient output omitted the whole-vector posterior");checks++;}
 let rejected=0;
 for(const change of [x=>x.posterior_vectors[0][0]="-1/1",x=>x.posterior_vectors[1]=["0/1"]]){
  const z=v.posteriorSixJetBundles(simple,circle);change(z);let bad=false;try{u.projectDifferenceBundles(z,circle);}catch{bad=true;}if(!bad)throw Error("Invalid vector posterior accepted");rejected++;
 }
 return {exact_nonzero_matrix_vector_checks:63,exact_circle_checks:9,invalid_vector_posteriors_rejected:rejected,checks,actual_shoulder_certificate:false};
}
module.exports={run};
if(require.main===module)process.stdout.write(JSON.stringify(run())+"\n");
