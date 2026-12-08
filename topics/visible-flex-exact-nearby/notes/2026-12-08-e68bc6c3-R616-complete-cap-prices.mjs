import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {caps,sharpenedRadial} from './2026-12-08-e68bc6c3-R607-angular-and-radial-columns.mjs';

function pinned(name,expected){
 const text=readFileSync(new URL(name,import.meta.url),'utf8');
 const actual=createHash('sha1').update('blob '+Buffer.byteLength(text)+'\0').update(text).digest('hex');
 if(actual!==expected)throw Error('kernel checksum '+name);
 return text;
}
const sha=x=>createHash('sha256').update(JSON.stringify(x)).digest('hex');
const kernels={
 radial:pinned('2026-12-07-e68bc6c3-R557-nonlinear-radial-in-label-fourier.mjs','b5f58d250a2f4c6197df7d8c1fbdc03d29302474'),
 finite:pinned('2026-12-07-e68bc6c3-R557-second-derivative-finite-leakage.mjs','a5f58a3a48a290a246a6b93a23dadf5f7600cb5c'),
 whole:pinned('2026-12-07-e68bc6c3-R557-nonlinear-whole-first-prices.mjs','2748ca79ce842aa46e9021f8d0c88680af1bfc79'),
 mixed:pinned('2026-12-07-e68bc6c3-R586-mixed-cap-prices.mjs','6f2b5e3123cbf4df42b9a5beea0adde044f04068'),
 conformal:pinned('2026-12-07-e68bc6c3-R551-current-conformal-prices.mjs','35f2992013012039713fa15ef5e4c66545bb3187'),
 high:pinned('2026-12-07-e68bc6c3-R557-high-derivative-finite-leakage.mjs','407312965e0e1d3180c5613518e7521915ee8d29'),
 finiteAnn:pinned('2026-12-07-e68bc6c3-R557-finite-spectral-annuli.mjs','48065bbc0cdbb485f4484c35b8b6e5b67d599c00'),
 lowMixed:pinned('2026-12-08-e68bc6c3-R593-forty-seven-low-mixed-caps.mjs','9fe91f46e270f91d4d88d9353cb25755359eb8c2')
};
function wholePrices(A,positive,roots,limits,gamma,kernels){
 const {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat}=A,names=['I','U','Z','add','sub','mul','div','sq','sqrt','exp','log','scale','toFloat'];
 const once=(s,a,b)=>{if(s.split(a).length!==2)throw Error('kernel interface '+a);return s.replace(a,b)};
 const two=1n<<128n,dist=[[1n,5000n],[1n,2500n],[1n,1000n],[3n,1000n],[3n,500n]];
 const sides=positive.map(s=>({...s,prefix:Object.fromEntries(dist.map(([a,b],i)=>['p'+i,{...s.whole,L:String(two*a/b),cmin:s.models[i].cQ128}]))}));
 const rounded=[[['.101','98.031','.116','94.319'],['.262','100.238','.251','96.435'],['.556','102.197','.534','98.291']],
                [['.400','13.837','.430','20.572'],['.453','47.446','.491','70.918'],['.480','47.471','.527','70.955']]];
 const costs=[[[.100060,98.030388,.115806,94.318658],[.261359,100.237615,.250044,96.434379],[.555887,102.196628,.533340,98.290406]],
              [[.399580,13.836840,.429405,20.571327],[.452505,47.445096,.490368,70.917800],[.479442,47.470584,.526347,70.954903]]];
 const keys=['absArate','twiceTaylorA','absDrate','twiceTaylorD'];
 const collar={angleBoxes:1024,sides:costs.map(s=>s.map(row=>Object.fromEntries(keys.map((k,j)=>[k,row[j]]))))};
 let w=kernels.whole.replace(/^export /gm,'');
 w=once(w,"envelope.state!=='R556 actual root and nonlinear four-mode field over the strict box; frozen physical identity 27cddce / 86e3bde'","envelope.state!=='R607/R614'");
 w=once(w,"const orders=[978,1120,1575,2048,4096,8192,16384,65536,262144,1048576,4194304,16777216]","const orders=[1024,2048,4096,8192,16384,32768,65536,131072,262144,1048576,4194304,16777216]");
 const b=w.indexOf('  rounded=['),e=w.indexOf('  ],rows=[],globals=[],gates=[];',b);
 if(b<0||e<0)throw Error('collar slots');
 w=w.slice(0,b)+'  rounded='+JSON.stringify(rounded)+',rows=[],globals=[],gates=[];'+w.slice(e+'  ],rows=[],globals=[],gates=[];'.length);
 w=w.replaceAll('absAsecondOverA','twiceTaylorA').replaceAll('absDsecondOverD','twiceTaylorD');
 w=once(w,'max(div(BigInt(rates.a[1]),amu),div(BigInt(rates.d[1]),dmu))','max(BigInt(rates.a[1]),BigInt(rates.d[1]))');
 const turn={baseState:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',roots};
 const full=Function(w+'\nreturn pricePrescribedNonlinearWholeForm;')()({state:'R607/R614',sides},turn,collar);
 let f=kernels.finite.slice(kernels.finite.indexOf('const formPrice='),kernels.finite.indexOf('const radialPrice='));
 const a=f.indexOf(' const caps=['),j=f.indexOf('];',a);
 if(a<0||j<0)throw Error('missing parameter list');
 const caps=limits.map((c,i)=>({...c,q:i?'.921':'1.008',d:i?'.939':'1.94',gamma:gamma[i]}));
 f=f.slice(0,a)+' const caps='+JSON.stringify(caps)+';'+f.slice(j+2);
 f=f.replaceAll('I(c.all)','q128(whole.globals[side].rawAllOrderQ128)');
 f=once(f,'orders.filter(n=>n>=65536)','orders.filter(n=>n>=1024)');
 const formFn=Function(...names,f+'\nreturn formPrice;')(...names.map(k=>A[k]));
 const form=Js=>formFn(full,{baseState:turn.baseState,sides:roots.map(r=>({rootDerivativesPhiQ128:r.principalQ128}))},Js);
 return {full,form,caps};
}
function principalAt(A,inputs,caps,Js){
 const names=['I','U','Z','add','sub','mul','div','sq','sqrt','exp','log','scale','toFloat'],values=names.map(k=>A[k]),strip=s=>s.replace(/^import .*;\n/gm,'').replace(/^export /gm,'');
 const cf=Function(...names,strip(inputs.conformal)+'\nreturn {currentConformalModel,currentConformalPrice};')(...values);
 const body=inputs.finite,from=body.indexOf('const principalPrice='),to=body.indexOf('export {formPrice,radialPrice};',from);
 if(from<0||to<0)throw Error('principal source');
 let principal=body.slice(from,to);
 const ca=principal.indexOf('const caps=['),cb=principal.indexOf('],rows=[],constants=[];',ca);
 if(ca<0||cb<0)throw Error('principal physics');
 principal=principal.slice(0,ca)+'const caps='+JSON.stringify(caps.map(c=>({side:c.side,par:[c.m,c.M,c.B,c.C],v:c.v})))+principal.slice(cb+1);
 const pp=Function(...names,...Object.keys(cf),principal+'\nreturn principalPrice;')(...values,...Object.values(cf))(Js);

 return pp;
}
function mixAngular(A,src,caps,roots){
 const names=['I','U','Z','add','sub','mul','div','sq','sqrt','exp','log','scale','toFloat'];
 let a=src.slice(src.indexOf(' function angular('),src.indexOf(' const rows=[];',src.indexOf(' function angular(')));
 const i=a.indexOf('  const c='),j=a.indexOf(';\n  const v=',i);
 if(i<0||j<0)throw Error('angular two-sided slot');
 a=a.slice(0,i)+'  const c='+JSON.stringify(caps.map(c=>({...c,col:'3.41'})))+'[side]'+a.slice(j);
 const pre='const pow=(x,n,d=1)=>exp(scale(log(x),n,d));const q128=s=>{const q=BigInt(s)<<32n;return[q,q];};const norm128=z=>q128(String(BigInt(z[1])>-BigInt(z[0])?BigInt(z[1]):-BigInt(z[0])));';
 return Function(...names,'turns',pre+a+'\nreturn angular;')(...names.map(k=>A[k]),{roots});
}
function assemble(A,positive,roots,caps,kernels,radialRows){
 const {I,Z,add,mul,sqrt,toFloat}=A;
 const convert=q=>q.map(BigInt),upper=q=>toFloat(q)[1],str=q=>q.map(String);
 const gamma=['.000123044','.004887526'];
 const {full,form}=wholePrices(A,positive,roots,caps,gamma,kernels);
 const angular=mixAngular(A,kernels.mixed,caps,roots);
 const Js=radialRows[0].rows.map(r=>r.J);
 const hCuts=[2**42,2**46], lCuts=Js.filter(x=>x<=2**26);
 function geoFloor(h,l){const n=BigInt(h)*BigInt(l);let a=BigInt(Math.floor(Math.sqrt(Number(n))));while((a+1n)**2n<=n)a++;while(a*a>n)a--;return Number(a);}
 const order=[...new Set([...Js,...hCuts.flatMap(h=>lCuts.map(l=>geoFloor(h,l)))])];
 const F=form(order),P=principalAt(A,kernels,caps,order);
 const lookup=(rows,side,j)=>rows.find(r=>r.side===side&&r.J===j);
 const mixed=[],single=[];
 for(let i=0;i<2;i++){
  const side=caps[i].side,f=j=>lookup(F.rows,side,j),pr=j=>convert(lookup(P.rows,side,j).priceQ160),rad=j=>convert(lookup(radialRows[i].rows,side,j).priceQ160);
  function row(h,l){
   const g=geoFloor(h,l),hf=f(h),lf=f(l);
   const q=[sqrt(mul(convert(hf.positiveForm.total.Q160),convert(lf.positiveForm.total.Q160))),
      convert(f(g).exactMoment.total.Q160), angular(i,I(h),I(l)).total,sqrt(mul(rad(h),rad(l))),pr(g)];
   const total=q.reduce(add,Z);
   return {side,h,l,geometricFloor:g,parts:q.map(upper),totalQ160:str(total),upper:upper(total)};
  }
  for(const j of Js)single.push(row(j,j));
  for(const h of hCuts)for(const l of lCuts)mixed.push(row(h,l));
 }
 return {gamma,rawAllOrder:full.globals.map(r=>r.rawAllOrderQ128),single,mixed};
}
const pf=JSON.parse(readFileSync(process.argv[2],'utf8'));
const positive=Array.isArray(pf)?pf:pf.sides.map(s=>{const r=s.receipt;return {side:r.side,form:r.form,whole:r.whole,models:r.models}});
const rs=readFileSync(process.argv[3],'utf8'),key='R607_TWO_ACTUAL_SYMBOLS ';
const line=rs.split('\n').find(x=>x.includes(key));
const roots=line?JSON.parse(line.slice(line.indexOf(key)+key.length)):JSON.parse(rs);
if(sha(positive)!=='c8c0f97545180b18e6c059407785fff370d07c4f9c4b5bae41fc49602ab643d0'||sha(roots)!=='36c2e20d02a1d01e8e8a729234304976bd5a5361561f53af61d60b6d08e12642')throw Error('actual R607 physical receipts');
const orders=[16384,20480,24576,28672,32768,49152,65536,131072,262144,1048576,8388608,67108864,2**30,2**32,2**36,2**40,2**42,2**46,2**48];
// Store the disjoint finite Sturm contributions as well as the complete infinite-tail price.
const mark='method:q.method});b=q.a';
if(kernels.finiteAnn.split(mark).length!==2)throw Error('Sturm plan interface');
kernels.finiteAnn=kernels.finiteAnn.replace(mark,'method:q.method,blockUpper:toFloat(q.priceQ160.map(BigInt))[1]});b=q.a');
const radial=sharpenedRadial(A,kernels,caps,orders);
const result=assemble(A,positive,roots,caps,kernels,radial);
console.log(JSON.stringify({...result,northSturm:radial[1].rows.filter(r=>[16384,32768].includes(r.J))}));
