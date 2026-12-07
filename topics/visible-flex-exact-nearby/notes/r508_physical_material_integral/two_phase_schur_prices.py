"""Outward scalar assembly of two physically phase-constrained projected Schur matrices."""
import json,sys
from decimal import Decimal as D,localcontext
def up(x):return x.next_plus()
def down(x):return x.next_minus()
with localcontext() as c:
 c.prec=48;out=[]
 eta=up(D('4.229875e10')+D('5.0260e7')+D('2.405530e9'))
 for m,fb,first,last,nf,br,er,im,en,p in [
 (3,'1630317','2109','2130','4.421e-10','2.758e-10','1.538362e-7','4690.576','1.331520e-19','.0098299358'),
 (7,'1846769','4053','5165','1.072e-9','2.619e-10','1.795445e-7','3091.614','8.77621e-20','.0102072440')]:
    werr=sum(map(D,[fb,first,last]))+eta*D(er)*D(im)/16
    terr=D(nf)+D(br)+eta*D(en)/16
    bw=[down(D('483649708.567')-werr),up(D('1112231397.644')+werr)]
    bt=[down(D('.0002148710659885')-terr),up(D('.012556968921041')+terr)]
    pt=up(D('1.33e-19')+D('2.266145')*D(en))
    fee=up(pt*bw[1]/bt[0]);ph=down(D(p)-fee)
    assert bw[0]>D('4.7999e8') and bw[1]<D('1.116e9') and bt[0]>D('.000214869') and bt[1]<D('.012556971')
    assert ph>(D('.00982767') if m==3 else D('.01020551'))
    out.append(dict(m=m,wideB=list(map(str,bw)),thinB=list(map(str,bt)),thinPhase=str(pt),phaseCost=str(fee),phaseAfter=str(ph)))
 print(json.dumps({'maxDirectAmplitudeMean':str(eta),'systems':out},indent=2))
