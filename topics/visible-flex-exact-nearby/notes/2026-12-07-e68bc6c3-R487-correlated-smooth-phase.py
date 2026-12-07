"""Signed physical R522 phase integrals with first-order real interval models.

The two independent normalized coordinates of each rectangle are cubic-clock
time and the Moebius angle. Their first moments vanish upon integration.
"""
import argparse
import json
import math
import hashlib
import os
import subprocess
import sys
from decimal import Decimal, localcontext
from pathlib import Path

import numpy as np

EPS = 2.0**-44
TINY = 1e-285


def pad(a):
    return EPS * a + TINY


class Field:
    """c + t*x + y*z + error, for -1 <= x,z <= 1."""
    def __init__(self, c, t=0., y=0., e=0.):
        self.c, self.t, self.y, self.e = c, t, y, e

    def variation(self):
        d = np.abs(self.t) + np.abs(self.y) + self.e
        return d + pad(d)

    def __neg__(self):
        return Field(-self.c, -self.t, -self.y, self.e)

    def __add__(self, other):
        if not isinstance(other, Field):
            other = Field(other)
        c,t,y,e = self.c+other.c, self.t+other.t, self.y+other.y, self.e+other.e
        size = abs(self.c)+abs(other.c)+abs(self.t)+abs(other.t)+abs(self.y)+abs(other.y)+e
        return Field(c,t,y,e+pad(size))

    __radd__=__add__

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        if not isinstance(other, Field):
            other=Field(other)
        a,b=self,other
        c=a.c*b.c
        t=a.t*b.c+a.c*b.t
        y=a.y*b.c+a.c*b.y
        e=abs(a.c)*b.e+abs(b.c)*a.e+a.variation()*b.variation()
        size=(abs(a.c)+a.variation())*(abs(b.c)+b.variation())
        return Field(c,t,y,e+pad(size))

    __rmul__=__mul__

    def reciprocal(self, floor):
        if np.min(abs(self.c)) < floor / 2:
            raise ArithmeticError("reciprocal center")
        c=1/self.c
        t,y=-self.t*c*c,-self.y*c*c
        d=self.variation()
        e=c*c*(self.e+d*d/floor)
        return Field(c,t,y,e+pad(abs(c)+abs(t)+abs(y)+e))

    def sqrt(self, floor):
        if np.min(self.c) < floor/2:
            raise ArithmeticError("square root center")
        c=np.sqrt(self.c)
        t,y=self.t/(2*c),self.y/(2*c)
        d=self.variation()
        e=(self.e+d*d/(np.sqrt(floor)+c)**2)/(2*c)
        return Field(c,t,y,e+pad(c+abs(t)+abs(y)+e))


def circle_table(size, maximum):
    # pi lies between these adjacent decimal bounds, from Machin's formula.
    # sin/cos of 2*pi/N use 20 Taylor terms, then complex multiplication.
    # All constants below are converted to binary64 only after 65-digit evaluation.
    with localcontext() as ctx:
        ctx.prec=70
        pi=Decimal('3.14159265358979323846264338327950288419716939937510582097494459230')
        h=2*pi/size
        re=sum((-1)**k*h**(2*k)/math.factorial(2*k) for k in range(20))
        im=sum((-1)**k*h**(2*k+1)/math.factorial(2*k+1) for k in range(20))
        x,y=Decimal(1),Decimal(0)
        cc,ss=[],[]
        for _ in range(size):
            cc.append(float(x));ss.append(float(y))
            x,y=x*re-y*im,x*im+y*re
    idx=np.arange(size)[None,:]*np.arange(maximum+1)[:,None]%size
    cos=np.asarray(cc)[idx]
    sin=np.asarray(ss)[idx]
    basis=np.empty((2*maximum+1,size))
    basis[0]=1.
    basis[1::2]=cos[1:];basis[2::2]=sin[1:]
    return basis


def read_cell(source):
    a=np.fromfile(source,'<f8',count=2)
    if not len(a):
        return None
    width,count=a
    f=[]
    for _ in range(int(count)):
        order,degree,fee=np.fromfile(source,'<f8',count=3)
        terms=2*int(degree)+1
        co=np.fromfile(source,'<f8',count=(int(order)+1)*terms).reshape(-1,terms)
        f.append((co,fee))
    assert len(f)==27
    return width,f


