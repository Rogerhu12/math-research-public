import {I,U,add,sub,mul,div,scale,sq,sqrt,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function moderateTwoFootContour() {
 const P=(...v)=>v.reduce(mul,U),A=(...v)=>v.reduce(add,I(0)),upper=v=>toFloat(v)[1],lower=v=>toFloat(v)[0];
 const e=div(I('.00002303'),sub(I('.00310'),I('.00075'))),h=I('.000595'),oldLo=I('.39464'),oldHi=I('2.531'),f0=I('.141'),fnew=I('.278');
 const a=sub(oldLo,P(add(f0,mul(add(U,f0),e)),oldHi)),v=P(add(U,f0),add(U,e),oldHi),fixLo=P(sub(U,f0),sub(U,e),oldLo), y=div(h,fixLo);
 const measure=P(I('2.55'),add(U,div(v,a))),mat=P(I('2.55'),y),bhi=mul(sub(U,fnew),h),blo=P(sub(U,fnew),fixLo,div(h,v)),btop=mul(add(U,fnew),h);
 if(lower(a)<=.0094||upper(measure)>795||upper(mat)>.00453||lower(blo)<.0000494||lower(bhi)<.0004295||upper(btop)>.000761)throw Error('contour margin');
 const k=I('21.1'),kmin=I('2.09'),wm=I('.595'),wh=I('4.46'),cm=I('.475'),ch=I('2.51'),c0=I('2.09'),R=I('.0001'),r=I('.000001'),thgap=I('.002'),der=scale(wh,3),beta=div(der,P(I(2),thgap,wm)),d1=A(div(k,P(I(4),kmin,I('.0003'))),scale(I('.41'),1,2),div(A(div(wh,I('.0003')),mul(c0,div(der,thgap))),scale(wm,2))); 
 const Aarg=div(ch,sqrt(kmin)),sa=mul(Aarg,add(I('.25'),mul(R,d1))),sr=mul(Aarg,add(I('.25'),mul(r,d1))),va=div(sqrt(k),cm),t3=P(r,r,r);
 const D=A(scale(sr,3,2),div(mul(r,sa),sub(R,r)),div(P(I(3),r,c0,sa),I('.001')),div(P(I(3),t3,va,beta),I('.001')),mul(sr,add(I('.25'),mul(r,d1))),P(t3,va,sq(beta)),div(P(sq(r),I('1.61'),I('4.46'),I(121)),sqrt(kmin)));
 if(upper(D)>100)throw Error('root complex density');
 const zp=I('.00000227'),Zi=div(U,sqrt(zp)),w=I('1.723'),W=I('.568'),q=div(P(w,I(17)),sqrt(W)),qi=div(sqrt(I('7.002')),P(I('.9987'),I('.243'))),wtheta=div(scale(A(P(I('5.71'),I('2.56')),P(I('1.95'),I(17))),2),W),det=A(P(I('18.10'),I(17)),sq(I('2.56'))),g=A(I('.39'),div(P(I(2),I('5.71'),det),P(W,I('.243')))),L=div(I('20.56'),scale(zp,2)),lp=scale(add(L,g),1,2),F=A(det,P(I(3),I('7.002'))),pv=P(w,w,w,A(div(I(6),sqrt(W)),div(scale(F,3),P(W,sqrt(W))))),dd=A(div(P(q,sq(add(L,g)),Zi),I(8)),scale(P(pv,Zi),1,2),scale(P(qi,sq(wtheta)),1,8));
 const mass=P(measure,A(P(I('1.561'),I(2),dd),P(I(2),q,Zi,lp))),lin=P(measure,A(P(I('1.561'),I(30),add(lp,scale(P(qi,wtheta),1,2))),I(500))),end=P(I(2),measure,I(100),I(500),sqrt(I(500)),I(6));
 if(upper(mass)>4e20||upper(lin)>2e11||upper(end)>3e10)throw Error('polynomial envelope');
 const expUpperNeg=x=>{let y=div(U,add(U,scale(x,1,65536)));for(let i=0;i<16;i++)y=sq(y);return y};
 const tail=J=>{let j=I(J),l=scale(j,2),B=add(I('4e20'),add(mul(I('2e11'),l),P(I('3e10'),l,sqrt(l)))),d=sub(blo,div(I('2.5'),l));return upper(P(sqrt(I(2)),B,expUpperNeg(scale(mul(add(blo,bhi),j),1,2)),add(U,div(U,d)),expUpperNeg(scale(mul(add(blo,bhi),j),1,2))))};
 return {nominalHeight:upper(h),positiveRealInputDerivative:lower(a),materialStrip:upper(mat),angularMeasure:upper(measure),lowerPhase:lower(blo),oneLargePhase:lower(bhi),upperPhase:upper(btop),rootDensity:upper(D),middleConstant:upper(mass),middleLinear:upper(lin),endpointDegreeThreeHalves:upper(end),tails:[131072,196608,262144].map(J=>({J,bound:tail(J)}))};
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('moderate-two-foot-contour.mjs'))console.log(JSON.stringify(moderateTwoFootContour(),null,2));