import {I,U,add,sub,mul,div,scale,sq,sqrt,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function moderateMiddleBound(){
 const A=(...x)=>x.reduce(add,I(0)),P=(...x)=>x.reduce(mul,U),v=(s,d=0)=>[I(s),I(d)];
 const prod=(a,b)=>[mul(a[0],b[0]),A(mul(a[1],b[0]),mul(a[0],b[1]))],sum=(...xs)=>xs.reduce((a,b)=>[add(a[0],b[0]),add(a[1],b[1])],v(0)),mult=(...xs)=>xs.reduce(prod,v(1)),sc=(p,x)=>prod(v(p),x);
 const inv=(lo,dx)=>[div(U,lo),div(dx,sq(lo))],up=x=>toFloat(x)[1];
 const put=(shell)=>{
  const sm=shell,S=I('5.435e-7'),der=mul(S,I('.00341796875')),gam=mul(der,I('.00341796875'));
  const Wmin=I(sm?'1.149':'.63'),wmin=I(sm?'1.5816':'.995'),wmax=I(sm?'1.61':'1.723'),Bmin=I('.387'),w2=sq(wmax),wt=I('4.42428'),dg=sm?gam:I(0),du=sm?der:I(0);
  const dp=sm?mul(der,I('2.319475')):I('3.54e-11'),da=sm?mul(gam,I('.788364')):I('4.202e-12');
  const p=[I(sm?'2.095':'3.64'),dp],a=[I(sm?'.179':'1.95'),da],u=[I(sm?'.41':'1.01'),du],Mhi=I(sm?'.178':'1.143'),Chi=I(sm?'1.096':'7.54'),Xhi=I(sm?'.040':'8.16');
  const wi2=div(U,sq(wmin)),dM=sm?A(mul(wi2,A(mul(der,I('.788364')),P(du,a[0]),P(u[0],gam,I('.788364')))),P(I(2),dg,Mhi)):I('1.02e-9');
  const dC=sm?A(mul(wi2,A(P(gam,I('3.131725')),P(du,p[0]),P(u[0],dp))),P(I(2),dg,add(U,Chi))):I('1.02e-9');
  const dX=sm?A(mul(wi2,A(P(S,I('2.319475')),P(du,p[0]),P(u[0],dp))),P(I(2),dg,add(U,Xhi))):I('1.02e-9');
  const dW=sm?A(P(I(2),gam,I('2.319475')),P(I(2),wi2,A(P(p[0],dp),P(a[0],da))),P(I(2),dg,wi2,A(sq(p[0]),sq(a[0])))):I('2.6e-10');
  const M=[Mhi,dM],C=[Chi,dC],X=[Xhi,dX],ci=inv(Bmin,dC),Wi=inv(Wmin,dW),wSq=[w2,P(I(2),dg,w2)],det=sum(mult(X,C),mult(M,M)),qmax=I(sm?'.029':'.914');
  const dF=A(det[1],P(qmax,wi2,dW),P(wt,wi2,A(sm?S:I(0),P(I(2),qmax,dg))));
  const F=[sm?I('2.1e-6'):I('2.1e-8'),dF]; if(sm&&up(dF)>2.09e-6)throw Error('box for F');
  const Qinv=div(sqrt(wt),mul(Bmin,wmin)),dlogQi=A(div(dW,scale(Wmin,2)),div(dC,Bmin),dg),Qi=[Qinv,mul(Qinv,dlogQi)];
  const g=sum(u,sc(2,mult(p,Wi,sum(X,mult(M,M,ci))))),mass=sum(mult(u,X,ci),mult(p,F,ci,Wi));
  const ell=sc(2,mult(sum(mult(p,M),mult(a,C)),Wi)),Zcoef=sum(ci,sc(.125,mult(ell,ell,Qi,Qi))),invZcoef=sum(sc(.125,mult(g,g)),sc(1.5,mult(wSq,F,ci,Wi))),c0=mult(M,ci);
  return {g,mass,Qi,ell,Zcoef,invZcoef,c0,dF,dW,dC,dM,dX};
 };
 const global=put(false),local=put(true);
 const tmin=I('.00002'),leng=I('.781'),span=I('.01709'),a0=div(U,scale(sqrt(I('2.09')),32)),f0=scale(a0,2,3),dg0=global.g[1],dm0=global.mass[1],df1=scale(A(mul(f0,dm0),P(I(4),a0,dg0)),2);
 const init=add(div(df1,sqrt(tmin)),I('.00000021'));let sides=[];
 for(let j=0;j<2;j++){
  const north=j===1,zinv=I(north?'3.495':'1.404'),zint=I(north?'.197':'.462'),dzrate=I(north?'322.651':'156.040'),B=I(north?'5.151':'1.616'),Btheta=I(north?'2.722':'5.460'),f1=I(north?'1.246':'.120'),f1a=I('.00281');
  const gt=global,lt=local,derT=A(mul(leng,Btheta),P(I(2),sqrt(leng),f1a)),absT=A(mul(leng,B),div(scale(f0,2),sqrt(tmin)),P(I(2),sqrt(leng),f1));
  const reg=A(scale(mul(dzrate,gt.g[1]),1,8),mul(zinv,gt.invZcoef[1]),mul(zint,gt.Zcoef[1]),P(absT,gt.mass[1]),P(derT,A(gt.c0[1],gt.Qi[1])));
  let pulse=I(0),pure=I(0);
  if(north){
   const dInv=I('.000001966'),dZ=I('2.852e-8'),dRat=I('.002935'),qInv=I('.396'),qZ=mul(span,I('.171')),dkr=add(dzrate,dRat),Tpoint=A(B,P(f0,I(32768)),P(f1,I(32))),Ta=A(Btheta,P(f1a,I(32)));
   pulse=A(scale(A(mul(dRat,lt.g[0]),mul(dkr,lt.g[1])),1,8),P(dInv,lt.invZcoef[0]),P(qInv,lt.invZcoef[1]),P(dZ,lt.Zcoef[0]),P(qZ,lt.Zcoef[1]),P(span,Tpoint,lt.mass[1]),P(Ta,A(mul(span,lt.c0[1]),mul(qZ,lt.Qi[1]),mul(dZ,lt.Qi[0]))));
   if(up(lt.mass[0])>.044)throw Error('physical local logarithmic gain');
   pure=A(I('.01462705'),P(sub(exp(mul(span,I('.044'))),U),I('.04576221')));
  }
  const dm=A(P(leng,gt.mass[1]),north?mul(span,lt.mass[1]):I(0)),M=I(north?'.038':'.265'),old=I(north?'.002324341':'.001726152');
  const price=A(P(exp(dm),old),P(exp(add(dm,M)),A(init,reg,pulse,pure)));
  sides.push({old:up(old),initialExtra:up(init),globalRegularForcing:up(reg),pulseRegularForcing:up(pulse),signedPureRadial:up(pure),extraExponent:up(dm),uniformError:up(price),value:price});
 }
 const diffQ=P(I('2.65126'),A(div(I('1.02e-9'),I('.387')),div(I('2.6e-10'),I('1.26')))),end=A(I('.012990471'),P(I('2.65126'),A(...sides.map(z=>z.value))),mul(diffQ,I(9)));
 const priceObj=a=>Object.fromEntries(Object.entries(a).map(([k,v])=>[k,Array.isArray(v[0])?v.map(up):up(v)]));
 return {fieldOnly:priceObj(global),pulses:priceObj(local),sides:sides.map(({value,...other})=>other),bodyAtMidpoint:up(end)};
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('moderate-middle-bound.mjs'))console.log(JSON.stringify(moderateMiddleBound(),null,2));