import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const pre='2026-12-07-e68bc6c3-', prev='2026-12-06-e68bc6c3-';
const sha=s=>createHash('sha256').update(s).digest('hex');
function source(name,expected){
 const s=readFileSync(new URL(name,import.meta.url),'utf8');
 const git=createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0').update(s).digest('hex');
 if(git!==expected)throw Error('different published input: '+name+' '+git);
 return s;
}
function once(s,a,b){if(s.split(a).length!==2)throw Error('source specialization: '+a);return s.replace(a,b);}
const rounded=[[[".101","4655",".116","4517"],[".262","4752",".251","4612"],[".556","4828",".534","4684"]],[[".400","984",".430","1231"],[".453","4044",".491","4655"],[".480","4044",".527","4655"]]];
const oldRates=[
 [[.100074,125.791,.115820,122.075],[.261390,128.416,.250100,124.623],[.555916,130.462,.533369,126.593]],
 [[.399648,26.583,.429452,33.261],[.452515,109.297,.490378,125.786],[.479453,109.297,.526358,125.786]]
];
export function completeCurrentCaps(summary,locked,old,wholeSource,formSource){
 if(locked.inputState!==old.baseState||summary.sha256!=='6d162ef09d4902dcfdffdf2b6ff0248ffbe0379fd6ec521cd7ae47b81f90ad6d')throw Error('physical identity');
 const Q=1n<<128n,sym=x=>[String(-BigInt(x)),String(x)];
 const turns={baseState:locked.inputState,roots:locked.runs.locked.map((r,i)=>({
  q0:r.q0,principalQ128:{a:r.jetAbsoluteUpper.map(sym),d:r.jetAbsoluteUpper.map(sym),
   difference:[r.difference,...r.jetAbsoluteUpper.slice(1).map(x=>sym(2n*BigInt(x)))]},
  liouvilleQ128:{potential:r.potential,derivative:r.derivative,logSlope:old.roots[i].liouvilleQ128.logSlope}
 }))};
 const envelope={state:'R580 actual P24 rotation root',sides:summary.sides.map(s=>({...s,
  prefix:{properPrefix:{...s.whole,L:String(Q/1000n),cmin:s.models[2].cQ128}}
 }))};
 const keys=['absArate','absAsecondOverA','absDrate','absDsecondOverD'];
 const collar={angleBoxes:1024,sides:oldRates.map(side=>side.map(row=>Object.fromEntries(
  keys.map((k,j)=>[k,row[j]*(j%2?37:1)]))))};
 let w=wholeSource.replaceAll('export ','');
 w=once(w,"envelope.state!=='R556 actual root and nonlinear four-mode field over the strict box; frozen physical identity 27cddce / 86e3bde'","envelope.state!=='R580 actual P24 rotation root'");
 w=once(w,'const orders=[978,1120,1575,2048,4096,8192,16384,65536,262144,1048576,4194304,16777216]',
  'const orders=[8192,16384,65536,262144,1048576,4194304,16777216]');
 const ra=w.indexOf('  rounded=['),rb=w.indexOf('  ],rows=[],globals=[],gates=[];',ra);
 if(ra<0||rb<0)throw Error('missing complete collar table');
 w=w.slice(0,ra)+'  rounded='+JSON.stringify(rounded)+',rows=[],globals=[],gates=[];'+w.slice(rb+'  ],rows=[],globals=[],gates=[];'.length);
 w=w.replaceAll('Same actual R556 nonlinear radial zero','Same actual R580 P24 nonlinear radial zero');
 const whole=Function(w+'\nreturn pricePrescribedNonlinearWholeForm;')()(envelope,turns,collar);
 let f=formSource.slice(formSource.indexOf('const formPrice='),formSource.indexOf('const radialPrice='));
 f=once(f,"m:'.79296',M:'1.56354',B:'20.365',L:'2.948621',gamma:'.05095'","m:'.80508231',M:'1.53943790',B:'14.474538',L:'2.658779',gamma:'.000123'");
 f=once(f,"m:'.88214',M:'1.16503',B:'9.846',L:'1.669122',gamma:'.05120'","m:'.89568699',M:'1.14699146',B:'5.596137',L:'1.792948',gamma:'.009131'");
 f=f.replaceAll('I(c.all)','q128(whole.globals[side].rawAllOrderQ128)');
 f=once(f,"I('3.41')","I(side?'3.41':'5.20292034')");
 f=once(f,"I('15.345')","I(side?'15.345':'23.41314153')");
 f=f.replaceAll('R556 actual nonlinear zero','R580 actual P24/alpha state');
 const names=['I','U','Z','add','sub','mul','div','sq','sqrt','exp','log','scale','toFloat'];
 const price=Function(...names,f+'\nreturn formPrice;')(...names.map(k=>A[k]));
 const powers=[22,23,26,30,36,40,48,62],Js=powers.map(p=>2**p);
 const form=price(whole,{baseState:turns.baseState,sides:turns.roots.map(r=>({rootDerivativesPhiQ128:r.principalQ128}))},Js);
 const {I,add,mul,exp,log,scale,toFloat}=A,pow=(x,n,d=1)=>exp(scale(log(x),n,d));
 const rows=[];
 for(const p of powers)for(let side=0;side<2;side++){
  const name=side?'north':'south',r=form.rows.find(x=>x.side===name&&x.J===2**p);
  const base=p>=28?28:17;
  const radial0=p>=28?(side?'.056152096':'.003337751'):(side?'2.088698685':'.951490278');
  const principal0=p>=28?(side?'.000040110':'.000088566'):(side?'2.088698685':'.951490278');
  const radial=mul(mul(I(radial0),pow(I(2),base-p,3)),I(side?'1.155':'1'));
  const principal=I(principal0),total=add(add(r.combinedQ160.map(BigInt),radial),principal);
  rows.push({power:p,J:String(1n<<BigInt(p)),side:name,
   K:[r.positiveForm.K,r.exactMoment.K,r.angularRemainder.K],
   formUpper:r.combinedUpper,radialUpper:toFloat(radial)[1],principalUpper:toFloat(principal)[1],
   completeQ160:total.map(String),completeUpper:toFloat(total)[1]});
 }
 const sums=powers.map(p=>{const r=rows.filter(x=>x.power===p),
  q=add(r[0].completeQ160.map(BigInt),r[1].completeQ160.map(BigInt));
  return {power:p,J:String(1n<<BigInt(p)),Q160:q.map(String),upper:toFloat(q)[1]};});
 return {status:'Proved complete physical cap graphs at R580 P24 plus prescribed rotation; all intermediate channels retained',
  state:turns.baseState,wholeEnvelopeSHA256:summary.sha256,collarSecondRateFactor:37,
  normalization:'norm(P_J D^(1/2) R_*^(-1/2) (R_phys-R_*) R_*^(-1/2) D^(1/2) P_J)',
  gripEpsilon:'1e-8',designedGamma:['.000123','.009131'],fractionalPullback:['2.658779','1.792948'],
  rawAllOrder:whole.globals.map(r=>r.rawAllOrderQ128),rows,sums};
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const summary=JSON.parse(readFileSync(new URL(pre+'R580-positive-form-envelope-summary.json',import.meta.url)));
 const locked=JSON.parse(source(pre+'R579-moderate-phase-and-root-symbols-receipt.json','93d20fdd1d021864d860d4b3767c7fd7c4017418'));
 const old=JSON.parse(source(pre+'R556-current-two-turns-receipt.json','1400105955789abd94344ba9a11318b0a1d5501e'));
 const ws=source(pre+'R557-nonlinear-whole-first-prices.mjs','2748ca79ce842aa46e9021f8d0c88680af1bfc79');
 const fs=source(pre+'R557-second-derivative-finite-leakage.mjs','a5f58a3a48a290a246a6b93a23dadf5f7600cb5c');
 source(prev+'R487-directed-time-algebra.mjs','7f6bc48900087f2fd2fe174210849a15fe3d9ab9');
 const output=JSON.stringify(completeCurrentCaps(summary,locked,old,ws,fs))+'\n';
 process.stdout.write(output);
 process.stderr.write(JSON.stringify({bytes:Buffer.byteLength(output),sha256:sha(output)})+'\n');
}
