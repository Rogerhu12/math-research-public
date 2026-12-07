"""Signed nodal and zero-nodal residual measurements in the R570 splitting."""
import numpy as np
from scipy.linalg import solve_banded
from math import fsum, sqrt

class SplitResidual:
    def __init__(self,grid,j):
        self.grid=grid
        self.nu=np.where(j,.5,1.)
        self.om=1+9*j*j
        self.node=np.zeros((len(grid),len(j)))
        self.node_error=np.zeros_like(self.node)
        self.count=np.zeros(len(grid)-1,dtype=int)
        self.weak2=0.
        self.zero_parts=[]
        self.legendre={}
        self.last=-1
        self.origin=self.prefix=self.radius=None

    def add_piece(self,b,p,q,first,last,ix,tx):
        n=len(first);np.add.at(self.count,ix,1)
        if self.count.max()>512:raise ValueError('unpaid accumulation count')
        h=last-first;parent_h=(self.grid[ix+1]-self.grid[ix])[:,None]
        # Radii in the true two fluxes are bounded against the material
        # quadratic test norm, independently of the mesh length.
        pe=np.asarray(p.e)[:,:,0];qe=np.asarray(q.e)[:,:,0]
        weak=np.sum(pe*pe/self.nu + qe*qe/(self.nu*self.om),axis=1)
        self.weak2+=fsum(h*weak)*(1+2e-11)+1e-230
        P=b.Ball(p.c);Q=b.Ball(q.c)
        aveP,errP=b.average(P);aveQ,errQ=b.average(Q)
        qr,er=b.average(b.times(b.extend(tx),Q))
        P0=aveP[:,:,0]/parent_h;Q0=aveQ[:,:,0];Q1=qr[:,:,0]
        left=-P0+Q0-Q1;right=P0+Q1
        ab=h[:,None]*(abs(P0)+abs(Q0)+abs(Q1))
        dr=h[:,None]*(errP[:,:,0]/parent_h+errQ[:,:,0]+er[:,:,0])+4e-12*ab+1e-240
        for r,off in [(left,0),(right,1)]:
            np.add.at(self.node,ix+off,h[:,None]*r)
            np.add.at(self.node_error,ix+off,dr)
        primitive=b.primitive_from_left(Q,b.extend(b.scale(b.box(np.nextafter(h,-np.inf),np.nextafter(h,np.inf)),.5)))
        R=b.plus(P,primitive,-1)
        R.e=np.broadcast_to(R.e,R.c[0].shape).copy()
        for i in range(n):
            if self.last!=ix[i]:
                self.last=ix[i]
                self.prefix=np.zeros_like(Q0[i]);self.radius=self.prefix.copy()
                self.origin=sum(((-1)**k)*v[i,:,0] for k,v in enumerate(P.c))
            old=R.c[0][i,:,0].copy();R.c[0][i,:,0]-=self.origin+self.prefix
            R.e[i,:,0]+=self.radius+2e-12*(abs(old)+abs(self.origin)+abs(self.prefix))+1e-240
            step=Q0[i]*h[i]
            self.radius+=h[i]*errQ[i,:,0]+2e-12*(abs(self.prefix)+abs(step))+1e-240
            self.prefix+=step
        # Center EACH parent primitive by its (arbitrary dyadic) weighted
        # average. Orthogonality on each subcell computes its oscillation.
        arr=np.stack([v[:,:,0] for v in R.c])
        degree=len(arr)-1
        if degree not in self.legendre:
            from fractions import Fraction
            # x^k = sum_d T[d,k] P_d(x); exact coefficients; convert each once.
            T=np.zeros((degree+1,degree+1))
            def doublefac(n):
                ans=1
                while n>0:ans*=n;n-=2
                return ans
            from math import factorial
            for k in range(degree+1):
                for d in range(k%2,k+1,2):
                    T[d,k]=float(Fraction((2*d+1)*factorial(k),doublefac(k-d)*doublefac(k+d+1)))
            self.legendre[degree]=T
        coeff=np.einsum('ab,bnm->anm',self.legendre[degree],arr,optimize=False)
        var=np.sum(coeff[1:]**2/np.arange(3,2*degree+2,2)[:,None,None],axis=0)
        er=R.e[:,:,0]+2e-12*np.sum(abs(arr),axis=0)+1e-240
        self.zero_parts.append((ix.copy(),h,coeff[0],var,er))

    def finish(self,south,north):
        self.node[0]+=south;self.node[-1]+=north
        self.node_error[0]+=2e-12*(abs(self.node[0])+abs(south))+1e-240
        self.node_error[-1]+=2e-12*(abs(self.node[-1])+abs(north))+1e-240
        h=np.diff(self.grid);delta=omega=0.
        for j,(nu,om) in enumerate(zip(self.nu,self.om)):
            diagonal=np.zeros(len(h)+1);main=nu/h+nu*h*om/3;offdiag=-nu/h+nu*h*om/6
            diagonal[:-1]+=main;diagonal[1:]+=main
            band=np.zeros((3,len(diagonal)));band[1]=diagonal;band[0,1:]=offdiag;band[2,:-1]=offdiag
            v=solve_banded((1,1),band,self.node[:,j],check_finite=True)
            dv=np.diff(v);avg=(v[:-1]+v[1:])/2
            omega+=fsum(nu*(dv*dv/h+om*h*(avg*avg+dv*dv/12)))*(1+2e-11)+1e-240
            dl=-nu*dv/h + nu*om*h*(v[:-1]/3+v[1:]/6)
            dr= nu*dv/h + nu*om*h*(v[:-1]/6+v[1:]/3)
            diff=self.node[:,j].copy();diff[:-1]-=dl;diff[1:]-=dr
            sums=abs(self.node[:,j]);sums[:-1]+=nu*abs(dv)/h+nu*om*h*(abs(v[:-1])/3+abs(v[1:])/6)
            sums[1:]+=nu*abs(dv)/h+nu*om*h*(abs(v[:-1])/6+abs(v[1:])/3)
            delta+=fsum((abs(diff)+self.node_error[:,j]*(1+2e-11)+2e-12*sums+1e-240)**2)*(1+2e-11)
        err=sqrt(self.weak2)*(1+2e-11)+1e-220
        nodal=(sqrt(omega)+sqrt(delta/.00003203295)+err)*(1+2e-11)
        av=np.zeros_like(self.node[:-1])
        for ix,hp,mid,var,er in self.zero_parts:
            np.add.at(av,ix,hp[:,None]*mid)
        av/=h[:,None]
        z2=zr=0.
        for ix,hp,mid,var,er in self.zero_parts:
            p=np.sum(((mid-av[ix])**2+var)/self.nu,axis=1)
            e=np.sum((er+2e-12*(abs(mid)+abs(av[ix])))**2/self.nu,axis=1)
            z2+=fsum(hp*p)*(1+2e-11)+1e-240
            zr+=fsum(hp*e)*(1+2e-11)+1e-240
        zero=(sqrt(z2)+sqrt(zr)+1.000126*err)*(1+2e-11)
        return nodal,zero


