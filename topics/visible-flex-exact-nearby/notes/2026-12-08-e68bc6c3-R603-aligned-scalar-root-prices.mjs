/* New uniform aligned C2 scalar and metric phase-velocity prices.
 * All arithmetic is Q160; prior physical observers are read, not rerun. */
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const inputs={
 '2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs':'7f6bc48900087f2fd2fe174210849a15fe3d9ab9',
 '2026-12-08-e68bc6c3-R603-moving-root-metric-jets-receipt.json':'1b778da80d3646a1760d19a44fb8441da44198bb',
 '2026-12-08-e68bc6c3-R603-two-sided-base-jets-receipt.json':'ff5d8b4b6f7ce820c9cbe075c5f9d8e601a64182',
 '2026-12-08-e68bc6c3-R603-root-alignment-shoulders-receipt.json':'6ed9cf56e9d2639f86874873c14ffa366a0cd95d'};
for(const [path,sha] of Object.entries(inputs)){
 const b=readFileSync(new URL(path,import.meta.url));
 if(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==sha)throw Error(path);
}
export function alignedScalarRootPrices(A,roots,base,shoulders,{wFloor=['.64','1.14'],cFloor=['.55','.49']}={}){
 const {I,U,Z,add,sub,mul,div,sq,sqrt,abs,toFloat,fromFloat}=A;
 const P=(...x)=>x.reduce(add,Z),M=(...x)=>x.reduce(mul,U),N=x=>[0n,abs(x)],F=fromFloat;
 const du=(v,g=[Z,Z],h=[[Z,Z],[Z,Z]])=>({v,g,h});
 const dprod=(x,y)=>du(mul(x.v,y.v),x.g.map((a,i)=>P(mul(a,y.v),mul(x.v,y.g[i]))),
  x.h.map((row,i)=>row.map((a,j)=>P(mul(a,y.v),mul(x.g[i],y.g[j]),mul(x.g[j],y.g[i]),mul(x.v,y.h[i][j])))));
 const ds=(x,y)=>du(add(x.v,y.v),x.g.map((a,i)=>add(a,y.g[i])),x.h.map((r,i)=>r.map((a,j)=>add(a,y.h[i][j]))));

 const e=I('2e-6'),eta=I('1e-7'),out=[];
 const jmul=(x,y)=>[mul(x[0],y[0]),P(mul(x[1],y[0]),mul(x[0],y[1])),
   P(mul(x[2],y[0]),M(I(2),x[1],y[1]),mul(x[0],y[2]))];
 const jadd=(x,y)=>x.map((a,i)=>add(a,y[i]));
 for(const zone of ['platform','shoulder'])for(let side=0;side<2;side++){
  const s=base.sides[side],r=roots.rows[side].q160,q=n=>N(r[n].map(BigInt)),
    sh=shoulders[side].q160,a=n=>N(sh[n].map(BigInt)),
    r1=q('rootEta'),r2=q('rootEtaEta'),is=zone==='shoulder',
    l1=is?a('l1'):q('alignedLogWFirst'),l2=is?a('l2'):q('alignedLogWSecond'),
    u1=is?a('u1'):q('alignedUFirst'),u2=is?a('u2'):q('alignedUSecond'),
    j1=is?a('jac1'):Z,j2=is?a('jac2'):Z,
    jdelta=mul(eta,j1),jmin=sub(U,jdelta),jmax=add(U,jdelta),
    wmin=I(side?'1.59269':'1.00195'),bmin=I(cFloor[side]),wlow=I(wFloor[side]),
    er=div(U,sq(wmin)),wr=F(s.w),ur=F(s.u),up=P(ur,mul(eta,u1)),
    hp=mul(e,wr),ha=hp,haa=mul(e,P(sq(wr),mul(ur,wr))),hpa=haa,
    ji=div(U,jmin),ji1=div(j1,sq(jmin)),
    ji2=P(div(j2,sq(jmin)),div(M(I(2),sq(j1)),M(sq(jmin),jmin))),
    vv=[P(F(s.v),e),mul(F(s.p),r1),P(mul(F(s.p_tau),sq(r1)),mul(F(s.p),r2))],
    pp=[P(F(s.p),mul(hp,ji)),P(mul(F(s.p_tau),r1),mul(hp,ji1)),
      P(mul(F(s.fullThird),sq(r1)),mul(F(s.p_tau),r2),mul(hp,ji2))],
    aa=[P(F(s.a),ha),mul(F(s.pa),r1),P(mul(F(s.pa_tau),sq(r1)),mul(F(s.pa),r2))],
    tt=[P(F(s.aa),haa),mul(F(s.aa_tau),r1),P(mul(F(s.aa_tau_tau),sq(r1)),mul(F(s.aa_tau),r2))],
    pt=[P(F(s.pa),mul(hpa,ji)),P(mul(F(s.pa_tau),r1),mul(hpa,ji1)),
      P(mul(F(s.fullThirdTheta),sq(r1)),mul(F(s.pa_tau),r2),mul(hpa,ji2))],
    uj=[up,u1,u2],ej=[er,M(I(2),l1,er),M(P(mul(I(4),sq(l1)),mul(I(2),l2)),er)],
    R=jadd(jmul(pp,pp),jmul(aa,aa)),ER=jmul(ej,R),
    WW=[Z,P(mul(I(2),vv[1]),ER[1]),P(mul(I(2),vv[2]),ER[2])],
    CC=jmul(ej,jadd(tt,jmul(uj,pp))),MM=jmul(ej,jadd(pt,jmul(uj,aa))),
    dp=mul(hp,ji),dpa=mul(hpa,ji),
    fw=P(mul(I(2),e),mul(er,P(M(I(2),F(s.p),dp),sq(dp),M(I(2),F(s.a),ha),sq(ha)))),
    fc=mul(er,P(haa,mul(up,dp))),fm=mul(er,P(dpa,mul(up,ha))),
    wl=sub(sub(F(s.WLower),fw),mul(eta,WW[1])),
    cl=sub(sub(F(s.minusCLower),fc),mul(eta,CC[1]));
  if(wl[0]<=wlow[1]||cl[0]<=bmin[1])throw Error('uniform aligned scalar denominator');
  WW[0]=P(F(s.W),fw,mul(eta,WW[1]));MM[0]=P(F(s.M),fm,mul(eta,MM[1]));
  const inv=[div(U,bmin),div(CC[1],sq(bmin)),
    P(div(CC[2],sq(bmin)),div(M(I(2),sq(CC[1])),M(sq(bmin),bmin)))],
    sw=[sqrt(WW[0]),div(WW[1],mul(I(2),sqrt(wlow))),
     P(div(WW[2],mul(I(2),sqrt(wlow))),div(sq(WW[1]),M(I(4),wlow,sqrt(wlow))))];
  let b0,b1,b2;
  if(is){
   b0=div(sqrt(a('kmax')),wmin);
   b1=P(div(a('k1'),mul(I(2),sh.kmin.map(BigInt))),l1);
   b2=P(div(a('k2'),mul(I(2),sh.kmin.map(BigInt))),div(sq(a('k1')),mul(I(4),sq(sh.kmin.map(BigInt)))),
      div(mul(a('k1'),l1),sh.kmin.map(BigInt)),sq(l1),l2);
  }else{
   b0=div(sqrt(mul(q('kappa'),I('.00008'))),wmin);
   b1=q('sqrtKappaOverWRelativeFirst');b2=q('sqrtKappaOverWRelativeSecond');
  }
  const ku=wr,k2u=P(sq(wr),mul(ur,wr)),
   VD=du(vv[0],[U,vv[1]],[[Z,Z],[Z,vv[2]]]),
   PD=du(pp[0],[mul(ku,ji),pp[1]],[[Z,mul(ku,ji1)],[mul(ku,ji1),pp[2]]]),
   AD=du(aa[0],[ku,aa[1]],[[Z,Z],[Z,aa[2]]]),
   TD=du(tt[0],[k2u,tt[1]],[[Z,Z],[Z,tt[2]]]),
   PT=du(pt[0],[mul(k2u,ji),pt[1]],[[Z,mul(k2u,ji1)],[mul(k2u,ji1),pt[2]]]),
   UD=du(up,[Z,u1],[[Z,Z],[Z,u2]]),ED=du(er,[Z,ej[1]],[[Z,Z],[Z,ej[2]]]),
   WD=ds(dprod(du(I(2)),VD),dprod(ED,ds(dprod(PD,PD),dprod(AD,AD)))),
   CD=dprod(ED,ds(TD,dprod(UD,PD))),MD=dprod(ED,ds(PT,dprod(UD,AD)));
  WD.v=WW[0];MD.v=MM[0];
  const sd=du(sqrt(WD.v),WD.g.map(x=>div(x,mul(I(2),sqrt(wlow)))),
     WD.h.map((r,i)=>r.map((x,j)=>P(div(x,mul(I(2),sqrt(wlow))),div(mul(WD.g[i],WD.g[j]),M(I(4),wlow,sqrt(wlow))))))),
   id=du(div(U,bmin),CD.g.map(x=>div(x,sq(bmin))),
     CD.h.map((r,i)=>r.map((x,j)=>P(div(x,sq(bmin)),div(M(I(2),CD.g[i],CD.g[j]),M(sq(bmin),bmin)))))),
   gd=du(b0,[Z,mul(b0,b1)],[[Z,Z],[Z,mul(b0,b2)]]),
   cd=ds(dprod(MD,id),dprod(dprod(gd,sd),id)),
   bd=dprod(du(jmax,[Z,j1],[[Z,Z],[Z,j2]]),cd);
  const geom=[b0,mul(b0,b1),mul(b0,b2)],
   speed=jadd(jmul(MM,inv),jmul(jmul(geom,sw),inv)),beta=jmul([jmax,j1,j2],speed),
   values={betaScalar:bd.g[0],betaScalarScalar:bd.h[0][0],betaScalarEta:bd.h[0][1],WLower:wl,minusCLower:cl,JLower:jmin,JUpper:jmax,
    speed:speed[0],speedEta:speed[1],speedEtaEta:speed[2],
    beta:beta[0],betaEta:beta[1],betaEtaEta:beta[2],
    W_eta:WW[1],W_eta_eta:WW[2],C_eta:CC[1],C_eta_eta:CC[2],M_eta:MM[1],M_eta_eta:MM[2]};
  out.push({zone,side,referenceScalarEightJetRadius:'2e-6',
   decimal:Object.fromEntries(Object.entries(values).map(([n,v])=>[n,toFloat(v)])),
   q160:Object.fromEntries(Object.entries(values).map(([n,v])=>[n,v.map(String)]))});
 }return out;
}
if(process.argv[1]?.endsWith('2026-12-08-e68bc6c3-R603-aligned-scalar-root-prices.mjs')){
const read=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
const result=alignedScalarRootPrices(A,
 read('2026-12-08-e68bc6c3-R603-moving-root-metric-jets-receipt.json'),
 read('2026-12-08-e68bc6c3-R603-two-sided-base-jets-receipt.json'),
 read('2026-12-08-e68bc6c3-R603-root-alignment-shoulders-receipt.json').rows);
const text=JSON.stringify({inputs,rows:result},null,2)+'\n';
if(process.argv[2])writeFileSync(process.argv[2],text);else console.log(text);
}
