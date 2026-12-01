"""Directed equator circumferences on the registered f105/7ea endpoint fields."""
import argparse
from hashlib import sha256
from importlib import import_module
import json
from pathlib import Path

from mpmath import iv
import numpy as np

A=import_module('3f95_strong_waist_exact_foot_equator_material')
W=A.W
iv.dps=40


def interval(q):
    return iv.mpf(q.numerator)/q.denominator


def prepare(exterior,files):
    if sha256(exterior.read_bytes()).hexdigest()!=A.BASE or len(files)>len(A.IDS):
        raise ValueError('different exterior or number of overlays')
    with np.load(exterior,allow_pickle=False) as e:
        n=int(e['spans']);m=len(e['ks']);mult=int(e['equator_multiplicity'])
        c=e['c'].reshape(n+mult-2,1+2*m,3)
        original=W.half_controls(c,n,mult)
    mids=[]
    for file,(physical,archive,_) in zip(files,A.IDS):
        if sha256(file.read_bytes()).hexdigest()!=archive:
            raise ValueError('different registered overlay')
        with np.load(file,allow_pickle=False) as e:
            if str(e['g'])!=A.G or str(e['parent'])!=physical:
                raise ValueError('different target or parent')
            n=int(e['spans']);m=int(e['modes'])
            c=e['c'].reshape(-1,n-1,2*m+1,3)
            mids.append([W.half_controls(c[i],n,1) for i in (0,-1)])
    prepare_q=np.vectorize(interval,otypes=[object])
    return prepare_q(original),[[prepare_q(a) for a in pair] for pair in mids]


def compute(exterior,files,n=384,degree=10):
    org,more=prepare(exterior,files)
    highest=max([4,(len(org)-1)//2,*[(len(a[0])-1)//2 for a in more]])
    if n%6 or n<=2*highest*degree:
        raise ValueError('exact trigonometric quadrature degree')
    radius=iv.mpf(['1.4816970305','1.4816970308'])
    high=iv.mpf(['1.5858100','1.5858113'])
    b=(radius-high)/3
    target=radius**2+32*b**2
    cs=[iv.cos(2*iv.pi*i/n) for i in range(n)]
    sn=[iv.sin(2*iv.pi*i/n) for i in range(n)]
    def derivative(c,k):
        m=(len(c)-1)//2
        return [sum(j*(-sn[(j*k)%n]*c[j,a]+cs[(j*k)%n]*c[m+j,a]) for j in range(1,m+1)) for a in range(3)]
    receipts=[]
    for t in (0,1):
        tt=t*(n//6)
        samples=[]
        for k in range(n):
            ell=(k-tt)%n
            radial=8*b*sn[(3*ell)%n]
            x,y,z=derivative(org,ell)
            a=radial*cs[k]-radius*sn[k]+cs[tt]*x-sn[tt]*y
            b0=radial*sn[k]+radius*cs[k]+sn[tt]*x+cs[tt]*y
            for pair in more:
                dx,dy,dz=derivative(pair[t],k)
                a+=dx;b0+=dy;z+=dz
            samples.append((a*a+b0*b0+z*z)/target-1)
        peak=max(float(abs(q).b) for q in samples)
        H=iv.mpf(max(abs(q).b for q in samples))/(1-(iv.pi*2*highest/n)**2/2)
        if float(H.b)>=.5:
            raise ArithmeticError('choose a better Taylor center')
        # For |h|<1, every Taylor coefficient of sqrt(1+h) has
        # modulus <=1. Both the true average and sampled average have
        # that tail, while the degree-p polynomial averages are equal.
        tail=H**(degree+1)/(1-H)
        mean=sum(iv.sqrt(1+q) for q in samples)/n+iv.mpf([-1,1])*2*tail
        debt=mean**2-1
        lower=max(0.,float(debt.a),-float(debt.b))
        receipts.append(dict(phase=t,grid_peak=peak,
            uniform_G_upper=float(H.b)*(1+1e-14),normalized_circumference=[float(mean.a)-1e-14,float(mean.b)+1e-14],
            circumference_constraint_lower=max(0.,lower-1e-14)))
    return dict(stage='actual-equator-circumference-reparametrization-constraint',
                physical=A.IDS[len(files)-1][2] if files else A.IDS[0][0],
                g=A.G,n=n,degree=degree,max_angular_mode=highest,phases=receipts)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('exterior',type=Path);p.add_argument('overlays',nargs='*',type=Path)
    a=p.parse_args();print(json.dumps(compute(a.exterior,a.overlays)))