def install_split(upstream):
    # Invoked on the physical validation function after the existing signed
    # load/port specialization, preserving both endpoint and metric terms.
    def replace_once(a,b):
        nonlocal upstream
        if upstream.count(a)!=1:raise ValueError(a)
        upstream=upstream.replace(a,b)
    replace_once('    constant=np.zeros((N,e));','    splitting=SplitResidual(grid,j)\n    constant=np.zeros((N,e));')
    replace_once('q=b.plus(q,vol,-1);value_err[ix]=q.e[:,:,0]', 'q=b.plus(q,vol,-1);value_err[ix]=q.e[:,:,0]\n        splitting.add_piece(b,p,q,L[ix],R[ix],i,tx)')
    replace_once('    M=(curr+aS+aN)/T', '    split_n,split_z=splitting.finish(aS,aN)\n    M=(curr+aS+aN)/T')
    replace_once('    deltaU=norms(', '''    lift=(1+(1.000126*.33708)**2+2*.01584*.33708)**.5
    rnode=math.hypot(split_n+edge+extra+3.326e-15,gauge)*(1+2e-11)
    rzero=(split_z+1.000126*4.283e-8*abs(raw[-2]))*(1+2e-11)
    liftEstimate=(lift*(rnode+.33708*rzero)/.00004007938+1.000126*rzero/.0919088)*(1+2e-11)
    deltaU=norms(''')
    replace_once('    return {"trialProductIntegrated":','    return {"splitNodal":rnode,"splitZero":rzero,"liftEstimate":liftEstimate,"trialProductIntegrated":')
    return upstream

