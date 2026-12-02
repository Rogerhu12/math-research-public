"""One-sided third/fourth/fifth-height traces at every actual finite material phase."""
from functools import lru_cache
import argparse
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from accurate_shell import AccurateShell
from cuff_velocity_traces import Trace
from phase_kinematics import spin
from reference_audit import dot,rot
from window_fixed_fit import angular

class CuffRegistration:
    def __init__(self,tr,side):
        u=tr.uniform;v=tr.physical(side,u);c1=v[1];S=np.linalg.norm(c1,axis=1);a=S.mean()
        v3,v4=[dot(c1,p[1])/S for p in v[4][:2]]
        f=np.stack((S/a,v3/a-S*v3.mean()/a**2,v4/a-S*v4.mean()/a**2))
        n=len(u);self.k=np.arange(1,n//2+1);w=np.full(len(self.k),2.);w[-1]=1
        self.fc=np.fft.rfft(f,axis=1)[:,1:]*w/n;self.ip=self.fc/(1j*self.k)
    def vals(self,u):
        z=np.exp(1j*self.k[:,None]*u);p=(self.ip@(z-1)).real;q=(self.fc[0]@z).real
        return u+p[0],1+q,((1j*self.k*self.fc[0])@z).real,p[1],p[2]
    def shift(self,u,h):
        a=self.vals(u);q=u+h
        for j in range(5):
            v=self.vals(q);dx=(v[0]-a[0]-h)/v[1];q-=dx
            if abs(dx).max()<4e-15:break
        b=self.vals(q);qu=a[1]/b[1];quu=(a[2]-b[2]*qu**2)/b[1]
        return q,qu,quu,(a[3]-b[3])/b[1],(a[4]-b[4])/b[1],float(abs(b[0]-a[0]-h).max())

class PhaseSource:
    def __init__(self,tr,h):
        self.tr=tr;self.h=h;self.order=tr.order
        self.cuff=[CuffRegistration(tr,k) for k in (0,1)]
        self.spectra={}
    def values(self,side,u):
        if self.h==0:return np.zeros((len(u),3,3))
        tr=self.tr;q,qu,quu,q3,q4,e=self.cuff[side].shift(u,self.h)
        a=tr.physical(side,u);b=tr.physical(side,q);r=q-u
        C1=spin(b[1],r);C2=spin(b[2],r);ex=lambda v:v[:,None]
        dC=C1*ex(qu);ddC=C2*ex(qu*qu)+C1*ex(quu)
        mat=np.stack((dC[:,:2],ddC[:,:2]),axis=1);base=[];target=[]
        for k,qj in enumerate((q3,q4)):
            A=a[5][k][0];rb=spin(b[5][k][0],r)
            B=rb+C1*ex(qj);rhs=np.stack((dot(a[1],A),dot(a[2],A)),axis=1)
            need=np.empty_like(B);need[:,:2]=np.linalg.solve(mat,rhs[:,:,None])[:,:,0];need[:,2]=A[:,2]
            target.append(need);base.append(B)
        d5=np.zeros_like(C1)
        az=a[5][2][0][:,2];bz=b[5][2][0][:,2]
        # The unneeded, angle-constant meridian-height fifth derivative cancels at the two angles.
        d5[:,2]=az-bz+3*(dot(a[5][0][0],a[5][0][0])-dot(target[0],target[0]))/a[6]
        return np.stack((target[0]-base[0],target[1]-base[1],d5),axis=1)
    def eval(self,side,u,du=0):
        if not du:return self.values(side,u)
        if side not in self.spectra:self.spectra[side]=np.fft.fft(self.values(side,self.tr.uniform),axis=0)/self.order
        k=np.fft.fftfreq(self.order,1/self.order);k[self.order//2]=0;ph=np.exp(1j*u[:,None]*k);coef=self.spectra[side].reshape(self.order,-1)
        d=(ph@((1j*k)[:,None]*coef)).real.reshape(len(u),3,3);x=self.values(side,u)
        if du==1:return d+rot(x)
        return (ph@(-(k*k)[:,None]*coef)).real.reshape(len(u),3,3)+2*rot(d)+rot(rot(x))

def run(a):
    shell=AccurateShell(a.source,a.parent);tr=Trace(shell,a.order)
    u=(np.arange(83)+.19)*2*np.pi/83;raw=np.load(a.position);tc=raw['coeff']
    knots=np.r_[np.zeros(6),np.arange(1,48)/48,np.ones(6)];desc,wa=angular(u,8)
    test=[.0,.125,.25,.375,.5,.625,.75,.875,1.]
    src={s:PhaseSource(tr,s*np.pi/3) for s in test}
    for side in (0,1):
        vals={s:src[s].values(side,u) for s in test}
        c1=2*vals[.5]-.5*vals[1.];c2=vals[1.]
        for s in test[1:]:
            coeff=2*s*(1-s)*tc[0]+s*s*tc[1]
            sp=BSpline(knots,np.pad(coeff,((3,3),(0,0))),5)
            required=vals[s];old=[]
            for j in (3,4,5):
                v=np.einsum('k,ukc->uc',sp(float(side),nu=j)*(1-2*side)**j,wa[0],optimize=True)
                if j==5:v[:,:2]=0.
                old.append(v)
            norms=lambda x:np.max(np.linalg.norm(x,axis=2),axis=0).tolist()
            quadratic=2*s*(1-s)*c1+s*s*c2
            print('trace',side,s,'baseline',norms(required),'old2001',norms(np.stack(old,axis=1)-required),
                  'time_nonquadratic',norms(quadratic-required),flush=True)
        eps=1e-5;plus=PhaseSource(tr,eps).values(side,u);minus=PhaseSource(tr,-eps).values(side,u)
        sec=(plus-minus)/(2*eps);first=tr.coefficients(side,u)
        print('h0 derivative relative',side,norms(sec-first),np.array(norms(sec-first))/np.maximum(1,norms(first)),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--parent',type=Path,required=True);p.add_argument('--position',type=Path,default='moving01.npz')
    p.add_argument('--order',type=int,default=1536);run(p.parse_args())
