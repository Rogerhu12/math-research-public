import * as Q from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {readFileSync} from 'node:fs';
function complexEnds(Q,original){const {I,U,Z,add,sub,mul,div,scale,exp,log,sq,sqrt,toFloat}=Q,pr=(...v)=>v.reduce(mul,U),sum=(...v)=>v.reduce(add,Z),top=x=>toFloat(x)[1];
 const s=I('.015'),r0=log(I('1.01')),r1=log(I('1.04')),theta=exp(pr(I(46),sub(s,r0))),m=I(141),k=I('.015625'),L=div(k,m),uf=I('1.002'),a=exp(mul(uf,L)),basis=exp(I('.69'));
 return [0,1].map(b=>{
 const c=I(b?'.009734':'.018316'),clo=I(b?'.009733273':'.01831563'),r=I(b?'.63470':'.998'),h=I(b?'6.979e-19':'1.145e-16'),shape=I(b?'2.28524e-7':'1.09716e-7'),g=b?I('1.235e-12'):Z,gam=mul(g,I('1.351')),eg=exp(scale(gam,2));
 const A0=div(h,sq(clo)),B0=div(I('.002116'),pr(m,sq(clo))),kap=div(log(div(B0,A0)),sub(r1,r0)),base=pr(A0,exp(mul(kap,sub(s,r0)))),base1=pr(I(3),kap,base);
 const deltaT=sum(pr(theta,shape),I('1e-13')),normMean=I('1e-10'),delta1=pr(r,I('2.12'),sum(pr(I('.0431'),deltaT),pr(I('.00027'),normMean),
 pr(sub(eg,U),I('.0431'),I('.00223')))),B=add(base1,delta1),A=add(base,div(delta1,m));
 const hframe=[pr(I('.082'),L,sq(c),A),pr(c,a,A),pr(I('.082'),L,c,a,B),pr(sq(a),add(div(pr(I(8),add(A,B)),k),mul(uf,A))),
 pr(sq(a),B,add(U,pr(I('.082'),uf,L))),pr(sq(a),sum(pr(I('.082'),k,B),mul(uf,A)))];
 const row=original.polar[b].jets[0].map((v,i)=>add(hframe[i],mul(basis,add(I(v),i===3?I('1.5e-7'):Z))));
 const [v,p,aa,xx,mm,cc]=row, ee=exp(gam),plus=sub(eg,U);
 const X=I('8.152'),M=I('1.141'),C=I('7.525'),W=I('7.001'),P=I('1.511'),Aang=I('.512'),K=I('9.582');
 const dX=add(mul(plus,add(X,U)),mul(eg,xx)),dM=add(mul(plus,M),mul(eg,mm)),dC=add(mul(plus,add(C,U)),mul(eg,cc)),
 dW=sum(scale(v,2),mul(plus,add(sq(P),sq(Aang))),pr(eg,sum(pr(I(2),P,p),sq(p),pr(I(2),Aang,aa),sq(aa)))),dK=mul(plus,K);
 const f=sum(I('2.20e-7'),mul(X,dC),mul(C,dX),mul(dX,dC),pr(I(2),M,dM),sq(dM),mul(K,dW),mul(W,dK),mul(dK,dW));
 return Object.fromEntries(Object.entries({base,base1,delta1,hrr:hframe[3],dX,dM,dC,dW,dK,F:f}).map(([n,y])=>[n,top(y)]));
 });}
const rows=JSON.parse(readFileSync(process.argv[2],'utf8'));
const r=complexEnds(Q,rows); if(r[0].F>=.000345||r[1].F>=.000094)throw Error('new physical complex cut gate');
console.log(JSON.stringify(r));