def project(models,basis,sub,subcount):
    size=basis.shape[1]
    rad=3.141592653589794/size
    t=(2*sub+1-subcount)/subcount
    h=1/subcount
    parsed=[]
    cols=max(model[0].shape[1] for model in models)
    stack=np.zeros((len(models)*3,cols))
    if cols>basis.shape[0]:
        raise ValueError("angular bandwidth exceeds certified table")
    for i,(coeff,fee) in enumerate(models):
        n,k=coeff.shape
        # Switch radial power series from t to t + h*x.
        a=[]
        for l in range(n):
            a.append(sum(math.comb(j,l)*t**(j-l)*h**l*coeff[j] for j in range(l,n)))
        cent=a[0];slope=a[1] if n>1 else np.zeros(k)
        j=np.arange(1,(k+1)//2)
        ang=np.zeros(k);ang[1::2]=rad*j*cent[2::2];ang[2::2]=-rad*j*cent[1::2]
        stack[3*i,:k]=cent;stack[3*i+1,:k]=slope;stack[3*i+2,:k]=ang
        cm=abs(cent[1::2])+abs(cent[2::2])
        sm=abs(slope[1::2])+abs(slope[2::2])
        remainder=fee+sum(abs(x).sum() for x in a[2:])+rad*np.dot(j,sm)+rad**2*np.dot(j*j,cm)/2
        # Each real dot contains at most k products and k additions. Direct BLAS
        # grouping or FMA obey the same bound. The input conversion and rotation
        # table contribute less than 2^-50 relative to the absolute coefficient sums.
        # Extra factor 4^n bounds all binomial basis changes and their cancellation.
        original=abs(coeff).sum()
        price=2.**-42*(1+k/32)*(4**n)*original+TINY
        parsed.append(remainder*(1+EPS)+price)
    values=(stack@basis[:cols]).reshape(len(models),3,size)
    return [Field(v[0],v[1],v[2],e) for v,e in zip(values,parsed)]


def evaluate(fields):
    W,C,M,iw2,u,v,p,a,n,dt,clock,r,jac=fields[:13]
    v=Field(v.c,v.t,v.y,v.e+8.960e-11)
    get=lambda i:fields[i:i+3]
    eta,lam=get(13),get(16)
    trials=[fields[19:23],fields[23:27]]
    # R496/R497 ReW>.6315, -C>.388 throughout the negative band.
    # The physical bridge has .998<w<1.722; in particular 1/w^2>1/3.
    w2=iw2.reciprocal(1/3)
    S=W.sqrt(.6315)
    V=S.reciprocal(.794)
    IV=W.reciprocal(.6315)
    N=n*S-M
    X=(M*M-n*n*W)*C.reciprocal(.388)
    X.e+=.00000000234/.388
    nV=n*V
    Y0=dt*C*(-w2*nV)
    YP=dt*(u*N+C*nV*p)
    YA=dt*(u*X+nV*N*p)
    Yh=2*dt*(-w2*nV*C*v-w2*N)
    Yu=dt*(N*p-C*a)
    Yk=.5*clock*C*S
    def metric(control):
        g,du,dk=control
        return Yh*g+Yu*du+Yk*dk
    raws=[Y0,metric(eta),metric(lam)]
    for z,zp,za,voleta in trials:
        g,du,dk=[a0+voleta*b0 for a0,b0 in zip(lam,eta)]
        raws.append(metric([g,du,dk])+Y0*z+YP*zp+YA*za)
    ans=[]
    for raw in raws:
        val=(-2*IV)*raw
        F=r*r*val*jac
        t=val*jac
        # The integrated degree-one model uses only the center and error, while
        # pointwise L1 bounds for density replacement include both linear parts.
        c=float(np.mean(F.c))
        e=float(np.mean(F.e))+pad(float(np.mean(abs(F.c))+np.mean(F.e)))*32
        aa=abs(t.c)+t.variation()
        bb=abs(r.c)+r.variation()
        ab=float(np.mean(aa));br=float(np.mean(aa*bb))
        ans.append([c,e,ab*(1+2e-11)+TINY,br*(1+2e-11)+TINY])
    return np.asarray(ans)


ORIGINAL_TRIALS=['661ac712a9cba9ab20891c7c0bebb89aee345c4946c4aa409ebb93aeb2bf30cc',
                 'd6e16470e0ae2458654392ad97acde042a9648d6efb0abc60e5d1b4680fcdddc']


def trial_hashes(directory):
    return [hashlib.sha256((directory/('phase-response-m%d-lambda.bin'%m)).read_bytes()).hexdigest()
            for m in (3,7)]


def select_identical_or_validate(directory,selector):
    if trial_hashes(directory)==ORIGINAL_TRIALS:
        print('Matched the original SuperLU vectors on the default target.')
        return
    flags=Path('/proc/cpuinfo').read_text()
    candidates=['Sandybridge','Haswell'] if 'avx2' in flags else ['Sandybridge']
    if 'avx512f' in flags:
        candidates+=['SkylakeX']
    if 'avx512_bf16' in flags:
        candidates+=['Cooperlake']
    for target in candidates+['Nehalem']:
        env={**os.environ,'OPENBLAS_CORETYPE':target}
        result=subprocess.run([sys.executable,str(selector),str(directory)],env=env,
                              stdout=subprocess.DEVNULL,check=False)
        if result.returncode==0 and trial_hashes(directory)==ORIGINAL_TRIALS:
            print('Matched original vectors using OpenBLAS target '+target)
            return
    subprocess.run([sys.executable,str(selector),str(directory)],stdout=subprocess.DEVNULL,check=True)
    print('Current vectors require their own complete R522 residual validation.')
    (directory/'new-trial-requires-validation').touch()


def main():
    par=argparse.ArgumentParser()
    par.add_argument('directory',type=Path)
    par.add_argument('--select',type=Path)
    par.add_argument('--angles',type=int,default=2048)
    par.add_argument('--subtime',type=int,default=2)
    args=par.parse_args()
    if args.select:
        select_identical_or_validate(args.directory,args.select)
        return
    if not (256<=args.angles<=16384 and args.subtime in (1,2,4,8)):
        raise ValueError('verified arithmetic range')
    idx=json.loads((args.directory/'correlated-phase-index.json').read_text())
    basis=circle_table(args.angles,512)
    total=np.zeros((5,4));acum=np.zeros_like(total);widthsum=0;cells=0
    with (args.directory/'correlated-phase.bin').open('rb') as src:
        while True:
            data=read_cell(src)
            if data is None:break
            width,models=data
            for k in range(args.subtime):
                a=(width/args.subtime)*evaluate(project(models,basis,k,args.subtime))
                total+=a;acum+=abs(a)
            widthsum+=width;cells+=1
            if not cells%1000:
                print("PHASE_PROGRESS",cells,total[3:,:2].tolist(),flush=True)
    if cells!=idx['cells'] or abs(widthsum-1)>1e-10:
        raise ValueError('clock cover')
    error=1e-10*acum.sum(axis=1)+1e-10
    # R522's uncovered clock gaps cost less than 1e-20 for all five rows.
    # The final column also pays the full H1 trial uncertainty only for m3,m7.
    if trial_hashes(args.directory)!=idx['trialIds']:
        raise ValueError('phase field and selected vector identities disagree')
    if idx['trialIds']==ORIGINAL_TRIALS:
        h1=[2.943888,1.766030]
    else:
        rows=[json.loads(s.partition(' ')[2]) for s in (args.directory/'revalidated-phase-responses.txt').read_text().splitlines()
              if s.startswith('CERTIFIED_LOCKED_PHYSICAL_RESPONSE ')]
        if len(rows)!=2 or [r['m'] for r in rows]!=[3,7] or any(r['state']!=idx['state'] for r in rows):
            raise ValueError('new R522 vectors lack their own true whole-radial validation')
        h1=[r['fullRadialResponseH1Error'] for r in rows]
    costs=np.asarray([0.,0.,0.,*h1])*2.266145
    delta=.005131
    out={}
    for i,(name,row) in enumerate(zip(['constant','eta','lambda','lambda3','lambda7'],total)):
        c,e,ab,br=row
        density=2*delta*br+delta*delta*ab
        fee=e+density+error[i]+1e-20
        out[name]=dict(center=c,quadratureError=e,densityCost=density,absolutePhysical=ab,
                       trial=[c-fee,c+fee],complete=[c-fee-costs[i],c+fee+costs[i]])
    print('CORRELATED_PHASE '+json.dumps(dict(identity=idx,angles=args.angles,subtime=args.subtime,prices=out),allow_nan=False))


if __name__=='__main__':
    main()
