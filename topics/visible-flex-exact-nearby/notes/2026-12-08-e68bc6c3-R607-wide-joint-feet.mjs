/* Actual joint feet before resetting the explicit R607 family. */
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {alignedScalarRootPrices} from './2026-12-08-e68bc6c3-R603-aligned-scalar-root-prices.mjs';
const inputs={
  "2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs": "7f6bc48900087f2fd2fe174210849a15fe3d9ab9",
  "2026-12-08-e68bc6c3-R603-aligned-scalar-root-prices.mjs": "9f1d3793d5eb1d443408a3c80dab2aef8fb7bdeb",
  "2026-12-08-e68bc6c3-R603-moving-root-metric-jets-receipt.json": "1b778da80d3646a1760d19a44fb8441da44198bb",
  "2026-12-08-e68bc6c3-R603-two-sided-base-jets-receipt.json": "ff5d8b4b6f7ce820c9cbe075c5f9d8e601a64182",
  "2026-12-08-e68bc6c3-R603-root-alignment-shoulders-receipt.json": "6ed9cf56e9d2639f86874873c14ffa366a0cd95d",
  "2026-12-08-e68bc6c3-R603-middle-joint-velocity-receipt.json": "569fa28d5942cf2f63572d79d86074e3ce972545"
};
for(const [path,sha] of Object.entries(inputs)){
 const b=readFileSync(new URL(path,import.meta.url));
 if(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==sha)throw Error(path);
}
export function complexRootPrices(A,compute,roots,base,shoulders){
 const {I,U,add,sub,mul,div,sq,exp,toFloat,fromFloat}=A;
 const radius=I('.0072'),wide=I('.07158'),q=div(radius,wide),
  harnack=div(sub(U,q),add(U,q)),bernstein=exp(mul(I(300),radius)),
  data=JSON.parse(JSON.stringify(base));
 const names=['v','v_tau','v_tau_tau','p','p_tau','p_tau_tau','a','a_tau','a_tau_tau',
  'aa','aa_tau','aa_tau_tau','pa','pa_tau','pa_tau_tau','fullThird','fullThirdTheta','lowThird'];
 for(let side=0;side<2;side++){
  const s=data.sides[side],old=base.sides[side],wmin=I(side?'1.59269':'1.00195');
  for(const n of names)s[n]=toFloat(mul(fromFloat(old[n]),bernstein))[1];
  s.WLower=toFloat(mul(fromFloat(old.WLower),harnack))[0];
  s.minusCLower=toFloat(mul(fromFloat(old.minusCLower),harnack))[0];
  s.W=toFloat(div(fromFloat(old.W),harnack))[1];
  s.M=toFloat(div(add(fromFloat(s.pa),mul(fromFloat(s.u),fromFloat(s.a))),sq(wmin)))[1];
 }
 return {physicalXHalfWidth:'.0072',widePositiveHalfPlaneStrip:'.07158',
  originalMobiusDegree:96,largestUsedLinearDegree:98,lowMaterialDegree:46,
  inverseMobiusDerivativeUpper:'3',bernsteinFactor:toFloat(bernstein),
  harnackFactor:toFloat(harnack),complexBase:data.sides,
  rows:compute(A,roots,data,shoulders,{wFloor:['.50','.90'],cFloor:['.43','.39']})};
}
export function wideJointFootPrices(A,middle,root,base){
 const {I,U,Z,add,sub,mul,div,sq,sqrt,exp,toFloat,fromFloat}=A;
 const pos=x=>[0n,fromFloat(x)[1]],pu=x=>[0n,BigInt(x[1])],out=x=>({decimal:toFloat(x),q160:x.map(String)});
 const ko=div(mul(mul(mul(I(3),I("1.042496")),I("1.138")),exp(I(".006102"))),I(".739814705"));
 const kn=div(mul(mul(mul(I(3),I("1.042496")),I("1.621")),exp(I(".006102"))),I(".91952716"));
 const factor=div(kn,ko),q=div(I(".0072"),I(".07158")),har=div(sub(U,q),add(U,q));
 const qr=base.sides.map(s=>div(mul(div(fromFloat(s.C),har),fromFloat(s.w)),sqrt(mul(fromFloat(s.WLower),har))));
 const qw=qr.map(x=>mul(kn,x));if(qw.some(x=>x[1]>=I(30)[0]))throw Error("root Q weight");
 const first=middle.baseNorthFirst.map(x=>mul(pos(x),factor));
 const second=middle.baseNorthSecond.map(row=>row.map(x=>mul(pos(x),factor)));
 let density2=Z;
 for(const r of root.rows){const dt=I(r.zone==="platform"?".00008":".00006"),w=mul(I(30),dt),d=r.q160;
  const x=[pu(d.betaScalar),pu(d.betaEta),Z];
  const xx=[[pu(d.betaScalarScalar),pu(d.betaScalarEta),Z],[pu(d.betaScalarEta),pu(d.betaEtaEta),Z],[Z,Z,Z]];
  density2=add(density2,mul(dt,sq(mul(I(30),x[0]))));
  for(let i=0;i<3;i++){first[i]=add(first[i],mul(w,x[i]));for(let j=0;j<3;j++)second[i][j]=add(second[i][j],mul(w,xx[i][j]));}
 }
 const midDensity=mul(I("132.117959"),factor),rootDensity=sqrt(density2),density=add(midDensity,rootDensity);
 const cosh=x=>div(add(exp(x),exp(sub(Z,x))),I(2));
 const energy=(N,Y)=>{let c0=U,c1=Z;for(let j=1;j<=N;j++){const c=cosh(mul(I(3*j),I(".002352")));c0=add(c0,mul(I(2),sq(c)));c1=add(c1,mul(I(2*(3*j)**2),sq(c)));}
 const L=sqrt(mul(sq(sq(I("1.112"))),add(c1,mul(sq(I("4.42")),c0))));
 return {L,value:mul(L,I(Y))};};
 const low=energy(46,"1.267373e-12"),trial=energy(354,"1.345964e-13");
 const Ah=mul(mul(density,add(low.value,trial.value)),I("1.00001"));
 const eta=add(div(I("1.267373e-12"),I(16)),I("8.17148e-18"));
 const D=add(Ah,mul(first[1],eta));if(D[1]>=I(".000004")[0])throw Error("wide actual energy domain");
 const r=I(".0018"),r1=I(".00175"),r0=I(".0016"),delta=sub(r1,r0),Db=I(".000008");
 const future=add(U,div(Db,sub(sub(r,Db),r1)));if(future[1]>=I("1.2")[0])throw Error("future derivative");
 const F=I("1.2"),Ve=mul(F,first[1]),Vh=I("6e-9"),es=I("1.00001e-6");
 const Kh=I(".00002"),Ke=I("2000000"),Khh=I(".14");
 const mixedFlow=add(mul(mul(F,second[0][1]),es),div(add(mul(Ah,Ve),mul(first[1],Vh)),delta));
 const mixed=add(mul(I("1.00004"),mixedFlow),add(add(mul(Kh,Ve),mul(Ke,Vh)),mul(Khh,mul(Vh,Ve))));
 const metricFlow=add(mul(F,second[1][1]),div(mul(I(2),mul(first[1],Ve)),delta));
 const metricHessian=add(mul(I("1.00004"),metricFlow),add(mul(I(2),mul(Ke,Ve)),mul(Khh,sq(Ve))));
 const mixedCost=mul(mixed,eta),metricCost=div(mul(metricHessian,sq(eta)),I(2));
 const body=mul(add(I("7.534570e-11"),I("1.753185e-11")),I("1.00001"));
 const fixedQ=mul(I("2.416279e-11"),I("1.00004"));
 const trialEtaFirst=mul(I("284.231861"),I("8.17148e-18"));
 const full=add(add(add(body,fixedQ),trialEtaFirst),add(mixedCost,metricCost));
 const values={kn,factor,midDensity,rootDensity,density,lowL:low.L,trialL:trial.L,Ah,eta,D,future,Ve,Vh,mixed,mixedCost,metricHessian,metricCost,body,fixedQ,trialEtaFirst,perFoot:full,returnError:mul(I(2),full)};
 return{radius:".0072",reference:".0018",response:".00175",commonSouth:".0016",rootWeights:qw.map(out),
  first:first.map(out),second:second.map(r=>r.map(out)),prices:Object.fromEntries(Object.entries(values).map(([k,v])=>[k,out(v)])),
  scope:"actual explicit family at the original R596 parameter: full scalar, amplitude, moving endpoints, and affine labels; no phase reset included"};
}
if(process.argv[1]?.endsWith('2026-12-08-e68bc6c3-R607-wide-joint-feet.mjs')){
 const read=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
 const base=read('2026-12-08-e68bc6c3-R603-two-sided-base-jets-receipt.json');
 const root=complexRootPrices(A,alignedScalarRootPrices,
  read('2026-12-08-e68bc6c3-R603-moving-root-metric-jets-receipt.json'),base,
  read('2026-12-08-e68bc6c3-R603-root-alignment-shoulders-receipt.json').rows);
 const feet=wideJointFootPrices(A,read('2026-12-08-e68bc6c3-R603-middle-joint-velocity-receipt.json'),root,base);
 if(feet.prices.returnError.decimal[1]>=2.65e-10)throw Error('actual return gate');
 const output=JSON.stringify({inputs,root,feet},null,2)+'\n';
 if(process.argv[2])writeFileSync(process.argv[2],output);else console.log(output);
}
