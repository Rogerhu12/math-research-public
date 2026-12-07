// Input: the JSON output argument of R590-physical-rotation-on-forty-seven-meridians.mjs.
import * as Q from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {readFileSync} from 'node:fs';
const {I,Z,U,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat}=Q;
const sum=(...xs)=>xs.reduce(add,Z),prod=(...xs)=>xs.reduce(mul,U),smaller=(a,b)=>a[1]<b[1]?a:b;
const upper=a=>toFloat(a)[1],roundPositive=v=>add(mul(I(v),I('1.00000000000004')),I('1e-120'));
function posterior(){
 let x=I('2.307967047e-7'),res=[];
 for(let i=0;i<8;i++){
  const mix=(a,b)=>add(I(a),mul(x,I(b)));
  const H=mix('1.684775e-11','1.236587e-5'),W=mix('1.157172e-15','7.824341e-9'),P=mix('1.158981e-11','8.860658e-6');
  const r=mix('1.963938e-17','1.473344e-11'),beta=mix('3.774255e-19','2.827149e-12');
  const V=add(W,prod(I(209199),sum(mul(I('1.000461'),r),beta,prod(I('1.000461'),I('4.283e-8'),P),mul(I('1.60320e-7'),add(H,W)),mul(I('.000128'),W),mul(x,I('1.361487502e-11')),mul(I('4.807519481e-7'),H),I('9.491e-19'))));
  const E=add(H,V),xn=div(add(I('2.535e-10'),mul(I('31.509222160'),E)),I('.00517906290'));
  res=[x,xn,E,scale(add(P,V),1,16),sum(I('4.362e-14'),mix('1.223e-17','9.551e-12'),V)].map(upper);
  x=xn;
 }
 return res;
}
function realSource(cuts){
 const omega=sqrt(I(1+9*47**2)),T=I('11.971');
 const a=add(I(4),div(I(64),omega)),b=scale(add(prod(I('13.261'),I('1.454'),I('1.27')),div(mul(I(600),sqrt(T)),omega)),1,16),k=div(mul(I('12.1'),sqrt(T)),omega);
 const acted=prod(I('2.823183e-11'),sqrt(sum(sq(a),sq(b),sq(k)))),base=I('8.441e-13'),external=prod(I('4.362e-14'),k);
 const shell=div(prod(I('2.207085e-7'),I('.00494'),sq(I('1.725')),sqrt(I('.0142'))),omega);
 const end=div(prod(I('1.000008'),sum(I('6.689e-15'),...cuts.map((c,i)=>prod(sq(I(i?'.009734':'.018316')),sum(prod(I('.604'),I(c[0])),prod(I('.012'),I(c[1]))))))),sqrt(omega));
 return [acted,base,external,shell,end,sum(acted,base,external,shell,end)].map(upper);
}

function body(mid,m,stored,window,F){
 const eta=scale(I('2.823183e-11'),1,16),xi=I('2.207085e-7');
 const ell=I(7/2048),left=6.215780,right=6.229946;
 const strip=I(window.physicalPhi),inflate=exp(scale(strip,m)),P=roundPositive(window.pw),A=roundPositive(window.aw),X=roundPositive(window.X),M=roundPositive(window.M),C=roundPositive(window.C);
 const windowW=roundPositive(window.W),windowLower=I(window.ReW),sf=I(window.widthY);
 const fb=F.reduce((a,x,k)=>add(a,mul(I(x),exp(scale(sf,k)))),Z);
 let bodySq=Z,cells=0,point=Z,cone=U;
 function cell(jet,w,length,inside){
  const z=jet.map(x=>I(x));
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
  grid.forEach((v,i)=>cell(v,smaller(I('.208'),prod(I(north?'.009734':'.01832'),exp(prod(I('1.002'),len,I(i+1))))),len,false));
 }
 const grid=stored.jets;
 grid.forEach((v,i)=>{
  const w=roundPositive(mid.upper[i][7]),a=mid.groups[i],b=mid.groups[i+1],len=add(sub(I(b),I(a)),I('1e-12'));
  if(a<right&&b>left){const span=sub(I(Math.min(b,right)),I(Math.max(a,left)));
   cell(v,w,add(span,I('1e-12')),true);cell(v,w,sub(len,span),false);
  }else cell(v,w,len,false);
 });
 return {strip,m,fb:upper(fb),raw:sqrt(bodySq),peak:upper(point),W:toFloat(cone)[0],cells};
}

