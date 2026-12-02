"""Directed R472 two-end tube for the actual monotone 2590c2f2 field."""
import argparse
import hashlib
from fractions import Fraction as F
from pathlib import Path
import sys
import numpy as np
from mpmath import iv
from monotone_closed import PARS, physical_spline
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'resonant-torus'))
from finite_window_tube_interval import I, hi, pack, dyad, plus, scale, rot, cross, norm2, dot
from forced_field_tube import correction_coefficients
from finite_tube_sections import section

Q = F(3,5000)
T = F(27,200)
EXPECTED = '2590c2f2910616d82a3b7b2c98e8c29a4dd2680b297fd9970d012c25f85f2fd5'


def meridian(n):
    iv.dps=35
    M=iv.mpf
    def exact(x):
        u=F(float(x))
        return M(u.numerator)/u.denominator
    B,d,k=[exact(x) for x in PARS]
    pi=iv.pi
    def derivatives(y,left):
        v=2*pi*y if left else pi*(2*y-1)
        s,c=iv.sin(v),iv.cos(v)
        ph=pi*y**2*(3-2*y)
        pp=6*pi*y*(1-y)
        pp2=6*pi*(1-2*y)
        factor=M(1)
        faclog=M(0)
        if left:
            factor=iv.exp(s**2*(B+c**2))
            faclog=4*pi*s*c*(B+c**2-s**2)
        else:
            ph+=(d+k*c)*s**3
            pp+=2*pi*s**2*(3*c*(d+k*c)-s**2*k)
            pp2+=(2*pi)**2*(d*(6*s*c**2-3*s**3)+k*(6*s*c**3-10*s**3*c))
        h=iv.sqrt(pp**2+M(1)/4)
        ell=(M(3)/5+h/10)*factor
        lp=pp*pp2*factor/(10*h)+ell*faclog
        sf,cf=iv.sin(ph),iv.cos(ph)
        return ell*sf,ell*cf,lp*sf+ell*cf*pp,lp*cf-ell*sf*pp
    r,z=M(17)/100,M(18)/100
    cols=[]
    for i in range(n):
        left=i<n//2
        dt=M([0,1])/n
        dr,dz,drr,dzz=derivatives(M([i,i+1])/n,left)
        cols.append((r+dt*dr,z+dt*dz,dr,dz,drr,dzz))
        for j in range(2):
            a,b=derivatives(M([2*i+j,2*i+j+1])/(2*n),left)[:2]
            r+=a/(2*n)
            z+=b/(2*n)
    return [pack(v)[:,None] for v in zip(*cols)]


def window_bounds(sp):
    p,b=F(17,100),F(1,100000)
    disk=[5*p*b,p*b,13*p*b]
    for j in (1,2):
        a,t=[Q**j*F(float(sp.c[0,3*(j-1)+i])) for i in (0,1)]
        for order in range(3):
            disk[order]+=abs((a+t)/2)*(3*j+1)**order+abs((a-t)/2)*(3*j-1)**order
    d,s,v=disk
    return d,5*d,s,37*d,5*s,v


