"""Tune the fixed meridional shape before bending, using the two complete polar caps.

The first metric mode is held at a true root while the signed cubic remainder
is priced on the two-dimensional shape family. The half-length is recomputed
only between different initial metrics, never during the amplitude expansion.
"""
from pathlib import Path
import argparse,json,tempfile
import numpy as np
from scipy.optimize import brentq
import r940_compute_the_second_and_third_order_whole_cap_obstruction_at_the_mixed_curvature_sphere_mode as sphere

def builder(a,b):
    def base(L):
        def alpha(s):
            t=np.pi*s/L;sn=np.sin(t)
            return np.pi/2+L/np.pi*(sn+a*sn**3+b*(np.sin(2*t)-2*sn))
        def shape(s):
            t=np.pi*s/L;sn=np.sin(t);cs=np.cos(t)
            return cs*(1+3*a*sn**2)+2*b*(np.cos(2*t)-cs)
        radius=sphere.solve(lambda s,y:[np.cos(alpha(s))],0.,L,[1.])
        return lambda s:(alpha(s),radius(s)[0],shape(s))
    return base

def find_length(a,b,guess=None):
    sphere.belt_base=builder(a,b)
    if guess is None:ls=np.linspace(.23,1.4,18)
    else:ls=np.unique(np.sort(np.r_[np.clip(guess+np.array([-.15,-.05,0,.05,.15]),.23,1.45),.23,1.45]))
    previous=None
    for L in ls:
        base=sphere.belt_base(L);z=np.linspace(0,L,91);al,P,_=base(z)
        if min(P)<.31 or min(np.sin(al))<.34:
            previous=None;continue
        sig=sphere.homogeneous(3,base,0,L)(L)[0]
        if previous and previous[1]>0>=sig:
            return brentq(sphere.rootfun,previous[0],L,xtol=1.2e-13)
        previous=(L,sig)
    return None

def price(a,b,n,out,save=False,guess=None):
    L=find_length(a,b,guess)
    if L is None:return None
    base=sphere.belt_base(L);s=np.linspace(0,L,1801);al,P,nn=base(s)
    z=sphere.solve(lambda s,y:[-np.sin(base(s)[0])],L,0.,[0.])(s)[0]
    D=2*max(1+z[0],np.hypot(P,z).max())
    support=min(1,np.min(P*np.sin(al)+z*np.cos(al)));B=max(1,np.max(np.abs(nn)),np.max(np.sin(al)/P))
    if min(support,1/B)<D/10:return None
    if save:dest=out/f'profile-{a:+.7f}-{b:+.7f}-n{n}';dest.mkdir(exist_ok=True)
    else:
        td=tempfile.TemporaryDirectory();dest=Path(td.name)
    row=sphere.calculation(n,L,dest,1.28/n)
    den=row['order2'][1]['homogeneous_mid_U']
    data=dict(a=a,b=b,L=L,cubic=row['forced_cubic_mid_U'],six=den,B=B,support=support,
              D=D,reach_estimate=min(1/B,support),order2_seam=row['order2_cap_belt_merivative_join'])
    if not save:td.cleanup()
    return data

def main(out):
    out.mkdir(exist_ok=True,parents=True);rows=[];zeros=[]
    for b in [0.,-.20,.20,-.40,.40]:
        line=[]
        for a in [-1.5,-1.2,-.9,-.6,-.3,0.,.3,.6,.9,1.2,1.5]:
            row=price(a,b,160,out)
            if row is None:line.append(None);continue
            line.append(row);rows.append(row)
            print('GENUINE_REPROFILED_BELT',json.dumps(row),flush=True)
        for left,right in zip(line,line[1:]):
            if (left is None or right is None or left['cubic']*right['cubic']>=0 or
                left['six']*right['six']<=0):continue
            def fun(a,n):
                r=price(a,b,n,out,guess=(left['L']+right['L'])/2)
                if r is None or r['six']*left['six']<=0:raise ValueError('lost the regular template')
                return r['cubic']
            try:
                a0=brentq(lambda v:fun(v,320),left['a'],right['a'],xtol=3.e-7)
                row=price(a0,b,640,out,True);fine=price(a0,b,1280,out,True)
                zeros.append(dict(row=row,fine=fine))
                print('PROFILE_WITH_CANCELLED_CUBIC',json.dumps(zeros[-1]),flush=True)
            except (ValueError,RuntimeError) as exc:print('PROFILE_BRACKET_REJECTED',str(exc),flush=True)
        (out/'all-profile-prices.json').write_text(json.dumps(dict(rows=rows,zeros=zeros),indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);main(p.parse_args().out)
