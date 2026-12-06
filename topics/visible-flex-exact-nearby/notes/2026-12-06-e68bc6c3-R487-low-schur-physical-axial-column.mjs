import {I,U,add,sub,mul,div,sq,sqrt,scale,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

export function pricePhysicalAxialColumn(){
 const sum=(...xs)=>xs.reduce(add),prod=(...xs)=>xs.reduce(mul),hyp=(x,y)=>sqrt(add(sq(x),sq(y)));
 const pi=I('3.141592653590'),W=I('.63157593'),w=I('1.722'),r=I('2.105'),T=I('11.970');
 const Fc=I('.000000001885'),Fi=I('.000000001004317'),w2=I('2.966'),w32=mul(W,sqrt(W));
 const r0=I('2.10'),p0=I('.021'),b0=I('2.20'),sig=I('.9998'),h=I('.9999'),x=div(p0,r0),cb=I('.9997');
 const ends=[{wl:I('.01831'),wh:I('.01832'),dp:I('.000000003212'),slope:I('.000014227'),rmin:I('2.10218586')},
             {wl:I('.0097332'),wh:I('.0097334'),dp:I('.0000000002076'),slope:I('.00000019704'),rmin:I('2.10317612')}];
 const coef=div(add(I('8.151067'),I('1.140087')),w32),corr=div(Fc,mul(I('.38823342'),w32)),cutCoef=div(scale(b0,2),prod(I('4.4'),sqrt(I('4.4'))));
 for(const e of ends){
  const dsig=div(prod(p0,e.dp),prod(sq(r0),sig,e.wl)),absP=mul(e.wh,p0);
  e.spin=div(add(prod(dsig,add(U,div(prod(absP,b0),prod(sq(r0),sq(sig))))),
    div(prod(e.dp,add(b0,div(p0,e.wl))),prod(sq(r0),sig))),sq(h));
  e.rawCov=div(prod(e.dp,sum(U,div(x,h),div(x,mul(sig,h)))),r0);
  e.angle=div(e.wh,mul(cb,e.rmin));
  const cw=I('4.4'),cw32=mul(cw,sqrt(cw)),dc=div(e.dp,sq(e.wl)),
    invChange=div(prod(I(3),p0,e.dp),prod(e.wl,cw,cw32));
  e.symmetricPortFee=mul(e.wh,add(div(add(dc,e.slope),cw32),prod(I(2),b0,invChange)));
 }
 const curvature=div(prod(w2,r,Fi),w32),ann=add(ends[0].spin,curvature),seam=add(ann,ends[1].spin);
 const columnDiff=mul(pi,seam),rawTrace=hyp(mul(r,columnDiff),add(prod(ends[1].wh,add(U,x),columnDiff),mul(r,seam)));
 const gradient=add(prod(coef,r,ann),mul(corr,add(w,mul(r,ann))));
 const mass=add(prod(coef,w,ann),div(mul(w2,Fc),sq(W)));
 const volume=mul(sqrt(T),hyp(gradient,mass));
 const south=mul(cutCoef,ends[0].rawCov),north=add(mul(cutCoef,add(ends[1].rawCov,mul(ends[1].wh,columnDiff))),mul(I('.144'),rawTrace));
 const total=add(volume,mul(I('1.00001'),add(south,north)));
 const gauge=sub(sum(...ends.map(e=>mul(e.rmin,sub(U,scale(sq(e.angle),1,2))))),mul(r,columnDiff));
 const h1=mul(sqrt(T),hyp(r,add(w,mul(r,ann))));
 const r501=add(total,mul(I('.000000000002655'),h1)),sym=add(r501,prod(I('1.00001'),sum(...ends.map(e=>e.symmetricPortFee))));
 const wMiddle=div(sqrt(prod(I('.99'),ends[1].wl)),exp(prod(I('1.001'),I('7.34'),I('.5'))));
 const wSouth=div(sqrt(prod(I('.99'),ends[0].wl)),exp(prod(I('1.001'),I('4.64'),I('.5'))));
 const annStretch=div(prod(ann,sq(r)),mul(I('.0024'),sqrt(W)));
 const collarStretch=div(prod(add(scale(pi,2),I(2)),seam,sq(I('2.15')),exp(U)),prod(ends[1].wl,I('2.069')));
 const e=I('.0001'),lo=sub(U,e),hi=add(U,e),vr=mul(sq(lo),I('.59809448')),en=mul(div(hi,lo),I('1.64342564')),
  energyGap=sub(scale(vr,6),en),projection=sqrt(scale(energyGap,1,6)),
  materialFirst=sub(sub(projection,sub(div(U,sq(lo)),U)),I('.000187')),kw=mul(I('1.99947'),materialFirst);
 const unitCenter=div(r501,gauge),det=mul(gauge,kw),axisN=div(gauge,I('1.415')),columnUnit=div(gauge,h1),rowUnit=div(kw,h1),tinyDiagonal=div(r501,axisN),twoInverse=add(div(U,rowUnit),div(tinyDiagonal,mul(columnUnit,rowUnit)));
 for(const [a,b] of [[sum(sq(x),sq(x),sq(sig)),U],[sum(sq(x),sq(h)),U],[I('4.4'),sub(sq(r0),scale(sq(p0),2))],
   [I('.0024'),wMiddle],[I('.0024'),wSouth],[annStretch,e],[collarStretch,e],[I('1.13'),kw],[sym,I('.000003')],[r501,I('.000004')],[I('4.205'),gauge],[h1,I('9.43')],[seam,I('.000000017')]])if(a[1]>=b[0])throw Error('physical axial price failed '+JSON.stringify([toFloat(a),toFloat(b)]));
 const entries={curvature,southSpin:ends[0].spin,northSpin:ends[1].spin,annularAngularDefect:ann,northernFlatDefect:seam,polarMeanDifference:columnDiff,
  northScalarTrace:rawTrace,volume,southRawPort:south,northRawPort:north,homogeneousRawJacobi:total,withFrozenKw:r501,genuineSymmetricWithFrozenKw:sym,centerGaugeMin:gauge,unitCenterGaussResidual:unitCenter,fieldH1:h1,wSouth,wMiddle,annStretch,collarStretch,roundEnergyGap:energyGap,roundFirstMoment:projection,cutoffMaterialFirstMoment:materialFirst,actualFrozenKappaPairAbsLower:kw,twoByTwoDeterminant:det,h1Lower:axisN,centerUnit:columnUnit,kwUnit:rowUnit,unitDiagonalUpper:tinyDiagonal,unitTwoByTwoInverse:twoInverse};
 return Object.fromEntries(Object.entries(entries).map(([k,v])=>[k,toFloat(v)]));
}
console.log(JSON.stringify(pricePhysicalAxialColumn(),null,2));
