import * as algebra from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';

// The observed outer integral is independent of the older pole and spectral table.
// Receipt R617_COMPLEX_REGULAR_MASS, physical theta width .00171, 13364 pieces.
// SHA256 ce110bb1eac98ca9f839eb13c635fd8fce3fae7a65dad62d6d5e6b63e4e47c29.
export function broadPhysicalCoefficients(ALG) {
const {I,U,add,sub,mul,div,sqrt,sq,exp,log,toFloat}=ALG,p=(...x)=>x.map(I).reduce(add),m=(...x)=>x.map(I).reduce(mul),d=(x,y)=>div(I(x),I(y)),n=x=>toFloat(x)[1],s=x=>sqrt(I(x)),assertLt=(x,y)=>{if(I(x)[1]>=I(y)[0])throw Error(n(I(x))+' >= '+y)};
const w=I('1.726'),wm=I('.89'),u=I('1.003'),q=I('.93'),qp=I(30),X=I('8.218'),C=I('12.252'),Cm=I('.242'),M=I('1.477'),W=I('7.278'),Wm=I('.612'),F=I('.14'),pa=m(w,'1.531'),aa=m(w,'.708'),z=I('.961'),Qinv=d(s(W),m(wm,Cm)),drift=d(M,Cm),spd=p(drift,m(z,Qinv)),pp=p(m(sq(w),p(X,1)),m(u,pa)),pt=p(m(sq(w),M),m(u,aa)),at=p(m(sq(w),p(C,1)),m(u,pa)),wt=m(2,p(m(pa,X),m(aa,M))),wa=m(2,p(m(pa,M),m(aa,C))),wd=p(wt,m(drift,wa));
const V3=p(m('37.096',exp(m(96,'2.57','.0135'))),m('1.70e-7','2.32',2,2048,'5.91',exp(m(3,'.0135'))),100);
const ang=k=>d(k,'.0005'),sa=ang(X),ma=ang(M),ca=ang(C);
const st=p(d(p(V3,m(q,pa),m(u,pp)),sq(wm)),m(2,u,p(X,1))),mt=p(sa,d(m(q,aa),sq(wm)),m(2,u,M)),ct=p(ma,m(u,p(X,C)),d(m(q,pa),sq(wm)));
const Ft=p(m(st,C),m(X,ct),m(2,M,mt),d(p(m(qp,W),m(q,wt),m(2,u,q,W)),sq(wm)));
const H=p(d(m(u,X),Cm),d(m(pa,F),m(Cm,Wm))),dh=p(d(p(m(q,X),m(u,st),d(m(u,X,ct),Cm)),Cm),d(p(m(pp,F),m(pa,Ft),d(m(pa,F,ct),Cm),d(m(pa,F,wt),Wm)),m(Cm,Wm)),m(spd,ang(H)));
const T=d(p(F,d(m(q,W),sq(wm))),Cm),g=p(d(m(2,pa,T),Wm),u),sd=p(st,m(drift,sa)),md=p(mt,m(drift,ma)),cd=p(ct,m(drift,ca)),td=p(sd,m(2,drift,md),m(sq(drift),cd));
const gd=p(d(m(2,p(m(p(pp,m(drift,pt)),T),m(pa,td),d(m(pa,T,wd),Wm))),Wm),q);
const waa=m(2,p(m(pt,M),m(pa,ma),m(at,C),m(aa,ca)));
const LL=d(p(waa,d(sq(wa),Wm),d(m(ca,wa),Cm)),m(2,sq(wm),sq(Cm)));
const vol=d(m(w,sq(w),Qinv,p(d(m(2,q),sq(wm)),d(m(3,F),Wm))),s(Wm));
const B=p(d(gd,2),d(sq(g),4),d(m(H,g),2),m(q,LL),vol);
assertLt(B,'4.04e8'); assertLt(H,40); assertLt(dh,'1.58e8');
return Object.fromEntries(Object.entries({Qinv,spd,V3,st,mt,ct,H,dh,B,T,g,vol,gd,LL}).map(([k,x])=>[k,n(x)]));
}
export function integratedInsertion(ALG) {
const {I,U,add,sub,mul,div,sqrt,sq,exp,log,toFloat}=ALG,p=(...x)=>x.map(I).reduce(add),m=(...x)=>x.map(I).reduce(mul),d=(x,y)=>div(I(x),I(y)),s=x=>sqrt(I(x)),power=(x,a)=>exp(m(a,log(I(x)))),lt=(x,y)=>{if(I(x)[1]>=I(y)[0])throw Error('gate '+toFloat(I(x))[1]+' >= '+y)},n=x=>toFloat(I(x))[1];
const h=I('.00015001'),d0=I('.00015'),rm=I('.376354'),rup=I('1.740'),mu=I('2.1964'),muh=I('30');
const lerp=(r,b)=>m(power(r,'.62'),power(b,'.38'));
const B=lerp('45.057','4.04e8'),H=lerp('.04487',40),DH=lerp('5.963','1.58e8'),qi=I('12.526'),dr=d('1.477','.242'),speed=p(dr,m(s(m(h,muh)),qi)),reserve=I('.0004');
lt(p('.00171',reserve,m(2,speed,h)),'.0045');const DR=d(m(2,s(muh),qi,40),reserve),DC=p(240,DH),c=p(11,H);
const b=p(c,m(DR,h,s(h))),K=exp(m(h,b)),S1=m(d(2,5),K,b),S2=m(K,p(m(d(4,35),p(DC,m(b,c))),m(d(2,5),DR,s(h)))),u=m(h,S1);
const inv=d(1,sub(U,u)),rq=m(d(2,5),DR,s(h)),errB=p(m(2,S2),m(sq(S1),p(3,m(2,u)),sq(inv))),errJ=m(rq,exp(m(rq,sq(h))),sq(inv));
const num=p(m(d(5,16),p(errB,errJ)),d(121,4),120,d(m(H,11),2),B,1),zr=exp(m(H,h));
const fgap=m(d(18,3),d(2,3),s(muh),zr,h,s(h),d(1,'.919527')),img=I('.000230');lt(p(img,fgap),m('.68','.00042'));
const fp=d(1,'.68'),f2=d(fp,img),f3=d(m(2,fp),sq(img)),gmin=d('.68',sq(I('1.723')));
const chr=m(5,sq(zr),d(1,sq(I('.919527'))),d(p(m(d(1,6),fp,f3),d(sq(f2),4)),sq(gmin)));
const cold=I('.0000199'),r0=m(rq,h,exp(m(rq,sq(h)))),gx=p(m(2,S1),m(sq(S1),h),r0),g=p(m(d(5,16),gx,sq(inv)),d(c,4)),reg=p(d(121,4),120,d(m(H,11),2),B,1);
const qc=d(1,m(rm,s(mu),s(s(mu)))),clipPrimitive=d(4,m(3,s(cold),s(s(cold))));
const interior=m(qc,4,s(s(cold)),num),ann=m(qc,p(m(g,clipPrimitive),m(reg,4,s(s(h)))));
const core=m(2,'2.072',p(interior,ann,m(p(chr,1000),rup,s(s(muh)),d(4,5),h,s(s(h)))));
const direct=m(d('2.072',rm),p('20529.896001','11040.609194','19.386886','75.655598','97108.772341','511805.540536'));
const ainv=x=>d(1,m(d(2,3),s(x),d0,s(d0))),wl=d(1,s(s(m(mu,d0)))),pure=m('2.072',wl,rup,d(5,36),sq(d('3.141593',2)),d(1,sq(rm)),p(ainv('20.35'),ainv(mu)));
const restore=m('2.072',d(m('2.644',9,'.4700'),m('.612',sq(I('.89')),rm,s(m(mu,d0)),s(s(m(mu,d0))))));
const coreRestore=m('2.072',d(m('2.644',9,'.4700'),m('.612',sq(I('.89')),rm,s(m(mu,cold)),s(s(m(mu,cold))))));
const mass=p(core,direct,m(2,pure),restore,coreRestore),geom=d(128,s(m(sub(U,exp(I('-.00084'))),sub(U,exp(I('-.00168')))))),pre=m(mass,geom);
lt(pre,'1.079e13');return Object.fromEntries(Object.entries({speed,DR,DC,B,H,DH,num,fgap,chr,core,direct,pure,restore,coreRestore,mass,geom,pre}).map(([k,x])=>[k,n(x)]));}

