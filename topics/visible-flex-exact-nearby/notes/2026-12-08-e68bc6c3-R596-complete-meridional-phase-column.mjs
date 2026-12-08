import {I,U,Z,add,sub,mul,div,sq,sqrt,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
function rawColumn(){
const T=(...v)=>v.map(I).reduce(mul,U),A=(...v)=>v.map(I).reduce(add,Z),D=(x,y)=>div(I(x),I(y)),hyp=(x,y)=>sqrt(A(sq(I(x)),sq(I(y)))),upv=x=>toFloat(x)[1];
const len=I('.014166'),sl=sqrt(len),w=I('1.594'),wmin=I('1.5816'),iw2=D(1,sq(wmin)),eta=I('1.350335e-12'),ee=I('2.762397e-11');
const zrow=['3.674e-10','6.413e-9','1.369e-9','6.55e-7','3.27e-7','8.734e-8'];
const uy=I('.392'),zz=ee,ps=ee,aa=ee,hc=D(T(A(138,uy),ee),sq(wmin)),hm=hc,hx=T(sl,zrow[3]);
const lg=T('1.235',eta),de=sub(exp(T(2,lg)),U),e=A(1,de),du=T('.565',eta),dk=T('5.484',eta);
const gradB=(b,dv,dperp,dp0,dp1)=>A(T(sl,de,dperp),T(e,dv),T(e,du,iw2,A(T(sl,dp0),dp1)));
const dx=gradB('.04',hx,'1.04','2.096',ps),dm=gradB('.1781',hm,'.1781','.1781',aa),dc=gradB('1.096',hc,'2.096','2.096',ps);
const dw=A(T(2,zz),T(2,e,iw2,A(T('2.096',ps),T('.1781',aa))),T(e,iw2,A(T(w,zrow[1],ps),T(w,zrow[2],aa))),T(sl,de,iw2,A(sq(I('2.096')),sq(I('.1781')))));
const rel=D(T('1.501',dw),'1.1488'),j0=I('.814'),dj=T(j0,rel),jmax=I('.815');
const mb=I('.1782'),cb=I('1.097'),xb=I('.041'),wb2=sq(w),vb=I('1.552'),pb=I('2.096'),ab=I('.1781'),kb=I('.02550'),wlo=I('1.1488'),oldF=I('1e-5');
const rho=D(1,wlo),dw2=T(sl,wb2,de),dk2=T(sl,iw2,A(dk,T(kb,de))),kk=T(kb,iw2);
const fc=A(T(cb,dx),T('.041',dc),T('.357',dm),T('.011',dw),T('4.426',dk2));
const dFJ=A(T(jmax,fc),T(oldF,dj)),fdens=A(T(wb2,e,dFJ),T(oldF,j0,dw2));
const dr=A(T(jmax,dc),T(cb,dj)),ds=A(T(jmax,dm),T(mb,dj)),dg=A(T(jmax,dx),T(xb,dj));
const dpot=A(T(2,wb2,A(T(j0,kk,de,sl),T(e,jmax,dk2),T(e,kk,dj))),T(3,rho,fdens),T(3,wb2,j0,oldF,sq(rho),dw));
const slope=A(T(pb,dr),T(ab,ds),T(jmax,cb,ps),T(jmax,mb,aa));
const dzKJv=A(T(vb,kk,dj),T(vb,jmax,dk2),T('.011',jmax,zz));
const lin=T(2,wb2,A(T(de,sl,j0,A(xb,cb,T(2,kk,vb))),T(e,A(dg,dr,T(2,dzKJv)))));
const n0=T(wb2,j0,oldF),val=A(lin,T(fdens,A(1,T(6,'1.553',rho))),T(n0,6,A(T(rho,zz),T(vb,sq(rho),dw))));
const ell=D(7,2048),dd=sq(ell),pR=A(T(ell,A(T('2.32',dr),D(dw,'2.46'))),T('.789',dd,ds));
const pT=A(T('2.32',ell,ds),T('.789',dd,dg)),p0=A(T(ell,slope),T(dd,A(val,T('2.32',dpot))));
const traced=T('1.000008',A(T('.000230739263',slope),T('.000000845743188',A(val,T('2.32',dpot))))),geom=A(hyp(pR,pT),traced);return Object.fromEntries(Object.entries({dx,dm,dc,dw,dr,ds,dg,fdens,slope,lin,val,dpot,pR,pT,traced,geom}).map(([k,v])=>[k,upv(v)]));
}
function typeColumn(){
const T=(...v)=>v.map(I).reduce(mul,U),A=(...v)=>v.map(I).reduce(add,Z),D=(x,y)=>div(I(x),I(y)),hyp=(x,y)=>sqrt(A(sq(I(x)),sq(I(y)))),upv=x=>toFloat(x)[1];
const d1=D(7,2048),d=sq(d1),l=I('.014166'),iw2=D(1,sq(I('1.5816'))),w2=sq(I('1.595')),u=I('.392'),p=I('2.097'),a=I('.179'),X=I('.042'),M=I('.180'),C=I('1.098'),Ki=I('.012'),ic=D(1,'.473');
const ca=I(375),ct=T(sq(ic),A(118,T(u,A(X,C)),T(Ki,p))),H=T(ic,iw2),Ht=T(iw2,A(ct,T(2,u,ic))),Ha=T(iw2,ca),pt=A(T(w2,A(1,X)),T(u,p)),pa=A(T(w2,M),T(u,a));
const q=A(T(2,d,A(1,ic)),T(d1,p,H)),qt=A(T(2,d1,A(1,ic)),T(2,d,ct),T(p,H),T(d1,pt,H),T(d1,p,Ht)),qa=A(T(2,d,ca),T(d1,pa,H),T(d1,p,Ha));
const tr=I('1.000008'),sl=sqrt(l),f=I('1.804e-11'),kap=I('8.137e-12'),bb=I(13);
const metric=A(T(f,A(q,T(tr,sl,hyp(qt,qa)))),T(kap,bb,q,l,tr));
const f0=T(H,d,'.789'),fr=A(T(Ht,d,'.789'),T(H,d1,'.789')),fa=A(T(Ha,d,'.789'),T(H,d,'3.132'));
const ang=A(T(f,A(T(139,f0),hyp(fr,fa))),T(kap,bb,f0,sl));
const gH=I('3.21'),gdH=I('1400'),th=T('1.726','.000000639'),yDer=A(T(72,'8.714168e-6'),T(117,'6.407019e-9'),T(138,'2.528823e-9'));
const trial=A(T(f,A(T(gH,139,th),T(gH,'57.112',yDer),T(gdH,th))),T(kap,bb,gH,'8.715e-6'),T('1.177e-7','8.860658e-6'));
return Object.fromEntries(Object.entries({q,qt,qa,metric,f0,ang,trial,total:A(metric,ang,trial)}).map(([k,v])=>[k,upv(v)]));
}
function recovered(){
const T=(...v)=>v.map(I).reduce(mul,U),A=(...v)=>v.map(I).reduce(add,Z),D=(x,y)=>div(I(x),I(y)),upv=x=>toFloat(x)[1];
const L0=I('7.824341e-9'),phi=I('8.714172e-6'),en=I('1.236587e-5'),et=I('8.860658e-6');const proj=T('1.000461','1.473344e-11'),node=I('2.827149e-12'),reference=A(proj,node,T('1.000461','4.283e-8',et),T('1.60320e-7',A(en,L0)),T('.000128',L0));
const bank=T('9.665e-6',phi),nl=T('4.273e-6',phi),met=T('2.398e-6',et),rim=T('8e-7',en),geo=A('1.861e-11','1.17e-11'),ty=I('1.092e-11');
const liftMove=T('.000022',L0),all=A(reference,bank,nl,met,rim,geo,ty,liftMove),solution=A(en,L0,T(593852,all)),feedback=T('31.509222160',solution);
return Object.fromEntries(Object.entries({reference,bank,nl,met,rim,geo,ty,all,solution,feedback}).map(([k,v])=>[k,upv(v)]));
}
function phasePrice(){
const T=(...v)=>v.map(I).reduce(mul,U),A=(...v)=>v.map(I).reduce(add,Z),D=(x,y)=>div(I(x),I(y)),out=x=>toFloat(x)[1];
const ell=D(7,2048),d=sq(ell),l=I('.01515'),w=I('1.595'),iw2=D(1,sq(I('1.5816'))),u=I('.392'),p=I('2.097'),a=I('.179'),C=I('.473'),M=I('.180'),W=I('1.1487'),A0=I('2.32'),A1=I('.789'),A2=I('3.132');
const dc=A(T(iw2,A(T(A2,d),T(A(T(u,A0),p),ell))),T(2,d,'2.098')),dm=A(T(iw2,A(T(A1,ell),T(u,A1,d),T(a,ell))),T(2,d,M));
const dw=A(T(2,A0,d),T(2,iw2,A(T(p,A0,ell),T(a,A1,d))),T(2,d,'7.531'));
const regular=T('1.00056',l,A(T(D(w,sqrt(W)),A(dm,T(D(M,C),dc))),T('.19',A(d,D(dc,C),D(dw,T(2,W))))));
const weight=D(T('.000104',l),T(2,sqrt(I('.002')))),clock=D(T('1.00056',l,'1.032e-9'),T(4,'.002',sqrt(I('.002'))));
const direct=sub(I('.005173085'),A(regular,weight,clock)),trueCost=T('1.010','31.509222160','.00014002'),net=sub(direct,trueCost);
const cycles=D(T(2,3,net),T('6.283186','.919528','1.143602'));
return {regular:out(regular),weight:out(weight),clock:out(clock),direct:toFloat(direct)[0],volume:out(trueCost),qOrdered:toFloat(net)[0],cycles:toFloat(cycles)[0]};
}
const raw=rawColumn(),type=typeColumn(),row=recovered(),phase=phasePrice();
if(raw.geom>=1.861e-11||type.total>=1.092e-11||row.solution>=.00014002||phase.qOrdered<=.00057||phase.cycles<=.00051)throw Error('coupled first-variation gates');console.log(JSON.stringify({raw,type,row,phase}));
