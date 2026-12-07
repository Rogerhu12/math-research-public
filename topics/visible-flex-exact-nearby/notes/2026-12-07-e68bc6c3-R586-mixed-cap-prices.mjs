import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export const mixedCaps = function(A,input){
 const once=(s,a,b)=>{if(s.split(a).length!==2)throw Error('specialization: '+a);return s.replace(a,b);};
 const n585='2026-12-07-e68bc6c3-R585-symmetric-cap-prices.mjs';
 const oldCap=input['2026-12-07-e68bc6c3-R580-complete-cap-prices.mjs'];
 const formSource=input['2026-12-07-e68bc6c3-R557-second-derivative-finite-leakage.mjs'];
 let setup=input[n585];
 setup=setup.slice(setup.indexOf('export const symmetricCaps ='),setup.indexOf(" const names=['I'")).replace(/^export /gm,'');
 const early="body=once(body,'const form=price(whole,{baseState:turns.baseState,sides:turns.roots.map(r=>({rootDerivativesPhiQ128:r.principalQ128}))},Js);','return {whole,turns};');\n ";
 setup=once(setup,'const capFn=Function(',early+'const capFn=Function(');
 setup+=" return form;\n};\nreturn symmetricCaps;";
 const {whole,turns}=Function(setup)()(A,input);
 let transform=oldCap.slice(oldCap.indexOf(' let f=formSource.slice'),oldCap.indexOf(" const names=['I'",oldCap.indexOf(' let f=formSource.slice')));
 let formText=Function('formSource','whole','once',transform+'\nreturn f;')(formSource,whole,once);
 formText=once(formText,'orders.filter(n=>n>=65536)','orders.filter(n=>n>=1024)');
 formText=once(formText,'const j=I(J),f=','const j=Array.isArray(J)?J:I(J),f=');
 const names=['I','U','Z','add','sub','mul','div','sq','sqrt','exp','log','scale','toFloat'];
 const priceForm=Function(...names,formText+'\nreturn formPrice;')(...names.map(k=>A[k]));
 const {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat}=A;
 const pow=(x,n,d=1)=>exp(scale(log(x),n,d)), upper=x=>[x[1],x[1]],minimum=xs=>xs.reduce((a,b)=>a[1]<b[1]?a:b);
 const hs=[40,42,46,48,62],ls=[14,15,16,17,18,19,20,21,22,23,24,26,30];
 const pairs=hs.flatMap(h=>ls.map(l=>({h,l,g:h+l})));
 const powers=[...new Set([...hs,...ls])],gPowers=[...new Set(pairs.map(x=>x.g))];
 const js=Object.fromEntries(powers.map(p=>[p,I(2**p)])),gs=Object.fromEntries(gPowers.map(p=>[p,pow(I(2),p,2)]));
 const form=priceForm(whole,{baseState:turns.baseState,sides:turns.roots.map(r=>({rootDerivativesPhiQ128:r.principalQ128}))},[...Object.values(js),...Object.values(gs)]);
 const lookup=(side,j)=>form.rows.find(r=>r.side===side&&r.J===j);
 let confText=input['2026-12-07-e68bc6c3-R551-current-conformal-prices.mjs'].replace(/^import .*;\n/gm,'').replace(/^export /gm,'');
 confText=once(confText,'const j=I(J),jminus=','const j=Array.isArray(J)?J:I(J),jminus=');
 const conf=Function(...names,confText+'\nreturn {currentConformalModel,currentConformalPrice};')(...names.map(k=>A[k]));
 let pText=formSource.slice(formSource.indexOf('const principalPrice='),formSource.indexOf('export {formPrice,radialPrice};'));
 pText=once(pText,"['.79296','1.56354','20.365','7224.063']","['.80508231','1.53943790','14.474538','5642.85294']");
 pText=once(pText,"['.88214','1.16503','9.846','4010.974']","['.89568699','1.14699146','5.596137','2937.75040']");
 pText=pText.replaceAll('I(J)','(Array.isArray(J)?J:I(J))');
 const pricePrincipal=Function(...names,'currentConformalModel','currentConformalPrice',pText+'\nreturn principalPrice;')(...names.map(k=>A[k]),conf.currentConformalModel,conf.currentConformalPrice);
 const principal=pricePrincipal(Object.values(gs));
 const radialBases=[[24,'.033829682','.305196035'],[25,'.014372513','.161873778'],[26,'.007477108','.103167339'],[27,'.004696598','.073911203'],[28,'.003337751','.056152096']];
 const radial=(side,p)=>{
  const candidates=radialBases.map(b=>mul(I(b[side+1]),pow(I(2),p>=b[0]?b[0]-p:5*(b[0]-p),3)));
  for(const b of [[14,'12.414845737','214.788679839'],[15,'4.731663850','34.570056165'],[16,'1.985422750','5.482307712'],[17,'.951490278','.944675630'],[50,'.000176582941','.000337941411']])
   if(p>=b[0])candidates.push(mul(I(b[side+1]),pow(I(2),b[0]-p,3)));
  return mul(minimum(candidates),I(side?'1.155':'1'));
 };
 const q128=s=>{const q=BigInt(s)<<32n;return[q,q];};
 const norm128=z=>q128(String(BigInt(z[1])>-BigInt(z[0])?BigInt(z[1]):-BigInt(z[0])));
 function angular(side,H,L){
  const c=side?{v:'1.297',m:'.89568699',M:'1.14699146',B:'5.596137',L:'1.792948',q:'.921',d:'.939',col:'3.41'}:{v:'2.520',m:'.80508231',M:'1.53943790',B:'14.474538',L:'2.658779',q:'1.008',d:'1.94',col:'5.20292034'};
  const v=I(c.v),m=I(c.m),M=I(c.M),a=div(scale(I(c.B),5,6),pow(m,2,3)),l1=pow(M,4,3),beta2=pow(add(U,scale(v,1,9)),1,3),two13=pow(I(2),1,3),Qe=div(pow(div(I(c.q),I(3)),2,3),I(c.d));
  const r=turns.roots[side].principalQ128,Ua=add(add(scale(norm128(r.a[0]),4,5),scale(norm128(r.d[0]),7,10)),scale(norm128(r.difference[0]),3,10));
  const fH=mul(pow(H,-1,6),I(c.L)),fL=mul(pow(L,-1,6),I(c.L));
  let best=null;
  for(const K of [8192,16384,32768,65536,131072,262144,524288,1048576]){
   const k=I(K),sm=pow(add(U,div(add(U,scale(v,1,9)),scale(sq(k),4))),1,3);
   const ell=add(a,mul(l1,sqrt(add(sq(k),scale(v,2,9)))));
   const ellH=mul(pow(H,-5,6),ell),ellL=mul(pow(L,-5,6),ell);
   const X=div(mul(mul(sqrt(mul(beta2,sm)),I(c.col)),mul(two13,pow(k,-2,3))),sqrt(sub(U,pow(I(2),-4,3))));
   const Y=mul(mul(mul(beta2,sm),scale(I(c.col),9,2)),pow(k,-1,3));
   const lo=mul(Ua,mul(ellH,ellL)),cross=mul(X,add(mul(ellH,fL),mul(fH,ellL))),hi=mul(Y,mul(fH,fL));
   const total=mul(Qe,add(add(lo,cross),hi));
   if(!best||total[1]<best.total[1])best={K,total,low:mul(Qe,lo),cross:mul(Qe,cross),high:mul(Qe,hi)};
  }
  return best;
 }
 const rows=[];
 for(const {h,l,g} of pairs)for(let side=0;side<2;side++){
  const name=side?'north':'south',fh=lookup(name,js[h]),fl=lookup(name,js[l]),fm=lookup(name,gs[g]);
  const pos=sqrt(mul(fh.positiveForm.total.Q160.map(BigInt),fl.positiveForm.total.Q160.map(BigInt)));
  const moment=fm.exactMoment.total.Q160.map(BigInt),ang=angular(side,js[h],js[l]);
  const rad=sqrt(mul(radial(side,h),radial(side,l)));
  const p=principal.rows.find(r=>r.side===name&&r.J===gs[g]),pr=p.priceQ160.map(BigInt);
  const parts=[pos,moment,ang.total,rad,pr],total=parts.reduce(add,Z);
  rows.push({highPower:h,lowPower:l,H:String(1n<<BigInt(h)),L:String(1n<<BigInt(l)),side:name,
   positiveFormCuts:[fh.positiveForm.K,fl.positiveForm.K],momentCut:fm.exactMoment.K,angularCut:ang.K,conformalDelta:p.delta,
   componentUpper:parts.map(x=>toFloat(x)[1]),upperQ160:String(total[1]),upper:toFloat(total)[1]});
 }
 const sums=pairs.map(({h,l})=>{
  const rr=rows.filter(r=>r.highPower===h&&r.lowPower===l),q=rr.reduce((s,r)=>s+BigInt(r.upperQ160),0n);
  return {highPower:h,lowPower:l,Q160Upper:String(q),upper:toFloat([q,q])[1]};
 });
 return {status:'R586 complete two-sided mixed physical cap blocks at the actual R580 P24/alpha root',state:turns.baseState,
  normalization:'norm(P_H D^(1/2) R_*^(-1/2) (R_phys-R_*) R_*^(-1/2) D^(1/2) P_L), and reverse direction',
  gripEpsilon:'1e-8',model:'whole positive/radial factors; bilinear exact moment; all angular cross blocks; full conformal annuli at sqrt(H L)',rows,sums};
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
  "2026-12-07-e68bc6c3-R557-nonlinear-complete-frobenius-receipt.json": "fa4a79d270a63b390143c3681a30f7aa5dab038a",
  "2026-12-07-e68bc6c3-R585-symmetric-cap-prices.mjs": "1c78363c9fb60ff61ec2d08a59f88a9992763ad0",
  "../results/R578-cell-averaged-complete-radial-impedance-and-parameter-boxes.md": "6ecdc86955f8ebff22bb7f8ada565c537aa2066a"
};
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const input={};for(const [name,expected] of Object.entries(manifest)){
  const s=readFileSync(new URL(name,import.meta.url),'utf8');
  const sha=createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0').update(s).digest('hex');
  if(sha!==expected)throw Error('different published input: '+name+' '+sha);input[name]=s;
 }
 const out=JSON.stringify(mixedCaps(A,input))+'\n';
 process.stdout.write(out);process.stderr.write(JSON.stringify({bytes:Buffer.byteLength(out),sha256:createHash('sha256').update(out).digest('hex')})+'\n');
}
