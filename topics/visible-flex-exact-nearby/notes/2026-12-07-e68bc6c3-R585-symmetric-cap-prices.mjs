import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export const symmetricCaps = function(A,input) {
 const oldCap=input["2026-12-07-e68bc6c3-R580-complete-cap-prices.mjs"];
 const wholeSrc=input["2026-12-07-e68bc6c3-R557-nonlinear-whole-first-prices.mjs"];
 const formSrc=input["2026-12-07-e68bc6c3-R557-second-derivative-finite-leakage.mjs"];
 const summary=JSON.parse(input["2026-12-07-e68bc6c3-R580-positive-form-envelope-summary.json"]);
 const locked=JSON.parse(input["2026-12-07-e68bc6c3-R579-moderate-phase-and-root-symbols-receipt.json"]);
 const old=JSON.parse(input["2026-12-07-e68bc6c3-R556-current-two-turns-receipt.json"]);
 const powers=[17,18,19,20,21,22,23,24,26,28,30,36,40,42,46,48,62];
 const once=(s,a,b)=>{if(s.split(a).length!==2)throw Error("source specialization: "+a);return s.replace(a,b);};
 const rounded=[
 [['.101','1178','.116','1143'],['.262','1202','.251','1167'],['.556','1222','.534','1185']],
 [['.400','199','.430','249'],['.453','816','.491','939'],['.480','816','.527','939']]
 ];
 let body=oldCap.slice(0,oldCap.indexOf("if(process.argv[1]===fileURLToPath(import.meta.url))"));
 body=body.replace(/^import .*;\n/gm,"").replace(/^export /gm,"").replaceAll("import.meta.url","undefined");
 const ra=body.indexOf("const rounded="),rb=body.indexOf("\nconst oldRates=",ra);
 if(ra<0||rb<0)throw Error("rounded table missing");
 body=body.slice(0,ra)+"const rounded="+JSON.stringify(rounded)+";"+body.slice(rb);
 body=once(body,"oldRates.map(side=>side.map","oldRates.map((side,si)=>side.map");
 body=once(body,"j%2?37:1","j%2?[9.36,7.46][si]:1");
 body=once(body,"prefix:{properPrefix:{...s.whole,L:String(Q/1000n),cmin:s.models[2].cQ128}}",
  "prefix:Object.fromEntries([[1n,5000n],[1n,2500n],[1n,1000n],[3n,1000n],[3n,500n]].map(([a,b],i)=>['p'+i,{...s.whole,L:String(Q*a/b),cmin:s.models[i].cQ128}]))");
 body=once(body,"const orders=[8192,16384,65536,262144,1048576,4194304,16777216]",
  "const orders=[1024,2048,4096,8192,16384,32768,65536,131072,262144,1048576,4194304,16777216]");
 body=once(body,"const powers=[22,23,26,30,36,40,48,62]","const powers="+JSON.stringify(powers));
 body=once(body,"formUpper:r.combinedUpper,","formQ160:r.combinedQ160,formUpper:r.combinedUpper,");
 const formNew=once(formSrc,"orders.filter(n=>n>=65536)","orders.filter(n=>n>=1024)");
 const capFn=Function("A",body+"\nreturn completeCurrentCaps;")(A);
 const form=capFn(summary,locked,old,wholeSrc,formNew);
 const names=['I','U','Z','add','sub','mul','div','sq','sqrt','exp','log','scale','toFloat'];
 const conformalSrc=input["2026-12-07-e68bc6c3-R551-current-conformal-prices.mjs"].replace(/^import .*;\n/gm,"").replace(/^export /gm,"");
 const conf=Function(...names,conformalSrc+"\nreturn {currentConformalModel,currentConformalPrice};")(...names.map(k=>A[k]));
 let principalSrc=formSrc.slice(formSrc.indexOf("const principalPrice="),formSrc.indexOf("export {formPrice,radialPrice};"));
 principalSrc=once(principalSrc,"['.79296','1.56354','20.365','7224.063']","['.80508231','1.53943790','14.474538','5642.85294']");
 principalSrc=once(principalSrc,"['.88214','1.16503','9.846','4010.974']","['.89568699','1.14699146','5.596137','2937.75040']");
 const principalFn=Function(...names,"currentConformalModel","currentConformalPrice",principalSrc+"\nreturn principalPrice;")(...names.map(k=>A[k]),conf.currentConformalModel,conf.currentConformalPrice);
 const principal=principalFn(powers.map(p=>2**p));
 const {I,U,add,mul,div,sqrt,exp,log,scale,toFloat}=A;
 const pow=(x,n,d=1)=>exp(scale(log(x),n,d));
 const radialBases=[[24,'.033829682','.305196035'],[25,'.014372513','.161873778'],[26,'.007477108','.103167339'],[27,'.004696598','.073911203'],[28,'.003337751','.056152096']];
 const select=x=>x.reduce((a,b)=>a.value[1]<=b.value[1]?a:b);
 const radialCertificate=JSON.parse(input['2026-12-07-e68bc6c3-R557-nonlinear-complete-frobenius-receipt.json']);
 if(radialCertificate.physicalState!==form.state)throw Error('radial physical container');
 for(const b of radialBases)for(let side=0;side<2;side++){
  const r=radialCertificate.radial.rows.find(x=>x.side===(side?'north':'south')&&x.J===2**b[0]);
  if(!r||BigInt(r.priceQ160[1])>=I(b[side+1])[0])throw Error('radial certificate rounding');
 }
 const lowNew=[['3.266e-10','8.029e-9','1.400e-9','1.37955e-6','3.4063e-7','7.3185e-8'],['3.266e-10','4.557e-9','8.8970e-10','2.84563e-7','1.23115e-7','3.0521e-8']];
 const lowOld=[['1.338835e-8','1.314385e-7','2.146525e-8','4.693967e-6','7.897903e-7','1.656483e-7'],['1.338835e-8','9.276409e-8','1.364750e-8','1.587656e-6','3.571917e-7','8.672370e-8']];
 const decimal=s=>{const [mant,e='0']=s.split('e'),[a,b='']=mant.split('.');return div(mul(I(a+b),pow(I(10),Number(e))),pow(I(10),b.length));};
 const jetGates=lowNew.map((xs,side)=>{
  const ratios=xs.map((x,k)=>div(decimal(x),decimal(lowOld[side][k])));
  const r=ratios.reduce((a,b)=>a[1]>b[1]?a:b),third=scale(r,8),second=mul(third,sqrt(I(7)));
  const bound=I(side?'7.46':'9.36');if(r[1]>=U[0]||second[1]>=bound[0])throw Error('symmetric transfer gate');
  return {side:side?'north':'south',lowJetRatioUpper:toFloat(r)[1],thirdJetRatioUpper:toFloat(third)[1],projectedSecondRatioQ160:second.map(String),projectedSecondRatioUpper:toFloat(second)[1],chosenSecondRatio:side?'7.46':'9.36'};
 });
 const rows=[];
 for(const p of powers)for(let side=0;side<2;side++){
  const name=side?'north':'south',f=form.rows.find(r=>r.power===p&&r.side===name);
  const candidates=radialBases.map(b=>({basePower:b[0],certificate:'first derivative radial component',value:mul(I(b[side+1]),pow(I(2),p>=b[0]?b[0]-p:5*(b[0]-p),3))}));
  if(p>=17)candidates.push({basePower:17,certificate:'complete R578 component domination',value:mul(I(side?'2.088698685':'.951490278'),pow(I(2),17-p,3))});
  const radialBase=select(candidates),radial=mul(radialBase.value,I(side?'1.155':'1'));
  const a=principal.rows.find(r=>r.side===name&&r.J===2**p);
  const total=add(add(f.formQ160.map(BigInt),radial),a.priceQ160.map(BigInt));
  rows.push({power:p,J:String(1n<<BigInt(p)),side:name,K:f.K,formQ160:f.formQ160,formUpper:f.formUpper,
   radialBasePower:radialBase.basePower,radialCertificate:radialBase.certificate,radialQ160:radial.map(String),radialUpper:toFloat(radial)[1],
   conformalDelta:a.delta,principalQ160:a.priceQ160,principalUpper:a.upper,completeQ160:total.map(String),completeUpper:toFloat(total)[1]});
 }
 const sums=powers.map(p=>{const r=rows.filter(x=>x.power===p),q=add(r[0].completeQ160.map(BigInt),r[1].completeQ160.map(BigInt));return {power:p,J:String(1n<<BigInt(p)),Q160:q.map(String),upper:toFloat(q)[1]};});
 return {status:'R585 actual R580 P24 plus rotation; complete cap graphs, all intermediate modes retained',state:form.state,wholeEnvelopeSHA256:summary.sha256,
  normalization:form.normalization,gripEpsilon:form.gripEpsilon,jetGates,collarRates:rounded,properPrefixes:['.0002','.0004','.001','.003','.006'],minimumSturmOrder:1024,
  rawAllOrder:form.rawAllOrder,principalParameters:principal.caps,principalConstants:principal.constants,rows,sums};
};

