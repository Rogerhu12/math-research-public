import { I,U,Z,add,sub,mul,div,log,exp,sqrt,sq,toFloat } from '../2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import { price } from './r634_incident_curvature_pressure_of_the_genuine_body.mjs';
const S=(...v)=>v.map(I).reduce(add,Z),M=(...v)=>v.map(I).reduce(mul,U);
const D=(x,y)=>div(I(x),I(y)),minus=(x,y)=>sub(I(x),I(y)),rt=x=>sqrt(I(x));
const lo=x=>toFloat(x)[0],hi=x=>toFloat(x)[1];
function lt(x,y){if(I(x)[1]>=I(y)[0])throw Error('invalid bound: '+toFloat(I(x))+' / '+toFloat(I(y)));}
function ports(north,s,real=false) {
  const p=price(north,I(s),true);
  const {L,wl,wm,W,g,kmin,kmax,jp,rx,az,ap,dz,dp,V,z,zb,xu,tu,Bx,gam,qhi,realF}=p;
  const nu=real?Z:p.nu, ua=real?U:p.ua, c=real?I('.919978'):p.c, beta=north?'1.398932':'1.722050';
  const metric=D(S(rt(S(4,sq(M(nu,gam)))),M(nu,gam)),2);
  const Zop=S(metric,M(g,rt(ap),z));
  const deriv=D(M(2,Bx),minus(rx,s)), multiplier=rt(M(Bx,S(Bx,deriv)));
  const kappa=I('3e-14'),kapReal=I('1.22e-14');
  function tent(J){
    const a=I(J?'.60':'.005999'), freq=rt(S(1,sq(I(3*J)))),ft=exp(D(M(2,log(freq)),3));
    if(J)lt(D(a,ft),L);
    const val=D(rt(D(a,3)),ft),rad=D(1,rt(a)),ang=D(M(rt(kmax),a),rt(12));
    const half=D(rt(D(a,3)),exp(D(log(freq),6)));
    const en=rt(S(sq(S(M(rt(ap),rad),M(nu,gam,rt(dp),ang))),M(dp,sq(ang))));
    const sym=S(M(ua,Zop,en),M(V,z,val));
    const bForward=S(M(400,jp,S(rad,M(nu,ang)),z),D(M(Bx,ang,zb),rt(kmin)));
    const bOpp=S(M(400,jp,S(tu,M(nu,xu)),val),D(M(Bx,ang,zb),rt(kmin)),M(deriv,z,val));
    return {a,val,rad,ang,half,en,sym,bForward,bOpp,ft};
  }
  const first=(i,o)=>S(M(400,jp,S(i.rad,M(nu,i.ang)),o.val),M(multiplier,i.half,o.half));
  function direction(inJ,outJ){
    const i=tent(inJ),o=tent(outJ),common=S(M(ua,i.en,o.en),M(V,i.val,o.val));
    const one=(a,b)=>S(common,M(kappa,first(a,b)),D(M(S(a.sym,M(kappa,a.bForward)),S(b.sym,M(kappa,b.bOpp))),c));
    return {forward:one(i,o),adjoint:one(o,i)};
  }
  const mixed=direction(0,24576),HH=direction(355,355),whole=direction(0,0);
  const leak=x=>hi(M(rt(2),x,exp(M(-3,24576-354,s))));
  const bound=x=>({normal:hi(x.forward),adjoint:hi(x.adjoint)});
  if(!real)return {width:s,whole:bound(whole),HH:bound(HH),lowHigh:bound(mixed),separated:[leak(mixed.forward),leak(mixed.adjoint)]};

  // Complete zero-height multiplier on the real wing. The far norm is needed
  // only on the actual cutoff support; elsewhere this differential vanishes.
  const pref=D('1.01',M(sq(I('.898')),'.387'));
  const bt=M(pref,66,'5.01'),btheta=M(pref,S(D(66,'.005'),D(M(66,3),'.00114')));
  lt(bt,1200);lt(btheta,620000);
  const midZ=M('.021',rt(D(M('7.29',exp(M(26,'.021'))),M(2,W,'.023'))));
  const ell=D(minus(north?'.004':'.25',D(realF,W)),M('12.254',rt('7.29')));
  const angle=D(1,rt(ell)), time=S(D(1,rt('.023')),M('3.14',angle),M(400,g));
  const dNear=S(M(400,jp,tu,z),D(M(Bx,xu,zb),rt(kmin)));
  const dMid=M(800000,S(bt,btheta),midZ),dFar=M(400,S(M(bt,time),M(btheta,angle)));
  const delta=M(kapReal,S(dNear,dMid,dFar));
  lt(delta,'.008');
  const a=tent(355), c0=I('.999978'), m=D(M(wl,'.47'),M(qhi,rt('1.740')));
  const low=minus(D(M('.9977',exp(M(-2,g,L))),S(M(D(8,15),a.a,az),D(M(2,S(1,D(1,1065*1065)),dz),M(kmin,sq(a.a))))),D(beta,M(m,a.ft)));
  const upper=S(D(ap,a.a),D(M(dp,kmax,sq(a.a)),12),M(V,sq(a.val)));
  const v0=rt(D(minus(upper,low),c0));
  const vk=S(v0,D(S(M(delta,v0),M(kapReal,a.bForward)),minus(c0,delta)));
  const deltaL=S(M(delta,v0,vk),M(kapReal,S(first(a,a),M(a.bForward,v0),M(a.bOpp,vk))));
  const lower=minus(low,deltaL),high=S(upper,deltaL);lt(0,lower);
  return {unperturbedLower:lo(low),unperturbedUpper:hi(upper),zeroHeightMultiplier:hi(delta),physicalChange:hi(deltaL),realHH:[lo(lower),hi(high)]};
}
console.log(JSON.stringify([false,true].map(n=>({end:n?'north':'south',real:ports(n,0,true),contours:(n?['.00005','.00010','.00022','.000275']:['.00005','.00010','.00018','.00022']).map(s=>ports(n,s))}))));
