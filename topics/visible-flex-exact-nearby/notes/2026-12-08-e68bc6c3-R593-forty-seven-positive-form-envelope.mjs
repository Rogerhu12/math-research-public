// New whole positive form at the actual R590 P46 root. The signed derivative rates are not intersected here.
// The complete non-divergence term is charged in reserve and qmax before its displayed .050 outer check.
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
import {positiveReferenceCurvature} from './2026-12-06-e68bc6c3-R487-positive-tail-supersolution.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
import {I as I160} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const {ONE:Q,I,as,qr,one,zero,add,sub,mul,div,neg,sq,hull,absTop,fd,cd}=pairedFieldPrimitives();
const pt=n=>[n,n],sym=q=>[-q[1],q[1]],positive=q=>[q[0]>0n?q[0]:0n,q[1]],min=(a,b)=>a<b?a:b,max=(a,b)=>a>b?a:b;
const H=1n<<32n,from160=x=>[fd(BigInt(x[0]),H),cd(BigInt(x[1]),H)],to160=x=>[x[0]*H,x[1]*H];
const fmt=(a,b)=>a[0]<=b[1]&&b[0]<=a[1],inter=(a,b)=>{if(!fmt(a,b))throw Error('disjoint rigorous enclosures');return[max(a[0],b[0]),min(a[1],b[1])];};
const starts=[512,768,1024,1280,1450,1536,1600,1680,1792,1920,2000,2048,2304,2560,2816,3072,3328,4096];
function smallExp(p){
 if(p<0n)return div(one,smallExp(-p));
 if(p>5n*Q)throw Error('exponent outside certified range');
 const x=qr(p,32n*Q);let e=one,b=one;
 for(let j=1n;j<=18n;j++){b=mul(b,x);b=[fd(b[0],j),cd(b[1],j)];e=add(e,b);}
 e[1]+=2n*cd(mul(x,b)[1],19n);
 for(let j=0;j<5;j++)e=sq(e);
 return e;
}
function logStep(a,v,h){const next=add(a,mul(pt(h),v));return [next,[smallExp(min(next[0],a[0]))[0],smallExp(max(next[1],a[1]))[1]]];}
function integerStrings(x){return JSON.parse(JSON.stringify(x,(_,v)=>typeof v==='bigint'?v.toString():v));}

