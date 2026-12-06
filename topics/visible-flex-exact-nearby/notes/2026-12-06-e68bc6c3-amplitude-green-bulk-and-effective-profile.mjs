import {ONE,I,U,Z,add,sub,mul,div,sq,abs,min,max,hull,scale,exp,log,sqrt,toFloat,fromHex} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';

export function frozenGreenMass(data,harmonic,{innerStep=2048,cellStep=128}={}) {
 if(innerStep%cellStep||innerStep<256||cellStep%16)throw Error('dyadic quadrature alignment');
 const eta=4.061398403453756e-6,lambda=6.581255954053919e-7,
  m=directedR487Metric(data,{eta,lambda,order:0}),S=m.southJoin,
  rho=sqrt(sub(U,sq(I('.998')))),c=I(harmonic.normalization.center),
  bytes=typeof Uint8Array.fromBase64==='function'?Uint8Array.fromBase64(harmonic.HBinary64LE):Uint8Array.from(Buffer.from(harmonic.HBinary64LE,'base64')),
  view=new DataView(bytes.buffer,bytes.byteOffset,bytes.byteLength),b=harmonic.HCols,T=harmonic.time.map(I),
  rows=T.map((_,i)=>{const v=Array.from({length:b},(_,j)=>I(view.getFloat64(8*(b*i+j),true)));
    let r=0n;for(let j=1;j<b;j++)r+=abs(v[j]);return add(sub(v[0],c),[-r,r]);}),
  t0=4.625,t1=6.8125,h=I(1/innerStep),hc=I(1/cellStep),rangeU=I('1.001'),
  second=I('9.55'), L=fromHex(data.knots.at(-1)[0]),tt=x=>sub(x,S);
 function southW(t){const a=exp(tt(t));return div(scale(a,2),add(add(U,rho),mul(sub(U,rho),sq(a))));}
 function northY(t){const x=exp(scale(sub(tt(t),L),2)),y=div(U,x);
   return sqrt(add(I('.4175'),add(mul(I('.29125'),add(x,y)),mul(I('.375'),sub(x,y)))));}
 const at=new Map();let lw=log(southW(I(t0)));
 for(let j=t0*innerStep;j<t1*innerStep;j++){
   if(j%(innerStep/cellStep)===0)at.set(j/innerStep,lw);
   const x=tt(I((j+.5)/innerStep)),v=m.evaluate(x,U,x),ui=add(v.u[0],[-abs(v.uError),abs(v.uError)]),
    err=mul(second,scale(sq(h),1,4));lw=add(lw,add(mul(h,ui),[-err[1],err[1]]));
 }
 at.set(t1,lw);const w1=exp(lw),n1=northY(I(t1)),penalty=exp(scale(mul(rangeU,hc),-1));
 let mass=Z,area=Z,i=0,j=0;
 for(let t=.5;t<11.4375;t+=1/cellStep){
   const lo=I(t),hi=add(lo,hc),mid=scale(add(lo,hi),1,2),left=sub(lo,I('.002001')),right=add(hi,I('.002001'));
   while(i+1<T.length&&T[i+1][1]<left[0])i++;
   j=Math.max(j,i+1);while(j<T.length-1&&T[j][0]<right[1])j++;
   let bH=0n;for(let n=i;n<=j;n++)bH=max(bH,abs(rows[n]));
   const x=[bH,bH],ex=exp(x),sh=div(I(4),sq(add(ex,div(U,ex))));
   let w2;if(t<t0)w2=mul(sq(southW(mid)),penalty);
   else if(t>=t1)w2=mul(sq(div(mul(w1,n1),northY(mid))),penalty);
   else w2=mul(sq(exp(at.get(t))),sq(penalty));
   mass=add(mass,mul(hc,mul(w2,sh)));area=add(area,mul(hc,w2));
 }
 const density=div(sqrt(I('.63157593')),mul(I('4.42424'),sqrt(I('4.42424')))),
  integral=mul(mass,density),factor=div(scale(I(harmonic.normalization.A),2),I(harmonic.normalization.reference));
 return {stateSha256:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',innerMidpoints:(t1-t0)*innerStep,areaCells:(11.4375-.5)*cellStep,
  wAtOuterJoin:toFloat(w1),densityLower:toFloat(density)[0],wSquaredIntegralLower:toFloat(area)[0],weightedWSquaredIntegralLower:toFloat(mass)[0],
  perTwoPiBulkAreaLower:toFloat(integral)[0],perTwoPiNormalizedBulkLower:toFloat(mul(factor,integral))[0]};
}export function physicalProfileTransfer(bulk){
 const e=I('.00001'),cr=I('.38823'),cc=I('.24325'),pg=I('1.511'),Wmax=I('1.722'),um=I('1.001'),
  Kmax=I('9.582'),A=I('8.152'),M=I('1.141'),C=I('7.525'),strip=I('.005'),k0=I('1.99947'),
  delta=I('2.00003'),ev=add(add(U,pg),add(e,delta)),
  ratio=div(ev,cr),j0=add(I(2),div(ratio,sub(U,mul(e,ratio)))),
  centerC=add(div(M,strip),add(mul(um,add(A,C)),mul(Kmax,mul(pg,Wmax)))),
  heTime=add(div(U,strip),add(scale(um,2),mul(Kmax,Wmax))),
  mgTime=add(mul(add(pg,e),Wmax),add(mul(Wmax,add(add(A,U),e)),mul(um,add(pg,e)))),
  eTime=add(heTime,add(mgTime,mul(I('2.0001'),Wmax))),
  jTime=add(mul(I(50),j0),add(scale(Wmax,2),div(add(eTime,mul(ratio,centerC)),sub(cr,mul(e,ev))))),
  jj=div(ev,cc),jAngle=div(add(I(2),div(jj,sub(U,mul(e,jj)))),strip),
  den=S=>sub(sq(I(S)),add(scale(e,2),I('.00000002'))),
  edgeS=div(exp(add(I('-6.999'),scale(e,2))),den('2.0901')),
  edgeN=div(mul(sq(I('.0097333034')),exp(add(I('1.001'),scale(e,2)))),den('2.0967')),
  lowerW=sub(I('.63157593'),I('.0001201')),r2=I('4.424261'),areaFactor=mul(exp(negate(scale(e,2))),div(sqrt(lowerW),mul(r2,sqrt(r2)))),
  lowerBulk=mul(I(bulk.weightedWSquaredIntegralLower),mul(k0,areaFactor));
 if(j0[1]>=I('13.7')[0]||jTime[1]>=I(9500)[0]||jAngle[1]>=I(4200)[0]||lowerBulk[0]<=I('.58876')[1])throw Error('profile-transfer budget');
 return {realLogPerNorm:toFloat(j0)[1],radialLogPerNorm:toFloat(jTime)[1],angularLogPerNorm:toFloat(jAngle)[1],
   southCutoffCostPerTwoPi:toFloat(edgeS)[1],northCutoffCostPerTwoPi:toFloat(edgeN)[1],bothIncludingFactor:toFloat(scale(add(edgeS,edgeN),2))[1],
   normalizedBulkPerTwoPiOnBall:toFloat(lowerBulk)[0]};
}
function negate(a){return [-a[1],-a[0]]}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('amplitude-green-bulk-and-effective-profile.mjs')){
 const {readFileSync}=await import('node:fs'),read=name=>JSON.parse(readFileSync(new URL(name,import.meta.url),'utf8')),
   h=read('./2026-12-06-e68bc6c3-R487-scalar-harmonic-coordinate-checkpoint.json'),
   d=read('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),bulk=frozenGreenMass(d,h);
 console.log(JSON.stringify({bulk,transfer:physicalProfileTransfer(bulk)},null,2));
}
