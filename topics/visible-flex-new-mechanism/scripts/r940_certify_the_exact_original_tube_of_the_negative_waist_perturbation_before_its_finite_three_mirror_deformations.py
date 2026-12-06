"""Directed bounds on the exact shared-Hermite reference for the new mu=-.08 family."""
import json
import sys
from pathlib import Path

import numpy as np
from flint import arb,ctx
ctx.prec=170


def parameter(cfg,k):
    # Include the literal decimal and the nearest binary64 convention.
    a=cfg[k];v=float(a)
    return arb(float(np.nextafter(v,-np.inf))).union(arb(float(np.nextafter(v,np.inf))))


def low(q):
    return float(np.nextafter(float(q.lower()),-np.inf))


def high(q):
    return float(np.nextafter(float(q.upper()),np.inf))


def bezier(c,u):
    while len(c)>1:c=[a+u*(b-a) for a,b in zip(c,c[1:])]
    return c[0]


def run(cfg):
    x,w,t,lam,mu=[parameter(cfg,k) for k in ('seam','width','tau','aspect','mu')]
    left=x-w;right=x+w;length=2*w;center=(1+(lam*t)**2)*x
    S=t*(1+(1+(lam*t)**2)*x*x).sqrt();H=lam*S;top=center+H
    def hyp(z):
        a=z/left;v=1-a*a;s=(1+z*z).sqrt()
        R=t*(s+mu*z*z*v**4)
        p=t*(z/s+mu*left*(2*a*v**4-8*a**3*v**3))
        m=t*(1/s**3+mu*(2*v**4-40*a*a*v**3+48*a**4*v**2))
        return R,p,m
    def cap(z):
        R=abs((top-z)*(H+z-center)).sqrt()/lam
        return R,(center-z)/(lam**2*R),-S**2/(lam**2*R**3)
    # The cutoff multiplier vanishes to fourth order at the left seam.
    u=t*(1+left**2).sqrt();p=t*left/(1+left**2).sqrt();k=t/(1+left**2)**(arb(3)/2)
    v,P,K=cap(right)
    c=[u,u+length*p/5,u+2*length*p/5+length**2*k/20,
       v-2*length*P/5+length**2*K/20,v-length*P/5,v]
    dc=[5*(b-a)/length for a,b in zip(c,c[1:])]
    ddc=[4*(b-a)/length for a,b in zip(dc,dc[1:])]
    m0=-P/(1+P**2).sqrt()
    # Along the ellipsoid, the outward normal height m increases. Its support
    # is concave in m, hence its minimum is at one of these two physical ends.
    su0=abs(S**2+(H**2-S**2)*m0**2).sqrt()+center*m0
    kmax=high(S/H**2);support=min(low(su0),low(top))
    maxrad=high(abs(S**2+center**2/(1-lam**2)).sqrt())
    details={}
    for key,count in [('waist',1536),('join',768)]:
        k1=0.;su1=1e10;ra1=0.
        for i in range(count):
            v=(arb(i)/count).union(arb(i+1)/count)
            if key=='waist':
                z=left*v;rr,pp,ss=hyp(z)
            else:
                z=left+length*v
                rr,pp,ss=bezier(c,v),bezier(dc,v),bezier(ddc,v)
            a=(1+pp**2).sqrt()
            k1=max(k1,high(abs(ss)/a**3),high(1/(a*rr)))
            su1=min(su1,low((rr-z*pp)/a))
            ra1=max(ra1,high(abs(rr**2+z**2).sqrt()))
        details[key]=[k1,su1,ra1,count]
        kmax=max(kmax,k1);support=min(support,su1);maxrad=max(maxrad,ra1)
    D=high(2*arb(maxrad));rfit=low(1/arb(kmax))
    certified=min(support,rfit)
    out=dict(D_upper=D,diameter_over_ten_upper=high(arb(D)/10),positive_radial_support_lower=support,
             abs_principal_upper=kmax,reach_lower=certified,sections=details)
    if not certified>high(arb(D)/10):raise ValueError(out)
    return out


if __name__=='__main__':
    cfg=json.loads(Path(sys.argv[1]).read_bytes())
    result=run(cfg)
    print('CERTIFIED_ORIGINAL_NEGATIVE_WAIST',json.dumps(result),flush=True)
    p=Path(sys.argv[2]);p.mkdir(exist_ok=True);(p/'original-geometry.json').write_text(json.dumps(result,indent=2)+'\n')
