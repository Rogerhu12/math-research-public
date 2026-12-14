"""Outward quadrature of the two Stokes numerators on the true shared rim."""
from flint import arb,ctx
import json
from pathlib import Path

ctx.prec=120
N=32768
V=arb('1.025')
A=[arb('.83'),arb('.66')]


def H(a,v):
    return (1-(a*v.sin())**2).sqrt()


def jets(a,s,v,z,ds,dv):
    B=a*v.cos()
    Bp=-a*v.sin()*dv
    zp=H(a,v)*dv
    r=(B*B+z*z).sqrt()
    rp=(B*Bp+z*zp)/r
    angle=s/a;rate=ds/a
    co=angle.cos();si=angle.sin()
    X=B*co;Y=B*si
    Xp=Bp*co-B*si*rate;Yp=Bp*si+B*co*rate
    den=r-X
    assert den>0
    return Y/den,z/den,(Yp*den-Y*(rp-Xp))/den**2,(zp*den-z*(rp-Xp))/den**2


def main():
    step=V/N
    zl=[arb(0),arb(0)]
    result=[arb(0),arb(0)]
    half=arb('0.5','0.5')
    for k in range(N):
        v=step*(k+half)
        x=(-arb('.157')+arb('.29')*v.sin())/v.cos()
        s=x.acos()
        ds=-(arb('.29')-arb('.157')*v.sin())/(v.cos()**2*s.sin())
        allj=[]
        for j,a in enumerate(A):
            interval=H(a,v)
            # Uniform integral enclosure for both the prefix and current cell.
            z=zl[j]+step*half*interval
            allj.append(jets(a,s,v,z,ds,1))
            zl[j]+=step*interval
        p,q=allj
        result[0]+=step*p[0]*q[3]
        result[1]+=step*p[1]*q[2]
    end=((-arb('.157')+arb('.29')*V.sin())/V.cos()).acos()
    step_s=end/N
    for k in range(N):
        s=step_s*(k+half)
        p,q=[jets(a,s,V,zl[j],1,0) for j,a in enumerate(A)]
        result[0]-=step_s*p[0]*q[3]
        result[1]-=step_s*p[1]*q[2]
    out=[str(4*r) for r in result]
    print('TRUE_SHORT_BOUNDARY_SIGNALS',out,flush=True)
    Path('short-stokes-boundary.json').write_text(json.dumps(out))

if __name__=='__main__':
    main()
