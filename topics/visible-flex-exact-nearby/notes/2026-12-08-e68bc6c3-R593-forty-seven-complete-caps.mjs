import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function completeP46Caps(A,input){

const once=(s,a,b)=>{if(s.split(a).length!==2)throw Error("source specialization "+a);return s.replace(a,b);};
const powers=[30,32,36,40,42,46,48],Js=powers.map(p=>2**p);
const summary=input.summary,turns=input.roots,Q=1n<<128n;
if(summary.sha256!=="36f859b389094c3904f8da1366a6aaaddb97e4e2710db7ad3c8825d479aeec86"||turns.baseState!=="27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203")throw Error("actual P46 input");
const state="R590 actual P46 rotation root";
const envelope={state,sides:summary.sides.map(s=>({...s,prefix:Object.fromEntries([[1n,5000n],[1n,2500n],[1n,1000n],[3n,1000n],[3n,500n]].map(([a,b],i)=>["p"+i,{...s.whole,L:String(Q*a/b),cmin:s.models[i].cQ128}]))}))};
const rounded=[
[[".101","200",".116","196"],[".262","204",".251","200"],[".556","207",".534","203"]],
[[".400","61",".430","67"],[".453","296",".491","313"],[".480","296",".527","313"]]
];
const measured=[
[[.100072,199.252,.115818,195.535],[.261384,203.236,.250094,199.443],[.555910,206.501,.533363,202.634]],
[[.399641,60.081,.429447,66.759],[.452509,295.516,.490373,312.005],[.479446,295.516,.526352,312.005]]
],keys=["absArate","absAsecondOverA","absDrate","absDsecondOverD"];
const collar={angleBoxes:1024,sides:measured.map(rows=>rows.map(row=>Object.fromEntries(keys.map((k,j)=>[k,row[j]]))))};
let w=input.wholeSource.replace(/^export /gm,"");
w=once(w,"envelope.state!=='R556 actual root and nonlinear four-mode field over the strict box; frozen physical identity 27cddce / 86e3bde'","envelope.state!=="+JSON.stringify(state));
w=once(w,"const orders=[978,1120,1575,2048,4096,8192,16384,65536,262144,1048576,4194304,16777216]","const orders=[1024,2048,4096,8192,16384,32768,65536,131072,262144,1048576,4194304,16777216]");
const ra=w.indexOf("  rounded=["),rb=w.indexOf("  ],rows=[],globals=[],gates=[];",ra);
if(ra<0||rb<0)throw Error("collar table");
w=w.slice(0,ra)+"  rounded="+JSON.stringify(rounded)+",rows=[],globals=[],gates=[];"+w.slice(rb+"  ],rows=[],globals=[],gates=[];".length);
w=w.replaceAll("Same actual R556 nonlinear radial zero","Actual R590 P46 root");
const whole=Function(w+"\nreturn pricePrescribedNonlinearWholeForm;")()(envelope,turns,collar);
const names=["I","U","Z","add","sub","mul","div","sq","sqrt","exp","log","scale","toFloat"];
const caps=[
{side:"south",v:"2.521",m:".80745884",M:"1.53483727",B:"16.012093",C:"8447.420631",L:"2.744246",gamma:".000126449",q:"1.008",d:"1.94"},
{side:"north",v:"1.297",m:".89830158",M:"1.14360110",B:"6.790900",C:"5030.869329",L:"1.900754",gamma:".009251339",q:".921",d:".939"}
];
let f=input.formSource.slice(input.formSource.indexOf("const formPrice="),input.formSource.indexOf("const radialPrice="));
const ca=f.indexOf(" const caps=["),cb=f.indexOf("];",ca);
if(ca<0||cb<0)throw Error("full-form parameters");
f=f.slice(0,ca)+" const caps="+JSON.stringify(caps)+";"+f.slice(cb+2);
f=f.replaceAll("I(c.all)","q128(whole.globals[side].rawAllOrderQ128)");
f=once(f,"orders.filter(n=>n>=65536)","orders.filter(n=>n>=1024)");
f=once(f,"I('3.41')","I(side?'13.195185':'117.173423')");
f=once(f,"I('15.345')","I(side?'59.378333':'527.280404')");
const formFn=Function(...names,f+"\nreturn formPrice;")(...names.map(k=>A[k]));
const form=formFn(whole,{baseState:turns.baseState,sides:turns.roots.map(r=>({rootDerivativesPhiQ128:r.principalQ128}))},Js);
// The retained raw radial boxes concern only the metric and density mean.
// Reprice their entire first-derivative finite column at the current labels.
let r=input.radialSource.replace(/^import .*;\n/gm,"").replace(/^export /gm,"");
const original=Function(...names,r+"\nreturn currentRadialParameters;")(...names.map(k=>A[k]));
const radialParameters=original.map((p,i)=>({...p,v:caps[i].v,m:caps[i].m,M:caps[i].M,B:caps[i].B,L:caps[i].L}));
for(let i=0;i<2;i++)if(!(turns.roots[i].q0[0]>Number(radialParameters[i].qmin)&&turns.roots[i].q0[1]<Number(radialParameters[i].qmax)))throw Error("true density outside pure radial box");
const pa=r.indexOf("const currentRadialParameters="),pb=r.indexOf("];",pa);
if(pa<0||pb<0)throw Error("pure radial parameters");
r=r.slice(0,pa)+"const currentRadialParameters="+JSON.stringify(radialParameters)+";"+r.slice(pb+2);
r=once(r,"for(const J of [16777216,33554432,67108864,134217728,268435456])","for(const J of "+JSON.stringify(Js)+")");
const radial=Function(...names,r+"\nreturn priceActualRadialInLabelFourier;")(...names.map(k=>A[k]))();
let c=input.conformalSource.replace(/^import .*;\n/gm,"").replace(/^export /gm,"");
const conf=Function(...names,c+"\nreturn {currentConformalModel,currentConformalPrice};")(...names.map(k=>A[k]));
let p=input.formSource.slice(input.formSource.indexOf("const principalPrice="),input.formSource.indexOf("export {formPrice,radialPrice};"));
p=once(p,"['.79296','1.56354','20.365','7224.063']",JSON.stringify([caps[0].m,caps[0].M,caps[0].B,caps[0].C]));
p=once(p,"['.88214','1.16503','9.846','4010.974']",JSON.stringify([caps[1].m,caps[1].M,caps[1].B,caps[1].C]));
p=once(p,"v:'2.520'","v:'2.521'");
const principal=Function(...names,"currentConformalModel","currentConformalPrice",p+"\nreturn principalPrice;")(...names.map(k=>A[k]),conf.currentConformalModel,conf.currentConformalPrice)(Js);
const {I,add,toFloat}=A,rows=[];
for(const power of powers)for(let side=0;side<2;side++){
 const name=side?"north":"south",J=2**power,fm=form.rows.find(x=>x.side===name&&x.J===J),rr=radial.rows.find(x=>x.side===name&&x.J===J),pp=principal.rows.find(x=>x.side===name&&x.J===J);
 const total=add(add(fm.combinedQ160.map(BigInt),rr.priceQ160.map(BigInt)),pp.priceQ160.map(BigInt));
 rows.push({power,J:String(1n<<BigInt(power)),side:name,formCuts:[fm.positiveForm.K,fm.exactMoment.K,fm.angularRemainder.K],
 formComponents:[fm.positiveForm.total.upper,fm.exactMoment.total.upper,fm.angularRemainder.total.upper],formQ160:fm.combinedQ160,
 radialCut:rr.K,radialQ160:rr.priceQ160,radialUpper:rr.upper,conformalDelta:pp.delta,principalQ160:pp.priceQ160,principalUpper:pp.upper,completeQ160:total.map(String),completeUpper:toFloat(total)[1]});
}
const sums=powers.map(power=>{const r=rows.filter(x=>x.power===power),s=add(r[0].completeQ160.map(BigInt),r[1].completeQ160.map(BigInt));return{power,J:String(1n<<BigInt(power)),Q160:s.map(String),upper:toFloat(s)[1]};});
return {status:"Complete actual R590 P46 physical cap graphs; all zero and intermediate channels, both mixed angular columns and genuine grips retained",physicalReference:turns.baseState,wholeEnvelopeSHA256:summary.sha256,gripEpsilon:"1e-8",collarRates:rounded,capParameters:caps,minimumSturmOrder:1024,minimumAngularOrder:8192,rawAllOrder:whole.globals.map(g=>g.rawAllOrderQ128),wholeGates:whole.gates,rows,sums};

}
const manifest={
  "2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs": "7f6bc48900087f2fd2fe174210849a15fe3d9ab9",
  "2026-12-07-e68bc6c3-R557-nonlinear-whole-first-prices.mjs": "2748ca79ce842aa46e9021f8d0c88680af1bfc79",
  "2026-12-07-e68bc6c3-R557-second-derivative-finite-leakage.mjs": "a5f58a3a48a290a246a6b93a23dadf5f7600cb5c",
  "2026-12-07-e68bc6c3-R557-nonlinear-radial-in-label-fourier.mjs": "b5f58d250a2f4c6197df7d8c1fbdc03d29302474",
  "2026-12-07-e68bc6c3-R551-current-conformal-prices.mjs": "35f2992013012039713fa15ef5e4c66545bb3187",
  "2026-12-08-e68bc6c3-R593-forty-seven-cap-inputs.json": "07aefaaf4fe451893e9929a21cb5861e4f9d4b4d",
  "2026-12-08-e68bc6c3-R593-forty-seven-positive-form-summary.json": "156de0efc361d2844987f3ffe53f4ff5e6fd50ae"
};
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const files={};for(const [name,want] of Object.entries(manifest)){
  const s=readFileSync(new URL(name,import.meta.url),'utf8'),got=createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0').update(s).digest('hex');
  if(got!==want)throw Error('changed published input: '+name+' '+got);files[name]=s;
 }
 const input={summary:JSON.parse(files['2026-12-08-e68bc6c3-R593-forty-seven-positive-form-summary.json']),roots:JSON.parse(files['2026-12-08-e68bc6c3-R593-forty-seven-cap-inputs.json']),wholeSource:files['2026-12-07-e68bc6c3-R557-nonlinear-whole-first-prices.mjs'],formSource:files['2026-12-07-e68bc6c3-R557-second-derivative-finite-leakage.mjs'],radialSource:files['2026-12-07-e68bc6c3-R557-nonlinear-radial-in-label-fourier.mjs'],conformalSource:files['2026-12-07-e68bc6c3-R551-current-conformal-prices.mjs']};
 const out=JSON.stringify(completeP46Caps(A,input))+'\n';process.stdout.write(out);process.stderr.write(JSON.stringify({bytes:Buffer.byteLength(out),sha256:createHash('sha256').update(out).digest('hex')})+'\n');
}