export function currentMetricEnvelope(data,original,current,side){
 const lo=original.eta-1.336e-10,hi=original.eta+1.336e-10;
 if(sub(as(original.eta),as(lo))[0]<I('.0000000001335')[1]||sub(as(hi),as(original.eta))[0]<I('.0000000001335')[1])throw Error('amplitude endpoints too narrow');
 const c=[lo,hi].map(e=>positiveReferenceCurvature(data,e,true));
 const ref=[lo,hi].map(eta=>directedR487Metric(data,{eta,lambda:original.lambdaMetric,order:4}));
 const root=sub(from160(current.roots[side].intervalQ160),from160(original.southJoinQ160));
 const polar=(l,r)=>side?add(root,[l,r]):sub(root,[l,r]),hullFn=key=>z=>hull(c[0][key](z),c[1][key](z));
 return {root,polar,ref,u:hullFn('u'),k:hullFn('k'),kp:hullFn('rootSlope')};
}
export function lockedPositiveForm(data,original,current,coverage,collars,side){
 if(coverage.ports.id!==original.stateSha256)throw Error('wrong coefficient data');
 const o=currentMetricEnvelope(data,original,current,side),L=Q/16n,N=4096,Qn=BigInt(N),bounds=[];
 const W=I('.630'),b=I('.38820'),wlo=I('.996'),whi=I(side?'1.851':'1.004'),grad=I('1.602'),F=I(side?'.000052512':'.000140464'),B=I('8.154'),zeta=I(side?'3.043':'1.276'),dC=I(side?'.000015183':'.000020627'),dS=I(side?'.000015833':'.000023571');
 const common=div(mul(F,mul(grad,whi)),mul(b,W)),wrong=div(F,sq(b)),Lpolar=side?'north':'south';
 const layers=coverage.ports.turnLayers.filter(i=>i.side===Lpolar).map(i=>{
   const q=i.diagonalRatioQ128.map(BigInt),oldB=BigInt(i.minNegativeBttQ128),newB=oldB-dC[1];
   const fee=div(add(dS,mul(dC,pt(absTop(q)))),pt(newB));
   return {time:[as(i.expanded[0])[0],as(i.expanded[1])[1]],ratio:add(q,sym(fee)),b:newB};
 });
 let logA=zero,logD=zero,amin=Q,amax=Q,dmin=Q,ca=0n,cdPrice=0n,cmin=null,integral=0n,pos=0n;
 const pieces=[],prefix={},stop=new Set(starts);
 for(let i=1;i<=N;i++){
  const end=L*BigInt(i)**2n/(Qn**2n),h=end-pos,loc=o.polar(pos,end),u=o.u(loc),rawK=o.k(loc),dtHalf=I('.00005')[0];
  if(u[0]<0n||u[1]>I(side?'.391':'.086')[1])throw Error('material radius slope outside the certified collar');
  const k=positive(rawK);
  let ck;
  if(pos<dtHalf){
    const sl=o.kp(o.polar(0n,end)),s=side?sl:neg(sl);
    if(s[0]<=0n)throw Error('near-turn curvature slope sign');
    const tight=inter(k,mul([pos,end],s));k[0]=tight[0];k[1]=tight[1];ck=s[0];
  }else{
    const lower=z=>{const n=o.k(z)[0];if(n>0n)return n;const mid=(z[0]+z[1])>>1n;if(mid<=z[0]||mid>=z[1])throw Error('curvature subdivision failed');return min(lower([z[0],mid]),lower([mid,z[1]]));};
    if(k[0]===0n)k[0]=lower(loc);
    ck=fd(k[0]*Q,end);
  }
  cmin=cmin===null?ck:min(cmin,ck);
  const material=add(loc,from160(original.southJoinQ160));let bf=b,rot=[-add(mul(u,wrong),common)[1],add(div(mul(u,B),b),common)[1]];
  const active=layers.filter(r=>fmt(r.time,material)).sort((a,b)=>a.time[0]<b.time[0]?-1:1);
  if(active.length&&active[0].time[0]<=material[0]){
    let until=active[0].time[1],ratio=active[0].ratio,bot=active[0].b;
    for(const r of active.slice(1)){if(r.time[0]>until)break;until=max(until,r.time[1]);ratio=hull(ratio,r.ratio);bot=min(bot,r.b);}
    if(until>=material[1]){rot=inter(rot,add(mul(u,ratio),sym(common)));bf=pt(max(b[0],bot));}
  }
  const P=div(mul(I(2),grad),mul(wlo,bf));
  const g=add(neg(u),sym(mul(P,add(k,div(mul(sq(whi),F),W)))));
  let a=add(g,rot),d=sub(g,rot);
  if(!side){a=neg(a);d=neg(d);}
  const local=bounds.find((_,j)=>end<=I(['.001','.003','.006'][j])[0]);
  if(local){a=inter(a,sym(as(local.absArate)));d=inter(d,sym(as(local.absDrate)));}
  const [la,ar]=logStep(logA,a,h),[ld,dr]=logStep(logD,d,h);logA=la;logD=ld;
  amin=min(amin,ar[0]);amax=max(amax,ar[1]);dmin=min(dmin,dr[0]);
  if(pos<dtHalf){ca=max(ca,mul(pt(ar[1]),pt(absTop(a)))[1]);cdPrice=max(cdPrice,mul(pt(dr[1]),pt(absTop(d)))[1]);}
  else{ca=max(ca,div(pt(absTop(sub(ar,one))),pt(pos))[1]);cdPrice=max(cdPrice,div(pt(absTop(sub(dr,one))),pt(pos))[1]);}
  const potential=div(mul(I(2),mul(k,ar)),b)[1];integral+=mul(pt(h),pt(potential))[1];
  pieces.push({h,k,a:ar,d:dr,potential});
  if(stop.has(i))prefix[i]={L:end,ca,cd:cdPrice,dmin,cmin};
  pos=end;
 }
 const tiny=div(mul(I(3),mul(sq(whi),mul(F,pt(amax)))),mul(b,W));
 const far=mul(zeta,smallExp(logA[1]))[1],reserve=amin-mul(pt(L),add(pt(far+integral),mul(tiny,pt(L))))[1];
 if(reserve<=0n||tiny[1]>=I('.050')[0])throw Error('zero-trace or off-shell form gate failed');
 let qmax=0n;
 for(let i=1;i<=N;i++){qmax=max(qmax,pieces[i-1].potential+tiny[1]);if(prefix[i])Object.assign(prefix[i],{alpha:reserve,qmax});}
 const moment=priceMoments(o,side);
 const result={side,scaleBits:128,parameterRootQ128:o.root,form:{L,bmin:b,tiny,far,alpha:reserve},prefix,models:moment,
           whole:prefix[N],absX:B,positiveResidual:F,layers:layers.map(r=>({ratio:r.ratio,bmin:r.b})),cells:N};
 return {model:{rows:pieces,L,bmin:b,tiny,far,zeroTraceReserve:reserve},receipt:integerStrings(result)};
}

