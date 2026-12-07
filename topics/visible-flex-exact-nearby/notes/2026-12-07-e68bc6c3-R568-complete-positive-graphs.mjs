import {I,Z,U,add,sub,mul,div,sq,sqrt,exp,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directionalRowsForLockedField} from './2026-12-07-e68bc6c3-R567-complete-sixteen-mode-degree.mjs';
import {createHash} from 'node:crypto';
import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';

const sum=(...x)=>x.reduce(add,Z),prod=(...x)=>x.reduce(mul,U);
const upper=x=>toFloat(x)[1],lower=x=>toFloat(x)[0];
const min=(a,b)=>[a[0]<b[0]?a[0]:b[0],a[1]<b[1]?a[1]:b[1]];
const max=(a,b)=>[a[0]>b[0]?a[0]:b[0],a[1]>b[1]?a[1]:b[1]];
const pos=x=>add(mul(I(x),I('1.000000000001')),I('1e-15'));
const energy=I('1.681389e-9'),eta=div(energy,I(16));
const gridBreaks=[[[2.1504,'.028177'],[3.9149,'.465527']],[[1.3999,'.006179'],[3.0166,'.025067'],[4.0833,'.123323'],[4.8666,'.475080']]];
const slopes=['1.275516','3.042810'],W=I('4.4243'),P=I('1.512'),A=I('.513');
function charge(base,jets,side,end,cross,g,g1,g2,increment=null,amplitude=eta){
 const [w,iw,b,W0,X,C,M,K,diff,ratio,u]=base;
 const zeta=I(gridBreaks[side].find(([t])=>end+1e-10<t)?.[1]??slopes[side]);
 const xi=I(cross?'2.5e-6':'0'),ell=I(1/2048),t=mul(xi,ell),d=mul(t,ell),ii=I('.634'),uu=I('.4'),amp=I('2.32'),ay=I('.789');
 const extra=[mul(d,amp),prod(ii,t,amp),prod(ii,d,ay),prod(sq(ii),amp,sum(xi,mul(uu,t))),prod(sq(ii),ay,sum(t,mul(uu,d))),mul(sq(ii),sum(mul(I('3.132'),d),prod(uu,amp,t)))];
 const [h,p,a,hxx,hxy,hyy]=jets.map((x,k)=>add(add(mul(I('1.25'),I(x)),extra[k]),increment?.[k]??Z));
 const ds=mul(I('2.00001'),add(mul(g,amplitude),d)),du=add(mul(g1,amplitude),t);
 const dW=sum(mul(I(2),h),mul(add(U,ds),sum(prod(I(2),P,p),prod(I(2),A,a),sq(p),sq(a))),mul(I('2.55'),ds));
 const frame=(x,amp,ang,slope)=>sum(mul(ds,amp),mul(add(U,ds),sum(x,prod(du,iw,add(ang,slope)))));
 const dX=frame(hxx,add(U,X),P,p),dC=frame(hyy,add(U,C),P,p),dM=frame(hxy,M,A,a);
 const dK=sum(mul(ds,K),mul(add(U,ds),sum(mul(g2,amplitude),mul(xi,sq(ii)))));
 const F=sum(I('1.885e-9'),mul(C,dX),mul(X,dC),prod(I(2),M,dM),mul(dX,dC),sq(dM),mul(K,dW),mul(dK,add(W,dW)));
 const V=sum(mul(I(2),dK),div(mul(I(3),F),sub(W0,dW))),Q=div(b,sub(b,dC)),R=prod(zeta,sq(iw)),pR=prod(w,p,R);
 const potential=mul(Q,sum(mul(W,sum(mul(I(2),dK),prod(I(2),K,ds))),div(mul(I(3),F),sub(U,div(dW,W0))),prod(I(2),K,W,pR),prod(W,V,add(pR,ds))));
 const drift=prod(Q,W,R,sum(mul(du,diff),mul(add(u,du),add(dX,dC)),prod(u,ratio,dC)));
 const renorm=prod(Q,W,I(2),K,div(dC,b)),T=sum(potential,drift,renorm);
 const e=sum(sq(w),prod(P,w,zeta)),de=sum(mul(ds,sq(w)),prod(p,w,zeta));
 const direct=div(sum(mul(V,add(e,de)),prod(I(2),K,de),mul(zeta,sum(mul(du,diff),mul(add(u,du),add(dX,dC)))),mul(dC,sum(div(prod(I(2),K,e),b),prod(u,ratio,zeta)))),sub(b,dC));
 const defect=min(direct,div(mul(max(Z,sub(T,I('.005'))),e),mul(W0,b)));
 const dD=div(sum(dC,prod(add(C,dC),I('1.501'),div(dW,sub(W0,dW)))),mul(W0,sqrt(W0)));
 return {defect,T,dD,F,dW,dX,dM,dC};
}
function natural(mid,outer,rows,transfer=null){
 const regions=[[],[],[],[]],bound=(s,n)=>I(s?n[1]:n[0]);
 for(const s of [0,1]){
  const b=bound(s,['.5507','.4724']),W0=bound(s,['.6444','1.1246']),cMax=bound(s,['2.88','1.398']);
  for(let i=0;i<mid.upper.length;i++){
   const l=mid.groups[i],r=mid.groups[i+1];if(s?r<6.230:l>4.672)continue;
   const data=mid.upper[i].map(pos),iJ=mul(W,sqrt(W)),C=min(cMax,mul(data[12],iJ)),ratio=data[10];
   const base=[data[7],data[8],b,W0,min(I('8.152'),mul(data[14],iJ)),C,min(I('1.141'),mul(data[13],iJ)),min(I('2.51'),data[15]),min(I('7.764'),mul(ratio,C)),ratio,min(I('1.002'),data[9])];
   const ctrl=l<6.757&&r>4.647;regions[2*s].push(charge(base,rows.jets[i],s,s?11.969690529955187-l:r,i===56,I('1.235'),ctrl?I('13.261'):Z,ctrl?I('2499.092'):Z,transfer?.field(base,s,'middle'),transfer?.amplitude));
  }
  const data=outer.rows.filter(k=>k.side===(s?'north':'south')),grid=s?rows.n:rows.s;
  const length=bound(s,['2.4','3.06']),cut=bound(s,['.01831563','.00973327']);
  for(let i=0;i<240;i++){
   const end=(i+1)*(s?3.06:2.4)/240,row=data.find(v=>v.length+1e-10>=end);
   const t=div(mul(I(i),sub(length,I('1e-10'))),I(240)),iw=div(U,mul(cut,exp(mul(I('.97'),t))));
   const C=cMax,ratio=pos(row.ellipticCoefficients[0]);
   const w=min(pos(row.wUpper),prod(cut,I('1.000004'),exp(mul(I('1.002'),pos(end)))));
   const base=[w,iw,b,W0,mul(C,add(U,ratio)),C,mul(C,div(pos(row.ellipticCoefficients[1]),I(2))),bound(s,['.999','2.51']),mul(ratio,C),ratio,I('1.002')];
   regions[2*s+1].push(charge(base,grid[i],s,end,false,s?I('1.235'):Z,Z,Z,transfer?.field(base,s,i===0?'near':'polar'),transfer?.amplitude));
  }
 }
 const summary=regions.map(a=>Object.fromEntries(Object.keys(a[0]).map(k=>[k,upper(a.reduce((v,r)=>max(v,r[k]),Z))])));
 const robin=[['1.347589683','1.275515444'],['.459475923','3.042809897']].map(([n,z],s)=>upper(mul(add(I(n),pos(Math.max(summary[2*s].dD,summary[2*s+1].dD))),I(z))));
 const south=Math.max(summary[0].defect,summary[1].defect),north=Math.max(summary[2].defect,summary[3].defect);
 if(south>=.002757131||north>=.002777772||robin[0]>=(transfer?.robin[0]??1.719628)||robin[1]>=(transfer?.robin[1]??1.398467)||summary.some(v=>v.F>=(transfer?.force??.000856)))throw Error('natural cap budget');
 return {summary,robin};
}

