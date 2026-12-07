// All times are real. All material angular estimates cover the closed complex tube.
import {I,U,add,sub,mul,div,sqrt,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {optimizeLockedLabelPrices} from './2026-12-06-e68bc6c3-amplitude-locked-label-real-complex-prices.mjs';
export function moderateLabelPrices(){
 const C=I, plus=(...x)=>x.reduce(add,C(0)),prod=(...x)=>x.reduce(mul,U),one=U,low=x=>toFloat(x)[0],high=x=>toFloat(x)[1];
 const W=C('.568'),B=C('.243'),w=C('.9987'),rt=sqrt(W),Qmin=div(mul(w,B),sqrt(C('7.002')));
 const p=C('3.31'),a=C('1.13'),X=C('18.10'),M=C('2.56'),u=C('.39'),span=C('1.561'),Z=C('.663'),Z2=C('.3461'),U1=C('.464');
 const Zn=C('.17'),Wn=C('1.5816'),Mlocal=C('.51'),Xlocal=C('.14'),Fn=C('.000035'),S0=C('.000000543412'),R0=C('.0181');
 const scaleAngular=C('1.155'),v0=plus(mul(scaleAngular,C('2.849424e-12')),C('8.959390e-11')),
 pp=mul(scaleAngular,C('2.047814e-11')),aa=mul(scaleAngular,C('2.436718e-12'));
 const CN=div(mul(C('1.59279'),B),sqrt(C('7.002')));
 const qC=div(plus(scale(aa,21),pp),w),qM=div(plus(scale(pp,21),aa),w),qW=scale(plus(v0,mul(p,pp),mul(a,aa)),2);
 const h=C('.015625'),ell=C('.21875'),d1=mul(h,ell),d0=mul(d1,d1),A=C('2.70'),A1=C('.92'),A2=C('3.64');
 const localC=plus(div(plus(mul(d0,A2),prod(u,d1,A)),mul(Wn,Wn)),div(mul(d1,p),Wn),mul(C('8'),d0));
 const localM=plus(div(plus(mul(d1,A1),prod(u,d0,A1)),mul(Wn,Wn)),div(mul(d1,a),Wn),scale(mul(d0,Mlocal),2));
 const localW=scale(plus(mul(d0,A),div(plus(prod(p,d1,A),prod(a,d0,A1)),Wn),mul(d0,plus(mul(p,p),mul(a,a)))),2);
 // Direct angular changes in physical radians, before the finite-clock Jacobian.
 const bodyC=div(plus(qM,div(mul(M,qC),B)),B),bodyRec=div(plus(div(qC,B),div(qW,scale(W,2))),Qmin);
 const locC=div(plus(localM,div(mul(Mlocal,localC),B)),B),locRec=div(plus(d0,div(localC,B),div(localW,scale(W,2))),Qmin);
 const singular=div(R0,scale(sqrt(C('.002088')),2));
 const raw=plus(mul(span,bodyC),mul(Z,bodyRec),mul(S0,plus(mul(R0,plus(locC,mul(Zn,locRec))),div(singular,Qmin))));
 const clockE=plus(C('4.005e-11'),prod(C('3'),C('2.55'),C('2.531'),raw));
 const R=C('.00250'),outOld=div(plus(R,C('2.306e-10')),C('.8591')),inner=plus(outOld,scale(clockE,2)),wide=C('.00310');
 if(high(plus(wide,clockE))>=.003157||high(inner)>=low(wide))throw Error('shooting tube');
 const ftheta=prod(C('2.55'),C('2.531'),plus(one,div(clockE,sub(wide,inner))));
 const cA=div(M,B),cB=div(one,Qmin),uc=plus(mul(U1,cA),prod(u,Z,cB)),zc=plus(mul(Z,cA),mul(Z2,cB));
 const end=div(scale(aa,2),rt),bulk=plus(div(mul(v0,Z),W),mul(pp,plus(div(uc,rt),div(mul(p,Z),W))),mul(aa,plus(div(mul(X,U1),mul(B,rt)),div(mul(p,zc),W))));
 const scalarOutput=prod(C('3'),C('1.141'),div(ftheta,Qmin),plus(end,bulk));
 const aloc=plus(div(mul(u,Xlocal),B),div(prod(Fn,C('1.593'),p),mul(B,W))),gE=exp(plus(mul(aloc,R0),prod(C('.000977'),u,C('1.40'),div(one,B))));
 const reg=plus(prod(div(C('1.593'),rt),plus(localM,div(mul(Mlocal,localC),B))),mul(Zn,plus(d0,div(localC,B),div(localW,scale(W,2)))));
 const shellErr=plus(mul(sub(gE,one),singular),prod(gE,reg,R0));
 const realReg=C('.00006615'),realE=exp(C('.000550')),realShell=plus(mul(sub(realE,one),singular),mul(realE,realReg));
 const realQ=C('2.634924e-10'),realS=mul(S0,realShell),L=plus(mul(C('1.000000002'),realQ),realS);
 // On the shell path the terminal Q_m itself is parameter independent.
 const Lunit=plus(C('.006790'),realShell);
 const shellTravel=div(prod(C('3'),S0,plus(Lunit,shellErr)),CN);
 // At |Im x|<=.006 one has |Im y|<.0153. The real terminal curvature
 // and W give |C|<1.49. Hence |Q|<16 throughout that wider terminal disk.
 const terminalVariation=div(mul(C('16'),shellTravel),C('.0029'));
 const resultC=plus(C('2.306e-10'),scalarOutput,
 div(prod(C('3'),C('1.141'),plus(L,mul(S0,shellErr))),sub(CN,terminalVariation)));
 const resultR=plus(C('2.306e-10'),div(prod(C('3'),C('1.089'),scale(L,2)),C('.7415')));
 const r0=C('.00247'),r=C('.0014'),theta=div(r,r0);
 const cap=exp(plus(mul(sub(one,theta),log(resultR)),mul(theta,log(resultC))));
 if(high(resultC)>=.000001 || high(raw)>=.000002 || high(shellTravel)>=.00000011)throw Error('analytic domains');
 const full=optimizeLockedLabelPrices({radius:'.0014',centeredComplex:'4.1e-8',centeredReal:'3.40e-9',directComplex:'4.1e-8',coarse:80});
 if(high(cap)>=4.1e-8||high(resultR)>=3.4e-9||!full.admissible)throw Error('KAM gate');
 const compact=o=>Object.fromEntries(Object.entries(o).map(([k,v])=>[k,toFloat(v)]));
 const info=compact({Qmin,CN,qC,qM,qW,localC,localM,localW,raw,clockE,inner,ftheta,scalarOutput,aloc,reg,singular,shellErr,realShell,L,shellTravel,terminalVariation,resultC,resultR,cap});
 return {state:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',times:'86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8',objects:['moderate m=3','moderate m=7'],bounds:info,full};
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('moderate-lock-labels.mjs'))console.log(JSON.stringify(moderateLabelPrices(),null,2));
