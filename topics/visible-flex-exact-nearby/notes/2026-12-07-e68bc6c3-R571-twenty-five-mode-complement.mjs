import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directionalRowsForLockedField} from './2026-12-07-e68bc6c3-R567-complete-sixteen-mode-degree.mjs';
const prefix='./2026-12-07-e68bc6c3-', path=new URL(prefix+'R562-whole-material-body-transfer.mjs',import.meta.url);
let source=readFileSync(path,'utf8');
if(createHash('sha1').update('blob '+Buffer.byteLength(source)+'\0').update(source).digest('hex')!=='3d79a5ceea9edc4840a3dcb1b0f7d18ec1c6a809') throw Error('Wrong reference source');
function replaceOne(a,b){if(source.split(a).length!==2)throw Error('Unexpected branch'); source=source.replace(a,b);}
replaceOne("15:{energy:'1.681389e-9'","15:{energy:'1.68235e-9'");
replaceOne('const v=evaluateCell(r,m,inside);',"r.which=(interval[1]<=4.29||interval[0]>=7.11)?'raw':(interval[0]>=4.54&&interval[1]<=6.86)?'type':'mixed';const v=evaluateCell(r,m,inside);");
replaceOne('angular:m===15?rawAngular:hi(rawAngular,typeAngular)','angular:r.which==="raw"?rawAngular:r.which==="type"?typeAngular:hi(rawAngular,typeAngular)');
source=source.split('if(process.argv')[0].replace(/from '(\.\/[^']+)'/g,(_,name)=>'from '+JSON.stringify(new URL(name,path).href));
const {materialBodyTransfer}=await import('data:text/javascript;base64,'+Buffer.from(source).toString('base64'));
const sum=(...xs)=>xs.reduce(add,Z),prod=(...xs)=>xs.reduce(mul,U),hi=(a,b)=>a[1]>b[1]?a:b;
function fixedUpper(mid,outer,rows){
 const R=I('1.2e-12'),c=I('1.002'),r=sqrt(I(31)),A=mul(I('29.758'),R),AA=mul(I('997.858'),R);
 function extend(row,iw,inMid){
  const pp=I(inMid?'2.047e-10':'4.601e-11'),p=mul(r,pp),q=mul(r,inMid?prod(I('1.005'),add(mul(I(1150),pp),mul(I(25000),R))):add(mul(I('22.9'),pp),mul(I(1750),R)));
  const x=[mul(I('1.841'),R),mul(iw,p),mul(iw,A),prod(sq(iw),add(q,mul(c,p))),prod(sq(iw),add(mul(I(45),p),mul(c,A))),prod(sq(iw),add(AA,mul(c,p)))];
  return row.map((v,i)=>add(I(v),div(x[i],I('1.25'))));
 }
 function pol(side){
  const len=I(side?'3.06':'2.4'),w=I(side?'.00973327':'.01831563'),grid=side?rows.n:rows.s;
  return grid.map((row,i)=>extend(row,div(U,mul(w,exp(prod(I('.97'),I(i),div(sub(len,I('1e-10')),I(240)))))),false));
 }
 const layout={jets:rows.jets.map((row,i)=>extend(row,mul(I('1.000001'),I(mid.upper[i][8])),true)),s:pol(0),n:pol(1)};
 const b=materialBodyTransfer(mid,outer,15,layout),a=materialBodyTransfer(mid,outer,15,layout,([l,h],w)=>[l>6.757||h<4.6473?Z:mul(I('13.261'),w),h<4.6473?Z:I('1.235')]);return {b,a};
}
function complementPrice(r){
const P=I('1.52'),A=I('.515'),w=I('1.724'),W=I('.629'),v=I('2.214'),bj=I('3.65'),T=I('11.971'),g=I('1.235');
const e=I(1/32768),R=I('4.448e-9'),kappa=I('1.683e-9'),kw=I('12.1');
const dw=I('.000026931'),J=I('.157'),Wcap=I('3.46'),rel=sub(exp(scale(log(sub(U,div(dw,Wcap))),-3,2)),U);
const patch=(previous,change)=>mul(J,add(mul(I(previous),rel),mul(add(U,rel),I(change))));
const pD=patch('3.860','.000126016'),pS=patch('.071','.000130609'),pA=patch('4.274','.01272819');
const pRad=hi(I(r.b.pointwise.radial),pD),pMix=hi(I(r.b.pointwise.mixed),pS);
const layer=prod(I(2),e,I(72),sq(I('1.00002')),pA);
const grad=add(hi(pRad,I(r.b.pointwise.angular)),pMix),geometric=hi(I(r.b.pointwise.potential),mul(I('.0008'),rel));
let C=U;for(let j=1;j<=24;j++)C=add(C,div(I(2),sqrt(I(1+9*j*j))));C=sqrt(mul(I('1.000000001'),C));
const slope=div(prod(I(2),w,bj,sqrt(add(sq(P),sq(A)))),sqrt(W));
const bodyResidual=sum(prod(I(3),R,C,add(div(I(2),W),slope)),div(prod(I(3),kappa,kw),W),div(prod(I(3),sq(w),I('1.885e-9')),mul(sq(W),sqrt(W))));
const cap=add(I('.000019785'),mul(I('1.0000161'),sum(I('.000003132'),mul(I('2.01'),I('.000002323')),I('1e-7'))));
const field=sum(hi(grad,geometric),layer,bodyResidual,cap,I('1e-8'),I('.000001177'));
const Gp=I('22.87'),av=sub(div(scale(v,6),W),U),avd=scale(add(div(mul(w,sqrt(add(sq(P),sq(A)))),W),mul(v,slope)),6);
const Cres=sum(mul(g,av),mul(Gp,av),mul(g,avd));
const etaResidual=div(add(mul(R,Cres),prod(kappa,kw,sqrt(T),g,av)),I(16));
const eta=sum(I(r.a.volumeEtaOver16),I('.000001'),I('.000007131'),I('.000001560'),I('.000037153'),I('.00000005'),I('.000018546'),etaResidual);
const delta=sqrt(add(sq(field),sq(eta))),m2=I('3534.473'),m3=I('1502.783'),g2=sub(div(U,m2),delta),g3=sub(div(U,m3),delta);
const res=Object.fromEntries(Object.entries({pD,pS,pA,layer,grad,geometric,C,slope,bodyResidual,cap,field,Cres,etaResidual,eta,delta,secondComplementInverse:div(U,g2),thirdComplementInverse:div(U,g3),scalarSchurSecondOrder:div(sq(delta),g2)}).map(([k,a])=>[k,toFloat(a)[1]]));
return res;
}
const input=s=>JSON.parse(readFileSync(new URL(prefix+'R539-'+s+'-coefficient-receipt.json',import.meta.url),'utf8'));
const middle=input('middle-radial'),outer=input('outer-polar'),rows=directionalRowsForLockedField(middle,outer);
const core=fixedUpper(middle,outer,rows),complete=complementPrice(core);
if(complete.delta>=.000132408 || complete.secondComplementInverse>=6643.638 || complete.thirdComplementInverse>=1876.087)throw Error('Compression gate');
console.log(JSON.stringify({core,complete},null,2));
