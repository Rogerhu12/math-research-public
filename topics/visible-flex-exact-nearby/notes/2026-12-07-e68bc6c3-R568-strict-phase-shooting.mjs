import {fileURLToPath} from 'node:url';
import {I,Z,U,add,sub,mul,div,sq,sqrt,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const sum=(...a)=>a.reduce(add,Z),prod=(...a)=>a.reduce(mul,U),hi=v=>toFloat(v)[1],lo=v=>toFloat(v)[0];
export function priceSlope(){
 const E=I('1.681389e-9'),eta=div(E,I(16)),w=I('1.594'),iw=I('.634'),u=I('.390'),W=I('1.737'),Wlo=I('1.15230');
 const v=I('1.555'),p=I('2.102'),a=I('.166'),X=I('.04665'),M=I('.16945'),C=I('.9232'),K=I('.00344'),F=I('.00002134'),k=I('.00872');
 const A=I('2.32'),Ay=I('.789'),u15=I(45),e2=I('2.00001'),H=I('1.393e-8'),P=I('1.126e-7'),Y=I('3.016e-8'),xx=I('4.179e-6'),xy=I('1.928e-6'),yy=I('6.579e-7');
 const g=mul(I('1.235'),eta),ds=prod(e2,g),du=mul(I('13.261'),eta),dw2=mul(sq(w),ds),dp=mul(w,P),da=mul(w,Y);
 const frame=(B,dB,old,dv)=>sum(mul(ds,B),mul(add(U,ds),sum(dB,prod(du,sq(iw),sum(old,dv)))));
 const dX=frame(add(U,X),xx,p,dp),dM=frame(M,xy,a,da),dC=frame(add(U,C),yy,p,dp);
 const dW=sum(mul(I(2),H),prod(ds,sq(iw),sum(sq(p),sq(a))),prod(add(U,ds),sq(iw),sum(mul(dp,sum(mul(I(2),p),dp)),mul(da,sum(mul(I(2),a),da)))));
 const dk=prod(I('2499.092'),sq(w),eta),dK=sum(mul(ds,K),prod(add(U,ds),sq(iw),dk));
 const dF=sum(mul(C,dX),mul(X,dC),mul(dX,dC),prod(I(2),M,dM),sq(dM),mul(K,dW),mul(dK,add(W,dW)));
 const inv=div(U,sqrt(Wlo)),J=prod(inv,sq(inv)),wl=sub(Wlo,dW),ri=div(U,sqrt(wl)),Jn=prod(ri,sq(ri)),dJ=prod(I('1.5'),Jn,div(dW,wl)),di=div(prod(Jn,dW),I(2));
 const pair=(a,da,b,db)=>sum(mul(a,db),mul(da,add(b,db)));
 const cj=pair(C,dC,J,dJ),mj=pair(M,dM,J,dJ),xj=pair(X,dX,J,dJ);
 const fow=div(F,Wlo),dfow=div(sum(dF,mul(fow,dW)),wl),kpot=sum(mul(I(2),k),prod(I(3),sq(w),fow)),dpot=sum(mul(I(2),dk),mul(I(3),pair(sq(w),dw2,fow,dfow)));
 const dV=pair(kpot,dpot,J,dJ),pz=sum(mul(p,C),mul(a,M)),dpz=sum(pair(p,dp,C,dC),pair(a,da,M,dM)),dPz=pair(pz,dpz,J,dJ);
 const w2J=mul(sq(w),J),dw2J=pair(sq(w),dw2,J,dJ);
 const D0=sum(mul(I(2),sum(X,C,prod(I(2),K,v))),mul(F,sum(I(2),mul(I(3),div(sum(mul(I(2),v),W),Wlo)))));
 const dD0=sum(mul(I(2),sum(dX,dC,mul(I(2),pair(K,dK,v,H)))),mul(dF,sum(I(5),div(prod(I(6),add(v,H)),wl))),prod(F,I(6),div(sum(H,mul(div(v,Wlo),dW)),wl)));
 const d5=pair(w2J,dw2J,D0,dD0);
 const increments=[sum(mul(A,cj),di),mul(Ay,mj),sum(prod(u15,A,mj),dPz),sum(prod(u15,Ay,xj),mul(A,dV),d5)];
 const prior=['.001333332','.896438','.004152611','2.117680'].map(I);
 const c=prior.map((x,i)=>add(x,increments[i])),L=I(1/2048),L3=mul(L,sq(L)),L5=mul(L3,sq(L));
 const unit=sum(mul(c[0],sqrt(div(mul(I(4),L3),I(3)))),mul(c[1],sqrt(mul(I(2),L5))),prod(I('1.000008'),sum(prod(c[2],I(2),sq(L)),prod(c[3],I(2),L3))));
 const response=mul(I('2420.841'),unit),foot=mul(I('18.262551'),response);
 const loW=I('1.15229'),Cmin=I('.49926'),rr=I('.341'),eFlow=exp(prod(I('.028'),I('.000432'))),wc=I('1.595'),iwc=I('.634');
 const c1=sum(prod(I('2.00001'),sum(U,C,dC),sq(L)),prod(sq(iwc),sum(prod(sq(L),I('3.132')),mul(L,sum(prod(I('.391'),A),p,dp)))));
 const m1=sum(prod(I('2.00001'),sq(L),add(M,dM)),prod(sq(iwc),sum(mul(L,Ay),prod(I('.391'),sq(L),Ay),mul(L,add(a,da)))));
 const w1=sum(prod(I(2),sq(L),A),prod(I(2),sq(iwc),sum(prod(add(p,dp),L,A),prod(add(a,da),sq(L),Ay))),prod(I('5.14'),sq(L)));
 const reg=sum(prod(wc,div(U,sqrt(loW)),sum(m1,mul(rr,c1))),prod(I('.033'),sum(sq(L),div(c1,Cmin),div(w1,mul(I(2),loW)))));
 const desired=sub(div(I('.0135093898'),eFlow),prod(reg,I('.000432'),eFlow));
 return {directFoot:lo(desired),netSlope:lo(sub(desired,foot)),sixJets:[H,P,Y,xx,xy,yy].map(hi),coefficientChanges:[dX,dM,dC,dW,dF,dJ].map(hi),weakChanges:increments.map(hi),currentWeak:c.map(hi),unitWeak:hi(unit),response:hi(response),footLoss:hi(foot)};
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const r=priceSlope();if(r.unitWeak>=2.587220e-8||r.netSlope<=.01236511)throw Error('current sixteen-mode phase slope');
 console.log(JSON.stringify(r,null,2));
}
