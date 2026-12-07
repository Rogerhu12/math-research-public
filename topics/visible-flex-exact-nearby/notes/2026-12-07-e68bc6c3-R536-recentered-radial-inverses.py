"""R536 first variation, physical weak row and true cap graphs, on every radial mode."""
from fractions import Fraction as Q
from math import isqrt
import json
def q(v):return Q(str(v))
def up(x,n=28):
 a=10**n;k=-((-x.numerator*a)//x.denominator)
 return f'{k//a}.{k%a:0{n}d}'
def rt(x):
 a=10**48
 return Q(isqrt((x.numerator*a*a+x.denominator-1)//x.denominator)+1,a)
def pairs(v,e=0):return q(v),q(e)
def mul(A,B):return A[0]*B[0],A[0]*B[1]+A[1]*B[0]+A[1]*B[1]
def plus(*xs): return tuple(sum(x[i] for x in xs) for i in (0,1))
def sc(v,A):return tuple(abs(q(v))*a for a in A)
def inv(A,lower):
 x,y=A;l=q(lower);assert y<l
 return 1/l,y/(l*(l-y))
def price(m,extent=None):
 x=q(['4.346666e-7','7.301401e-7'][m==7]) if extent is None else extent; h=Q(1,256);l=Q(7,32);d=h*h*l*l;dp=h*l
 a=q('2.319474');a1=q('.788363');a2=q('3.131725')
 p=q(['2.047814e-11','1.857430e-11'][m==7]);z=q(['2.849424e-12','2.650316e-12'][m==7]);va=q('2.436718e-12')
 hs=q('1.006e-9');wmin=q('1.59065');wmax=q('1.723');WL=q('.63144');SL=q('.7946');Cmin=q('.3879')
 def region(shell):
  g=x*d if shell else 0
  g1=x*dp/wmin if shell else 0
  g2=x/(wmin*wmin) if shell else 0
  d0=z+(x*d*a if shell else 0);d1=p+(x*dp*a/wmin if shell else 0);d2=va+(x*d*a1/wmin if shell else 0)
  ex=q('2.00001')*g
  hxx=hs+(x*a*(1+dp)/(wmin*wmin) if shell else 0)
  hxt=hs+(x*a1*(d+dp)/(wmin*wmin) if shell else 0)
  htt=hs+(x*(d*a2+dp*a)/(wmin*wmin) if shell else 0)
  X0=q('.059' if shell else '8.152');C0=q('1.087' if shell else '7.525');M0=q('.218' if shell else '1.141')
  P=q('1.512');A=q('.513');K0=q('2.477');V0=q('1.598' if shell else '2.21212')
  xx=hxx+g1*(P+d1)+ex;xt=hxt+g1*(A+d2);tt=htt+g1*(P+d1)+ex
  dx=ex*X0+(1+ex)*xx;dc=ex*C0+(1+ex)*tt;dm=ex*M0+(1+ex)*xt
  dw=2*d0+(1+ex)*(2*P*d1+2*A*d2+d1*d1+d2*d2)+ex*q('2.55')
  db=2*d0+2*P*d1+2*A*d2+d1*d1+d2*d2+2*(V0+d0)*ex
  F0=q('1.885e-9')
  fbar=C0*xx+X0*tt+2*M0*xt+xx*tt+xt*xt+K0*db+g2*(q('4.425')+db)
  df=q('4.00005')*g*F0+(1+q('4.00005')*g)*fbar
  sx=SL-q('2')*dw; wl=WL-dw;assert sx*sx<wl
  J=pairs(1/(WL*SL),Q(3,2)*dw/(wl*wl*sx))
  isw=pairs(1/SL,dw/(2*wl*sx)); iw=pairs(1/WL,dw/(wl*WL))
  F=(F0,df); C=(C0,dc); M=(M0,dm);X=(X0,dx);K=(K0,ex*K0+(1+ex)*g2);v=(V0,d0)
  fc=mul(F,inv(C,Cmin));w2=pairs('2.966',q('2.966')*ex)
  area=mul(w2,J);D=mul(C,J);S=mul(M,J);G=mul(plus(X,fc),J)
  pot=plus(sc(2,mul((q('9.543'),x if shell else 0),J)),sc(3,mul(mul(area,F),iw)))
  field=max(rt(D[1]**2+2*S[1]**2+G[1]**2),pot[1])
  Praw=(q('2.096') if shell else wmax*P,wmax*d1)
  Araw=(q('.233') if shell else wmax*A,wmax*d2)
  oldS=(q('2.55'),2*d0+dw)
  dg=mul(J,plus(mul(Praw,C),mul(Araw,M),mul(fc,Praw)))
  mg=mul(area,plus(sc(2,plus(X,C,sc(2,mul(K,v)))),mul(F,plus(pairs(2),sc(3,mul(oldS,iw)))),sc(2,mul(fc,plus(C,pairs(1))))))
  c1=q('13.261')*wmax
  metric=rt((c1*isw[1])**2+(c1*dg[1]+q('1.234')*mg[1])**2)/16
  Lc=dc/(Cmin-dc)
  kw=q('.25')*q('2.966')*q('2.105')*2/q('.5874')**2*(Lc/(1-Lc))
  return dict(scalar=field,metric=metric,kw=kw,D=D[1],S=S[1],G=G[1],V=pot[1],W=dw,C=dc,F=df)
 out=region(False);inside=region(True)
 H=q('.003438');trace=q('1.000008')
 capAngle=trace*rt(3*m*H)
 shellField=inside['D']+2*inside['S']*capAngle+inside['G']*capAngle**2+inside['V']*H*trace**2
 fullfield=min(max(out['scalar'],inside['scalar']),out['scalar']+shellField)
 leng=rt(q('11.97'));short=rt(q('.003438'))
 metric=leng*out['metric']+short*inside['metric']
 kw=leng*out['kw']+short*inside['kw']
 # Disks in the actual finite trace direction about the true real polar branches.
 t=q('250000');du=q('1.01')**7*21*va/(q('.005')*q('2.07'))
 assert q('.0013')+t*du<q('.00297')
 # The pure |D| principal cancels in the change of the complete normal graph.
 jdiff=q('5.846')/(t-1)
 raw=((rt(Q(21))+q('5.846'))*out['D']+q('.227')*jdiff+rt(Q(21))*out['S'])*q('1.000016')
 etaCap=q('2.468')/16*q('1.000008')*(q('.227')*q('.001')/(t-1)+out['D']*q('.001'))
 field=fullfield+raw
 total=rt(field**2+(metric+etaCap)**2+kw**2)
 old=q(['4678.08','3086.18'][m==7]); assert total*old<1
 inverse=old/(1-old*total)
 mismatch=q('4e-10')+q('.0184')*p+(rt(Q(21))+q('5.846'))*q('2.9e-12')
 rhs=q(['3.358717e-12','3.238740e-12'][m==7])+2*q('1.000008')*out['D']*mismatch
 return dict(m=m,interior={k:up(v) for k,v in inside.items()},exterior={k:up(v) for k,v in out.items()},
             R=up(t*du,18),field=up(field),shellH1=up(shellField),rawCap=up(raw),eta=up(metric+etaCap),
             etaCap=up(etaCap),kappa=up(kw),operator=up(total),inverse=up(inverse,9),source=up(rhs),step=up(inverse*rhs))
if __name__=='__main__':
 print(json.dumps([price(m) for m in (3,7)],indent=2))
