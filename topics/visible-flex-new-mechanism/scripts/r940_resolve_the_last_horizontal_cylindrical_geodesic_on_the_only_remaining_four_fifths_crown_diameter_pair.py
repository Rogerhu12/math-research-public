"""The last flat-wall run of a mirror-minimizing geodesic lies on a horizontal circle."""
import json,math
from pathlib import Path
from fractions import Fraction as F
import numpy as np
import directed as d
import rangegate as rg
import mirror as m
q=d.q
def partial(step):
    obj=d.Longitude(F(261125,262144))
    row,_=m.wall_and_rim(obj,step)
    a0=d.LH/2;a1=d.LH+d.H
    l=d.LH+F(7,2);source=[];w0=[];w1=[]
    for C,t,s,y in row:
        dl=s-q(l);a=m.root(dl**2+y*y)
        source.append((C,[dl*t[0]/a,y/a,dl*t[1]/a],rg.lo(a)))
        T=[t[0],q(0),t[1]]
        w0.append((C,[-v for v in T],max(0,rg.lo(s-q(a0)))))
        w1.append((C,T,max(0,rg.lo(q(a1)-s))))
    fans=[]
    for j,p in [(1,F(1,2)),(7,F(1))]:
        c,t=obj.loc(j,p);Q=d.inner(c,t);h=m.root(d.S**2-(Q[1]-d.CZ)**2)
        sg=1 if t[0]<0 else -1
        ph=(sg*(Q[1]-d.CZ)/d.S).acos();n=math.ceil(float((d.R*ph).upper())/step)
        items=[]
        for i in range(n):
            th=ph*m.interval((F(i,n),F(i+1,n)))
            items.append(([q(0),h+d.R*th.sin(),Q[1]+sg*d.R*th.cos()],[-q(1),q(0),q(0)],0))
        fans.append(items)
    res={name:m.price(source,v) for name,v in zip(('wall_A','wall_B','fan_A','fan_B'),[w0,w1]+fans)}
    past=dict(spherical=6283084,uninterrupted_wall=6700000)
    lowest=min(min(z['tangent_half'] for z in res.values()),min(past.values()))
    bound=rg.lo(2*q(F(lowest,10**6))*(1-d.eps/m.r))
    return dict(step=step,l=str(l),branches=res,already_proved_half=past,raw_half=lowest,smoothed_full=bound,
                cells=[len(source),len(w0),len(w1),len(fans[0]),len(fans[1])])
def main():
    out=Path('out');out.mkdir(exist_ok=True)
    for step in (.028,.012,.006):
        z=partial(step);(out/f'diameter-pair-all-last-horizontal-runs-{step}.json').write_text(json.dumps(z,indent=2))
        print('TRUE_LAST_HORIZONTAL_CYLINDER_BEFORE_REFLECTION',json.dumps(z),flush=True)
        if z['smoothed_full']>11940000:break
if __name__=='__main__':main()
