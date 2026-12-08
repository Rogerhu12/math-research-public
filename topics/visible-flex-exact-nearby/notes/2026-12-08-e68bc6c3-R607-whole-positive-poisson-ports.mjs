import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

export function positivePortQ(side,J,materialOrder=354){
 if(![0,1].includes(side)||!Number.isSafeInteger(J)||J<49152||J>196608) throw Error('side or certified threshold');
 if(!Number.isSafeInteger(materialOrder)||materialOrder<0||materialOrder>4096) throw Error('material order outside 0..4096');
 const nmat=3*materialOrder;
 const {I,add,sub,mul,div,sq,sqrt,exp,log,toFloat}=A;
 const m=(...a)=>a.map(I).reduce(mul),p=(...a)=>a.map(I).reduce(add),d=(a,b)=>div(I(a),I(b)),pow=(a,n)=>exp(m(n,log(I(a)))),max=(x,y)=>I(x).map((v,i)=>v>I(y)[i]?v:I(y)[i]),min=(x,y)=>I(x).map((v,i)=>v<I(y)[i]?v:I(y)[i]),pos=(x,y)=>{if(I(x)[0]<=I(y)[1])throw Error('positive comparison')};
 const s=I('.000161'),R=I('.005'),rr=I('.0004869'),ro=I('.0032'),zmax=I('1.006'),dz=I('.006027'),oldB=I(side?'1.057009':'8.248127');
 const mpsi=I(side?'.9015611125':'.8103879867'),Mpsi=I(side?'1.139416560':'1.529222600');
 function delta(rad){pos(rr,rad);const zb=m(zmax,rad),dg=m(dz,log(d(rr,sub(rr,rad)))),bprime=m(oldB,pow(d('1.671',m(oldB,sub(I('.00384893'),ro))),d(zb,ro)));
  return p(m(exp(dz),zb,bprime),m(Mpsi,sub(exp(dg),I(1))));}
 const sidePair=(x,y)=>I(side?y:x),wmin=sidePair('.995','1.58'),wmax=sidePair('1.010','1.61'),u=sidePair('.086','.391'),q=sidePair('1.007005','.919528'),ql=sidePair('1.007003','.919527'),bmin=sidePair('.5506','.4723'),fmin=sidePair('.402','.232'),Wfloor=sidePair('.6443','1.1245');
 const l=I('.005999'),klo=sidePair('19.17','2.167'),kt=sidePair('25','60'),km=sidePair('.125856','.03163'),g=sidePair('1.276','3.043');
 const Wr=I('4.427'),H=d(p(m(u,'8.218'),d(m(wmax,'1.531','.14'),'.612')),'.242'),ht=m(l,H);
 const dp=delta(m(3,s)),psi=p(Mpsi,dp);pos(mpsi,dp);
 function physicalJacobian(b){
  const h=d(p(R,b),sub(R,b));
  return d(m(q,psi,exp(ht),sqrt(min('7.278',m(h,Wr))),min(d(h,bmin),d(1,'.242'))),wmin);
 }
 // Integrate 1/J from the real angle. The right Riemann sum is a lower bound.
 const step=I('.000005');let accumulated=I(0),dist=I(0),Jb;
 for(let i=1;i<=990;i++){
  dist=m(i,step);Jb=physicalJacobian(dist);
  accumulated=p(accumulated,d(step,Jb));
  if(accumulated[0]>s[1]) break;
 }
 pos(accumulated,s);
 // Lower real part of the principal two by two form in its displaced diagonal coordinates.
 const rat=d(p(R,dist),sub(R,dist)),ang=p(d(dp,sub(mpsi,dp)),d(m(2,dist),R),ht),nu=d(m(3,s,q,psi,exp(ht)),m(2,l,sqrt(m(l,klo))));
 const eig=sub(sub(I(1),d(sq(ang),2)),d(p(sq(nu),sqrt(p(sq(sq(nu)),m(4,sq(m(nu,ang)))))),2));
 const rel=d(m(eig,sub(I(1),d(dp,mpsi)),exp(m(-2,ht))),rat);
 const am=d(m(ql,mpsi,exp(m(-1,ht))),m(wmax,Wr)),dm=d(exp(m(-1,ht)),m(q,Mpsi,wmax,Wr)),fc=m(l,g,exp(p(m(l,g),ht)),sqrt(d(m(wmax,Wr),m(wmin,Wfloor)))),ff=sq(p(1,fc));
 const V=m(Jb,d(p(m(2,km),d(m(3,sq(wmax),'.14'),'.612')),m('.612',sqrt(I('.612')))));
 const crc=sub(I(1),p(m(sub(I(1),rel),ff),d(m(2,V,sq(l),ff),am),sidePair('.000123029','.004863755')));pos(crc,0);
 const Ac=d(m(q,psi,exp(ht)),m(wmin,'.612')),Dc=d(exp(ht),m(ql,sub(mpsi,dp),wmin,'.612')),shear=d(m(3,s),m(2,l,sqrt(m(l,klo))));
 const beta=max(p(m(Ac,p(1,sq(shear))),Dc),V),K0=max(d(m(p(1,sq(l)),ff),am),d(1,dm)),MU=p(beta,d(m(sq(beta),K0),crc));
 // The canonical multiplier and its derivative are priced on the actual translated contour.
 const rootJ=m('3.75',psi),rootDist=m(s,rootJ);pos('.0024',rootDist);
 const wm=I('2.2'),beta0=pow(d('2.19',sq(q)),d(1,3)),me=m(pow(sub(mpsi,dp),d(-1,6)),sqrt(d(m(wmax,wm),m(beta0,ql))));
 const zb=m(zmax,3,s),bprime=m(oldB,pow(d('1.671',m(oldB,sub(I('.00384893'),ro))),d(zb,ro)));
 const oldMin=sidePair('.8114271879','.9027163832'),localMin=sub(oldMin,m(zb,bprime));pos(localMin,0);
 const psiLog=m(3,p(d(m(zmax,bprime),localMin),d(dz,sub(rr,m(3,s)))));
 const dmRoot=m(me,p(d(psiLog,6),d(rootJ,sub(R,rootDist))));
 const n=m(3,J),nl=pow(d(6,m(kt,sq(n))),d(1,3));pos(l,nl);
 const wp=sqrt(p(m('1.5',pow(d(kt,6),d(1,3))),d(nl,m(3,pow(n,d(2,3))))));
 const mWp=p(m(me,wp),m(dmRoot,sqrt(d(m(km,nl),3)),pow(n,d(-1,3))));
 const canon=m(pow('1.5',d(1,3)),'1.05',sqrt(I(2)),sqrt(n),mWp);
 const nrad=m(n,s),small=nrad[0]>I(80)[1]?m(exp(m(-1,d(nrad,4))),exp(m(-1,d(nrad,4))),exp(m(-1,d(nrad,4))),exp(m(-1,d(nrad,4)))):exp(m(-1,nrad));
 const normal=m(canon,small),realGain=sqrt(d(m(wmax,sidePair('4','1.3')),m(ql,mpsi,sqrt(Wfloor))));
 const highRead=m(MU,normal,realGain,exp(m(nmat,s,rootJ)),sqrt(p(d(1,l),d(l,3),d(m(kt,sq(l),sq(m(nmat,rootJ))),12))));
 // Transfer the radial test derivative in the real far wing along its entire drift.
 const uu=I('1.002'),L=sidePair('4.672','5.75'),Wm=I('4.427'),adv=sidePair('.017084','1.303431'),Cy=sqrt(d(m(Wm,sqrt(Wm),exp(adv),sub(sub(exp(m(uu,L)),I(1)),m(uu,L))),m(bmin,sq(fmin),sq(uu))));
 const far=sqrt(p(m(sq(Cy),p(1,nmat**2)),sq(p(sqrt(d(m(Wm,sqrt(Wm)),bmin)),m(p(g,d(p(I('1.477'),m(d('1.142',bmin),'12.252')),m(R,bmin)),m(nmat,d('1.142',bmin))),Cy)))));
 // Project all three material Riesz slots; leave each Poisson solution unrestricted.
 const amin=d(m(ql,mpsi,exp(m(-1,ht)),sqrt(Wfloor)),m(wmax,'12.252')),ga=d(exp(m(nmat,dist)),sqrt(amin));
 const c=d('1.477','.242'),dc=d(c,sub(R,dist)),D=a=>m(ga,Jb,sqrt(p(m(sq(a),p(1,nmat**2)),sq(p(1,m(a,p(dc,m(nmat,c))))),sq(shear))));
 const dual=sqrt(p(sq(far),m(K0,sq(D(l))))),weak=m(normal,p(D(nl),d(m(beta,sqrt(K0),dual),crc))),polar=m(normal,d(m(beta,sqrt(m(K0,p(sidePair('12294.741','486367.293'),'8.108405')))),crc));
 // Known holomorphic material weak densities need no Fourier projection.
 function analyticColumn(Gt,Ga,Gv,cut) {
  const cReal=d('1.142',bmin),dcReal=d(p('1.477',m(cReal,'12.252')),m(R,bmin));
  const realBody=m(sqrt(L),p(m(Cy,p(Gv,d(Ga,R),m(Gt,p(g,dcReal,d(cReal,R))))),m(Gt,sqrt(d(m(Wm,sqrt(Wm)),bmin)))));
  const angular=p(Gv,d(p(Ga,m(c,Gt)),sub(R,dist)),m(dc,Gt));
  const local=a=>m(sqrt(a),Jb,sqrt(p(sq(p(Gt,m(a,angular))),sq(m(shear,Gt)))));
  const corr=p(realBody,m(sqrt(K0),local(l)),m(cut,sqrt(p(sidePair('12294.741','486367.293'),'8.108405'))));
  return m(normal,p(local(nl),d(m(beta,sqrt(K0),corr),crc)));
 }
 const eta=analyticColumn('1.934144',0,'188.511489',side?'.000034432437':0),kap=analyticColumn(0,0,66,0);
 return {s,dp,dist,Jb,rootDist,rootJ,realGain,normal,l,kt,ang,nu,crc,K0,beta,MU,me,dmRoot,highRead,weak,polar,eta,kap,Cy};
}

export function positivePort(side,J,materialOrder=354){
 return Object.fromEntries(Object.entries(positivePortQ(side,J,materialOrder)).map(([k,v])=>[k,A.toFloat(v)]));
}

if (process.argv[1] && new URL(import.meta.url).pathname===process.argv[1]) {
 for(const J of [49152,65536,73728,81920,98304,114688,131072,163840,196608]) {
  console.log(JSON.stringify({J,south:positivePort(0,J),north:positivePort(1,J)}));
 }
}
