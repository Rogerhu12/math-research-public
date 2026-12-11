"""A smooth registered shoulder on the safe four-turn collar, with adjustable polar height."""
from functools import lru_cache
import inspect
import json
import os
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
import physical_word as old
import wide_saddles as wide

TAU=2*np.pi
COLLAR=.002
TAG=os.environ['SMOOTH_PORT']
SHORT_PATH=TAG!='high'
K0=wide.K0
R0=wide.R0
EZ=wide.EZ
norm=old.norm


def height(t):
    if not SHORT_PATH:return 4.35+.77*t
    _,h,_,_,B,S,_,_,_,_,M,*_=old.turns.constants(float(t),0)
    return 1.22+h*(S/np.sqrt(2)+1.044)+(M-np.sin(B))


@lru_cache(maxsize=40)
def tangent_spectrum(t):
    n=2048
    k=np.arange(385)
    q=TAU*np.arange(n)/n
    E=old.ring(t,old.HC*q,1.04)[1]
    coef=np.fft.rfft(E,axis=0)[k]/n
    coef[1:]*=2
    return k,coef


def extension(t,s,q,h,hp,hpp):
    # Genuine periodic trigonometric field, with a heat scale proportional to physical s.
    k,A=tangent_spectrum(float(t))
    freq=(k/old.HC)**2
    scale=.7
    D=np.exp(-scale*s[:,None]**2*freq)
    Ds=-2*scale*s[:,None]*freq*D
    Dss=(4*scale**2*s[:,None]**2*freq**2-2*scale*freq)*D
    exp=np.exp(1j*k[:,None]*q[None])
    def calc(rad,d):
        m=exp*(1j*k[:,None])**d
        return np.stack([np.real((rad*A[None,:,c])@m) for c in range(3)],axis=-1)
    C,Cq,Cqq=calc(D,0),calc(D,1),calc(D,2)
    Cs,Csq,Css=calc(Ds,0),calc(Ds,1),calc(Dss,0)
    v=(s-h)[:,None,None];vp=(1-hp)[:,None,None];vpp=-hpp[:,None,None]
    return np.stack([v*C,vp*C+v*Cs,v*Cq,vpp*C+2*vp*Cs+v*Css,vp*Cq+v*Csq,v*Cqq])


def make_base():
    src=inspect.getsource(old.substrate)
    for before,after in [
        ('.065*np.tanh(s/.065)','COLLAR*np.tanh(s/COLLAR)'),
        ('(h/.065)**2','(h/COLLAR)**2'),
        ('/.065**2','/COLLAR**2'),
        ('O=np.asarray(belt).transpose(1,0,2,3)',
         'O=np.asarray(belt).transpose(1,0,2,3)+extension(t,s,q,h,hp,hpp)'),
        ('1-.5*R0*R0','1-K0*R0*R0'),
        ('.5*R0/(1-.5*R0**2)**2','K0*R0/(1-K0*R0**2)**2'),
        ('a=.65+.12*(1-t if par else t);bb=-.5/a','a=1/8+(2/9-1/8)*t;bb=-K0/a'),
        ('f=.5+a*a','f=K0+a*a')]:
        assert src.count(before)==1,before
        src=src.replace(before,after)
    env=dict(vars(old));env.update(R0=R0,K0=K0,COLLAR=COLLAR,extension=extension)
    exec(src,env)
    return env['substrate']
substrate=make_base()


def install():
    src=inspect.getsource(wide.Rolling.__init__)
    import textwrap
    src=textwrap.dedent(src)
    assert src.count('4.35+.77*t')==1
    ns=dict(vars(wide));ns['height']=height
    exec(src.replace('4.35+.77*t','height(t)'),ns)
    wide.Rolling.__init__=ns['__init__']
    src=textwrap.dedent(inspect.getsource(wide.Problem.state))
    assert src.count('4.35+.77*self.ts[i]')==1 and src.count('scale=.8')==1
    src=src.replace('4.35+.77*self.ts[i]','height(self.ts[i])')
    src=src.replace('scale=.8','scale=5*np.sqrt(len(A))')
    ns=dict(vars(wide));ns['height']=height
    exec(src,ns)
    wide.Problem.state=ns['state'];wide.substrate=substrate


def jets(t,s,q,L):
    B,I,Z=substrate(t,np.asarray(s),np.remainder(np.asarray(q),TAU),L,height(t),0,0)
    return (B+I+height(t)*Z).reshape(6,len(s),len(q),3)