function pinned(name,sha){
 const u=new URL('./2026-12-08-e68bc6c3-'+name+'.mjs',import.meta.url);
 const b=readFileSync(u);
 if(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==sha) throw Error('source '+name);
 return b.toString();
}
function section(source,left,right){
 const i=source.indexOf(left),j=source.indexOf(right,i);
 if(i<0||j<=i) throw Error('missing pinned section '+left);
 return source.slice(i,j);
}
function actualBandInverse(ALG){
 const a=pinned('R617-effective-matching','19c676188f7743f6af2081649c4eaf2f2fde7847');
 const b=pinned('R617-jost-layer-bounds','487b1f78fdf73eef47bd6a1c819f3d714f3b4dac');
 const names='const {I,U,Z,ONE,scale,add,sub,mul,div,sqrt,exp,log,toFloat}=ALG;\n';
 const helpers='const lt=(x,y)=>{if(I(x)[1]>=I(y)[0])throw Error("comparison")};const A=(...v)=>v.map(I).reduce(add),P=(...v)=>v.map(I).reduce(mul),D=(a,b)=>div(I(a),I(b)),S=v=>sqrt(I(v)),sq=v=>P(v,v),lo=v=>toFloat(v)[0],up=v=>toFloat(v)[1];\n';
 // Use the original seven frequency edges, signed first-variation bound and odd-numerator sieve.
 const oldGreen=section(a,'const tau=','export function schur');
 const sieve=section(a,'export let enumerateDyadic;','const isEntry=').replace('export ','')+'}\n';
 const m=Function('ALG',names+helpers+oldGreen+sieve+'\nreturn {originalEdges:cuts,firstR,repeat,enumerateDyadic,lo,up};')(ALG);
 const prices=section(b,'const trims=','// Complex pole cancellation');
 const schur=section(b,'function evaluate(','const rows=');
 return Function('ALG','m',names+prices+schur+'\nreturn evaluate;')(ALG,m);
}
const evaluate=actualBandInverse(algebra);
const rows=[[750,135,65],[750,160,85],[775,135,95],[725,135,55]];
const output={broad:broadPhysicalCoefficients(algebra),mass:integratedInsertion(algebra),
  rows:rows.map(t=>evaluate(80000,10000,[28,34],t,48,algebra.I('1.079e13')))};
console.log('R617_COMPLEX_INSERTION_AND_FINITE_BANDS '+JSON.stringify(output));
