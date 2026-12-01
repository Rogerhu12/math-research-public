"""All-time, all-angle exact-rim Gram upper bound on the first actual Frenet cell."""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path
import zipfile
import numpy as np


def binary_units(x):
    n,d=float(x).as_integer_ratio()
    return n << (1075-d.bit_length())


def traces(path):
    n=400
    with np.load(path,allow_pickle=False) as arc:
        assert int(arc['radial_divisor'])==n and str(arc['kind'])=='straight-after-3/50'
        assert str(arc['g'])=='b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db'
        assert int(arc['modes'])<=4096 and int(arc['time_degree'])<=32
    sums=np.zeros((3,6,3),dtype=object)
    with zipfile.ZipFile(path) as arc,arc.open('c.npy') as f:
        if np.lib.format.read_magic(f)!=(1,0): raise ValueError('array format')
        shape,fortran,dtype=np.lib.format.read_array_header_1_0(f)
        assert dtype==np.dtype('complex128') and not fortran and shape[2]==3 and shape[-1]==3
        rowbytes=int(np.prod(shape[2:]))*dtype.itemsize
        for j in range(shape[0]):
            a=np.frombuffer(f.read(2*rowbytes),dtype).reshape((2,)+shape[2:])
            if np.any(a[0]): raise ValueError('the true boundary traces must vanish')
            for k in range(shape[3]):
                wt=2 if k else 1
                for c in range(3):
                    for part in (a.real,a.imag):
                        p,v,b=[binary_units(x) for x in part[1,:,k,c]]
                        B=[0,0,0,20*n*n*p-8*n*v+b,20*n*n*p-4*n*v,20*n*n*p]
                        for i,x in enumerate(B):
                            sums[0,i,c]+=wt*abs(x)
                            sums[2,i,c]+=wt*k*abs(x)
                        for i in range(5):sums[1,i,c]+=wt*5*n*abs(B[i+1]-B[i])
            skip=(shape[1]-2)*rowbytes
            while skip:
                l=min(skip,1<<20)
                if len(f.read(l))!=l:raise EOFError('coefficient stream')
                skip-=l
    return [[Q(max(sums[g,:,c]),20*n*n*(1<<1074)) for c in range(3)] for g in range(3)]


def certify(path):
    a,v,t=traces(path)
    # R449's trace on r=1 supplies D1, J1; R449 k^2-1 yields lambda0^2<.032^2.
    # The underlying k is the mean of sqrt(cos(l)^2+9/4096*cos(3xi)^2).
    # A sharper lambda0 upper follows by Jensen using mean(cos^2 l)
    # <=1-mean(l^2-l^4/3) with l=sin(3xi)/64.
    R=Q(51,50);r=Q(9973,10000);d1=Q(5089684,10**7);j1=Q(6707418,10**7)
    b=Q(7,2);lam=Q(32,1000);delta=Q(1,400);L=Q(3,50);w=Q(9,200)
    assert 1-Q(1,2*64**2)+Q(1,8*64**4)+Q(9,2*64**2)-1<lam**2
    oneplus=(R*R-d1)/(R*R-1)
    assert oneplus<1+b*b
    disk=R*R-oneplus*(R*R-r*r)
    sqrtD=Q(65,100)
    assert disk>sqrtD**2
    ratio=(R*R-r*r)/(R*R-1)*2*R/(R+sqrtD)
    J=R-(R-j1)*ratio
    assert J>Q(52,100)
    rv=Q(1061,1000);qlo=Q(1059,1000)
    # r=1+3y/4+y^6/5 and y=-v*sqrt(2-v^2).
    assert 1-Q(3,4)*Q(1414214,10**6)*delta>r
    assert Q(3,4)*2/Q(141421,100000)<rv and 2-delta**2>Q(141421,100000)**2
    assert Q(141421,100000)*(1-delta*delta)*(Q(3,4)-Q(6,5)*(Q(15,10)*delta)**5)>qlo
    rho_v=rv+(R-r)*30*(delta/L)**2/L
    inv=R/J
    tv=b*R*rho_v/(r*sqrtD)*inv
    gap=(R-r)*10*(delta/L)**3/r
    z=Q(5,4)*w*w*(delta/w)**5
    zp=Q(5,2)*w*Q(5,2)*(delta/w)**4
    # When the material angle is fixed, V0=r' e_r + z' n and U0=r e_theta.
    # All angular frame departure is W=(-lambda*beta*z,-lambda*z,lambda*beta*R*(r/rho-1)).
    # Include the angle derivative and the Frenet skew action on the stored finite correction.
    tang=t[0]+t[1]+a[0]+a[1]+lam*(1+b)*(z+a[2])
    normal=t[2]+lam*(b*a[0]+a[1])+lam*b*R*gap
    vt=v[0]+v[1]+tv*tang;vn=v[2]+tv*normal
    ut=inv*tang;un=inv*normal
    e=(2*rv*vt+2*zp*vn+vt*vt+vn*vn)/(qlo*qlo)
    g=(2*ut+ut*ut+un*un)/(r*r)
    f=(rv*ut+zp*un+vt+vt*ut+vn*un)/(qlo*r)
    U=max(e,g)+f
    def up(x):
        s=10**18
        return str((x.numerator*s+x.denominator-1)//x.denominator)
    h=hashlib.sha256()
    with path.open('rb') as stream:
        for buf in iter(lambda:stream.read(1<<20),b''):h.update(buf)
    print(json.dumps(dict(stage='true-rim-first-whole-cell',archive=h.hexdigest(),source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        radial=['0','1/400'],time='0..pi/3',angle='whole circle',scale='upper integers times 1e-18',
        controls=[[up(x) for x in axes] for axes in [a,v,t]],gamma=[up(e),up(f),up(g)],upper=up(U),
        absolute_U=float(U))),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('path',type=Path);certify(p.parse_args().path)
