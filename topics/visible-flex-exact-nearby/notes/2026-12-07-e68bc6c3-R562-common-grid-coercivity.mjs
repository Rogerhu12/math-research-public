import {I,Z,U,add,sub,mul,div,sq,sqrt,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {fileURLToPath} from 'node:url';
const sum=(...v)=>v.reduce(add,Z),prod=(...v)=>v.reduce(mul,U);
const top=v=>toFloat(v)[1],bottom=v=>toFloat(v)[0];
export function radialPrices(){
 const ln=I('4.704e-10'),slope=I('1.21e-8'),curve=I('2.197e-6');
 const [dv,r,t,rr,rt,tt]=['5.200e-8','5.830e-6','5.153e-6','.000133910','.000109170','.000106416'].map(I);
 const p=I('1.512'),a=I('.513'),W=I('.63154'),Wtop=I('7.002'),C=I('7.525'),Cmin=I('.38821'),M=I('1.141'),X=I('8.152');
 const exp1=exp(ln),exp2=exp(mul(I(2),ln)),eg=sub(exp2,U),dP=sum(mul(sub(exp1,U),p),mul(exp1,r)),dA=sum(mul(sub(exp1,U),a),mul(exp1,t));
 const dw=sum(mul(I(2),dv),mul(dP,add(mul(I(2),p),dP)),mul(dA,add(mul(I(2),a),dA)));
 const H=(bound,delta,grad)=>sum(mul(eg,add(U,bound)),mul(exp2,sum(delta,mul(slope,grad))));
 const dc=H(C,tt,add(p,r)),dx=H(X,rr,add(p,r)),dm=H(M,rt,add(a,t)),cov=I('9.582'),w2=I('2.968');
 const dk=mul(w2,curve),dK=sum(mul(eg,cov),mul(exp2,curve));
 const df=sum(I('1.885e-9'),mul(dx,C),mul(dc,X),mul(dx,dc),mul(dm,add(mul(I(2),M),dm)),mul(dK,add(Wtop,dw)),mul(cov,dw));
 const J=div(U,prod(sub(W,dw),sqrt(sub(W,dw)))),scaleC=sub(U,div(dc,Cmin)),scaleW=sub(U,div(dw,W)),upperW=add(U,div(dw,W));
 const d=div(mul(I('.1005324265'),scaleC),mul(upperW,sqrt(upperW)));
 const rootW=sqrt(W),scaleJ=div(U,mul(scaleW,sqrt(scaleW))),s=prod(sqrt(div(scaleJ,scaleC)),sum(I('.435415165'),div(dm,sqrt(prod(Cmin,W,rootW)))));
 const g=prod(J,sum(X,dx,div(df,sub(Cmin,dc)))),v=prod(J,sum(mul(I(2),add(I('9.543'),dk)),div(prod(I(3),w2,exp2,df),sub(W,dw))));
 if(!(bottom(d)>.1004&&top(s)<.437&&top(g)<16.4&&top(v)<39))throw Error('coefficient transfer failed');
 const q=div(U,mul(I(1449),I('3.14'))),D=I('.1004'),S=I('.437'),G=I('16.4'),V=I(39);
 const rows=[3,7,15,31,46,64,80,96,100,106].map(m=>{const p=mul(I(3*m),q),c=sub(D,sum(prod(I(2),S,sqrt(D),p),mul(G,sq(p)),mul(V,sq(q)))),H2=sum(U,sq(p),sq(q));if(sqrt(D)[0]<=mul(p,S)[1]||c[0]<=0n)throw Error('nonpositive meridional budget');return {m,coercivity:bottom(c),inverse:top(div(H2,c))};});
 return {transfers:[dw,dc,dm,dx,df].map(top),coefficients:{radial:bottom(d),mixed:top(s),angular:top(g),potential:top(v)},rows};
}
if(process.argv[1]===fileURLToPath(import.meta.url))console.log(JSON.stringify(radialPrices(),null,2));
