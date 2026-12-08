import {I,U,Z,add,sub,mul,div,sq,sqrt,abs,toFloat,fromFloat,exp,log} from "./2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs";
const A={I,U,Z,add,sub,mul,div,sq,sqrt,abs,toFloat,fromFloat,exp,log};
export function actualLowSevenSlot(A,strip='.0009'){
 const{I,U,Z,add,sub,mul,div,sq,sqrt,exp,toFloat}=A;
 const out=x=>({decimal:toFloat(x),q160:x.map(String)});
 const Y=I("1.267373e-12"),Y0=I("1.268105e-12"),r=I("1.112"),wm=I("1.726"),u=I("4.42"),ss=I(".000030"),ell=div(U,I(32768)),sigma=I(strip);
 const b=mul(wm,ss),a=mul(mul(r,sqrt(I(93))),Y0);
 const realq=add(add(div(a,sqrt(ell)),div(mul(b,ell),I(2))),mul(r,I("1.901e-12")));
 const q=mul(realq,exp(mul(I(138),sigma)));
 let c0=I("1.095"),c1=Z,c2=Z;
 for(let j=1;j<=46;j++){const n=I(3*j),x=mul(n,sigma),h=div(add(exp(x),exp(sub(Z,x))),I(2));
  const w=div(mul(I("2.0004"),sq(h)),sqrt(add(U,sq(n))));
  c0=add(c0,w);c1=add(c1,mul(sq(n),w));c2=add(c2,mul(sq(sq(n)),w));}
 const h=mul(sqrt(c0),Y),d=mul(sqrt(c1),Y),dd=mul(sqrt(c2),Y);
 const ha=mul(r,d),hst=add(mul(mul(I(138),r),q),mul(mul(u,sq(r)),d)),
 htt=add(mul(sq(r),dd),mul(mul(u,r),q));
 const seven=[h,q,ha,hst,htt,mul(r,q),mul(sq(r),d)];
 const max=seven.reduce((x,y)=>x[1]>y[1]?x:y,Z);
 if(max[1]>=I(".000001")[0])throw Error("seven-slot gate");
 return {Y:"1.267373e-12",Y0:"1.268105e-12",negativeBandLengthLower:"1.55",
  oneSidedLength:"1/32768",fullBandHssY0:".000030",wBounds:["1/1.112","1.726"],uBound:"4.42",
  thetaStrip:strip,qL2:out(a),qLipschitz:out(b),physicalGradientReal:out(realq),
  physicalGradientComplex:out(q),traceConstants:[c0,c1,c2].map(x=>out(sqrt(x))),
  materialTraces:[h,d,dd].map(out),slots:seven.map(out),maxSeven:out(max),
  method:"one-sided average uses the actual independent Hss bound; material trace uses the complete H1 reproducing kernel per finite cosine mode",
  scope:"same original R596 locked point low y; no assertion on arbitrary xi or a new inverse",
  exclusions:["new nonlinear zero","Hss of y obtained only after including the saved center correction separately","all additional full-source increments"]};
}
export const prices={narrow:actualLowSevenSlot(A),wide:actualLowSevenSlot(A,".0035")};
