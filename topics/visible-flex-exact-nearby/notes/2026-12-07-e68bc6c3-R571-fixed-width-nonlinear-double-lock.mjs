import {readFileSync} from 'node:fs';
import {I,Z,U,add,sub,mul,div,sq,sqrt,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
function projectedLoad(){
const sum=(...a)=>a.reduce(add,Z),prod=(...a)=>a.reduce(mul,U),two=a=>sqrt(sum(...a.map(sq))),hi=x=>toFloat(x)[1],eps=I(1/32768),root=sqrt(eps),W=['.01831566','.00973332'].map(I).map(sq),H=['1.372e-8','6.372e-9'].map(I),K=['7.065e-6','6.230e-6'].map(I);
const x=two(W.map((w,i)=>mul(w,H[i]))),y=two(W.map((w,i)=>mul(w,K[i]))),r=mul(root,sum(mul(I('.37398'),x),prod(eps,I('.019711'),y))),a=prod(eps,root,sum(prod(I('.072994'),x,I('111')),prod(eps,I('.004081'),two(W.map((w,i)=>mul(w,I(i?'.094':'.106'))))))),v=I('5.718e-20'),p=mul(root,sum(prod(I('.37398'),I('.00125'),x),prod(eps,I('.019711'),y)));
const trace=I('1.00002'),t=mul(trace,sqrt(mul(I(2),eps))),z=mul(t,sqrt(I(45)));
const b=sum(mul(I('.010'),r),mul(I('.26'),p),prod(I('.18'),z,r),mul(a,add(I('.18'),mul(I('.69'),z))),mul(v,t));
return {r:hi(r),a:hi(a),low:hi(p),projected:hi(b),first:hi(prod(I('2817.175'),b)),oneFoot:hi(prod(I('18.262551'),I('2817.175'),b))};
}
function nonlinearTube(midData){
const hi=x=>toFloat(x)[1],sum=(...a)=>a.reduce(add,Z),prod=(...a)=>a.reduce(mul,U),R=I('1.2e-12'),eps=I(1/32768),cmin=I('.00973327'),ws=I('.01831563'),wm=I('.019'),outerW=I('.21'),innerW=I('1.724'),tw=I('1.00002'),S0=I('1.841'),S1=I('29.758'),S2=I('997.858'),omega=I(45),root=sqrt(I(31));
const cb=sq(cmin),mibw=sq(I('5.053')),wing=I('5.47'),mid=I('6.54'),eta=div(R,I(16));
const cutSource=I('.001'),extra=I(50000),pw=I('0.21'),nearAngle=I(5.5);
const Ap=sum(prod(I('.22'),omega),I(13)),Bp=sum(prod(nearAngle,tw,omega,sqrt(omega)),prod(I(3),tw,sqrt(omega)),prod(I(9),sq(pw),tw),prod(I(500),sq(pw))),l=I(1/512);
const pO=prod(exp(mul(Ap,l)),sum(div(R,sqrt(l)),prod(l,Bp,R),prod(eps,sum(mul(extra,R),prod(cutSource,sq(wm))))));
const Ac=sum(prod(I(10),omega),I(700)),Bc=sum(prod(I(25),tw,omega,sqrt(omega)),prod(I(225),tw,sqrt(omega)),prod(I(250),sq(innerW),tw),div(sum(mul(I(8000),sq(innerW)),I(200000)),I(16)),I(256)),lc=I(1/1024);
const pM=prod(exp(mul(Ac,lc)),R,sum(div(U,sqrt(lc)),mul(lc,Bc)));
const gh0=I('.001'),gh1=I('.946'),ghA=I('.0002'),ghAA=I('.023'),ghM=I(47),gh2=I(171000);
const po=mul(root,pO),pm=mul(root,pM),dco=div(sum(mul(add(S2,ghAA),R),prod(I('1.002'),add(po,mul(gh1,R)))),cb),dcm=mul(mibw,sum(mul(S2,R),mul(I('1.002'),pm)));
const dmo=div(sum(mul(omega,po),prod(I('1.002'),S1,R),mul(ghM,R)),cb),dmm=mul(mibw,sum(mul(omega,pm),prod(I('1.002'),S1,R)));
const dwo=sum(prod(I(2),S0,R),prod(I('3.1'),div(add(po,mul(gh1,R)),cmin)),prod(I('1.1'),div(mul(add(S1,ghA),R),cmin)),prod(I(9),eta)),dwm=sum(prod(I(2),S0,R),prod(I('3.1'),I('5.053'),pm),prod(I('1.1'),I('5.053'),S1,R),prod(I(9),eta));
const djo=prod(I('1.51'),I('.157'),div(dwo,I(4))),djm=prod(I('1.51'),I('1.97'),div(dwm,I('.629')));
const od=add(prod(I('.157'),add(dco,mul(I(15),eta))),mul(I('2.89'),djo)),md=add(prod(I('1.97'),add(dcm,mul(I(200),eta))),mul(I('7.54'),djm));
const os=add(prod(I('.157'),add(dmo,mul(I(15),eta))),mul(I('1.15'),djo)),ms=add(prod(I('1.97'),add(dmm,mul(I(200),eta))),mul(I('1.15'),djm));
const iow=sqrt(div(sum(div(U,sq(cb)),div(U,sq(sq(ws)))),I('3.88')));
const outerL=sum(prod(iow,R,sum(mul(nearAngle,omega),prod(I('.22'),omega),I(13),I(3))),prod(I(9),R,sqrt(wing)),prod(I(500),R,wing),prod(eps,extra,R,sum(div(U,cb),div(U,sq(ws)))),prod(I(2),eps,cutSource),prod(eps,gh2,R,sum(div(U,cb),div(U,sq(ws)))));
const q2=I(2),wr=I('.00973327'),owj=I('.157'),mwJ=I('1.97'),u=I('1.002'),eLen=sqrt(mul(q2,eps));
const mag=[0,1,2].map(j=>mul(eLen,[I('.001'),gh1,ghM][j])),vg=[R,mul(R,add(U,mag[1])),mul(R,add(U,mag[0]))];
const dWlo=(iw,w)=>sum(mul(q2,vg[0]),prod(iw,I('3.1'),vg[1]),prod(iw,I('1.1'),vg[2]),prod(I(9),eta,sqrt(w)));
const djlo=prod(I('1.51'),owj,div(dWlo(div(U,wr),wing),I(4))),djmi=prod(I('1.51'),mwJ,div(dWlo(I('5.053'),mid),I('.629')));
const sL=(j,iw,dj,len,gm)=>sum(prod(j,iw,R,sum(omega,u,mag[2],mul(u,mag[0]))),prod(j,gm,eta,sqrt(len)),prod(I('1.15'),dj));
const mixed=sqrt(sum(sq(sL(owj,div(U,cb),djlo,wing,I(15))),sq(sL(mwJ,mibw,djmi,mid,I(200)))));
const mixedCost=prod(I(2),S1,mixed);
let moments=Z,weight=Z,act=Z,jm=Z;for(let i=0;i<midData.upper.length;i++){const r=midData.upper[i],dt=add(sub(I(midData.groups[i+1]),I(midData.groups[i])),I('2e-11')),j=mul(I('1.001'),I(r[11])),b=mul(I('1.001'),sq(I(r[8]))),w=mul(b,j);moments=add(moments,mul(dt,sq(w)));weight=add(weight,mul(dt,w));jm=add(jm,mul(dt,j));if(midData.groups[i]<=6.757&&midData.groups[i+1]>=4.647)act=add(act,mul(dt,w));}
const mL=sum(prod(sqrt(moments),R,I(2500)),prod(R,I(256),weight),prod(I(250),R,sqrt(mid),mwJ),prod(eta,I(8000),jm),prod(eta,I(200000),act),prod(u,R,sqrt(moments)));
const oL=prod(owj,sum(outerL,prod(u,iow,R),prod(u,eps,gh1,R,sum(div(U,cb),div(U,sq(ws))))));
const fullAngular=sum(prod(S1,tw,sqrt(omega),add(oL,mL)),prod(I('8.17'),add(djo,djm)),prod(mwJ,I(200),eta));
const cL=(j,iw,dj,len,gm)=>sum(prod(j,iw,R,sum(omega,u,prod(eLen,ghAA),mul(u,mag[1]))),prod(j,gm,eta,sqrt(len)),prod(I('7.54'),dj));
const dcL=[cL(owj,div(U,cb),djlo,wing,I(15)),cL(mwJ,mibw,djmi,mid,I(200))],dsL=[sL(owj,div(U,cb),djlo,wing,I(15)),sL(mwJ,mibw,djmi,mid,I(200))];
const lF=[],lFx=[];for(let i=0;i<2;i++){const j=i?mwJ:owj,dj=i?djmi:djlo,wi=i?innerW:outerW,dW=i?dWlo(I('5.053'),mid):dWlo(div(U,wr),wing),K=i?I(5):I('2.51'),dK=prod(i?I(2600):I(8),eta);lF.push(sum(prod(I('8.37'),dcL[i]),prod(I('2.35'),dsL[i]),prod(K,j,dW),prod(I('4.5'),j,dK,sqrt(i?mid:wing)),prod(I(70),dj)));lFx.push(prod(i?I('7.54'):I('2.89'),i?mL:oL));}
const pV=(i)=>{const J=i?mwJ:owj,wi=i?innerW:outerW,W=i?I('.629'):I(4),K=i?I(5):I('2.51'),L=i?mid:wing,dJ=i?djmi:djlo,dW=i?dWlo(I('5.053'),mid):dWlo(div(U,wr),wing);
return sum(prod(I(2),sq(wi),S0,tw,sum(mul(K,dJ),prod(J,i?I(2600):I(8),eta,sqrt(L)),prod(I(14),J,eta,sqrt(L)))),prod(I(3),sq(wi),div(S0,W),sum(mul(tw,lFx[i]),mul(lF[i],U),prod(I('.1'),div(J,W),dW),prod(I(2),J,eta,sqrt(L)))));};
const pot=add(pV(0),pV(1));
const Us=prod(I('1.002'),div(R,mul(I('2.09'),cb)),div(add(S1,S2),I('.634'))),capOp=mul(I('2.01'),Us);
const mAmp=(i)=>{const wi=i?innerW:outerW,W=i?I('.629'):I(4),j=i?mwJ:owj,K=i?I(5):I('2.51'),L=i?mid:wing,dj=i?djmi:djlo,dW=i?dWlo(I('5.053'),mid):dWlo(div(U,wr),wing),dk=prod(i?I(2600):I(8),eta),g=I('1.235');const b=add(I(2),div(I('13.3'),W)),xs=i?mL:oL;
const plain=prod(g,sq(wi),sum(prod(I(2),tw,xs),prod(I(2),sum(dcL[i],prod(I('8.37'),dj),prod(I(2),sum(prod(I('2.214'),j,dk,sqrt(L)),prod(K,j,R),prod(K,I('2.214'),dj))))),prod(b,sum(mul(tw,lFx[i]),lF[i])),prod(I('.1'),j,div(sum(mul(I(6),R),prod(div(I('13.3'),W),dW)),W)),prod(I(320),eta,sqrt(L))));
if(!i)return plain;const g1=I(14),wp=I('2.62'),wa=I('.90');return sum(plain,prod(g1,I('1.5'),dW),prod(g1,sum(mul(wp,dcL[i]),mul(wa,dsL[i]),prod(I('3.22'),vg[1]),prod(I('.43'),vg[2]))));};
const etaBody=div(add(mAmp(0),mAmp(1)),I(16)),etaPort=prod(div(I('2.47'),I(16)),sum(prod(I('2.214'),capOp),prod(I(20),Us),prod(I(200),R)));
const state=sum(I('.000004368'),I('.000060'),od,md,mixedCost,fullAngular,pot,capOp,etaBody,etaPort),inv=div(I('2420.841'),sub(U,mul(I('2420.841'),state))),load=I('1.934e-16');
const trueRadius=mul(inv,load),qo=add(div(mul(root,sum(mul(Ap,pO),mul(Bp,R),mul(extra,R))),cb),add(mul(root,cutSource),div(mul(gh2,R),cb))),qm=prod(root,I('1.005'),sum(mul(Ac,pM),mul(Bc,R))),mixa=prod(I('1.005'),sum(mul(omega,pm),prod(S1,R),prod(I(200),eta))),anga=prod(I('1.005'),sum(mul(S2,R),mul(u,pm),prod(I(200),eta))),E=add(I('1.681389e-9'),add(trueRadius,I('1e-16'))),face=sub(sub(mul(I('.0134955'),I('2.5e-6')),I('2.535e-10')),mul(I('18.262551'),E));
return {polarAcceleration:hi(qo),negativeJets:[qm,mixa,anga].map(hi),totalLow:hi(E),face:toFloat(face)[0],speed:[pO,pM].map(hi),radial:hi(add(od,md)),mixed:hi(mixedCost),angular:hi(fullAngular),potential:hi(pot),caps:hi(capOp),metric:[etaBody,etaPort].map(hi),difference:hi(state),inverse:hi(inv),displacement:hi(trueRadius)};}
function highBody(mid){
const sum=(...xs)=>xs.reduce(add,Z),prod=(...xs)=>xs.reduce(mul,U),hi=x=>toFloat(x)[1],mx=(a,b)=>a[1]>b[1]?a:b,mn=(a,b)=>a[1]<b[1]?a:b;
const wv=sqrt(I(2305)),E=I('1.68235e-9'),xx=I('2.5e-6'),h=I(1/2048),shell=I('.001961'),J0=I('.105'),xiDD=I('.00030'),Smax=I('.00030');let grad=Z,val=Z,met1=Z,met2=Z,baux=Z;
function use(dt,w,di,D,S,X,J,ratio,K,active,g,g1){const dm=mul(I('.998'),div(U,di)),Ddelta=add(div(sub(D,dm),I(2)),xiDD),Xdelta=mn(add(X,I('.016')),add(Ddelta,add(mul(ratio,D),I('.016')))),mix=add(S,Smax);
const eig=div(add(add(Ddelta,Xdelta),sqrt(add(sq(sub(Ddelta,Xdelta)),prod(I(4),sq(mix))))),I(2));grad=mx(grad,eig);
const varJ=div(sub(add(J,I('.00006')),J0),I(2)),valLocal=add(prod(I(2),sq(w),K,varJ),I('.17'));val=mx(val,valLocal);
const Jplus=add(J,I('.00006')),Dplus=add(D,xiDD),Xplus=add(X,I('.016')),Kl=K,sdir=prod(g1,I('.401')),gval=sum(prod(g1,w,sum(mul(I('1.515'),Dplus),mul(I('.515'),mix))),prod(g,sq(w),sum(mul(I(2),add(Dplus,Xplus)),prod(I(4),Kl,Jplus,I('2.214')),I('1.8'))));
met1=add(met1,mul(dt,sq(sdir)));met2=add(met2,mul(dt,sq(gval)));baux=add(baux,mul(dt,sq(mn(I('12.1'),prod(I('2.01'),sq(w),sqrt(I('4.425')),div(U,sq(I('.630'))))))));}
for(const [north,T] of [[false,'2.4'],[true,'3.06']])use(I(T), I('.21'),I(north?'7.10':'4.63'),I('.604'),I('.012'),I('.669'),I('.156'),I('.15'),I(north?'2.51':'1.00'),false,I(north?'1.235':'0'),Z);
for(let i=0;i<mid.upper.length;i++){const r=mid.upper[i].map(x=>add(mul(I(x),I('1.000000000002')),I('1e-14'))),l=mid.groups[i],b=mid.groups[i+1],active=l<=6.757&&b>=4.647;use(add(sub(I(b),I(l)),I('2e-12')),r[7],r[0],r[12],r[13],r[14],r[11],r[10],add(r[15],I('.0001')),active,I('1.235'),active?I('13.262'):Z);}
const rho=prod(h,I('2.646')),delta=add(div(sub(div(U,sqrt(I('1.15230'))),div(U,sqrt(I('1.7370')))),I(2)),prod(I('2.32'),div(sub(I('.40857'),I('.40173')),I(2))));
const shellCost=div(prod(xx,sqrt(shell),sum(delta,rho,prod(sq(h),I('4.265')))),wv);
const z=add(grad,div(val,wv)),met=div(add(sqrt(met1),div(sqrt(met2),wv)),I(16)),k=div(sqrt(baux),wv),field=prod(E,sqrt(sum(sq(z),sq(met),sq(k))));
const ends=div(prod(I('1.000008'),sqrt(I(2)),I('5.5e-10')),sqrt(wv)),extra=I('3e-12');
return{grad:hi(grad),potential:hi(val),fieldTest:hi(z),metricTest:hi(met),auxTest:hi(k),angularShell:hi(delta),shell:hi(shellCost),response:hi(field),comparisonEnds:hi(ends),unprojectedBody:hi(sum(field,shellCost,ends,I('8.559e-13'),extra)),polarPrimitive:0};
}
const mid=JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json',import.meta.url),'utf8'));
const result={projected:projectedLoad(),continuation:nonlinearTube(mid),remaining:highBody(mid)};
if(result.projected.projected>=1.934e-16||result.continuation.displacement>=1.2e-12||result.continuation.inverse>=4892||result.continuation.face<=2.76e-9||result.remaining.unprojectedBody>=4.448e-9)throw Error('fixed-width continuation bound');
console.log(JSON.stringify(result));
