import { readFileSync } from 'node:fs';
import { positiveReferenceCurvature } from '../2026-12-06-e68bc6c3-R487-positive-tail-supersolution.mjs';
import { I,U,Z,add,sub,mul,div,log,exp,sqrt,sq,toFloat } from '../2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

const source=n=>JSON.parse(readFileSync(new URL('../2026-12-06-e68bc6c3-'+n,import.meta.url)));
const clock=source('amplitude-frozen-conformal-metric-data.json'),start=source('R487-final-physical-turning-circles-receipt.json');
const fixed=s=>[I(s)[0]>>32n,(I(s)[1]+(1n<<32n)-1n)>>32n];
const offset=[fixed('4.63176731631272577816090963726')[0],fixed('4.63176731631272577816090963727')[1]];
for(const [left,right,low,high] of [['4.67141821484','4.67141821486','.0446682937','.0446682939'],['6.230920331054','6.23092033111','.3895506598','.3895506601']]){
 const z=[fixed(left)[0]-offset[1],fixed(right)[1]-offset[0]];
 for(const eta of [start.eta-1.337e-10,start.eta+1.337e-10]){
   const u=positiveReferenceCurvature(clock,eta,true).u(z);
   if(u[0]<=fixed(low)[1]||u[1]>=fixed(high)[0])throw Error('signed turn slope');
 }
}
const S=(...v)=>v.map(I).reduce(add,Z),M=(...v)=>v.map(I).reduce(mul,U),D=(x,y)=>div(I(x),I(y)),dif=(x,y)=>sub(I(x),I(y)),rt=x=>sqrt(I(x)),hi=x=>toFloat(x)[1],lo=x=>toFloat(x)[0];
const lt=(x,y)=>{if(I(x)[1]>=I(y)[0])throw Error('strict inequality');};
const r=I('.001'),E=exp(M(2,r)),dc=S(M(dif(E,1),'13.252'),M(E,r,S(1,'1.530',r))),dm=S(M(dif(E,1),'1.476'),M(E,r,S(1,'.708',r)));
const dw=S(M(2,r),M(dif(E,1),S(sq(I('1.530')),sq(I('.708')))),M(E,S(M(2,r,S('1.530','.708')),M(2,sq(r)))));
const C0=dif('.385',dc), W0=dif('.630',dw), WR=S('4.426',dw), Ca=S('12.252',dc),Ma=S('1.476',dm),Wr=S('7.278',dw);
const P=M('1.727',S('1.530',r)),wl=I('.994'),wu=I('1.612'),span=I('1.560');
const u0=I('.0446682937'),u1=I('.3895506601'),ue=M('.5',dif(sq(u1),sq(u0))),ul=log(D(wu,wl));
function rates(n,loss){
 const dC=D(Ca,n),dM=D(Ma,n),dW=D(Wr,n),c=dif(C0,dC),wm=dif(W0,dW),wx=S(WR,dW),m=S('1.142',dm,dM);
 const ci=D(dC,c), wi=D(dW,wm); lt(S(sq(ci),M(2,ci,wi)),1);
 const ai=D(S(dM,M(D(S('1.476',dm),C0),dC)),c);
 const plus=S(M(sq(D(m,c)),ul),M('4e-11',u1,sq(D(S(Ma,dM),c)))),minus=S(M(sq(ai),ul),M(D(wx,M(sq(wl),sq(c))),ue));
 const err=M(loss,S(D(ul,sq(c)),D(M(span,P),M(c,wm))));
 const ql=D(M(wl,c),rt(wx)),qh=D(M(wu,S(Ca,dC)),rt(wm)),rat=D(qh,ql);
 const jf=M(rat,exp(S(plus,err))),jb=M(rat,exp(S(minus,err)));
 const fp=exp(S(plus,err)),fm=exp(S(minus,err));
 const separation=D(M(2,dif('.3895506598','.0446682939')),M(4,qh,fm));
 return {residual:String(loss),forwardSlope:hi(fm),backwardSlope:hi(fp),endSeparation:lo(separation),upExponent:hi(S(plus,err)),downExponent:hi(S(minus,err)),forwardJac:hi(jf),backwardJac:hi(jb),qLow:lo(ql),qHigh:hi(qh)};
}
const real=n=>rates('1e40',n),tube=n=>rates(1023,n);
console.log(JSON.stringify({dc:hi(dc),dM:hi(dm),dW:hi(dw),real:[real(0),real('.05')],tube:[tube(0),tube('.05')]}));
