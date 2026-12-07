"""Transfer two dyadic wave designs on the *same* turning-time clocks."""
import argparse
import json
from pathlib import Path
from fractions import Fraction as Q
import numpy as np

def f(x):return Q.from_float(float(x))
def up(q):return float(np.nextafter(float(q),np.inf))
def price(first,second,order,cap):
    a,b=map(np.load,(first,second));j=list(a['orders']).index(order);k=list(b['orders']).index(order)
    if not np.array_equal(a['times'],b['times']):raise ValueError('different times')
    t0,t1=map(f,a['times']);rho=[Q('4.67141821484562359211101798676949668'),Q('6.23092033107797819748558976283892594')][cap]
    root=(rho-Q(1,10**34),rho+Q(1,10**34))
    g=max(abs((t-t0)/(t1-t0)) for t in root);h=t1-t0
    if g>=Q(1,1000):raise ValueError('not the turn side of the supplied two clock rows')
    rows=np.stack([a['raw'][j],b['raw'][k]]);ret=[]
    for component in range(2):
        magnitudes=[]
        for n in range(rows.shape[-1]):
            y,yd,z,zd=[f(v)-f(w) for v,w in zip(rows[0,:,component,n],rows[1,:,component,n])]
            A=yd*h;B=3*(z-y)-2*A-zd*h;C=-2*(z-y)+A+zd*h
            magnitudes.append(abs(y)+g*(abs(A)+g*(abs(B)+g*abs(C))))
        l0=sum(magnitudes);l1=sum(n*x for n,x in enumerate(magnitudes))
        l2=sum(n*n*x for n,x in enumerate(magnitudes))
        # dy/dtheta<7.527; |d2y/dtheta2|<24 follows from its Mobius derivative.
        ret.append([up(l0),up(Q('7.53')*l1),up(Q('57')*l2+24*l1)])
    return ret

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('folder',type=Path);a=p.parse_args();r={}
    for side in (0,1):
        for role in ('own','opposite'):
            cap=side if role=='own' else 1-side
            for j in (10,13):
                name=f'{role}-{side}.npz';v=price(a.folder/f'A{side}'/name,a.folder/f'B{side}{j}'/name,j,cap)
                r[f'{side}-{j}-{role}']=v
    print(json.dumps(r,sort_keys=True))
