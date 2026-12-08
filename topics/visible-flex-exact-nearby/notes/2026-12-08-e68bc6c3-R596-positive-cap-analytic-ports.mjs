import {I,add,sub,mul,div,exp,log,sqrt,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

export function priceCap(side,s,j=20480,withBody=false) {
 if (!Number.isSafeInteger(j)||j<20480) throw Error("external high Fourier cut");
 const m=(...v)=>v.map(I).reduce(mul),a=(...v)=>v.map(I).reduce(add);
 const d=(x,y)=>div(I(x),I(y)),r=x=>sqrt(I(x)),sq=x=>m(x,x);
 const neg=x=>sub(I(0),I(x)),dif=(x,y)=>sub(I(x),I(y)),E=x=>exp(I(x)),pow=(x,b)=>E(m(b,log(I(x))));
 const lo=(x,y)=>I(x)[0]<I(y)[0]?I(x):I(y),hi=(x,y)=>I(x)[1]>I(y)[1]?I(x):I(y);
 const l=I('.005999'),R=I('.02386'),cut=I('.005'),RR=I('.00384893'),outer=I('.0033');
 const wmin=I(side?'1.58':'.995'),wu=I(side?'1.61':'1.010'),u=side?'.391':'.086';
 const mpsi=I(side?'.89830':'.80745'),Mpsi=I(side?'1.14361':'1.53485'),B=I(side?'6.80':'16.02');
 const q=I(side?'.919528':'1.007005'),ql=I(side?'.919527':'1.007003');
 const loK=I(side?'2.167':'19.17'),kt=I(side?'60':'25'),kMax=I(side?'.03163':'.125856');
 const ra=I(side?'.480':'.556'),rd=I(side?'.527':'.534'),g=I(side?'3.043':'1.276');
 const We=I(side?'1.73820':'1.66681'),Ce=I(side?'.99655':'3.04155'),Wemin=I(side?'1.15095':'.64884');
 const rad=m(3,s),hcap=d(a(R,cut),dif(R,cut)),Wreal=m(We,E(m(l,a(u,d(a(ra,rd),2)))));
 const H=d(a(m(u,'8.153'),d(m(wu,'1.512','.001'),'.5688')),'.2431'), ht=m(H,l);
 const der=m(B,pow(d('1.671',m(B,dif(RR,outer))),d(rad,outer))),delta=m(rad,der),psi=a(Mpsi,delta);
 const J=d(m(q,psi,E(ht),r(m(hcap,Wreal)),hcap),m(wmin,'.3882')),dist=m(s,J);
 if(dist[1]>=cut[0]||delta[1]>=mpsi[0])throw Error('true complex characteristic exits the certified collar');
 const wRat=d(a(R,dist),dif(R,dist)), angle=a(d(delta,dif(mpsi,delta)),d(m(2,dist),R),ht);
 const shear=d(m(3,s,q,psi,E(ht)),m(2,l,r(m(l,loK))));
 const C=dif(1,d(sq(angle),2)),Y=m(shear,angle),eig=dif(C,d(a(sq(shear),r(a(sq(sq(shear)),m(4,sq(Y))))),2));
 const rel=d(m(eig,dif(1,d(delta,mpsi)),E(m(-2,ht))),wRat);
 const am=d(m(ql,mpsi,E(neg(ht))),m(wu,Wreal)),dm=d(E(neg(ht)),m(q,Mpsi,wu,Wreal));
 const fcost=m(l,g,E(m(l,a(g,d(ra,2))))),f2=sq(a(1,fcost));
 const V=m(J,d(a(m(2,kMax),d(m(3,sq(wu),'.001'),'.5688')),m('.5688',r('.5688'))));
 const residue=dif(1,a(m(dif(1,rel),f2),d(m(2,V,sq(l),f2),am),side?'.00927':'.000127'));
 if(residue[0]<=0n)throw Error('positive-cap reserve');
 const A=d(m(q,psi,E(ht)),m(wmin,'.5688')),D=d(E(ht),m(ql,dif(mpsi,delta),wmin,'.5688'));
 const nu=d(m(3,s),m(2,l,r(m(l,loK)))),beta=hi(a(m(A,a(1,sq(nu))),D),V);
 const K0=hi(d(m(a(1,sq(l)),f2),am),d(1,dm)),M=a(beta,d(m(sq(beta),K0),residue));
 const Croot=m(q,psi,side?'1.349100':'1.418831'),QL=d(m(wu,Ce),r(Wemin));
 const gain=m(r(d(QL,m(ql,mpsi))),E(m(1062,s,Croot)));
 const low=m(gain,r(a(d(1,l),d(m(kt,sq(l),sq(m(1062,Croot))),12),d(l,3))));
 // ell_n=(6/(kt n^2))^(1/3) for modes |n| >= 61440; n=3j.
 const n=m(3,j),lh=pow(d(6,m(kt,sq(n))),d(1,3));
 if(lh[1]>=l[0])throw Error('tail lift leaves its collar');
 const wp=r(a(m('1.5',pow(d(kt,6),d(1,3))),d(lh,m(3,pow(n,d(2,3))))));
 const price=m(r(2),M,low,wp,E(neg(m(n,s))));
 const d0=I('.00014'),nb=I(1062),Js=I(side?'1.191359':'1.218704'),rc=I(side?'.0017168357':'.0013328855');
 const rr=I(side?'.002098445':'.001777847'),Ar=I(side?'9.328974':'7.439853'),Dr=I(side?'3.802096':'4.423685'),Vr=I(side?'793.939':'1012.584'),kk=I(side?'2.288':'20.573');
 const free=dif(rc,m(Croot,s)),slice=d(free,3),gap=dif(free,slice);
 if(gap[0]<=0n)throw Error('shoulder output misses the deformed root');
 const Bh=m(r(709),E(m(nb,dif(rr,slice))));
 const force0=m(Bh,a(m(kk,d0,Dr,a(sq(nb),d(nb,slice))),m(Vr,Js)));
 const tail0=d(m(5,sq(d0),Ar,force0),2);
 const first=m(r(m(Js,d(QL,m(ql,mpsi)))),E(m(nb,Js,Croot,s)));
 const Hh=a(first,tail0),Hhx=m(Croot,a(m(Js,nb,first),d(tail0,gap)));
 const Hp=m(5,d0,Ar,r(709),E(m(nb,rr))),Hpx=d(m(Croot,Hp),free);
 const outerLift=(y,yx)=>r(a(m(sq(y),a(d(1,l),d(l,3))),d(m(kt,sq(l),sq(yx)),12)));
 const tr=m(r(2),M,wp,E(neg(m(n,s))));
 const cutHs=m(tr,outerLift(Hh,Hhx)),cutPs=m(tr,outerLift(Hp,Hpx));
 const hiP=side?['4.169e-18','3.436e-19']:['2.018e-10','4.592e-12'];
 const extra=E(neg(m(j-20480,side?'.0024846466':'.0016748481')));
 const hr=a(cutHs,d(m(extra,hiP[0]),pow(n,d(1,3)))),pr=a(cutPs,d(m(extra,hiP[1]),pow(n,d(1,3))));
 // Full normalized fast-minus-cap residual; the two slow-height terms cancel.
 const ext=a(s,'.00005'),rx=m(3,ext),de=m(rx,B,pow(d('1.671',m(B,dif(RR,outer))),d(rx,outer)));
 const jc=m(q,a(Mpsi,de),side?'1.349100':'1.418831'),hx=m(jc,ext);
 if(de[1]>=mpsi[0]||hx[1]>=cut[0])throw Error('root multiplier strip');
 const beta0=pow(d(side?'2.25':'20.48',sq(q)),d(1,3));
 const wm=m(We,d(a(R,hx),dif(R,hx))),mult=m(pow(dif(mpsi,de),d(-1,6)),r(d(m(wu,wm),m(beta0,ql))));
 const mder=d(mult,'.00005'),momentWp=a(m(mult,wp),m(mder,r(d(m(kMax,lh),3)),pow(n,d(-1,3))));
 const normal=m(pow('1.5',d(1,3)),'1.05',r(2),E(neg(m(n,s))));
 const stB=m(5,r(709),E(m(nb,rr))),stH=m(stB,side?'12.135':'43.950');
 const capNorm=m(normal,r(n),M,momentWp),pNorm=m(normal,pow(n,d(1,6)),mult,Croot,Js);
 const WFh=a(m(capNorm,outerLift(Hh,Hhx)),m(pNorm,stH));
 const WFp=a(m(capNorm,outerLift(Hp,Hpx)),m(pNorm,stB));
 const volume={};
 if (withBody) {
  // Entire meridional-latitude measure, first using the exact positive QJ identity.
  const mK=I(1062),uu=I('1.002'),L=I('5.75'),Wm=I('4.427'),bmin=I('.388'),gmin=I(side?'.2326':'.4021');
  const adverse=I(side?'2.15':'.10'),Cy=r(d(m(Wm,r(Wm),E(adverse),dif(dif(E(m(uu,L)),1),m(uu,L))),m(bmin,sq(gmin),sq(uu))));
  const dam=d(bmin,m(Wm,r(Wm))),cb=d('1.142',bmin),cbt=d(d('1.142','.2431'),'.005');
  const waveFar=r(a(m(sq(Cy),a(1,sq(mK))),sq(a(d(1,r(dam)),m(a(g,cbt,m(mK,cb)),Cy)))));
  // Uniform L² substitution in the translated collar; sigma' multiplies the weighted angle slot.
  const aj=d(m(ql,mpsi,E(neg(ht)),r('.630')),m(wu,'7.526')),ga=d(E(m(mK,dist)),r(aj));
  const wideCb=d('2.815','.0305'),ctx=d(wideCb,dif(R,dist)),cc=d('1.142','.2431'),cross=a(ctx,m(mK,cc));
  const weakR=t=>m(ga,J,r(a(m(sq(t),a(1,sq(mK))),sq(a(1,m(t,cross))),sq(nu))));
  const b0=m(weakR(l),r(K0)),global=r(a(sq(waveFar),sq(b0)));
  const bh=weakR(lh);
  const far0=d(m(beta,r(K0),global),residue);
  const cutSq=a(side?'912349.314':'12255.772','8.108405'),cutFac=d(m(beta,r(m(K0,cutSq))),residue);
  const weak=m(normal,r(n),momentWp,a(bh,far0)),polar=m(normal,r(n),momentWp,cutFac);
  const only=m(capNorm,low);
 Object.assign(volume,{ordinaryHeight:only,positiveMaterial:weak,originalCutSource:polar,outsideEnergyDual:waveFar,collarEnergyDual:b0});
 }
 const out={...volume,weightUpper:mult,frobeniusHeight:WFh,frobeniusMomentum:WFp,capFromHeight:cutHs,capFromMomentum:cutPs,residualFromHeight:hr,residualFromMomentum:pr,s:I(s),width:rad,dist,thetaArg:angle,shear,coercivity:residue,localForm:beta,localNormSquared:K0,traceForm:M,lowLift:low,highLift:wp,weightedPrice:price};
 return Object.fromEntries(Object.entries(out).map(([k,v])=>[k,toFloat(v)]));
}

if(process.argv[1]?.endsWith('R596-positive-cap-analytic-ports.mjs'))
 {
 const vol=process.argv.includes('--volume');
 const cuts=vol?[20480,24576,28672,32768,36658,40960,49152,65536]:[20480,36658];
 console.log(JSON.stringify(cuts.map(j=>[j,priceCap(0,'.00043',j,vol),priceCap(1,'.00033',j,vol)])));
 }