from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import re
import subprocess
import sys
from json import loads
notes=Path(__file__).resolve().parent
dest=Path(sys.argv[1]).resolve()
stage=sys.argv[2]
base="2026-12-07-e68bc6c3-R565-sixteen-negative-particular.py"
def read(name,blob):
    b=(notes/name).read_bytes()
    if hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()!=blob:raise ValueError(name)
    return b.decode()
def change(s,a,b):
    if a not in s:raise ValueError('missing original '+a)
    return s.replace(a,b)

def sharpen(s):
    # The operator uses degree 3 instead of 2 and the load degree 8 instead of
    # 6. The two metric profiles now occupy columns 3..7 and 8..12.
    for a,b in [
        ("range(3)],b.extend(tm),whole[:,:,:,3]","range(4)],b.extend(tm),whole[:,:,:,4]"),
        ("range(3)],b.extend(tm),cl[:,6,None,None]","range(4)],b.extend(tm),cl[:,7,None,None]"),
        ("cl[:,7+k,None,None]","cl[:,8+k,None,None]"),
        ("range(3)],b.extend(tm),cl[:,10,None,None]","range(4)],b.extend(tm),cl[:,12,None,None]"),
        ("range(7)],b.extend(tm),F[:,:,7,None]","range(9)],b.extend(tm),F[:,:,9,None]")]:
        s=change(s,a,b)
    return install_split(s)

if stage=="stream":
    load="2026-12-07-e68bc6c3-R487-specific-material-load-stream.mjs"
    coeff="2026-12-06-e68bc6c3-R487-low-schur-ritz-coefficients.mjs"
    L=change(change(read(load,"b35ddd95d6e93a7a97429b65ae5ce629a7c39f4c"),"O=6,","O=8,"),"e=8,","e=25,")
    C=change(read(coeff,"fe85d21aa95271a66d40a13633241602f254cbc0"),"O=2,M=14,half=256","O=3,M=48,half=512")
    with TemporaryDirectory() as d:
        w=Path(d);pair={load:L,coeff:C}
        for n,s in pair.items():
            (w/n).write_text(s)
            for dep in re.findall(r"from '\./([^']+)'",s):
                if dep not in pair and not (w/dep).exists():(w/dep).symlink_to(notes/dep)
        subprocess.run(['node','--max-old-space-size=5000',w/load,dest/'physical-input.v8',
            '089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb',dest],check=True)
elif stage=="validate":
    original=read(base,'5593c67c4f5848c8a2868d7505b588d41a559dfd')
    for a,b in [('8,31,4','8,49,5'),('len(fm),16,8','len(fm),25,10'),('range(8)])','range(17)])'),
        ('newton-m15.npy','newton-m24.npy'),('fn(15,head','fn(24,head'),('1987.763','28062.982'),
        ("scope = pyexec(name,src,'physical_primal')","scope = pyexec(name,sharpen(src),'physical_primal');scope['SplitResidual']=SplitResidual"),
        ("unit['trialProductIntegrated']+28062.982*unit['fullWeakResidualUpper']","unit['trialProductIntegrated']+min(unit['liftEstimate'],28062.982*unit['fullWeakResidualUpper'])"),
        ("'fullWeakError':unit['fullWeakResidualUpper']","'nodal':unit['splitNodal'],'zero':unit['splitZero'],'liftBound':unit['liftEstimate'],'fullWeakError':unit['fullWeakResidualUpper']"),
        ("28062.982*result['reducedPositiveResidualUpper']","min(result['liftEstimate'],28062.982*result['reducedPositiveResidualUpper'])"),
        ('TRUE_SIXTEEN_PARTICULAR','E25_SPLIT_SIGNED_PHYSICAL')]:
        original=change(original,a,b)
    exec(compile(original,str(notes/base),'exec'),{'__file__':str(notes/base),'__name__':'__main__','sharpen':sharpen,'SplitResidual':SplitResidual})
else:raise ValueError(stage)
