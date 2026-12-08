import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const identities={
 '2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs':'7f6bc48900087f2fd2fe174210849a15fe3d9ab9',
 '2026-12-08-e68bc6c3-R603-moving-root-metric-jets-receipt.json':'1b778da80d3646a1760d19a44fb8441da44198bb',
 '2026-12-08-e68bc6c3-R603-two-sided-base-jets-receipt.json':'ff5d8b4b6f7ce820c9cbe075c5f9d8e601a64182'};
for(const [path,sha] of Object.entries(identities)){
 const b=readFileSync(new URL(path,import.meta.url));
 if(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==sha)throw Error(path);
}
export function rootSpeedPrices(A,metric,base,{sqrtFactor='.00008'}={}){
 const {I,U,Z,add,sub,mul,div,sq,sqrt,abs,fromFloat,toFloat}=A;
 const plus=(...a)=>a.reduce(add,Z),times=(...a)=>a.reduce(mul,U),v=x=>fromFloat(x),n=x=>[0n,abs(x)],two=I(2);
 return base.sides.map((s,side)=>{
  const m=metric.rows[side].q160,q=name=>m[name].map(BigInt),u=name=>n(q(name)),
   r1=u('rootEta'),r2=u('rootEtaEta'),l1=u('alignedLogWFirst'),l2=u('alignedLogWSecond'),
   u1=u('alignedUFirst'),u2=u('alignedUSecond'),wmin=I(side?'1.59269':'1.00195'),
   Wmin=I(side?'1.14':'.64'),Bmin=I(side?'.49':'.55'),et=I('1e-7'),
   ev=div(U,sq(wmin)),e1=times(two,l1,ev),e2=times(plus(times(I(4),sq(l1)),times(two,l2)),ev);
  const p=v(s.p),a=v(s.a),aa=v(s.aa),pa=v(s.pa),uu=plus(v(s.u),times(et,u1)),
   vr1=times(p,r1),vr2=plus(times(v(s.p_tau),sq(r1)),times(p,r2)),
   pr1=times(v(s.p_tau),r1),pr2=plus(times(v(s.fullThird),sq(r1)),times(v(s.p_tau),r2)),
   ar1=times(pa,r1),ar2=plus(times(v(s.pa_tau),sq(r1)),times(pa,r2)),
   aar1=times(v(s.aa_tau),r1),aar2=plus(times(v(s.aa_tau_tau),sq(r1)),times(v(s.aa_tau),r2)),
   par1=times(v(s.pa_tau),r1),par2=plus(times(v(s.fullThirdTheta),sq(r1)),times(v(s.pa_tau),r2));
  const R=plus(sq(p),sq(a)),R1=times(two,plus(times(p,pr1),times(a,ar1))),
   R2=times(two,plus(sq(pr1),times(p,pr2),sq(ar1),times(a,ar2))),
   W1=plus(times(two,vr1),times(e1,R),times(ev,R1)),
   W2=plus(times(two,vr2),times(e2,R),times(two,e1,R1),times(ev,R2)),
   D=plus(aa,times(uu,p)),D1=plus(aar1,times(u1,p),times(uu,pr1)),
   D2=plus(aar2,times(u2,p),times(two,u1,pr1),times(uu,pr2)),
   C1=plus(times(e1,D),times(ev,D1)),
   C2=plus(times(e2,D),times(two,e1,D1),times(ev,D2)),
   N=plus(pa,times(uu,a)),N1=plus(par1,times(u1,a),times(uu,ar1)),
   N2=plus(par2,times(u2,a),times(two,u1,ar1),times(uu,ar2)),
   M1=plus(times(e1,N),times(ev,N1)),
   M2=plus(times(e2,N),times(two,e1,N1),times(ev,N2));
  if(sub(v(s.WLower),times(et,W1))[0]<=Wmin[1]||sub(v(s.minusCLower),times(et,C1))[0]<=Bmin[1])throw Error('whole root-speed tube');
  const Wmax=plus(v(s.W),times(et,W1)),Mmax=plus(v(s.M),times(et,M1)),
   drift1=plus(div(M1,Bmin),div(times(Mmax,C1),sq(Bmin))),
   drift2=plus(div(M2,Bmin),div(times(two,M1,C1),sq(Bmin)),div(times(Mmax,C2),sq(Bmin)),div(times(two,Mmax,sq(C1)),times(sq(Bmin),Bmin))),
   b0=div(sqrt([q('kappa')[1],q('kappa')[1]]),wmin),
   b1=u('sqrtKappaOverWRelativeFirst'),b2=u('sqrtKappaOverWRelativeSecond'),
   sw1=div(W1,times(two,Wmin)),sw2=plus(div(W2,times(two,Wmin)),div(sq(W1),times(I(4),sq(Wmin)))),
   ic1=div(C1,Bmin),ic2=plus(div(C2,Bmin),times(two,sq(ic1))),
   acoustic0=div(times(b0,sqrt(Wmax)),Bmin),
   acoustic1=times(acoustic0,plus(b1,sw1,ic1)),
   acoustic2=times(acoustic0,plus(b2,sw2,ic2,times(two,plus(times(b1,sw1),times(b1,ic1),times(sw1,ic1))))),
   ell=I(sqrtFactor),speed1=plus(drift1,times(sqrt(ell),acoustic1)),
   speed2=plus(drift2,times(sqrt(ell),acoustic2));
  const table={W_eta:W1,W_eta_eta:W2,C_eta:C1,C_eta_eta:C2,M_eta:M1,M_eta_eta:M2,
   drift_eta:drift1,drift_eta_eta:drift2,acousticFactor:acoustic0,
   acousticFactorEta:acoustic1,acousticFactorEtaEta:acoustic2,
   speedEta:speed1,speedEtaEta:speed2};
  return{side,rootPlateauLength:'.00008',tube:{WLower:side?'1.14':'.64',minusCLower:side?'.49':'.55',wLower:side?'1.59269':'1.00195'},decimal:Object.fromEntries(Object.entries(table).map(([k,x])=>[k,toFloat(n(x))[1]])),
   q160:Object.fromEntries(Object.entries(table).map(([k,x])=>[k,n(x).map(String)]))};
 });
}
if(process.argv[1]?.endsWith('R603-aligned-root-speed-metric-taylor.mjs')){
const read=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
console.log(JSON.stringify({inputs:identities,etaRadius:'1e-7',scaleBits:160,
 scope:'fixed actual R596 scalar; both root-aligned .00008 negative plateaus; pure metric eta',
 rows:rootSpeedPrices(A,read('2026-12-08-e68bc6c3-R603-moving-root-metric-jets-receipt.json'),
 read('2026-12-08-e68bc6c3-R603-two-sided-base-jets-receipt.json'))}));

}
