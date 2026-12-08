// Physical scalar and fixed radial metric conversion of the 709-moment R497 bank.
import * as Q from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const {I,U,Z,add,mul,div,sq,scale,sqrt,toFloat}=Q;
const prod=(...xs)=>xs.reduce(mul,U),sum=(...xs)=>xs.reduce(add,Z);
const w4=sqrt(I('10.438858742')),N=prod(I('1.885e-9'),I('2.06')),W=I('.62');
const shellNorm=prod(I('1.846306e-7'),sq(I(7/2048)),sq(I('1.726')),sqrt(I('.0142')));
const t=mul(w4,I('2.813187e-12')),eta=div(I('1.351391e-11'),I(16));
const ef=mul(w4,mul(eta,I('1.235'))),m=sum(U,div(mul(I(6),I('5.05')),W));
const op=div(scale(N,3),W),sv=prod(op,t),sm=prod(N,m,ef),sp=mul(shellNorm,sum(prod(op,I('2.32')),prod(N,m)));
const bulk=sum(sv,sm,sp);
const nonMetric=prod(mul(I('1.6e-7'),I('1.351391e-11')));
const hnorm=sum(I('1.684775e-11'),prod(I('1.846306e-7'),I('1.236587e-5')),I('7.704e-16'));
const seam=prod(I('1.1821e-10'),hnorm),all=sum(sv,sp,seam,nonMetric);
console.log(JSON.stringify(Object.fromEntries(Object.entries({sv,sm,sp,bulk,seam,nonMetric,all,highValue:div(bulk,sqrt(I(1+141**2)))}).map(([k,v])=>[k,toFloat(v)[1]]))));