export function transferPositiveCaps(mid,outer,transfer){
 return natural(mid,outer,directionalRowsForLockedField(mid,outer),transfer);
}

function raw(src,directed,rows){
 let code=src.split('\n').filter(l=>!l.startsWith('import ')).join('\n').split('if(typeof process')[0].replace('export function','function');
 if(!code.includes("I('.000064895')")||!code.includes("energy=I('2.135727e-9')"))throw Error('raw template layout');
 code=code.replace("I('.000064895')","I('.000856')").replace("const q=I('2.849424e-12'),qp=I('2.047814e-11'),qa=I('2.436718e-12');","const q=Z,qp=Z,qa=Z;")
 .replace("prod(I('1.01'),I('1.01'),I('1.01'))","Array(15).fill(I('1.01')).reduce(mul,U)").replace('sqrt(I(7))','sqrt(I(31))').replace('sqrt(I(6))','sqrt(I(30))')
 .replace("I('2.135727e-9')","I('1.681389e-9')").replace(/const jet=\(side===[^;]+;/,"const jet=rows.cut[side==='south'?0:1].map(I);")
 .replace('prod(I(2),sq(wh),c)','prod(I("1.25"),sq(wh),c)')
 .replaceAll("prod(I(9),","prod(I(45),").replace("'.001202','.001181174'","'.00125','.001181174'").replace("'.000144','.000139510'","'.00021','.000139510'")
 .replace("assert(delta[1]<I('.10')[0]","assert(delta[1]<I('.99')[0]").replace("scope:'R556 actual nonlinear four-mode zero with prescribed irrational rotation; both genuine raw caps, all angular orders and all intermediate modes'","scope:'R567 sixteen-mode solution surface and both complete raw caps'");
 return Function(...Object.keys(directed),'rows',code+'\nreturn priceR559();')(...Object.values(directed),rows);
}

export function completeCaps(mid,outer,template){
 const hash=createHash('sha1').update('blob '+Buffer.byteLength(template)+'\0').update(template).digest('hex');
 if(hash!=='0b8089a41d64c9f106c9866ca9ce616ed6ef09a6')throw Error('raw multiplier template changed');
 const rows=directionalRowsForLockedField(mid,outer);
 const naturalPort=natural(mid,outer,rows),rawPort=raw(template,{I,Z,U,add,sub,mul,div,sq,sqrt,exp,log,toFloat},rows);
 const caps=rawPort.caps.map((p,s)=>{
  const a=sub(I(s?'.000137':'.00116'),pos(p.curvatureChange));
  const cubic=lower(mul(exp(I('-.001')),sub(a,mul(I('2.51'),I(s?'.00000017':'.0000091')))));
  if(cubic<=(s?.00013:.0011)||p.curvatureTotal>=(s?.00015:.00125)||p.relativeRaw>=(s?.047619:.050988))throw Error('polar cubic or complete raw budget');
  return {side:p.side,angularInput:p.angularInput,curvatureChange:p.curvatureChange,curvatureTotal:p.curvatureTotal,positiveFirstPolarHarmonic:lower(a),rescaledCubicLower:cubic,Qbridge:p.Qbridge,zeroTurnTraceSquared:p.zeroTurnL2Squared,relativeRaw:p.relativeRaw,poissonExcess:p.rawVersusNaturalPoissonExcess};
 });
 return {reference:rawPort.baseState,modes:16,xi:'.0000025',energy:'1.681389e-9',regionOrder:['S-middle','S-polar','N-middle','N-polar'],absoluteMargin:[.002757131,.002777772],...naturalPort,caps};
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const read=k=>readFileSync(new URL('./2026-12-07-e68bc6c3-'+k,import.meta.url),'utf8');
 const mid=JSON.parse(read('R539-middle-radial-coefficient-receipt.json')),outer=JSON.parse(read('R539-outer-polar-coefficient-receipt.json'));
 console.log(JSON.stringify(completeCaps(mid,outer,read('R556-raw-polar-response.mjs')),null,2));
}