function angular(files,grid){
 const m=46;
 const windows=[{physicalPhi:'.017',widthY:'.045',W:7.001,ReW:.56889,pw:1.511,aw:.514,X:8.152,C:7.525,M:1.141},...files.wide.rows];
 const priced=windows.map(w=>body(files.mid,m,grid,w,files.F));
 const sharp=I('6.689e-15'),wide=I('.025'),tail=[];
 for(const j of [47,64,128,256,512,1120,2049,4097]){
  const wave=sqrt(add(U,I((3*j)**2)));
  let r=null;let width=null;
  for(const y of priced){
   const b=prod(sqrt(I(2)),y.raw,exp(scale(y.strip,-j)));
   if(r===null||b[1]<r[1]){r=b;width=upper(y.strip);}
  }
  const bext=prod(I(66),sqrt(I('23.942')),I('8.699e-12'),exp(scale(I('.07158'),-j)));
  const cr=smaller(prod(sharp,exp(scale(log(I('1.01')),-j))),prod(wide,exp(scale(log(I('1.04')),-j))));
  const end=div(prod(I('1.000008'),cr),sqrt(scale(wave,2))),bodyAll=add(r,bext);
  tail.push({j,chosenRawStrip:width,rawBodyL2:upper(r),frozenExternalL2:upper(bext),polar:upper(end),weak:upper(add(div(bodyAll,wave),end)),oneLoss:j<128?null:upper(add(bodyAll,mul(wave,end))),twoLosses:j<256?null:upper(sum(mul(wave,bodyAll),prod(wave,wave,end)))});
 }
 return {m,windows:priced.map(a=>({strip:upper(a.strip),rawL2:upper(a.raw),W:a.W,referenceF:a.fb})),tail};
}

const read=n=>JSON.parse(readFileSync(new URL(n,import.meta.url)));
const z=JSON.parse(readFileSync(process.argv[2]));
const base='./2026-12-07-e68bc6c3-';
const files={mid:read(base+'R539-middle-radial-coefficient-receipt.json'),wide:read(base+'R567-balanced-angular-strip-receipt.json'),F:read('./2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json').parts.residual.coefficientwiseWholeRadialBounds};
const cuts=z.polar.map(p=>p.cut);
// R562 cap formula with its signed R570 baseline slope and the full R590 cut rows.
const capText=readFileSync(new URL(base+'R562-complete-projected-polar-gap.mjs',import.meta.url),'utf8');
let capSource=capText.slice(capText.indexOf('export function projectedCapGap'),capText.indexOf('if(process.argv')).replace('export function','function');
for(const [a,b] of [
 ["baselineFlux=I(north?'4.828840e-14':'8.46263e-13'),baseGap=div(baselineFlux,astar)","baseGap=I(north?'6.979e-19':'1.145e-16')"],
 ...['a','y','p'].map(k=>['scale(mul(w2hi,'+k+'),2)','mul(w2hi,'+k+')']),
 ["mul(I(45),I('.11'))","mul(I(138),I('.11'))"]]){
 if(!capSource.includes(a))throw Error('incompatible polar formula: '+a);
 capSource=capSource.replace(a,b);
}
const projectedCapGap=Function(...Object.keys(Q),'sum','prod','top',capSource+';return projectedCapGap;')(...Object.values(Q),sum,prod,upper);
const caps=cuts.map((cut,i)=>projectedCapGap(46,!!i,cut,{energy:'2.824e-11',zeroQuintic:true}));
const posteriorBounds=posterior(),weak=realSource(cuts);
const traceWide=caps.map((p,i)=>add(I(i?'.001579':'.002218'),prod(roundPositive(p.normalizedDirichletIncrement),exp(scale(log(div(I('1.04'),I('1.01'))),46)))));
if(traceWide.some(q=>upper(q)>=.00223)||weak[5]>=1.474776e-10||posteriorBounds[1]>=2.207084287e-7)throw Error('R590 enclosure failed');
console.log(JSON.stringify({posteriorBounds,caps,weak,angular:angular(files,{jets:z.middle,s:z.polar[0].jets,n:z.polar[1].jets})}));
