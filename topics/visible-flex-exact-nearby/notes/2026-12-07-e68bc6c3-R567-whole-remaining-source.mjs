import {I,Z,U,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {middleDirectionalRows} from './2026-12-07-e68bc6c3-R539-middle-radial-jet-prices.mjs';
import {polarDirectionalRows} from './2026-12-07-e68bc6c3-R539-outer-polar-green-prices.mjs';
import {directionalRowsForLockedField} from './2026-12-07-e68bc6c3-R567-complete-sixteen-mode-degree.mjs';
import {projectedCapGap} from './2026-12-07-e68bc6c3-R562-complete-projected-polar-gap.mjs';
const sum=(...xs)=>xs.reduce(add,Z),prod=(...xs)=>xs.reduce(mul,U),smaller=(a,b)=>a[1]<b[1]?a:b;
const upper=a=>toFloat(a)[1],roundPositive=v=>add(mul(I(v),I('1.00000000000004')),I('1e-120'));
export function remainingSource(m,J){
 const i=[3,7,15].indexOf(m);if(i<0||J<=m)throw Error('outside projected complement');
 const E=I(['2.135727e-9','3.465329e-9','1.681389e-9'][i]),qcost=m===15?Z:I('1.26e-10');
 const T=I('11.971'),wave=sqrt(add(U,I((3*J)**2)));
 const pureField=add(I(4),div(I(64),wave)),metric=scale(add(prod(I('13.261'),I('1.454'),I('1.27')),div(mul(I(600),sqrt(T)),wave)),1,16);
 const auxiliary=div(mul(I('12.1'),sqrt(T)),wave);
 const K=sqrt(sum(sq(pureField),sq(metric),sq(auxiliary)));
 const response=sum(mul(E,K),mul(qcost,pureField));
 const base=J>=8?I('8.559e-13'):div(I('7.608e-9'),wave);
 const xi=I(['3.25e-6','3.30e-6','2.50e-6'][i]);
 const rootShell=m===3?I('.01709'):I('.001961');
 const dforcing=m===3?I('.0405'):I('.818');
 const smooth=div(prod(xi,dforcing,sqrt(rootShell)),wave);
 const cap=I(['1.11e-12','1.26e-12','1.127e-12'][i]);
 const boundary=div(prod(I('1.000008'),sqrt(I(2)),sum(I('5.4e-10'),cap)),sqrt(wave));
 return {m,J,fieldTest:upper(pureField),metricTest:upper(metric),auxiliaryTest:upper(auxiliary),response:upper(response),baseline:upper(base),shell:upper(smooth),endpoints:upper(boundary),whole:upper(sum(response,base,smooth,boundary))};
}

function body(mid,m,stored,window,F){
 const i=[3,7,15].indexOf(m),energy=I(['2.135727e-9','3.465329e-9','1.681389e-9'][i]),eta=scale(energy,1,16),xi=I(['3.25e-6','3.30e-6','2.50e-6'][i]);
 const ell=I(m===3?7/2048:1/2048),left=m===3?6.212:6.23048,right=m===3?6.231:6.233;
 const strip=I(window.physicalPhi),inflate=exp(scale(strip,m)),P=roundPositive(window.pw),A=roundPositive(window.aw),X=roundPositive(window.X),M=roundPositive(window.M),C=roundPositive(window.C);
 const windowW=roundPositive(window.W),windowLower=I(window.ReW),sf=I(window.widthY);
 const fb=F.reduce((a,x,k)=>add(a,mul(I(x),exp(scale(sf,k)))),Z);
 let bodySq=Z,cells=0,point=Z,cone=U;
 function cell(jet,factor,w,length,inside){
  const fixed=m===15?Array(6).fill('0'):['2.85e-12','2.048e-11','2.437e-12','1.006e-9','1.006e-9','1.006e-9'];
  const z=jet.map((x,i)=>add(mul(I(factor),I(x)),I(fixed[i])));
  let g=mul(I('1.235'),eta),s=scale(eta,14),k=mul(I('2499.092'),eta);
  if(inside){
   const w0=I('1.58'),base=I('2.32'),der=I('.789'),u=I('.4'),d=mul(xi,sq(ell)),t=mul(xi,ell);
   g=add(g,d);s=add(s,div(t,w0));k=add(k,div(xi,sq(w0)));
   [mul(base,d),div(mul(base,t),w0),div(mul(der,d),w0),div(mul(base,sum(xi,mul(u,t))),sq(w0)),
    div(mul(der,sum(t,mul(u,d))),sq(w0)),div(sum(mul(I('3.132'),d),prod(u,base,t)),sq(w0))].forEach((v,i)=>{z[i]=add(z[i],v);});
  }
  const [v,rad,ang,rr,ra,aa]=z.map(h=>mul(h,inflate)),e=exp(g),e2=sq(e),de=sub(e,U),de2=sub(e2,U);
  const dp=sum(mul(de,P),mul(e,rad)),da=sum(mul(de,A),mul(e,ang));
  const dw=sum(scale(v,2),mul(dp,sum(scale(P,2),dp)),mul(da,sum(scale(A,2),da)));
  const h=(v,b,t)=>sum(mul(de2,sum(U,b)),mul(e2,sum(v,mul(s,t))));
  const dx=h(rr,X,sum(P,rad)),dc=h(aa,C,sum(P,rad)),dm=h(ra,M,sum(A,ang));
  const K=I('5.0'),dk=sum(mul(de2,K),mul(e2,k)),f=sum(fb,mul(C,dx),mul(X,dc),scale(mul(M,dm),2),mul(dx,dc),sq(dm),mul(dk,sum(windowW,dw)),mul(K,dw));
  const wl=sub(windowLower,dw);if(wl[0]<=0n)throw Error('lost strip');
  if(wl[0]<cone[0])cone=wl;
  const weighted=div(prod(sq(w),e2,f),mul(wl,sqrt(wl)));
  const total=weighted;
  bodySq=sum(bodySq,mul(length,sq(total)));if(total[1]>point[1])point=total;cells++;
 }
 for(const north of [false,true]){
  const grid=north?stored.n:stored.s;
  const len=scale(I(north?'3.060000001':'2.400000001'),1,240);
  grid.forEach((v,i)=>cell(v,m===15?1.25:2,smaller(I('.208'),prod(I(north?'.009734':'.01832'),exp(prod(I('1.002'),len,I(i+1))))),len,false));
 }
 const grid=stored.jets;
 grid.forEach((v,i)=>{
  const w=roundPositive(mid.upper[i][7]),a=mid.groups[i],b=mid.groups[i+1],len=add(sub(I(b),I(a)),I('1e-12'));
  if(a<right&&b>left){const span=sub(I(Math.min(b,right)),I(Math.max(a,left)));
   cell(v,m===15?'1.25':'2.24',w,add(span,I('1e-12')),true);cell(v,m===15?'1.25':'2.24',w,sub(len,span),false);
  }else cell(v,m===15?'1.25':'2.24',w,len,false);
 });
 return {strip,m,fb:upper(fb),raw:sqrt(bodySq),peak:upper(point),W:toFloat(cone)[0],cells};
}
function input(files,m,stored){
 if(stored)return stored;
 if(m===15)return directionalRowsForLockedField(files.mid,files.outer);
 return {jets:middleDirectionalRows(files.mid,m),s:polarDirectionalRows(files.outer,m,false).jets,n:polarDirectionalRows(files.outer,m,true).jets};
}
export function inspectAngular(files,m,stored){
 const i=[3,7,15].indexOf(m);if(i<0)throw Error('unknown shooting input');
 const E=I(['2.135727e-9','3.465329e-9','1.681389e-9'][i]),grid=input(files,m,stored);
 const windows=[{physicalPhi:'.017',widthY:'.045',W:7.001,ReW:.56889,pw:1.511,aw:.514,X:8.152,C:7.525,M:1.141},...files.wide.rows];
 const priced=windows.map(w=>body(files.mid,m,grid,w,files.F));
 const sharp=I(['1.11e-12','1.26e-12','1.127e-12'][i]),wide=I('.025'),tail=[];
 for(const j of [16,47,128,256,512,1120,2049,4097]){
  const wave=sqrt(add(U,I((3*j)**2)));
  let r=null;let width=null;
  for(const y of priced){
   const b=prod(sqrt(I(2)),y.raw,exp(scale(y.strip,-j)));
   if(r===null||b[1]<r[1]){r=b;width=upper(y.strip);}
  }
  const ss=m===15?I('.07158'):I('.017'),bext=prod(I(m===15?'66':'44'),sqrt(I('23.942')),E,exp(scale(ss,-j)));
  const cr=smaller(prod(sharp,exp(scale(log(I('1.01')),-j))),prod(wide,exp(scale(log(I('1.04')),-j))));
  const end=div(prod(I('1.000008'),cr),sqrt(scale(wave,2))),bodyAll=add(r,bext);
  tail.push({j,chosenRawStrip:width,rawBodyL2:upper(r),frozenExternalL2:upper(bext),polar:upper(end),weak:upper(add(div(bodyAll,wave),end)),oneLoss:j<128?null:upper(add(bodyAll,mul(wave,end))),twoLosses:j<256?null:upper(sum(mul(wave,bodyAll),prod(wave,wave,end)))});
 }
 return {m,windows:priced.map(a=>({strip:upper(a.strip),rawL2:upper(a.raw),W:a.W,referenceF:a.fb})),tail};
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const read=name=>JSON.parse(readFileSync(new URL('./'+name+'.json',import.meta.url)));
 const root='2026-12-07-e68bc6c3-',files={mid:read(root+'R539-middle-radial-coefficient-receipt'),outer:read(root+'R539-outer-polar-coefficient-receipt'),wide:read(root+'R567-balanced-angular-strip-receipt'),F:read('2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt').parts.residual.coefficientwiseWholeRadialBounds};
 const fifteen=directionalRowsForLockedField(files.mid,files.outer);
 const caps=[false,true].map((n,i)=>projectedCapGap(15,n,fifteen.cut[i],{energy:'1.681389e-9',zeroQuintic:true}));
 console.log(JSON.stringify({caps,rows:[3,7,15].map(m=>({widths:inspectAngular(files,m,m===15?fifteen:null),all:remainingSource(m,m+1),common:remainingSource(m,16)}))},null,2));
}
