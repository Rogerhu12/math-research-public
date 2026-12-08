import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function lowerMixedP46Caps(A,input){

const once=(s,a,b)=>{if(s.split(a).length!==2)throw Error("specialization: "+a);return s.replace(a,b);};
const names=["I","U","Z","add","sub","mul","div","sq","sqrt","exp","log","scale","toFloat"];
const {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat}=A;
const get=n=>input[n],cuts=[16384,24576,32768,49152,65536,131072,1048576,8388608,67108864],Hnum=4398046511104;
const capSource=get("2026-12-08-e68bc6c3-R593-forty-seven-complete-caps.mjs");
const marker="export function completeP46Caps(A,input){";
let b=capSource.slice(capSource.indexOf(marker)+marker.length,capSource.indexOf("\n}\nconst manifest="));
b=once(b,"const powers=[30,32,36,40,42,46,48],Js=powers.map(p=>2**p);","const Js=input.cuts;");
b=once(b,"for(const power of powers)for(let side=0;side<2;side++){","for(const J of Js)for(let side=0;side<2;side++){\n const power=Number.isInteger(Math.log2(J))?Math.log2(J):null;");
b=once(b,'const name=side?"north":"south",J=2**power,fm=','const name=side?"north":"south",fm=');
b=b.replaceAll("J:String(1n<<BigInt(power))","J:String(J)");
b=once(b,"const sums=powers.map(power=>{const r=rows.filter(x=>x.power===power),s=","const sums=Js.map(J=>{const power=Number.isInteger(Math.log2(J))?Math.log2(J):null,r=rows.filter(x=>x.J===String(J)),s=");
b=once(b,"wholeGates:whole.gates,rows,sums};","wholeGates:whole.gates,rows,sums,cached:{whole,form,radial,principal},specialized:{w,f,r,p,c}};");
const base={
 summary:JSON.parse(get("2026-12-08-e68bc6c3-R593-forty-seven-positive-form-summary.json")),
 roots:JSON.parse(get("2026-12-08-e68bc6c3-R593-forty-seven-cap-inputs.json")),
 wholeSource:get("2026-12-07-e68bc6c3-R557-nonlinear-whole-first-prices.mjs"),
 formSource:get("2026-12-07-e68bc6c3-R557-second-derivative-finite-leakage.mjs"),
 radialSource:get("2026-12-07-e68bc6c3-R557-nonlinear-radial-in-label-fourier.mjs"),
 conformalSource:get("2026-12-07-e68bc6c3-R551-current-conformal-prices.mjs"),cuts
},lower=Function("A","input",b)(A,base),turns=base.roots;
let ht=get("2026-12-07-e68bc6c3-R557-high-derivative-finite-leakage.mjs");
ht=ht.slice(ht.indexOf("const pw="),ht.indexOf("export function priceHighDerivativeRadial"));
ht=once(ht,"I(c.side==='south'?'7224.063':'4010.974')","I(c.C)");
ht=once(ht,"I('2.4')","I('1.671')");ht=once(ht,"I('.0049')","I('.00384893')");
const helpers=Function(...names,ht+"\nreturn {blockBound,coefficientRows};")(...names.map(k=>A[k]));
let st=get("2026-12-07-e68bc6c3-R557-finite-spectral-annuli.mjs");
st=st.slice(st.indexOf("function splitFiniteRadial("),st.indexOf("export function finiteRadialAnnuli"));
const split=Function(...names,"blockBound","coefficientRows",st+"\nreturn splitFiniteRadial;")(...names.map(k=>A[k]),helpers.blockBound,helpers.coefficientRows);
let pt=get("2026-12-07-e68bc6c3-R557-three-lines-complete-caps.mjs");
pt=pt.slice(pt.indexOf("export function threeLinePotentialJets"),pt.indexOf("export function threeLineCompleteCaps")).replace(/^export /gm,"");
const potential=Function(...names,pt+"\nreturn threeLinePotentialJets;")(...names.map(k=>A[k]));
const raw=Function(...names,lower.specialized.r+"\nreturn {currentRadialParameters,actualRadialTail};")(...names.map(k=>A[k]));
const pars=raw.currentRadialParameters.map((c,i)=>({...c,C:i?"5030.869329":"8447.420631"}));
const wider=[
 {side:0,A:".0054769006463739",V:"1.136446",R:".414353"},
 {side:0,A:".0095844025531652",V:"1.303991",R:".417977"},
 {side:0,A:".0102689713820609",V:"1.364696",R:".418558"},
 {side:1,A:".0008546953877178",V:"67.731520",R:"3.230858"}
];
const northTable=[[512,"76.870012767"],[768,"48.279000000"],[1024,"20.111229282"],[1280,"9.369556649"],[1536,"3.895190683"],[1792,"1.613457084"],[2048,".708976016"],[2304,".366788576"],[2560,".238910395"],[2816,".189133236"],[3072,".084942716"]];
const tail=(c,lam)=>{
 let best=raw.actualRadialTail(c,lam);
 for(const w of wider.filter(w=>w.side===(c.side==="south"?0:1))){
  const t=raw.actualRadialTail({...c,...w},lam);if(t&&(!best||t[1]<best[1]))best=t;
 }
 if(c.side==="north"){
  for(const [l,bd] of northTable)if(I(l)[1]<=lam[0]){const t=I(bd);if(!best||t[1]<best[1])best=t;}
  // Continuous weighted B(lambda), with lambda B(lambda) decreasing.
  // This is not a monotonicity claim about a piecewise-constant lookup.
  if(lam[0]>=I(3072)[1]){const t=div(mul(I(".084942716"),I(3072)),lam);if(!best||t[1]<best[1])best=t;}
 }
 return best;
};
const sharp=pars.map(c=>split(c,[...cuts,Hnum],tail,16,{potentialJets:potential}));
const lowerRows=lower.rows.map(row=>{
 const r=sharp.find(t=>t.side===row.side).rows.find(t=>String(t.J)===row.J);
 const total=add(add(row.formQ160.map(BigInt),r.priceQ160.map(BigInt)),row.principalQ160.map(BigInt));
 return {J:row.J,side:row.side,formCuts:row.formCuts,formQ160:row.formQ160,radialCut:r.K,radialQ160:r.priceQ160,principalQ160:row.principalQ160,completeQ160:total.map(String),upper:toFloat(total)[1]};
});
const lowerSums=cuts.map(J=>{const rr=lowerRows.filter(r=>r.J===String(J)),s=add(...rr.map(r=>r.completeQ160.map(BigInt)));return{J:String(J),Q160:s.map(String),upper:toFloat(s)[1]};});
const H=I(Hnum),gs=cuts.map(J=>sqrt(mul(H,I(J))));
const ft=once(lower.specialized.f,"const j=I(J),f=","const j=Array.isArray(J)?J:I(J),f=");
const priceForm=Function(...names,ft+"\nreturn formPrice;")(...names.map(k=>A[k]));
const form=priceForm(lower.cached.whole,{baseState:turns.baseState,sides:turns.roots.map(r=>({rootDerivativesPhiQ128:r.principalQ128}))},gs);
const ct=once(lower.specialized.c,"const j=I(J),jminus=","const j=Array.isArray(J)?J:I(J),jminus=");
const conf=Function(...names,ct+"\nreturn {currentConformalModel,currentConformalPrice};")(...names.map(k=>A[k]));
const ptext=lower.specialized.p.replaceAll("I(J)","(Array.isArray(J)?J:I(J))");
const principal=Function(...names,"currentConformalModel","currentConformalPrice",ptext+"\nreturn principalPrice;")(...names.map(k=>A[k]),conf.currentConformalModel,conf.currentConformalPrice)(gs);
const old=get("2026-12-07-e68bc6c3-R586-mixed-cap-prices.mjs");
let angular=old.slice(old.indexOf(" function angular("),old.indexOf(" const rows=[];",old.indexOf(" function angular(")));
const ai=angular.indexOf("  const c="),bi=angular.indexOf(";\n  const v=",ai);
const ap=lower.capParameters.map((c,i)=>({...c,col:i?"13.195185":"117.173423"}));
angular=angular.slice(0,ai)+"  const c="+JSON.stringify(ap)+"[side]"+angular.slice(bi);
const pre="const pow=(x,n,d=1)=>exp(scale(log(x),n,d));const q128=s=>{const q=BigInt(s)<<32n;return[q,q];};const norm128=z=>q128(String(BigInt(z[1])>-BigInt(z[0])?BigInt(z[1]):-BigInt(z[0])));\n";
const angularFn=Function(...names,"turns",pre+angular+"\nreturn angular;")(...names.map(k=>A[k]),turns);
const mixedRows=[];
for(let i=0;i<cuts.length;i++)for(let side=0;side<2;side++){
 const name=side?"north":"south",L=cuts[i];
 const lo=lower.cached.form.rows.find(r=>r.side===name&&r.J===L),fm=form.rows.find(r=>r.side===name&&r.J===gs[i]),pr=principal.rows.find(r=>r.side===name&&r.J===gs[i]);
 // R593 section 6 separately certified whole positive-column squares at H=2^42.
 const pos=sqrt(mul(I(side?".008977778":".004754684"),lo.positiveForm.total.Q160.map(BigInt)));
 const rh=sharp[side].rows.find(r=>r.J===Hnum),rl=sharp[side].rows.find(r=>r.J===L);
 const rad=sqrt(mul(rh.priceQ160.map(BigInt),rl.priceQ160.map(BigInt))),ang=angularFn(side,H,I(L));
 const parts=[pos,fm.exactMoment.total.Q160.map(BigInt),ang.total,rad,pr.priceQ160.map(BigInt)],total=parts.reduce(add,Z);
 mixedRows.push({H:String(Hnum),L:String(L),side:name,positiveCuts:[16777216,lo.positiveForm.K],momentCut:fm.exactMoment.K,angularCut:ang.K,radialCuts:[rh.K,rl.K],principalDelta:pr.delta,componentUpper:parts.map(p=>toFloat(p)[1]),Q160:total.map(String),upper:toFloat(total)[1]});
}
const mixedSums=cuts.map(L=>{const rr=mixedRows.filter(r=>r.L===String(L)),s=add(...rr.map(r=>r.Q160.map(BigInt)));return{H:String(Hnum),L:String(L),Q160:s.map(String),upper:toFloat(s)[1]};});
return {status:"R593 actual P46 complete lower caps and both mixed orientations; all intermediate and zero channels, full genuine grips",state:turns.baseState,gripEpsilon:"1e-8",inverseStrip:".00384893",inverseDerivative:"1.671",potentialStrip:".001",potentialBound:"2e11",radialParameters:pars,wholeEnvelopeSHA256:base.summary.sha256,lower:{rows:lowerRows,sums:lowerSums},mixed:{rows:mixedRows,sums:mixedSums},radial:sharp};

}
const manifest={
  "2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs": "7f6bc48900087f2fd2fe174210849a15fe3d9ab9",
  "2026-12-08-e68bc6c3-R593-forty-seven-complete-caps.mjs": "2abccd6926a5fa5bfc538ebd9995fe846f1a511b",
  "2026-12-08-e68bc6c3-R593-forty-seven-cap-inputs.json": "07aefaaf4fe451893e9929a21cb5861e4f9d4b4d",
  "2026-12-08-e68bc6c3-R593-forty-seven-positive-form-summary.json": "156de0efc361d2844987f3ffe53f4ff5e6fd50ae",
  "2026-12-07-e68bc6c3-R557-nonlinear-whole-first-prices.mjs": "2748ca79ce842aa46e9021f8d0c88680af1bfc79",
  "2026-12-07-e68bc6c3-R557-second-derivative-finite-leakage.mjs": "a5f58a3a48a290a246a6b93a23dadf5f7600cb5c",
  "2026-12-07-e68bc6c3-R557-nonlinear-radial-in-label-fourier.mjs": "b5f58d250a2f4c6197df7d8c1fbdc03d29302474",
  "2026-12-07-e68bc6c3-R551-current-conformal-prices.mjs": "35f2992013012039713fa15ef5e4c66545bb3187",
  "2026-12-07-e68bc6c3-R557-high-derivative-finite-leakage.mjs": "407312965e0e1d3180c5613518e7521915ee8d29",
  "2026-12-07-e68bc6c3-R557-finite-spectral-annuli.mjs": "48065bbc0cdbb485f4484c35b8b6e5b67d599c00",
  "2026-12-07-e68bc6c3-R557-three-lines-complete-caps.mjs": "c5a8a81f119427c15da0e0b693b98992eeeb6858",
  "2026-12-07-e68bc6c3-R586-mixed-cap-prices.mjs": "6f2b5e3123cbf4df42b9a5beea0adde044f04068",
  "2026-12-07-e68bc6c3-R557-wider-positive-langer.mjs": "5a5ab316c4e85d64ef0eca64f435bd8531e8ae93",
  "../results/R578-cell-averaged-complete-radial-impedance-and-parameter-boxes.md": "6ecdc86955f8ebff22bb7f8ada565c537aa2066a",
  "2026-12-07-e68bc6c3-R557-direct-finite-riccati.md": "2410fc47ee288c478a37af681476b0b28d1a3bb1",
  "2026-12-07-e68bc6c3-R557-weighted-langer-continuation.md": "bed1aef6c55d42f08f003b0f99aaeaaefbe05ccb"
};
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const input={};for(const [name,want] of Object.entries(manifest)){
  const s=readFileSync(new URL(name,import.meta.url),'utf8'),got=createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0').update(s).digest('hex');
  if(got!==want)throw Error('different published input '+name+' '+got);input[name]=s;
 }
 const out=JSON.stringify(lowerMixedP46Caps(A,input))+'\n';process.stdout.write(out);process.stderr.write(JSON.stringify({bytes:Buffer.byteLength(out),sha256:createHash('sha256').update(out).digest('hex')})+'\n');
}