const manifest={
  "2026-12-07-e68bc6c3-R580-complete-cap-prices.mjs": "2f327972a3f77629ec1c2809e058037d575f2a43",
  "2026-12-07-e68bc6c3-R557-nonlinear-whole-first-prices.mjs": "2748ca79ce842aa46e9021f8d0c88680af1bfc79",
  "2026-12-07-e68bc6c3-R557-second-derivative-finite-leakage.mjs": "a5f58a3a48a290a246a6b93a23dadf5f7600cb5c",
  "2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs": "7f6bc48900087f2fd2fe174210849a15fe3d9ab9",
  "2026-12-07-e68bc6c3-R579-moderate-phase-and-root-symbols-receipt.json": "93d20fdd1d021864d860d4b3767c7fd7c4017418",
  "2026-12-07-e68bc6c3-R556-current-two-turns-receipt.json": "1400105955789abd94344ba9a11318b0a1d5501e",
  "2026-12-07-e68bc6c3-R580-positive-form-envelope-summary.json": "1a68783b6fe8617f634d634f5cf18f157113a460",
  "2026-12-07-e68bc6c3-R551-current-conformal-prices.mjs": "35f2992013012039713fa15ef5e4c66545bb3187",
  "2026-12-07-e68bc6c3-R557-nonlinear-complete-frobenius-receipt.json": "fa4a79d270a63b390143c3681a30f7aa5dab038a"
};
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const input={};for(const [name,expected] of Object.entries(manifest)){
  const s=readFileSync(new URL(name,import.meta.url),'utf8');
  const sha=createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0').update(s).digest('hex');
  if(sha!==expected)throw Error('different published input: '+name+' '+sha);input[name]=s;
 }
 const out=JSON.stringify(symmetricCaps(A,input))+'\n';
 process.stdout.write(out);process.stderr.write(JSON.stringify({bytes:Buffer.byteLength(out),sha256:createHash('sha256').update(out).digest('hex')})+'\n');
}
