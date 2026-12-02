"""Certify angular noncharacteristicity on the two unmasked interior transverse circles."""
import json
from bisect import bisect_right
from fractions import Fraction as F
from math import factorial
from hashlib import sha256
from pathlib import Path
import numpy as np
from mpmath import iv
from finite_window_tube_interval import I,dyad,pack,rot,plus,scale,cross,dot,norm2,vals
from meridian_simpson_interval import integral


def spline_value(t,cf,y,d):
    k=5
    for _ in range(d):
        cf=[k*(b-a)/(t[j+k+1]-t[j+1]) for j,(a,b) in enumerate(zip(cf,cf[1:]))]
        t=t[1:-1];k-=1
    s=bisect_right(t,y)-1
    assert k<=s<len(cf)
    p=cf[s-k:s+1]
    for h in range(1,k+1):
        for j in range(k,h-1,-1):
            a=(y-t[s-k+j])/(t[s+1+j-h]-t[s-k+j])
            p[j]=(1-a)*p[j-1]+a*p[j]
    return p[-1]


def coefficients(y,src,opt,width=F(0),original=False):
    # For .4<y<.88 both the inner window mask and outer repair are identically zero.
    assert F(2,5)<y<F(22,25)
    from finite_twojet import splines
    base=splines(256);q=F(9,20000)
    assert sha256(base.c.astype('<f8').tobytes()).hexdigest()=='bf907effff343d74276e74c146cfea325de240a675f7303fdaa92d027fbe6411'
    terms={}
    def add(t,d,c,scale0=F(1),zeros=0):
        t=[F(float(x)) for x in t];cf=[F(0)]*zeros+[F(float(v)) for v in c]+[F(0)]*zeros
        assert len(t)==len(cf)+6
        key=tuple(map(int,d))
        z=terms.setdefault(key,[F(0)]*4)
        assert not any(y-width<=v<=y+width for v in t)
        for j in range(4):
            val=scale0*spline_value(t,cf,y,j)
            if width:
                rad=sum(abs(scale0*spline_value(t,cf,y,k))*width**(k-j)/factorial(k-j) for k in range(j+1,6))
                val=I(dyad(val-rad).a,dyad(val+rad).b)
            if isinstance(val,I) and isinstance(z[j],F):z[j]=dyad(z[j])
            z[j]+=val
    def archive(name,digest,n):
        raw=np.load(opt/name)
        assert sha256(raw['coeff'].astype('<f8').tobytes()).hexdigest()==digest
        for j,d in enumerate(raw['desc']):add(raw['knots'],d,raw['coeff'][:,j],zeros=n)
    for j in range(6):
        m=3*(1+j//3);c=j%3
        add(base.t,(m,c,int(c==1)),base.c[:,j],q**(1+j//3))
    if original:return terms
    archive('window-fixed01-4.npz','253356d7346bfbe38f8d3fe4a37b6ac1c8b18e0603cb43f310f0e534aaaca630',3)
    path=src/'parabolic-ring-fields-01.json'
    assert sha256(path.read_bytes()).hexdigest()=='faf0a3c57a6088a9608724410ce5f9edc92f7752f667cdd1afecf1f4d8e1750f'
    for b in json.loads(path.read_text()):
        if not F(b['left'])<y<F(b['right']):continue
        tt=b.get('terms') or [dict(m=0,pol=0,component=j,coefficients=b[k]) for k,j in [('radial',0),('vertical',2)]]
        for e in tt:add(b['knots'],(e['m'],e['component'],e['pol']),e['coefficients'],zeros=3)
    archive('window-parabolic01-8.npz','ea21a270f37a5c05c6343bf63e2e8f8baeee1479894317f779d7ea3eb5ed4762',4)
    return terms


def merid(y,width):
    M=iv.mpf
    assert y-width>F(1,2)
    convert=lambda x:M(x.numerator)/x.denominator
    r,z=integral(y,1024)
    w=convert(width);t=convert(y)+M([-1,1])*w
    phase=iv.pi*(2*t-1);b=M('.7931279734076653');s=iv.sin(phase);c=iv.cos(phase)
    ph=iv.pi*t**2*(3-2*t)+b*s**3
    ph1=6*iv.pi*t*(1-t)+6*iv.pi*b*s*s*c
    ph2=6*iv.pi*(1-2*t)+12*iv.pi**2*b*(2*s*c*c-s**3)
    ell=1+(iv.sqrt(ph1**2+M(1)/4)-4)/10;ep=ph1*ph2/(10*iv.sqrt(ph1**2+M(1)/4))
    r+=w*M([-1,1])*ell*iv.sin(ph);z+=w*M([-1,1])*ell*iv.cos(ph)
    bs=[(r,z),(ell*iv.sin(ph),ell*iv.cos(ph)),(ep*iv.sin(ph)+ell*ph1*iv.cos(ph),ep*iv.cos(ph)-ell*ph1*iv.sin(ph))]
    ph3=-12*iv.pi+24*iv.pi**3*b*(2*c**3-7*s*s*c)
    hyp=iv.sqrt(ph1**2+M(1)/4)
    epp=(ph2**2/(4*hyp**3)+ph1*ph3/hyp)/10
    T=epp-ell*ph1**2;B=2*ep*ph1+ell*ph2
    bs.append((T*iv.sin(ph)+B*iv.cos(ph),T*iv.cos(ph)-B*iv.sin(ph)))
    return [tuple(pack([v]) for v in row) for row in bs]

def check(y,n=2048,width=F(0)):
    src=Path(__file__).resolve().parent;opt=src.parent/'resonant-nonlinear-work'
    coeff=coefficients(y,src,opt,width);M=iv.mpf;iv.dps=32;bs=merid(y,width)
    u=[M([i,i+1])*2*iv.pi/(3*n) for i in range(n)]
    trig={}
    for m in {k[0] for k in coeff}:
        sc=(pack([iv.cos(m*x) for x in u]),pack([iv.sin(m*x) for x in u]))
        for p in (0,1):
            a,b=sc[p],sc[1-p]
            trig[m,p]=(a,(-1 if p==0 else 1)*m*b,-m*m*a)
    def j(d,k):
        v=[bs[d][0],I(0),bs[d][1]] if k==0 else [I(0),I(0),I(0)]
        for (m,c,p),co in coeff.items():v[c]=v[c]+(co[d] if isinstance(co[d],I) else dyad(co[d]))*trig[m,p][k]
        return tuple(v)
    x=j(0,0);v=j(1,0);du=j(0,1);w=plus(du,rot(x));a=j(2,0)
    b=plus(j(1,1),rot(v));c=plus(plus(j(0,2),scale(rot(du),2)),rot(rot(x)))
    cr=cross(v,w);D=norm2(cr);area=D.sqrt();H=dot(cr,c);C=H/area
    print('ring',str(y),'halfwidth',str(width),'angular cells',n,'D',vals(D),'Huu',vals(H),'C',vals(C),flush=True)
    assert H.b.max()<0 or H.a.min()>0
    alpha=(dot(cr,b).sq()/H-dot(cr,a))/area
    A0=dot(cr,b).sq()/H/area;B0=dot(cr,b)/area
    kstar=(norm2(w)*A0-2*dot(v,w)*B0+norm2(v)*C)/D
    print('normal alpha target zero',vals(alpha),'nonzero principal curvature',vals(kstar),flush=True)
if __name__=='__main__':
    for y in (F('0.50006154983'),F('0.78312466065')):check(y,width=F(1,50000))
