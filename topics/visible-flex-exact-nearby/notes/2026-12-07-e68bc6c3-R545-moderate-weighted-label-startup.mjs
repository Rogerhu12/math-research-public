// First correction using both measured boundaries on the same actual R540 feet.
import {I,U,Z,ONE,add,sub,mul,div,sqrt,exp,log,scale,sq,min,max,fd,cd,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {optimizeLockedLabelPrices} from './2026-12-06-e68bc6c3-amplitude-locked-label-real-complex-prices.mjs';
export function simultaneousLabelStartup() {
 const R=I('.00247'),T=I('.00113'),er=I('3.392e-9'),ec=I('2.491e-7'),eta=div(U,I(150)),N=40000;
 const alpha=div(add(I(-1114),scale(sqrt(I(3)),3)),I(1693)),pi=[I('3.14159265358979323846264338327950288419716939')[0],I('3.14159265358979323846264338327950288419716940')[1]];
 const d=scale(sub(R,T),2),xd=exp(sub(Z,d)),xr=exp(scale(R,-2)),xt=exp(scale(T,-2));
 const hlo=(a,b)=>fd(a*b,ONE),hup=(a,b)=>cd(a*b,ONE);
 const eta2=sq(eta),sums=[0n,0n,0n,0n,0n,0n];let rd=ONE,rrh=ONE,rrl=ONE,tt=ONE;
 for(let n=1;n<=N;n++){
  rd=hup(rd,xd[1]);rrh=hup(rrh,xr[1]);rrl=hlo(rrl,xr[0]);tt=hup(tt,xt[1]);
  const j=BigInt(n),fl=fd(j*alpha[0]+ONE/2n,ONE),a=j*alpha[0]-fl*ONE,b=j*alpha[1]-fl*ONE;
  const dist=a>0n?a:(b<0n?-b:0n);if(dist<=0n||max(-a,b)>ONE/2n)throw Error('quadratic reduction');
  const s=hlo(pi[0],dist),ss=hup(s,s),p3=hup(s,ss),p5=hlo(hlo(hlo(hlo(s,s),s),s),s),p7=hup(hup(p3,ss),ss);
  const sl=s-cd(p3,6n)+fd(p5,120n)-cd(p7,5040n),sin2=hlo(sl,sl);
  const den=hlo(sin2,4n*rrl+2n*hlo(eta2[0],ONE+hlo(rrl,rrl)));
  const real=cd(4n*rrh*ONE,den),border=cd(hup(rd,hup(ONE+tt,ONE+tt))*ONE,den);
  sums[0]+=real;sums[1]+=j*j*real;sums[2]+=border;sums[3]+=j*j*border;sums[4]+=j**4n*real;sums[5]+=j**6n*real;
 }
 function tail(j,D){
  const n=BigInt(N+1),k=2+2*j,ratio=mul(exp(sub(Z,D)),div(I((n+1n)**BigInt(k)),I(n**BigInt(k))));
  const fee=div(scale(mul(exp(scale(D,-Number(n))),I(n**BigInt(k))),2),mul(mul(eta2,sq(I('.1923'))),sub(U,ratio)));
  if(ratio[1]>=ONE)throw Error('geometric tail');return fee[1];
 }
 const pair=scale(add(sq(er),sq(mul(eta,ec))),2);
 function out(j,k,D){return sqrt(mul(pair,[0n,sums[k]+tail(j,D)]));}
 const realV=out(0,0,scale(R,2)),realD=out(1,1,scale(R,2)),stripV=out(0,2,d),stripD=out(1,3,d);
 const realD2=out(2,4,scale(R,2)),realD3=out(3,5,scale(R,2));
 const fullT=exp(add(log(er),mul(div(T,R),log(div(ec,er)))));
 const dy=div(ec,sub(R,T)),inputD=mul(stripD,add(U,dy));
 const radius=sub(sub(T,fullT),stripV),cc=mul(stripD,fullT),cr=mul(realD,er),newFull=add(cc,cr);
 const show=i=>toFloat(i)[1];
 const stage=optimizeLockedLabelPrices({radius:'.00108933',centeredComplex:'1.816e-9',centeredReal:'6.775e-11',directComplex:'1.884e-9',coarse:80});
 if(!stage.admissible || radius[0]<=I('.00108933')[1] || cc[1]>=I('1.816e-9')[0] || cr[1]>=I('6.775e-11')[0] || newFull[1]>=I('1.884e-9')[0])throw Error('continuation');
 const rfac=add(U,div(ec,R)),d2=scale(div(ec,sq(R)),2),d3=scale(div(ec,mul(R,sq(R))),6),k1=mul(realD,rfac),k2=add(mul(realD2,sq(rfac)),mul(realD,d2)),k3=add(add(mul(realD3,mul(rfac,sq(rfac))),scale(mul(realD2,mul(rfac,d2)),3)),mul(realD,d3));
 const b=stage.best;
 const up2=add(mul(I('21.501'),sq(add(U,k1))),mul(I('1.003645'),k2)),up3=add(add(mul(I('82040'),mul(add(U,k1),sq(add(U,k1)))),scale(mul(I('21.501'),mul(add(U,k1),k2)),3)),mul(I('1.003645'),k3));
 if(b.admittedLabelStrip<.00064843||b.inputDerivativeLower<.99635742||b.outputDerivativeLower<.99635742||b.output.realFirstDerivativeUpper>1.003645||b.input.realFirstDerivativeUpper>1.003645||b.input.realSecondDerivative>21.501||b.output.realSecondDerivative>21.501||b.input.realThirdDerivative>82040||b.output.realThirdDerivative>82040)throw Error('reported continuation');
 const final={strip:toFloat(div(I('.00064843'),add(U,inputD)))[0],realLower:toFloat(mul(I('.99635742'),sub(U,k1)))[0],realUpper:show(mul(I('1.003645'),add(U,k1))),realSecond:show(up2),realThird:show(up3),realShift:show(add(realV,sub(I('.000319687'),scale(I('.0001488525'),2))))};
 return {final,continuation:stage,N,R:'.00247',T:'.00113',realV:show(realV),realD:show(realD),realD2:show(realD2),realD3:show(realD3),stripV:show(stripV),stripD:show(stripD),inputD:show(inputD),fullT:show(fullT),
  next:{radius:toFloat(radius)[0],centeredComplex:show(cc),centeredReal:show(cr),full:show(newFull)}};
}

if(typeof process!=='undefined'&&process.argv[1]?.endsWith('moderate-weighted-label-startup.mjs'))console.log(JSON.stringify(simultaneousLabelStartup(),null,2));