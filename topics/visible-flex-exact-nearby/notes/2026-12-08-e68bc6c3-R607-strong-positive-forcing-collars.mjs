import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
function pin(name,sha){
 const b=readFileSync(new URL(name,import.meta.url));
 if(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==sha)throw Error(name);
 return b.toString();
}
function part(s,a,b){const i=s.indexOf(a),j=s.indexOf(b,i);if(i<0||j<=i)throw Error(a);return s.slice(i,j);}
const four=pin('2026-12-08-e68bc6c3-R607-four-head-conjugacy-and-positive-ports.mjs','0b50d19ea70e4daa4b8f4d50f8893e4470cf39bc');
const full=pin('2026-12-08-e68bc6c3-R607-complete-forced-shooting-ports.mjs','ff2804e50887f3438575510a05ac57cdfaa7b84d');
function rep(s,a,b){if(!s.includes(a))throw Error(a);return s.replaceAll(a,b);}
let factory=part(full,'const pre=','const incoming=form(true)');
factory=rep(factory,"I(side?'.00090':'.00096')","I('.0005075')");
factory=rep(factory,'.000759','.0005025');
factory=rep(factory,'return {crc,dist,trace,weak','return {crc,mu:MU,beta,K0,l,kt,dist,trace,weak');
let positive=Function('A','four','part',factory+';return form(true);')(A,four,part);
export function pressureWing(A,side,own,initial){
 const {I,U,add,sub,mul,div,sq,sqrt,exp,toFloat}=A,p=(...a)=>a.map(I).reduce(add),m=(...a)=>a.map(I).reduce(mul),d=(a,b)=>div(I(a),I(b)),max=(...v)=>v.map(I).reduce((a,b)=>a[1]>=b[1]?a:b);
 const lam=I('1.11'),Bc=I('1.010289'),w=I('1.726'),wc=I('.89'),W=I('7.278'),Wc=I('.612'),J0=d(1,m(Wc,sqrt(Wc))),ix=I('2.353704'),FI=I('4.014875e-8'),Ic=m(ix,sq(w),J0,FI);
 const L=m(sqrt(I(2)),'1.081178e7','114.285',p(initial,Ic));
 const Ln=max(m('4.973',L),m(4,p(initial,Ic))),h=d(Ln,I(side?'.77454':'1.37957')),hx=d(m(Bc,Ln),I(side?'.007803':'.049578'));
 const lift=sqrt(p(m(p(d(1,own.l),d(own.l,3)),sq(h)),d(m(own.kt,sq(own.l),sq(hx)),12)));
 const p0=p(own.gauss,m(own.trace,own.mu,lift));
 const D=I('.00014'),wm=I(side?'1.58':'.995'),wM=I(side?'1.61':'1.010'),Wm=I(side?'.94':'.53'),WM=I('2.2'),km=I(side?'60':'25'),capC=I(side?'1.3':'4'),loC=I(side?'.4046':'.4541');
 const H=d(p(m('1.003','8.218'),d(m(w,'1.531','.14'),Wc)),'.242'),B=exp(m(2,D,H));
 const qminus=d(I(side?'.919527':'1.007003'),exp(m(D,H))),qplus=m(I(side?'.919528':'1.007005'),exp(m(D,H)));
 const xt=d(m(wM,capC),m(qminus,sqrt(Wm))),inv=d(m(qplus,sqrt(WM)),m(wm,loC));
 if(m('.000503',B,inv)[1]>=I('.0024')[0])throw Error('positive coefficient physical domain');
 const A0=d(m(B,wM,WM),qminus),D0=d(B,m(qminus,wm,Wm)),k=m(km,D);
 const V=d(m(B,inv,p(m(2,k),d(m(3,sq(wM),'.14'),Wm))),m(Wm,sqrt(Wm)));
 const l=sqrt(d(V,A0)),rh=sqrt(d(m(k,D0),A0)),k0=sqrt(m(A0,V)),k1=sqrt(m(A0,k,D0));
 const ell=d(m('2.718282',D,k1),sub(I('.75'),m('2.718282',D,k0))),r=sub(d('.0005025',B),m(B,ell));
 const raw=m(4,p(max(m(l,h),m(rh,hx),p0),m(D,B,inv,sq(wM),d('.14',m(Wm,sqrt(Wm))))));
 const Y=d(raw,l),Yx=d(m(raw,B),rh),Pc=m(raw,B),ha=m(xt,Yx),ht=p(d(m(wM,WM,Pc),qminus),d(m('1.477',ha),loC));
 const R0=I(side?'.000176':'.000077'),R=I(side?'.000174':'.000075');
 if(m(R0,xt)[1]>=r[0])throw Error('positive narrow physical width');
 const gap=sub(R0,R),hatt=d(ha,gap),hmt=d(ht,gap),DeltaW=p(m(2,Y),d(m(2,p(m('1.531',ht),m('.708',ha))),wm));
 const ca=d(m(W,sqrt(W),J0,'.14'),m('.242',sub(I('.005'),R)));
 const htt=d(p(m(sq(wM),'.14'),m(2,'1.477',hmt),m(p('8.218',d('.14',loC)),hatt),m('1.003',p('8.218',capC),ht),m(2,'1.003','1.477',ha),m(sq(wM),p(d(k,sq(wm)),d('.21',Wm)),DeltaW),m(ca,ha)),loC);
 const top=max(Y,d(ha,wm),d(ht,wm),d(ha,sq(wm)),d(ht,sq(wm)),d(p(hatt,m('1.003',ht)),sq(wm)),d(p(htt,m('1.003',ht)),sq(wm)),d(p(hmt,m('1.003',ha)),sq(wm)));
 return {top,R,r,p0,h,hx,xt,ck:ell};
}
for(const i of [0,1]){
 const port=positive(i,114688,354),g=pressureWing(A,i,port,i?'18845':'192622');
 for(const j of [262144,393216,524288,786432])for(const s of ['0','.000025']){
 const m=(...x)=>x.map(A.I).reduce(A.mul),d=(a,b)=>A.div(A.I(a),A.I(b));
 const gap=A.sub(g.R,A.I(s)),coef=d(m(2,g.top),A.sqrt(A.sub(A.U,A.exp(m(-6,gap))))),ex=m(3,j,gap),L=A.log(A.I(2)),k=ex[0]/L[1],v=[k<<160n,k<<160n],out=m(coef,A.exp(A.sub(m(v,L),ex)));
 console.log(JSON.stringify({i,j,s,positiveCoercivity:A.toFloat(port.crc)[0],farWing: A.toFloat(g.p0)[1],curvatureRemaining:A.toFloat(g.r)[0],maxJet:A.toFloat(g.top)[1],upper: A.toFloat(out)[1]*2**(-Number(k)),upperQ160:out[1].toString(),binaryScale:-Number(k)}));
 }
}