function priceMoments(o,side){
 const total=I('.006'),out=[];let slope=null,def=0n,peak=0n,k2=0n,useAnalytic=true;
 for(let i=0;i<600;i++){
   const a=mul(total,qr(BigInt(i),600n))[0],b=mul(total,qr(BigInt(i+1),600n))[1];
   const z=o.polar(a,b),k=o.k(z),kp=o.kp(z),signed=side?kp:neg(kp),t=[a,b];
   if(useAnalytic){try{
     const zz=to160(z);for(const metric of o.ref){const e=metric.evaluate(zz,I160(1),zz);if(e.kError[1]||e.uError[1]){useAnalytic=false;break;}
        k2=max(k2,cd(absTop(e.k[2]),H));}
   }catch{useAnalytic=false;}}
   if(!i&&!useAnalytic)throw Error('root has no bounded analytic second derivative');
   const g=b<=I('.00021')[0]?o.kp(o.polar(0n,b)):null,s=g?(side?g:neg(g))[0]:fd(k[0]*Q,b);
   slope=slope===null?s:min(slope,s);peak=max(peak,k[1]);let d=k2;
   if(!useAnalytic){if(!a)throw Error('root denominator');d=cd(absTop(sub(mul(t,signed),k))*Q*Q,a*a);}
   def=max(def,d);
   if([20,40,100,300,600].includes(i+1))out.push({distance:(i+1)*.006/600,cQ128:String(slope),tkprimeMinusKOverTSquaredQ128:String(def),maxKQ128:String(peak)});
 }
 return out;
}

if(process.argv[1]===fileURLToPath(import.meta.url)){
 const read=n=>JSON.parse(readFileSync(new URL(n,import.meta.url)));
 const pre='2026-12-07-e68bc6c3-',prev='2026-12-06-e68bc6c3-';
 const data=read(prev+'amplitude-frozen-conformal-metric-data.json'),original=read(prev+'R487-final-physical-turning-circles-receipt.json'),turns=read('2026-12-08-e68bc6c3-R593-forty-seven-cap-inputs.json');
 if(turns.baseState!==original.stateSha256)throw Error('different current physical input');
 const current={roots:turns.roots.map(r=>({intervalQ160:r.intervalQ160}))},coverage=read(prev+'R487-low-schur-complete-material-receipt.json');
 const rows=[0,1].map(side=>lockedPositiveForm(data,original,current,coverage,null,side).receipt);
 const receipt={state:'R590 actual P46 rotation root',scaleBits:128,sides:rows};
 const output=JSON.stringify(receipt)+'\n';writeFileSync(process.argv[2],output);
 console.log(JSON.stringify({bytes:Buffer.byteLength(output),sha256:createHash('sha256').update(output).digest('hex'),sides:rows.map(r=>({side:r.side,whole:r.whole,models:r.models,form:r.form}))}));
}