def audit(ny,nu,block):
    assert ny>=256 and ny&(ny-1)==0
    sp,ends=physical_spline(PARS,output=True)
    digest=hashlib.sha256(sp.c.astype('<f8').tobytes()).hexdigest()
    assert digest==EXPECTED
    b=correction_coefficients({'knots':sp.t,'coeff':sp.c},ny,False)
    phys=meridian(ny)
    print('physical field',digest,'meridian radial angular',ny,nu,'end defects',ends,flush=True)
    corrections=window_bounds(sp)
    print('window jet allowances',list(map(float,corrections)),flush=True)
    active=(np.arange(ny)<(2*ny+4)//5)[:,None]
    def pad(j,r):
        e=np.where(active,hi(float(r)),0.)
        z=I(-e,e)
        return j[0]+z,j[1]+z,j[2]
    boxes={s:[] for s in (-1,1)}
    minima={s:np.full(6,np.inf) for s in (-1,1)}
    q=dyad(Q)
    maxD=0.
    minz=np.inf
    minouter=np.inf
    for start in range(0,nu,block):
        th=[iv.mpf([j,j+1])*2*iv.pi/(3*nu) for j in range(start,min(nu,start+block))]
        trig={}
        for m in (3,6):
            for h in range(3):
                ts=[m*t+h*iv.pi/2 for t in th]
                trig[m,h]=pack([iv.cos(t) for t in ts])[None,:],pack([iv.sin(t) for t in ts])[None,:]
        def jet(d,h):
            out=[phys[2*d],I(0.),phys[2*d+1]] if h==0 else [I(0.),I(0.),I(0.)]
            for i,m in enumerate((3,6)):
                co,si=trig[m,h]
                w=(q if i==0 else q*q)*m**h
                for j,tr in enumerate((co,si,co)):
                    out[j]=out[j]+w*b[d][:,3*i+j,None]*tr
            return tuple(out)
        x=jet(0,0)
        xy=jet(1,0)
        ju=jet(0,1)
        xu=plus(ju,rot(x))
        xyy=jet(2,0)
        xyu=plus(jet(1,1),rot(xy))
        xuu=plus(plus(jet(0,2),scale(rot(ju),2)),rot(rot(x)))
        x,xy,xu,xyy,xyu,xuu=[pad(v,d) for v,d in zip((x,xy,xu,xyy,xyu,xuu),corrections)]
        cr=cross(xy,xu)
        ar=norm2(cr)
        area=ar.sqrt()
        normal=tuple(t/area for t in cr)
        E,FF,G=norm2(xy),dot(xy,xu),norm2(xu)
        A,BB,C=dot(normal,xyy),dot(normal,xyu),dot(normal,xuu)
        minz=min(minz,float(x[2].a.min()))
        minouter=min(minouter,float(x[0].a[-1].min()))
        maxD=max(maxD,float(norm2(x).b.max()))
        al,be=(G*BB-FF*C)/ar,(E*C-FF*BB)/ar
        for sign in (-1,1):
            s=sign*dyad(T)
            qa=plus(x,scale(normal,s))
            wu=plus(scale(xu,1-s*be),scale(xy,-s*al))
            dd=ar-s*(E*C+G*A-2*FF*BB)+s.sq()*(A*C-BB.sq())
            eta=qa[0]*wu[1]-qa[1]*wu[0]
            R,Z=norm2(qa[:2]).sqrt(),qa[2]
            sr,sz=normal[2],-dot(normal[:2],qa[:2])
            could=(sz.a<=0)&(sz.b>=0)
            row=np.array([qa[0].a.min(),Z.a.min(),eta.a.min(),(E-s*A).a.min(),dd.a.min(),
                          sr.a[could].min() if could.any() else 1.])
            minima[sign]=np.minimum(minima[sign],row)
            if min(row)<=0:
                raise AssertionError((start,sign,row.tolist(),np.unravel_index(np.argmin(dd.a),dd.a.shape)))
            bounds=lambda z:I(z.a.min(1)[:,None],z.b.max(1)[:,None])
            boxes[sign].append([bounds(t) for t in (R,Z,sr,sz,eta)])
    assert F(minz)>F(1,250) and F(minouter)>F(2,5)
    a,bend,eps=F(3,1000000),F(45,10000),F(1,10**9)
    reach=T*(1-a)**2/(1+a+bend*T)
    material=2*Q*abs(F(float(sp.c[-1,0])))
    assert F(maxD)<((10*reach-2*eps)/2)**2
    assert F(maxD)<((20*material-2*eps)/2)**2
    print('max squared norm exact binary upper',F(maxD),'min shell height/end radius',minz,minouter,flush=True)
    print('unmarked D upper about',2*np.sqrt(maxD),'marked reach and material lower',reach,material,flush=True)
    for sign in (-1,1):
        merged=[I(np.column_stack([p[i].a[:,0] for p in boxes[sign]]),
                  np.column_stack([p[i].b[:,0] for p in boxes[sign]])) for i in range(5)]
        print('end sign, radial height angular minor det turn',sign,minima[sign],flush=True)
        section(sign,*merged)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--radial',type=int,default=4096)
    p.add_argument('--angular',type=int,default=256)
    p.add_argument('--block',type=int,default=8)
    a=p.parse_args()
    audit(a.radial,a.angular,a.block)
