"use strict";
function verify(){
 const S=10n**40n;
 function fl(a,b){let z=a/b;return a<0n&&a%b?z-1n:z;}
 function ce(a,b){return -fl(-a,b);}
 class I{
  constructor(l,h=l){this.l=l;this.h=h;}
  add(y){y=q(y);return new I(this.l+y.l,this.h+y.h);}
  neg(){return new I(-this.h,-this.l);}
  sub(y){return this.add(q(y).neg());}
  mul(y){y=q(y);const v=[this.l*y.l,this.l*y.h,this.h*y.l,this.h*y.h];return new I(fl(v.reduce((a,b)=>a<b?a:b),S),ce(v.reduce((a,b)=>a>b?a:b),S));}
  div(y){y=q(y);if(y.l<=0n)throw Error("positive divisor required");const v=[fl(this.l*S,y.l),fl(this.l*S,y.h),fl(this.h*S,y.l),fl(this.h*S,y.h)],w=[ce(this.l*S,y.l),ce(this.l*S,y.h),ce(this.h*S,y.l),ce(this.h*S,y.h)];return new I(v.reduce((a,b)=>a<b?a:b),w.reduce((a,b)=>a>b?a:b));}
  sq(){if(this.l<0n)throw Error("nonnegative square required");return this.mul(this);}
 }
 function q(x){if(x instanceof I)return x;let s=String(x),sign=1n;if(s[0]==="-"){sign=-1n;s=s.slice(1);}const p=s.split("."),v=sign*BigInt((p[0]||"0")+(p[1]||"").padEnd(40,"0"));return new I(v);}
 const checks=[];
 function less(x,y,name){if(q(x).h>=q(y).l)throw Error(name);checks.push(name);}
 function expUp(x){x=q(x);let sum=q(1),term=q(1);for(let n=1;n<=20;n++){term=term.mul(x).div(n);sum=sum.add(term);}const next=term.mul(x).div(21);less(x.div(22),".5","exponential remainder ratio");return new I(sum.l,sum.add(next.mul(2)).h);}
 const a=q(".4"),d=q(".006"),f0=q(1).add(a.sq().sq().div(100)),v0=a.sq().mul(a).div(25),c0=a.sq().mul(".12"),j=q(4).sub(c0).div(d);
 const fa=f0.add(v0.mul(d)).add(c0.mul(d.sq()).div(2)).add(j.mul(d.sq()).mul(d).div(6));
 const va=v0.add(c0.mul(d)).add(j.mul(d.sq()).div(2)),mu2=q(4).div(fa);
 function state(t){
  t=q(t);const z=mu2.mul(t.sq());let C=q(1),A=q(1),ct=q(1),st=q(1);
  for(let k=1;k<=12;k++){ct=ct.mul(z).div((2*k)*(2*k-1));st=st.mul(z).div((2*k)*(2*k+1));C=C.add(ct);A=A.add(st);}
  less(z.div(26*25),".5","hyperbolic remainder ratio");
  C=new I(C.l,C.add(ct.mul(z).div(26*25).mul(2)).h);
  A=new I(A.l,A.add(st.mul(z).div(26*27).mul(2)).h);
  return {f:fa.mul(C).add(va.mul(t).mul(A)),v:fa.mul(mu2).mul(t).mul(A).add(va.mul(C))};
 }
 const long=state(".04"),M=q("1.658944"),mu=q("1.999705"),eps=q(".00000001");
 less(mu2,mu.sq(),"mu upper");less(q("1.999704").sq(),mu2,"mu lower");
 less(long.f.sq(),M.sq().mul(q(".63").sq().sub(long.v.sq())),"M upper");
 const l=state(".038795664343465"),u=state(".038795664343467"),native=q("6124895493223875").div("36028797018963968");
 less(l.v.add(mu2.mul(l.f).mul(eps).div(2)),".17","root lower");
 less(native,u.v.add(mu2.mul(u.f).mul(eps).div(2)),"dyadic root upper");
 const fel=l.f.add(l.v.mul(eps)).add(mu2.mul(l.f).mul(eps.sq()).div(3));
 const feu=u.f.add(u.v.mul(eps)).add(mu2.mul(u.f).mul(eps.sq()).div(3));
 less("1.00387497786001",fel,"flat radius lower");less(feu,"1.00387497786003","flat radius upper");
 const H=q("3.34"),am=q(".18"),Ab=q(10000);
 const dq=eps.mul(Ab.add(am.mul("1.67").mul(q(1).add(H.sq()))));
 const db=eps.mul(mu.mul(Ab).add(am.mul(H).mul(q(1).add(H.sq()))));
 less(dq,".000100037","dq");less(db,".000200044","db");
 const min=q(".16"),bp=mu.mul(M.sub(min)).div(2);
 const kp=q("6.25").add(q("6.25").mul(dq).add(bp.mul(2).mul(db)).add(db.sq()).div(min.sub(dq)));
 const kn=mu.sq().mul(M.add(dq)),bu=Ab.div(min.sub(dq));
 less(q(1).add(mu.sq().mul(M.sub(min).sq()).div(4)).div(M.add(min).div(2)),"6.25","mixed corner");
 less(kp,"6.258","flat shape");less(kn,"6.635","negative shape");less(bu,"62540","angular derivative");
 const lowerF=q("1.00387497786001"),den=lowerF.sub(q("62540").mul(".000002"));
 less(".878794",den,"ruling denominator");
 less(q("6.258").mul(lowerF).div(den),"7.149","coast shape");
 const r0=q(1).div(".63");
 const rv=r0.sub(min).mul("1.875").div(".008").add(q(".0173").mul("1.875").div(".015")).add(q(".2744").mul("1.875").div(".030"));
 const xf=u.f.sub(1);let logu=q(0),pow=q(1);
 for(let k=1;k<=9;k++){pow=pow.mul(xf);logu=logu.add(pow.div(k).mul(k%2?1:-1));}
 less(xf,".004","log alternating remainder domain");
 const Aw=r0.mul(2).mul(rv).div(min).mul(expUp(logu.mul(q(2).add(mu.sq().mul(M.sq()).mul(4)))));
 less(Aw,"8389","weighted first derivative");
 less(mu.mul(Aw).div(2).mul(expUp(am.mul(q(2).add(H.sq().mul(4))).mul(eps))),Ab,"B bootstrap");
 less(mu.mul(M).mul(expUp(am.mul(q(1).add(H.sq())).mul(eps))),H,"h bootstrap");
 function dec(n){const sign=n<0n?"-":"";if(n<0n)n=-n;return sign+(n/S)+"."+(n%S).toString().padStart(40,"0");}
 const values={M,mu,flatUpper:kp,negativeUpper:kn,angularDerivative:bu,flatDenominator:den,weightedDerivative:Aw};
 return {scale:"10^-40",checks,values:Object.fromEntries(Object.entries(values).map(([k,x])=>[k,[dec(x.l),dec(x.h)]]))};
}
if(typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(verify(),null,2));
