import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

function pinned(name, expected) {
 const data=readFileSync(new URL(name,import.meta.url));
 if(createHash('sha1').update('blob '+data.length+'\0').update(data).digest('hex')!==expected)throw Error(name);
 return data.toString();
}
function part(s,from,to) {
 const i=s.indexOf(from),j=s.indexOf(to,i);
 if(i<0||j<=i)throw Error(from);
 return s.slice(i,j);
}
const saved=pinned('2026-12-08-e68bc6c3-R607-four-head-conjugacy-and-positive-ports.mjs','0b50d19ea70e4daa4b8f4d50f8893e4470cf39bc');
const code=part(saved,'export function widerPort','function pinned').replace('export ','').replace('return {s,dp,dist','return {canon,s,dp,dist');
if(!code.includes('return {canon,s,dp,dist'))throw Error('canonical multiplier unavailable');
const port=Function('A',code+'\nreturn widerPort;')(A);

export function forcedInterior(A){
 const {I,U,add,sub,mul,div,exp,log,sq,sqrt,scale,toFloat}=A,p=(...z)=>z.map(I).reduce(add),m=(...z)=>z.map(I).reduce(mul),d=(a,b)=>div(I(a),I(b)),max=(a,b)=>I(a)[1]>=I(b)[1]?I(a):I(b),pair=(i,s,n)=>I(i?n:s);
 const T=I('1.561'),e=I('.00014'),Hz=m(T,'.0017'),neg=p('.255926759',Hz),pos=p('.006101509',Hz),osc=p(neg,pos);
 const qhi=m('.919528',exp(neg)),qlo=d('.919527',exp(pos)),iq=I('1.976'),qstar=I('1.000230'),ix=m(qhi,iq,qstar);
 const c= d('1.477','.242'),w=I('1.726'),W=I('7.278'),Wl=I('.612'),z=I('.961'),zc=sqrt(I('.000226')),vl=d(m(2,'1.531',iq,qstar),sqrt(Wl));
 const FI=I('4.014875e-8'),dw=m(vl,p(m(T,sq(z)),d(m(sq(w),FI),Wl))),dwx=d(m(2,z,T,p(m('1.531',c),'.708')),sqrt(Wl));
 const cf=m('1.00000001',p(m('1.003',d(sub(I('51.239937'),I('45.458')),'1.2351')),m(T,'.00003'))),slope=p(m(d(m(z,'1.516'),'.89'),cf),d(m(2,z,'.516',T),sqrt(I('.64763')))),frem=d(m(2,'1.516',iq,qstar,sq(w),FI),m(I('.64763'),sqrt(I('.64763'))));
 const cv=d(m(ix,sqrt(w)),Wl),cy=d(sqrt(m(z,w,W)),qlo),lam=I('1.11');
 const Vreg=d(m(2,cv,z,sqrt(z)),lam),Vrem=d(m(cv,3,sq(w),FI),m(lam,sqrt(zc),Wl)),ym=m(lam,cy);
 const IB=m(d(m(qhi,sqrt(z)),sqrt(m('.89','.64763'))),cf),IC=d(m(T,sqrt(m(z,w,'7.011'))),qlo),couple=d(p(d(IB,lam),m(lam,IC)),2);
 const ex=p(osc,d(p('7.695',m(T,'1.003'),slope,frem),2),couple,Vrem);
 const Hmax=d(p(m('1.003','8.218'),d(m(w,'1.531','.14'),Wl)),'.242'),Bc=exp(m(e,2,Hmax)),width=I('.000759'),loss=[];
 const bounds=[0,1].map(i=>{
  const q_e=pair(i,'1.007003','.919527'),qu=pair(i,'1.007005','.919528'),q0=d(q_e,exp(m(e,Hmax))),q1=m(qu,exp(m(e,Hmax))),wi=pair(i,'.995','1.58'),wu=pair(i,'1.010','1.61'),wm=I('2.2'),wl=pair(i,'.53','.94'),kk=pair(i,'20.573','2.288'),ik=m(kk,e);
  const ac=d(m(Bc,wu,wm),q0),D=d(Bc,m(q0,wi,wl)),V=d(m(Bc,q1,iq,qstar,p(m(2,ik),d(m(3,sq(wu),'.14'),wl))),m(wl,sqrt(wl)));
  const lambda=sqrt(d(V,ac)),rho=sqrt(d(m(ik,D),ac)),k0=sqrt(m(ac,V)),k1=sqrt(m(ac,ik,D)),L=d(m('2.718282',e,k1),sub(I('.75'),m('2.718282',e,k0)));
  loss.push(m(Bc,L));
  return {ac,D,V,lambda,rho,k0,k1,L,q0,q1};
 });
 const rr=sub(d(width,exp(osc)),p(...loss)),ret={qhi,qlo,ix,physical:m(width,ix),osc,dw,dwx,cf,slope,frem,IB,IC,couple,ex,gain:exp(ex),Bc,rr,loss: p(...loss)};
 return {ret,bounds,toFloat,osc,qhi,qlo,ix,w,W,Wl,z,zc,c,FI,lam,Bc,rr,width,gain:exp(ex)};
}
export function forcedOutput(A,side,J,N,port){
 const {I,U,add,sub,mul,div,sq,sqrt,exp,log,toFloat}=A;
 const m=(...z)=>z.map(I).reduce(mul),p=(...z)=>z.map(I).reduce(add),d=(a,b)=>div(I(a),I(b)),pw=(x,a,b)=>exp(d(m(a,log(I(x))),b)),max=(...v)=>v.map(I).reduce((a,b)=>a[1]>=b[1]?a:b);
 const u=forcedInterior(A),pairs=(i,a,b)=>I(i?b:a),f=u.ret;
 const sh=u.bounds.map((o,i)=>{
  const wi=pairs(i,'.995','1.58'),wu=pairs(i,'1.01','1.61'),wl=pairs(i,'.53','.94'),W=I('2.2'),khi=pairs(i,'20.573','2.288'),klo=pairs(i,'20.35','2.1964'),depth=I('.00014');
  const sqlo=sqrt(d(sqrt(m(klo,depth)),m(wu,W))),sqhi=sqrt(d(sqrt(m(khi,depth)),m(wi,wl)));
  const outgoing=m(4,max(d(u.lam,o.lambda),m(u.Bc,p(d(1,sqlo),d(sqhi,o.rho)))));
  const incoming=m(4,max(d(o.lambda,u.lam),d(o.rho,sqlo),sqhi));
  return {...o,sqlo,sqhi,outgoing,incoming};});
 const target=sh[side],Q=port(side,J,354),psi=p(pairs(side,'1.529222600','1.139416560'),Q.dp);
 if(m(Q.s,psi)[1]>=u.rr[0])throw Error('negative terminal strip');
 const n=3*N,phys=f.physical,margin=sub(I('.005'),phys),A0=m(u.w,u.W,'1.976','1.000230'),A1=d(d(m(u.W,sqrt(u.W)),'.242'),margin);
 const c1=d(u.c,margin),degree=m(sqrt(I(2*N+1)),exp(m(n,phys)));
 const weak=[m(degree,A0),m(degree,u.ix,sqrt(p(1,sq(p(c1,m(n,u.c))),sq(I(n))))),m(degree,u.ix,p(A1,m(n,A0)))];
 // Pointwise absolute coefficient rows of the physical differential.
 const J0=d(1,m(u.Wl,sqrt(u.Wl))),F=I('.14'),D=m('12.252',J0),S=m('1.477',J0),G=m(p('8.218',d(F,'.242')),J0),V=m(p(m(2,sq(u.z)),d(m(3,sq(u.w),F),u.Wl)),J0);
 function analyticMultiplier(pt,pa,pv){
  const ptNorm=sqrt(pt.map(sq).reduce(add)),pvNorm=sqrt(pv.map(sq).reduce(add)),wideA=d(m(u.W,sqrt(u.W)),'.242');
  const cross=pt.map((t,k)=>p(m(u.c,t),pa[k])),coeff=sqrt(cross.map(sq).reduce(add));
  return [m(degree,A0,ptNorm),m(degree,u.ix,p(pvNorm,m(p(n,d(1,margin)),coeff))),m(degree,u.ix,p(m(n,A0),d(wideA,margin)),ptNorm)];
 }
 const actualJac=analyticMultiplier([D,S,I(0)],[S,G,I(0)],[I(0),I(0),V]);
 const actual=[I(0),m(u.ix,d(sq(u.w),m(u.Wl,sqrt(u.Wl))),u.FI),I(0)];
 function param(pv,pa,p0){
  const aa=d(m(u.W,sqrt(u.W)),'.242');
  return [m(A0,pv),m(u.ix,p(p0,d(p(m(u.c,pv),pa),margin))),m(u.ix,d(m(aa,pv),margin))];
 }
 const eta=param('1.934144',0,'188.511489'),kappa=param(0,0,66),xi=param('.216998','.025817','.275796');
 function read(g,length,fromOther=false){
  const [gy,gp,gx]=g,small=sqrt(d(u.z,m('.89',u.Wl))),inv= sqrt(d(m(u.w,u.W),u.zc));
  const direct=max(m(u.lam,gy),p(m(inv,gp),m(small,gx))),region=sh.map(o=>m(o.outgoing,max(m(o.lambda,gy),m(o.rho,gx),gp)));
  const center=m(sqrt(I(2)),fromOther?region[1-side]:max(direct,...region),u.gain,target.incoming,length);
  const trace=fromOther?center:max(center,m(4,max(m(target.lambda,gy),m(target.rho,gx),gp),length));
  const y=d(trace,target.lambda),yx=d(m(psi,u.Bc,trace),target.rho),pp=m(psi,u.Bc,trace);
  const lift=sqrt(p(m(p(d(1,Q.l),d(Q.l,3)),sq(y)),d(m(Q.kt,sq(Q.l),sq(yx)),12)));
  const wp=m(pw('1.5',1,3),'1.05',sqrt(I(2)),pw(3*J,1,6),Q.me,pp);
  const expo=m(3,J,Q.s),L2=log(I(2)),U0=1n<<160n,k=expo[0]/L2[1],scale=[k*U0,k*U0];
  const coeff=m(p(m(Q.MU,Q.canon,lift),wp),exp(sub(m(scale,L2),expo)));
  return {ceilQ160:coeff[1].toString(),scale2:-Number(k),display:toFloat(coeff)[1]*2**(-Number(k))};
 }
 return {side,J,N,incident:read([I(0),I(1),I(0)],I(1),true),weak:read(weak,sqrt(I('1.561'))),jac:read(actualJac,sqrt(I('1.561'))),actual:read(actual,I(1)),eta:read(eta,I('1.561')),kappa:read(kappa,I('1.561')),xi:read(xi,I('.014166')),rho:A.toFloat(u.rr),slope:A.toFloat(psi),fromShort:sh.map(t=>toFloat(t.outgoing)),toShort:sh.map(t=>toFloat(t.incoming))};
}
export {port as canonicalPort};
if(process.argv[1]?.endsWith('R607-forced-negative-material-to-exterior.mjs')){
 for(const J of [65536,73728,81920,98304,114688,131072,163840,196608]){
  for(const e of [0,1])console.log(JSON.stringify(forcedOutput(A,e,J,354,port)));
 }
}
