"""Continuous equator metric and the actual six endpoint labels after arclength registration."""
import argparse
from itertools import combinations
from pathlib import Path
from importlib import import_module
import json
import numpy as np
from mpmath import iv

Q=import_module('3f95_strong_waist_all_time_equator_speed')
A,L=Q.A,Q.L
iv.dps=36


def bound(ext,files):
    whole=Q.certify(ext,files)
    if whole['normalized_speed_squared_residual']>=.003894:
        raise ValueError('unverified speed bound')
    H=iv.mpf('.003894');rest=H**15/(1-H);low=iv.sqrt(1-H)-rest
    ratio=(1+rest/iv.sqrt(1-H))*(1+rest/low)
    lower=(1-rest/iv.sqrt(1-H))*(1-rest/low)
    error=max((ratio**2-1).b,(1-lower**2).b)
    # The scalar p is the degree-14 Taylor polynomial. Its first four
    # derivatives in z are bounded by 1,1,2,8 on this interval. This
    # follows, even with absolute binomial coefficients, by evaluating
    # the derivatives of 2-sqrt(1-z) at H.
    Z=[iv.mpf(26)**j * H for j in range(5)]
    fourth=Z[4]+4*Z[1]*Z[3]+3*Z[2]**2+12*Z[1]**2*Z[2]+8*Z[1]**4
    n=384;dx=2*iv.pi/n
    simpson=2*iv.pi*dx**4*fourth/180
    org,more=L.prepare(ext,files)
    r=iv.mpf(['1.4816970305','1.4816970308']);high=iv.mpf(['1.5858100','1.5858113'])
    b=(r-high)/3;g=r**2+32*b*b
    cs=[iv.cos(k*dx) for k in range(n)];sn=[iv.sin(k*dx) for k in range(n)]
    def evaluate(c,cos,sin,d):
        m=(len(c)-1)//2
        if d:return [sum(k*(-sin(k)*c[k,i]+cos(k)*c[m+k,i]) for k in range(1,m+1)) for i in range(3)]
        return [c[0,i]+sum(cos(k)*c[k,i]+sin(k)*c[m+k,i] for k in range(1,m+1)) for i in range(3)]
    def xyrot(a,t):
        x,y,z=a
        return [cs[t]*x-sn[t]*y,sn[t]*x+cs[t]*y,z]
    def xyz(index,t,theta=None):
        ell=index-t
        if theta is None:
            co=lambda k:cs[(index*k)%n];si=lambda k:sn[(index*k)%n]
            c0=lambda k:cs[(ell*k)%n];s0=lambda k:sn[(ell*k)%n]
            vr=8*b*s0(3);vt=r
        else:
            co=lambda k:iv.cos(k*theta);si=lambda k:iv.sin(k*theta)
            c0=lambda k:iv.cos(k*(theta-t*dx));s0=lambda k:iv.sin(k*(theta-t*dx))
            vr=r-3*b*c0(3);vt=b*s0(3)
        d=theta is None
        x,y,z=xyrot(evaluate(org,c0,s0,d),t)
        out=[vr*co(1)-vt*si(1)+x,vr*si(1)+vt*co(1)+y,z]
        for pair in more:
            extra=evaluate(pair[int(t>0)],co,si,d)
            out=[a+b for a,b in zip(out,extra)]
        return out
    endpoint=[]
    for t in [0,n//6]:
        vel=[]
        for k in range(n):
            u=xyz(k,t)
            vel.append(iv.sqrt(sum(a*a for a in u)/g))
        mean=sum(vel)/n
        mean_p=mean+iv.mpf([-1,1])*rest
        dp=iv.mpf([low.a,(iv.sqrt(1+H)+rest).b])/mean_p
        pts=[];bounds=[]
        for k in range(0,n,n//6):
            s=k*dx
            if k:
                w=vel[0]+vel[k]+4*sum(vel[1:k:2])+2*sum(vel[2:k:2])
                integral=w*dx/3+iv.mpf([-1,1])*(simpson+2*iv.pi*rest)
                theta=s-(integral/mean_p-s)/dp
            else:theta=iv.mpf(0)
            bounds.append([float((theta-s).a)-1e-15,float((theta-s).b)+1e-15])
            pts.append([v/mean for v in xyz(k,t,theta)])
        endpoint.append((pts,bounds))
    best=0.;choice=None
    for sel in combinations(range(6),3):
        rads=[]
        for pts,_ in endpoint:
            v=sum((pts[i][a]-pts[j][a])**2 for i,j in combinations(sel,2) for a in range(3))/9
            rads.append(iv.sqrt(v))
        gap=float(abs(rads[0]-rads[1]).a)-1e-14
        if gap>best:best,choice=gap,sel
    return dict(g=A.G,physical_parent=A.IDS[-1][2],new_coordinate='degree-14 primitive, 768 coefficient samples',
        all_time_equator_G_relative_upper=float(error)*(1+1e-14),fourth_derivative_upper=float(fourth.b)+1e-11,
        endpoint_inverse_shifts=[r[1] for r in endpoint],material_lower=best,labels=choice)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('exterior',type=Path);p.add_argument('files',type=Path,nargs=2)
    o=p.parse_args();print(json.dumps(bound(o.exterior,o.files)),flush=True)
