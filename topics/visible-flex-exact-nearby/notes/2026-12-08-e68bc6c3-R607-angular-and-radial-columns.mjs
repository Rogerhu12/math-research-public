import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

const caps=[
 {side:'south',m:'.80260728',M:'1.54411498',B:'40.539533',C:'109703.471',v:'2.519492',L:'3.740500',q:'1.008',d:'1.94'},
 {side:'north',m:'.89290419',M:'1.15051389',B:'25.004204',C:'80208.403',v:'1.295724',L:'2.913660',q:'.921',d:'.939'}
];
// Each absolute upper is rounded from the signed Q128 endpoint table of R612.
const rootBounds=[
 {a:['.045604173','.059013837','.801035227','17.710506866','519.759855382'],
  d:['.055734001','.059034124','.801472491','17.705839243','519.677397800'],
  difference:['.018888094','.081519146'],pd:['2.519491966','8.762952450','1.403246241']},
 {a:['.389665355','.091121725','.612423257','5.560815954','52.228344644'],
  d:['.412945194','.091118996','.612462193','5.560194097','52.211385859'],
  difference:['.045579914','.169021240'],pd:['1.295723651','4.641604507','.634190798']}
];
const names=['I','U','Z','add','sub','mul','div','sq','sqrt','exp','log','scale','toFloat'];
function pinned(name,expected){
 const s=readFileSync(new URL(name,import.meta.url),'utf8'),hash=createHash('sha1').update('blob '+Buffer.byteLength(s)+'\0').update(s).digest('hex');
 if(hash!==expected)throw Error('source identity '+name);
 return s;
}
const angular=pinned('2026-12-08-e68bc6c3-R593-forty-seven-angular-columns.mjs','0318402668be9ff1874d1c6b6af9948778619560');
const files={
 radial:pinned('2026-12-07-e68bc6c3-R557-nonlinear-radial-in-label-fourier.mjs','b5f58d250a2f4c6197df7d8c1fbdc03d29302474'),
 conformal:pinned('2026-12-07-e68bc6c3-R551-current-conformal-prices.mjs','35f2992013012039713fa15ef5e4c66545bb3187'),
 finite:pinned('2026-12-07-e68bc6c3-R557-second-derivative-finite-leakage.mjs','a5f58a3a48a290a246a6b93a23dadf5f7600cb5c')
};
function angularPrices(A,angular){
 const upper=x=>String((A.I(x)[1]+(1n<<32n)-1n)>>32n),sym=x=>['-'+upper(x),upper(x)];
 const roots=rootBounds.map(({a,d,difference,pd})=>({principalQ128:{a:a.map(sym),d:d.map(sym),difference:difference.map(sym)},liouvilleQ128:Object.fromEntries(['potential','derivative','logSlope'].map((key,i)=>[key,upper(pd[i])]))}));
 const prior='[".89830158","1.14360110","6.790900"]:[".80745884","1.53483727","16.012093"]';
 const actual=[1,0].map(i=>JSON.stringify([caps[i].m,caps[i].M,caps[i].B])).join(':');
 const s=angular.slice(angular.indexOf('export function '),angular.indexOf('const input=JSON'));
 if(s.split(prior).length!==2)throw Error('angular table');
 return Function(...names,s.replace(/^export /gm,'').replace(prior,actual)+'\nreturn fullAngularColumns;')(...names.map(k=>A[k]))({baseState:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',roots});
}
export function priceReferenceComponents(A,inputs,caps,Js) {
 const names=['I','U','Z','add','sub','mul','div','sq','sqrt','exp','log','scale','toFloat'];
 const values=names.map(k=>A[k]),strip=s=>s.replace(/^import .*;\n/gm,'').replace(/^export /gm,'');
 const once=(s,t,v)=>{if(s.split(t).length!==2)throw Error('source interface '+t);return s.replace(t,v)};
 let radial=strip(inputs.radial);
 const p=Function(...names,radial+'\nreturn currentRadialParameters;')(...values);
 const ps=p.map((r,i)=>Object.fromEntries(Object.keys(r).map(k=>[k,caps[i][k]??r[k]])));
 const a=radial.indexOf('const currentRadialParameters='),b=radial.indexOf('];',a);
 if(a<0||b<0)throw Error('radial source');
 radial=radial.slice(0,a)+'const currentRadialParameters='+JSON.stringify(ps)+';'+radial.slice(b+2);
 radial=once(radial,'for(const J of [16777216,33554432,67108864,134217728,268435456])','for(const J of '+JSON.stringify(Js)+')');
 const rr=Function(...names,radial+'\nreturn priceActualRadialInLabelFourier();')(...values);
 const cf=Function(...names,strip(inputs.conformal)+'\nreturn {currentConformalModel,currentConformalPrice};')(...values);
 const body=inputs.finite,from=body.indexOf('const principalPrice='),to=body.indexOf('export {formPrice,radialPrice};',from);
 if(from<0||to<0)throw Error('principal source');
 let principal=body.slice(from,to);
 const ca=principal.indexOf('const caps=['),cb=principal.indexOf('],rows=[],constants=[];',ca);
 if(ca<0||cb<0)throw Error('principal physics');
 principal=principal.slice(0,ca)+'const caps='+JSON.stringify(caps.map(c=>({side:c.side,par:[c.m,c.M,c.B,c.C],v:c.v})))+principal.slice(cb+1);
 const pp=Function(...names,...Object.keys(cf),principal+'\nreturn principalPrice;')(...values,...Object.values(cf))(Js);
 return {radial:rr,principal:pp};
}
function relativeJets(A,c,N){
 const {I,U,Z,add,mul,div,scale,exp}=A, r=I('.0004869'),ri=div(U,r),oldR=I('.0038489'),ratio=div(r,oldR),pi=I('3.14159265358979');
 const sumExp=d=>{
  const a=div(scale(I(d),4),pi),v=[exp(I(d))];
  for(let j=1;j<N;j++){let z=Z;for(let k=1;k<=j;k++)z=add(z,scale(mul(a,v[j-k]),k));v[j]=scale(z,1,j);}
  return v;
 };
 const zv=sumExp('.0059630539'),gv=sumExp('.0060265539');
 const w=Array(N).fill(Z);for(let j=1;j<N;j++)w[j]=scale(zv[j-1],1,j);
 const old=c.side==='south'?['1.53483727','16.012093','8447.420631']:['1.14360110','6.790900','5030.869329'];
 const prod=(a,b)=>a.map((_,j)=>{let e=Z;for(let k=0;k<=j;k++)e=add(e,mul(a[k],b[j-k]));return e});
 let powers=Array(N).fill(Z);powers[0]=U;
 let cf=Array(N).fill(Z),rho=U;
 for(let j=0;j<N;j++){
  const a=j===0?I(old[0]):j===1?mul(I(old[1]),r):j===2?scale(mul(I(old[2]),mul(r,r)),1,2):mul(I('1.671'),rho);
  cf=cf.map((v,k)=>add(v,mul(a,powers[k])));
  powers=prod(powers,w);rho=mul(rho,ratio);
 }
 const cauchy=I('1.682'),jets=[Z,I(c.M),I(c.B),I(c.C)],newCf=prod(cf,gv);
 let factor=U;
 for(let j=1;j<N;j++){
  factor=scale(mul(factor,ri),j);
  if(j>=3)jets[j+1]=mul(factor,newCf[j][1]<cauchy[1]?newCf[j]:cauchy);
 }
 // coefficientRows needs the Nth derivative of psi' for its amplitude.
 // Build that final bound with the preceding Cauchy estimate when N was supplied.
 jets[N+1]=mul(scale(mul(factor,ri),N),cauchy);
 return jets;
}
function truePotentialJets(A,c,N){
 const {I,U,add,mul,div,exp,log,scale}=A, south=c.side==='south';
 const r=I(south?'.0021':'.0032'),v0=I(c.v),vp=scale(I(south?'8.762952450':'4.641604507'),1,3);
 const V=I(south?'327.281445':'9.725709'),D=I(south?'39578.494':'88.050180');
 const growth=log(div(D,vp)),invR=div(U,r),jets=[v0,vp];
 let fact=1n,ir=U;
 const at=Array.from({length:64},(_,k)=>{
  const n=k+1,s=scale(r,n,64);
  return {scale:div(U,s),coef:mul(vp,exp(scale(growth,n,64)))};
 });
 for(let k=1;k<=N-2;k++){
  fact*=BigInt(k);ir=mul(ir,invR);
  const best=scale(mul(V,ir),fact);
  if(k<2)continue;
  let m=best;
  for(const q of at){
   q.coef=mul(q.coef,q.scale);
   const d=scale(q.coef,fact/BigInt(k));
   if(d[1]<m[1])m=d;
  }
  jets[k]=m;
 }
 return jets;
}
function sharpenedRadial(A,inputs,caps,Js) {
 const names=['I','U','Z','add','sub','mul','div','sq','sqrt','exp','log','scale','toFloat'];
 const as=names.map(k=>A[k]),{I,div,mul}=A;
 const clip=(s,a,b)=>{const i=s.indexOf(a),j=s.indexOf(b,i);if(i<0||j<i)throw Error('source section '+a);return s.slice(i,j)};
 const base=inputs.radial.replace(/^import .*;\n/gm,'').replace(/^export /gm,'');
 const raw=Function(...names,base+'\nreturn {currentRadialParameters,actualRadialTail}')(...as);
 let h=clip(inputs.high,'const pw=','export function priceHighDerivativeRadial');
 const p=h.indexOf('const m=I(c.m),M=I(c.M),jets='),q=h.indexOf(' const comp=bell(jets,N)',p);
 if(p<0||q<0)throw Error('label jets');
 h=h.slice(0,p)+'const m=I(c.m),M=I(c.M),jets=relativeJets(A,c,N+1);\n'+h.slice(q);
 const help=Function(...names,'A','relativeJets',h+'\nreturn {blockBound,coefficientRows}')(...as,A,relativeJets);
 const sp=clip(inputs.finiteAnn,'function splitFiniteRadial(','export function finiteRadialAnnuli(');
 const split=Function(...names,...Object.keys(help),sp+'\nreturn splitFiniteRadial')(...as,...Object.values(help));
 const pot=(c,N)=>truePotentialJets(A,c,N);
 const td=clip(inputs.lowMixed,'const wider=[','const sharp=pars.map');
 const tail=Function('raw','I','div','mul',td+'\nreturn tail;')(raw,I,div,mul);
 return raw.currentRadialParameters.map((p,i)=>split({...p,...caps[i]},Js,tail,16,{potentialJets:pot}));
}
const extraFiles={
 high:pinned('2026-12-07-e68bc6c3-R557-high-derivative-finite-leakage.mjs','407312965e0e1d3180c5613518e7521915ee8d29'),
 finiteAnn:pinned('2026-12-07-e68bc6c3-R557-finite-spectral-annuli.mjs','48065bbc0cdbb485f4484c35b8b6e5b67d599c00'),
 lowMixed:pinned('2026-12-08-e68bc6c3-R593-forty-seven-low-mixed-caps.mjs','9fe91f46e270f91d4d88d9353cb25755359eb8c2')
};
export {caps,angularPrices,sharpenedRadial};
const isMain=typeof process!=='undefined'&&process.argv[1]?.includes('angular-and-radial-columns.mjs');
if(isMain){
 const Js=[16384,20480,24576,28672,32768,49152,65536,131072,262144,1048576,8388608,67108864,2**30,2**32,2**36,2**40,2**42,2**46,2**48];
 const a=angularPrices(A,angular),p=priceReferenceComponents(A,files,caps,Js);
 const radial=sharpenedRadial(A,{...files,...extraFiles},caps,Js);
 console.log(JSON.stringify({angular:a.rows,radial,firstRadial:p.radial.rows,principal:p.principal.rows}));
}
