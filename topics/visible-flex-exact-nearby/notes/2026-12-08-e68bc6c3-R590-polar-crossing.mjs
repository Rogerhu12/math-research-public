import * as Q from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {compareNatural} from './2026-12-07-e68bc6c3-R562-natural-polar-transfer.mjs';
const {I,U,Z,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat}=Q;
const prod=(...v)=>v.reduce(mul,U),sum=(...v)=>v.reduce(add,Z),top=x=>toFloat(x)[1];
function price(north){
 const E=I('2.824e-11'),f=I(north?'2.285239e-7':'1.097152e-7'),g=north?div(mul(I('1.235'),E),I(16)):Z;
 const hom=exp(scale(g,2)),t=div(add(prod(hom,I('1.000008'),E),mul(sub(hom,U),I('2.21212'))),sq(I('2.09')));
 const center=mul(I('2.12'),add(div(add(t,mul(I('.000426'),f)),sub(U,I('.00080284'))),sub(exp(g),U)));
 const natural=compareNatural({side:north?'north':'south',m:46,energy:'2.824e-11',normalizedDirichletIncrement:top(f),centerIncrement:top(center),seamFormOnIndices0Through15:'0'});
 const gap=I(north?'9.401416e-11':'7.138424e-11'),w=I(north?'.009734':'.018316');
 // Weighted Young on H^{1/2}(material theta); the other trace may have every Fourier mode.
 const young=add(U,sqrt(div(I(3),prod(I(2),exp(U),log(I('1.01'))))));
 const seam=prod(young,gap,add(mul(I(138),I('.11')),prod(I(3),I('3.860'),I('.027'),sq(w))));
 const baseline=I(north?'.000015945':'.000088308'),full=sum(baseline,I(natural.naturalToNaturalHOneHalf),seam);
 return {center:top(center),natural:natural.naturalToNaturalHOneHalf,multiplier:top(young),seam:top(seam),cross:top(full),material:top(mul(I('1.0000161'),full))};
}
const caps=[price(false),price(true)];
const W=I('.63'),j=div(U,mul(W,sqrt(W))),H=I('.000025'),P=I('1.515'),A=I('.515'),dp=I('1.18e-6'),da=I('1.00e-6');
const dw=sum(I('8e-10'),mul(dp,add(scale(P,2),dp)),mul(da,add(scale(A,2),da)));
const F=sum(I('1.885e-9'),prod(H,I('7.525')),prod(H,I('8.152')),scale(mul(H,I('1.141')),2),scale(sq(H),2),prod(I('5.0'),dw),prod(I('1e-7'),add(I('7.002'),dw)));
const drift=div(mul(F,j),I('.38820'));
const etaType=div(prod(drift,I('1.725'),I('1.725'),sqrt(I('11.971')),sum(prod(I('13.261'),I('1.516')),prod(I(2),I('1.235'),I('8.526')))),scale(sqrt(I(19882)),16));
const field=add(I('1.2164030'),sum(I('.002003'),drift,I(Math.max(...caps.map(a=>a.material)))));
const northW=I('.009734'),rho=I('.00619'),d=I('2.12'),t0=div(I('2.213'),sq(I('2.09'))),shape=I('.00297');
const mean=div(sum(sq(northW),prod(northW,rho,d,sum(I('.504'),mul(I('.0141'),shape),mul(I('.001'),t0)))),I('.9997'));
const osc=scale(prod(northW,rho,d,sum(I('.00014'),mul(I('.0431'),shape),mul(I('.00027'),t0))),1,3);
const northMetric=scale(prod(I('1.000008'),I('1.235'),sum(prod(I(2),I('.145'),add(mean,osc)),prod(I(50),I('9.401416e-11'),sq(northW)))),1,16);
const col=add(I('.00980507'),sum(I('.002003'),etaType,northMetric));
const warp=I('.43');let a=U;for(let j=0;j<46;j++)a=mul(a,warp);
const anchor=prod(I('1.000008'),I(47),sub(U,sq(warp)),a,sqrt(div(I(2),sub(U,sq(scale(warp,48,47))))));
const k=I('.079217'),full=sqrt(sum(sq(field),sq(col),sq(k)));
console.log(JSON.stringify({caps,deltaW:top(dw),fullF:top(F),angularType:top(drift),etaType:top(etaType),field:top(field),eta:top(col),northMetric:top(northMetric),reverseAnchor:top(anchor),joint:top(full)}));
