"""Outward elementary coefficient checks for the joint four-centre estimate."""
import os,hashlib,json
from fractions import Fraction as F
from pathlib import Path
from flint import ctx,arb
ctx.prec=160
checks={}
def chk(name,expression):
    checks[name]=bool(expression)
    print("STRICT",name,checks[name],flush=True)
    assert checks[name]
a=arb(104)/100
chk("arc",a.sin()>arb(8624)/10000 and a.sin()<arb(863)/1000 and
    1-a.cos()>arb(4935)/10000 and 1-a.cos()<arb(494)/1000 and
    (a/2).tan()<arb(574)/1000 and a.sinh()<arb(124)/100)
chk("steering",a.sin()*(arb(139)/1000).tan()>arb(1198)/10000 and a**3/(3*arb.pi())<arb(1194)/10000)
chk("angle",(arb(810)/1000).cos()**2<arb(476)/1000 and
    (arb(815)/1000).cos()**2>arb(470)/1000 and (arb(815)/1000).sin()<arb(729)/1000)
chk("far",4-arb(510)/1000/(arb(11)/10).cos()>arb(2875)/1000 and
    4-arb(525)/1000/(arb(11)/10).cos()>arb(284)/100)
def q(x):return F(str(x))
chk("centre radius",2*q(.706)**2+2*q(.530)*(q(.184)**2+q(.172)**2)+4*q(.476)*q(.092)**2<q(1.081))
chk("centre height",4*q(.476)*q(.184)**2+4*(q(.729)*q(.092))**2<q(.083)
     and 16*(q(.729)*q(.092)+q(.075))<q(2.28))
chk("cycle",20*q(.086)+F(5,3)*q(1.081)+5*q(.083)<4 and 5*q(2.28)<20*q(.576)+F(5,3)*q(3.76))
B=q(.494)
chk("base",(q(1.568)**2+q(.53)*B**2)*(1/q(1.99)+1/q(.91))<q(4.145))
c=q(.08)/q(2.30)
rows=[(q(.086),0,4.335),(q(.2),0,4.289),(q(.046),c,4.307),(q(.2),c,4.272),
      (0,q(.086)/q(1.15),4.270),(0,q(.178),4.048),(q(.2),q(.178),4.064)]
for i,(m,n,bound) in enumerate(rows):
    Q=min(2*m,2*m+q(2.30)*n-q(.08))
    H=q(4.145)-q(2.85)*n-q(1.065)*m*(B-m)+q(.524)*Q*Q+((2*n+q(.729)*Q)**2+q(1.904)*(B-m)**2)/q(1.45)
    print("ROW",i,str(H),float(H))
    chk("v"+str(i),0<=Q and H<q(bound)<q(4.336))
for d,h in [(B**2,q(.247)),(2*B**2,0),(q(.4)**2,q(.294))]:
    chk("high"+str(h),q(.530)*d+q(1.904)*h**2<q(.260))
chk("last",q(4.145)+q(.26)/q(1.45)<q(4.336))
raw=json.dumps(checks,sort_keys=True,separators=(',',':')).encode()
Path("bounds.json").write_bytes(raw)
print("DIGEST","bounds.json",len(raw),hashlib.sha256(raw).hexdigest())
