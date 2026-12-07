import {I,U,add,sub,mul,div,scale,sqrt,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function integralRiemannPrice() {
  const t=I('.000101'),zmax=sqrt(mul(I(22),t)),w=I('.995'),b=I('.387'),W=I('.63'),ell=I('2.74'),F=I('2.1e-8'),w2=I('2.969'),grad=I('2.106'),M=I('1.143');
  const g=add(I('.41'),div(mul(scale(grad,2),add(mul(I(22),t),div(mul(w2,F),W))),mul(w,b)));
  const cross=div(mul(scale(grad,2),add(U,div(M,b))),sqrt(W));
  const pos=exp(I('.015657')),neg=exp(I('.385036')),cZ=add(scale(cross,1,2),mul(ell,pos)),cZ0=div(scale(neg,2),mul(ell,b));
  const cF=div(mul(scale(w2,3),neg),mul(mul(ell,b),W));
  const up=v=>toFloat(v)[1];if(up(g)>.44||up(cZ)>13.50||up(cZ0)>13.50||up(cF)>20)throw Error('root price');
  const tail=add(add(mul(I('.22'),t),scale(mul(mul(I('13.50'),zmax),t),2,3)),mul(mul(I(20),F),div(scale(sqrt(t),2),sqrt(I(2)))));
  const south=add(I('1.88220005331472'),tail),north=add(I('.76553475284329'),tail),log=add(south,north);
  const variation=mul(I('.395'),exp(add(I('2.932'),I('4.030')))),ratio=sqrt(div(I('4.42428'),W));
  const bound=scale(mul(mul(variation,ratio),exp(log)),1,2);
  return {rows:2952,closedAngularCells:256,endpointT:up(t),oneEndpointLog:up(tail),south:up(south),north:up(north),log:up(log),variation:up(variation),amplitudeRatio:up(ratio),kernelConstant:up(bound)};
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('riemann-integrated-prices.mjs')) console.log(JSON.stringify(integralRiemannPrice(),null,2));