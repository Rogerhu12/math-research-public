import {I,Z,U,add,sub,mul,div,sq,sqrt,exp,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
function priceFixedJac(){
 const sum=(...x)=>x.reduce(add,Z),prod=(...x)=>x.reduce(mul,U),hi=x=>toFloat(x)[1],eps=I(1/32768),u=I('1.002'),w=I('.019'),w2=sq(w),J=I('.1561'),wl=I(4);
 const phy=I('1.515'),ang=I('.515'),X=I('8.156'),C=I('2.882'),M=I('1.143'),K=I('2.51'),gap=I('1.372e-8'),tau=I('1.377e-8'),ha=I('7.0e-12'),hv=I('2.01e-17');
 const hess=I('.002435'),hm=I('1.66e-6'),hc=I('2.208e-8'),dW=sum(mul(I(2),hv),prod(I(2),w,sum(mul(phy,tau),mul(ang,ha))),prod(w2,sum(sq(tau),sq(ha)))),dJ=prod(I('1.5'),div(J,wl),dW);
 const dD=add(mul(J,hc),mul(C,dJ)),dS=add(mul(J,hm),mul(M,dJ)),dX=add(mul(J,hess),mul(X,dJ));
 const dF=sum(mul(C,hess),mul(X,hc),mul(I(2),mul(M,hm)),mul(hess,hc),sq(hm),mul(K,dW)),dV=prod(w2,sum(prod(I(2),K,dJ),prod(I(3),sum(div(mul(dF,J),wl),div(mul(I('.1'),dJ),wl),div(prod(I('.1'),J,dW),sq(wl))))));
 const trace=I('1.00002'),layer=prod(I(2),eps,sq(trace)),omega=I(45),angle=mul(layer,omega),bulk=sum(dD,prod(I(2),sqrt(angle),dS),mul(angle,dX),mul(layer,dV));
 const G=[I('1.372e-8'),I('6.372e-9')],cutW=[I('.01831566'),I('.00973332')],j1=div(I(3),mul(exp(U),log(I('1.01')))),d0=mul(C,J);
 const edge=G.map((h,i)=>{const wc=cutW[i],H=mul(sq(wc),h),DJ=prod(I('1.5'),div(J,wl),sum(prod(I(2),wc,phy),H),h),s=sum(prod(J,j1,h),mul(M,DJ));
  const e0=prod(I(3),div(d0,wl),H),e1=prod(I(3),div(d0,wl),wc,ang,h),e2=mul(J,h);
  return mul(sq(trace),sum(e0,prod(sqrt(omega),add(e1,s)),prod(omega,sqrt(omega),e2)));});
 const g=I('1.235'),eM=prod(g,cutW[1],cutW[1],G[1],sum(prod(I(2),J,add(C,U)),prod(I(3),d0,div(I('2.57'),wl))));
 const hom=prod(I(2),g,w2,J,sum(I('.2'),mul(I(2),add(X,C)),prod(I(4),K,I('2.214')),div(prod(I('.3'),I('2.57')),wl)));
 const metric=div(mul(trace,add(eM,mul(eps,hom))),I(16)),diff=sum(bulk,...edge,metric),old=I('2420.841'),inv=div(old,sub(U,mul(old,diff)));
 return {dW:hi(dW),matrix:[dD,dS,dX,dV].map(hi),bulk:hi(bulk),ports:edge.map(hi),amplitude:hi(metric),total:hi(diff),relative:hi(mul(old,diff)),inverse:hi(inv)};
}
function supplier(){
const hi=x=>toFloat(x)[1],sum=(...x)=>x.reduce(add,Z),prod=(...x)=>x.reduce(mul,U),eps=I(1/32768),trace=I('1.00002'),tw=I('1.01'),s=log(tw),n=I(45),upperA=[];
for(let r=0;r<3;r++){let total=Z;for(let i=0;i<=15;i++){const j=I(3*i),wt=Array(2*i).fill(tw).reduce(mul,U),power=Array(2*r).fill(j).reduce(mul,U);total=add(total,div(prod(I(i?2:1),wt,power),sqrt(add(U,sq(j)))));}upperA.push(mul(trace,sqrt(total)));}
const [tr0,tr1,tr2]=upperA,w=I('.019'),w2=sq(w),slope=prod(I('.0431'),div(I('2.12'),I('2.09')),add(tr1,tr2)),r=add(slope,prod(w2,I('2.12'),I('.00027'),div(tr0,sq(I('2.09')))));
const h=add(div(r,I(48)),I('.0005')),ht=add(r,I('.001')),pMean=add(I('.002'),prod(div(I('2.12'),I('2.09')),I('.015'),add(tr1,tr2))),p=sum(tr1,div(r,I(3)),pMean,I('.001')),pTheta=sum(tr2,r,I('.001'));
const z0=add(tr0,I('.36')),zt=add(tr1,I('.001')),ztt=add(tr2,I('.001'));
const q=sum(prod(I('1.002'),p),prod(I(2),I('.05'),sum(pTheta,mul(I('1.002'),zt))),prod(I('2.51'),sum(prod(I(2),w2,z0),prod(I('.004'),p),prod(I('.00002'),zt))),prod(I(4),sum(ztt,mul(I('1.002'),p))),I(1));
const qt=prod(q,div(I(3),mul(exp(U),s)));
const rt=prod(sqrt(mul(I(2),eps)),sum(mul(I('.37398'),h),prod(eps,I('.019711'),q))),ra=prod(eps,sqrt(mul(I(2),eps)),sum(mul(I('.072994'),ht),prod(eps,I('.004081'),qt))),r0=prod(eps,sqrt(mul(I(2),eps)),sum(mul(I('.072994'),h),prod(eps,I('.004081'),q)));
const phi0=mul(trace,sqrt(mul(I(2),eps))),phia=mul(phi0,sqrt(I(45)));
const wt=exp(mul(I('2.004'),eps)),qv=I(352),tt=prod(I(18),div(qv,sq(I('.009'))),wt),deltaC=sum(prod(wt,eps,sum(I(6),prod(eps,I('.5'),tt),prod(I('1.002'),qv),prod(I('2.51'),w2,I(209)))),mul(sub(wt,U),I('3.89'))),dW=prod(I(2),w,eps,sum(prod(I('1.515'),I('8.156')),prod(I('.515'),I('1.143')))),osc=sum(prod(I('.1561'),deltaC),prod(I('2.882'),I('1.5'),div(I('.1561'),I(4)),dW),prod(I('.00125'),I('.26')));
 if(osc[1]>=I('.010')[0])throw Error('polar radial oscillation');
 const time=mul(rt,sum(I('.010'),mul(I('.18'),phia))),angle=mul(ra,add(I('.18'),mul(I('.69'),phia))),val=mul(r0,phi0),cost=sum(time,angle,val),base=I('0.000004368'),op=add(cost,base),old=I('2420.841'),inv=div(old,sub(U,mul(old,op)));
return {oscillation:hi(osc),traces:upperA.map(hi),slopeHigh:hi(h),slopeTheta:hi(ht),p:hi(p),pTheta:hi(pTheta),acceleration:hi(q),deltaHighH1:[rt,ra,r0].map(hi),cost:[time,angle,val].map(hi),supplier:hi(cost),total:hi(op),inverse:hi(inv),first:hi(mul(inv,I('6.816e-15')))};
}
console.log(JSON.stringify({state:priceFixedJac(),supplier:supplier()},null,2));