def audit(L):
    # All s use 1.04 <= Y <= 1.042, so every sector seam stays strictly inside a flat panel.
    # Compare the actual analytic two-jets on both sides in addition to that exact bound.
    sr=np.unique(np.r_[np.linspace(0,L,27),[.0005,.001,.002,.004,.008,.016],L-np.array([.001,.01])])
    q=np.arange(4)*np.pi/2
    side=np.zeros(6);finite=np.zeros(5)
    for t in (0.,.25,.5,.75,1.):
        h=2.e-7
        fr=jets(t,sr,q+h,L);fl=jets(t,sr,q-h,L);fc=jets(t,sr,q,L)
        side=np.maximum(side,np.max(norm(fr-fl)/(1+norm(fc)),axis=(1,2)))
        si=np.array([.0006,.0018,.005,.015,.2,.63*L,L-.001])
        qa=q+.043
        g=jets(t,si,qa,L)
        sp=jets(t,si+h,qa,L);sm=jets(t,si-h,qa,L)
        qp=jets(t,si,qa+h,L);qm=jets(t,si,qa-h,L)
        n=[(sp[0]-sm[0])/(2*h),(qp[0]-qm[0])/(2*h),(sp[1]-sm[1])/(2*h),
           (qp[1]-qm[1])/(2*h),(qp[2]-qm[2])/(2*h)]
        finite=np.maximum(finite,np.array([np.max(norm(z-g[j])/(1+norm(g[j]))) for j,z in enumerate(n,1)]))
    print('SAFE_SECTOR_JETS',side.tolist(),'FINITE_JETS',finite.tolist(),'Y_RANGE',[1.04,1.042],flush=True)
    assert max(side)<.005 and max(finite)<.005,(side,finite)
    return side.tolist(),finite.tolist()


def transfer(x,nold,mold,nnew,mnew,ntime):
    u=np.linspace(0,1,4*nnew+9)
    def matrix(n):
        i=np.minimum((u*n).astype(int),n-1)
        A=np.zeros((len(u),n+3))
        A[np.arange(len(u))[:,None],i[:,None]+np.arange(4)]=old.cubic(n*u-i)[0]
        return A
    lift=np.linalg.lstsq(matrix(nnew),matrix(nold),rcond=None)[0]
    assert np.max(abs(matrix(nnew)@lift-matrix(nold)))<1.e-10
    blocks=[];off=0
    for j in range(3):
        extra=int(j==2);on=2*mold+extra;nn=2*mnew+extra
        sub=x[:,off:off+(nold+3)*on].reshape(len(x),nold+3,on);off+=(nold+3)*on
        new=np.zeros((len(x),nnew+3,nn))
        pre=np.einsum('ab,tbc->tac',lift,sub)
        new[:,:,0:extra+mold]=pre[:,:,0:extra+mold]
        new[:,:,extra+mnew:extra+mnew+mold]=pre[:,:,extra+mold:]
        blocks.append(new.reshape(len(x),-1))
    blocks.append(x[:,-1:])
    a=np.concatenate(blocks,axis=1)
    return CubicSpline(np.linspace(0,1,len(x)),a,axis=0,bc_type='natural')(np.linspace(0,1,ntime))


def main():
    install()
    L,wroll,wcurv={'high':(5.2,.45,.29),'low_short':(4.6,.45,.29),
                   'low_middle':(5.2,.45,.29),'low_long':(6.0,.45,.29)}[TAG]
    side,fd=audit(L)
    x=None;reports=[];arrays={}
    for level,(nr,nm,nt,ns,nq,tt,it) in enumerate([(6,3,5,15,32,5,14),(12,5,9,25,64,9,22)]):
        def build(ns,nq,tt,micro):
            s=np.unique(np.r_[np.linspace(0,L,ns),micro])
            return wide.Problem(L,nr,nm,nt,np.linspace(0,1,tt),s,TAU*np.arange(nq)/nq,wroll,wcurv)
        p=build(ns,nq,tt,[.001,.004,.012,.035,.09])
        if x is None:x=np.zeros((nt,p.nc))
        else:x=transfer(x,6,3,nr,nm,nt)
        x,history=p.fit(x,it)
        fine=build(2*ns-1,2*nq,2*tt-1,[.0004,.0012,.002,.003,.006,.009,.017,.024,.057])
        a=fine.check(x);a.update(level=level,L=L,height0=height(0),terminal_height=height(1),
                                 max_collard_Y=1.042,seam_two_jets=side,derivative_check=fd)
        print('SMOOTH_PORT_RETURN',json.dumps(a,allow_nan=False),flush=True)
        a['steps']=history;reports.append(a);arrays['x'+str(level)]=x.copy()
        np.savez_compressed('smooth_port.npz',**arrays)
        Path('smooth_port.json').write_text(json.dumps(reports,allow_nan=False)+'\n')
if __name__=='__main__':main()
