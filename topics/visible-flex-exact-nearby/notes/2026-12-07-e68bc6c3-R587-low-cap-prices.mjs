import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export const lowCaps = function(A,input,Js=[16384,24576,28672,32768,49152,57344,65536]){
 if(!Array.isArray(Js)||Js.some(j=>!Number.isSafeInteger(j)||j<1))throw Error('positive integer cuts required');
 const mixedSource=input['2026-12-07-e68bc6c3-R586-mixed-cap-prices.mjs'];
 const start=mixedSource.indexOf("export const mixedCaps = function(A,input){");
 if(start<0)throw Error('mixed kernel identity');
 const begin=mixedSource.indexOf("\n",start),end=mixedSource.indexOf(" const {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat}=A;",begin);
 if(end<0)throw Error('mixed input prelude');
 const setup=mixedSource.slice(begin,end);
 const {whole,turns,priceForm,names}=Function('A','input',setup+'\nreturn {whole,turns,priceForm,names};')(A,input);
 const form=priceForm(whole,{baseState:turns.baseState,sides:turns.roots.map(r=>({rootDerivativesPhiQ128:r.principalQ128}))},Js);
 const formSource=input['2026-12-07-e68bc6c3-R557-second-derivative-finite-leakage.mjs'];
 const once=(s,a,b)=>{if(s.split(a).length!==2)throw Error('specialization: '+a);return s.replace(a,b);};
 let principalCode=mixedSource.slice(mixedSource.indexOf(' let confText='),mixedSource.indexOf(' const radialBases='));
 principalCode=once(principalCode,'pricePrincipal(Object.values(gs))','pricePrincipal(Js)');
 const principal=Function('A','input','names','formSource','once','Js',principalCode+'\nreturn principal;')(A,input,names,formSource,once,Js);
 const {I,U,Z,add,mul,div,exp,log,scale,toFloat}=A,pow=(x,n,d=1)=>exp(scale(log(x),n,d));
 const oldBases=[[24,'.033829682','.305196035'],[25,'.014372513','.161873778'],[26,'.007477108','.103167339'],[27,'.004696598','.073911203'],[28,'.003337751','.056152096']];
 const completeBases=[[16384,"12.414845737","214.788679839"],[24576,"7.033758344","91.129300957"],[26624,"6.285729842","68.622335728"],[28672,"5.671659849","55.152884009"],[32768,"4.731663850","34.570056165"],[65536,"1.985422750","5.482307712"],[131072,".951490278",".944675630"],[1125899906842624,".000176582941",".000337941411"]];
 const rows=[];
 for(const J of Js)for(let side=0;side<2;side++){
  const name=side?'north':'south',f=form.rows.find(r=>r.side===name&&r.J===J),p=principal.rows.find(r=>r.side===name&&r.J===J);
  const cs=[];
  for(const b of oldBases){
   const forward=J>=2**b[0],r=mul(I(b[side+1]),pow(div(I(2**b[0]),I(J)),forward?1:5,3));
   cs.push({base:2**b[0],direction:forward?'forward':'backward',exponent:forward?'1/3':'5/3',value:r});
  }
  for(const b of completeBases)if(J>=b[0])
   cs.push({base:b[0],direction:'forward',exponent:'1/3',value:mul(I(b[side+1]),pow(div(I(b[0]),I(J)),1,3))});
  const c=cs.reduce((a,b)=>a.value[1]<b.value[1]?a:b),rad=mul(c.value,I(side?'1.155':'1'));
  const total=add(add(f.combinedQ160.map(BigInt),rad),p.priceQ160.map(BigInt));
  rows.push({J,side:name,K:[f.positiveForm.K,f.exactMoment.K,f.angularRemainder.K],radialBase:c.base,radialDirection:c.direction,radialExponent:c.exponent,delta:p.delta,
   componentUpper:[f.combinedUpper,toFloat(rad)[1],p.upper],upperQ160:String(total[1]),upper:toFloat(total)[1]});
 }
 const sums=Js.map(J=>{const q=rows.filter(r=>r.J===J).reduce((s,r)=>s+BigInt(r.upperQ160),0n);return {J,Q160Upper:String(q),upper:toFloat([q,q])[1]};});
 return {status:'R587 complete actual R580 P24 physical caps at prescribed positive integer cuts',state:turns.baseState,gripEpsilon:'1e-8',rows,sums};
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
  "../results/R578-cell-averaged-complete-radial-impedance-and-parameter-boxes.md": "6ecdc86955f8ebff22bb7f8ada565c537aa2066a",
  "2026-12-07-e68bc6c3-R586-mixed-cap-prices.mjs": "6f2b5e3123cbf4df42b9a5beea0adde044f04068"
};
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const input={};for(const [name,expected] of Object.entries(manifest)){
  const s=readFileSync(new URL(name,import.meta.url),'utf8');
  const sha=createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0').update(s).digest('hex');
  if(sha!==expected)throw Error('different published input: '+name+' '+sha);input[name]=s;
 }
 const cuts=process.argv.slice(2).map(Number);
 const out=JSON.stringify(lowCaps(A,input,cuts.length?cuts:undefined))+'\n';
 process.stdout.write(out);process.stderr.write(JSON.stringify({bytes:Buffer.byteLength(out),sha256:createHash('sha256').update(out).digest('hex')})+'\n');
}
