"""Invert the computed harmonic disk and measure both signs of the full rigid-motion witness."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.spatial import cKDTree
import r940_price_the_actual_outward_world_with_free_harmonic_disk_coordinates_and_differentiate_its_area_moments as disk
import r940_continue_the_actual_finite_high_excess_annulus_with_a_free_pose_and_its_own_diameter as free
import r940_bend_the_actual_high_excess_annulus_at_finite_amplitude_and_fit_all_three_metric_entries_on_its_world as core


class Inverse:
    def __init__(self,mesh,count,m,cor):
        self.m=m;self.trace=cor.reshape(-1,m);self.h=2*np.pi/m
        self.rad=np.r_[.02,.02+np.cumsum(4*mesh[2][:count-m:m]/self.h)]
        modes=np.arange(-24*m,24*m+1);self.k=modes
        self.cf=np.fft.fft(self.trace[0])[modes%m]/m*np.sinc(modes/m)**2
        R,T=np.meshgrid(np.r_[0.,.006,.013,self.rad],self.h*np.arange(m),indexing='ij')
        self.x=R.ravel()*np.exp(1j*T.ravel());z=self.at(self.x)[0]
        self.tree=cKDTree(np.c_[z.real,z.imag])
    def at(self,x):
        r=abs(x);t=np.angle(x)%(2*np.pi)
        z=np.zeros(len(x),complex);zx=z.copy();zy=z.copy()
        i=np.flatnonzero(r>=.02)
        if len(i):
            k=np.clip(np.searchsorted(self.rad,r[i],side='right')-1,0,len(self.rad)-2)
            j=np.floor(t[i]/self.h).astype(int)%self.m;nextj=(j+1)%self.m
            dur=self.rad[k+1]-self.rad[k];rr=(r[i]-self.rad[k])/dur
            u=t[i]/self.h-np.floor(t[i]/self.h)
            a=self.trace[k,j];b=self.trace[k,nextj];c=self.trace[k+1,j];d=self.trace[k+1,nextj]
            z[i]=x[i]+(1-rr)*((1-u)*a+u*b)+rr*((1-u)*c+u*d)
            ur=((1-u)*(c-a)+u*(d-b))/dur
            ut=((1-rr)*(b-a)+rr*(d-c))/(self.h*r[i])
            cs=x[i].real/r[i];sn=x[i].imag/r[i]
            zx[i]=1+cs*ur-sn*ut;zy[i]=1j+sn*ur+cs*ut
        small=np.flatnonzero(r<.02)
        for start in range(0,len(small),32):
            i=small[start:start+32]
            a=x[i,None]/.02
            positive=self.k>0;negative=self.k<0
            z[i]=x[i]+self.cf[self.k==0][0]
            zx[i]=1;zy[i]=1j
            for test,w,sgn in [(positive,a,1),(negative,a.conj(),-1)]:
                k=abs(self.k[test]);c=self.cf[test]
                z[i]+=(w**k)@c
                d=(w**(k-1))@(c*k/.02);zx[i]+=d;zy[i]+=1j*sgn*d
        return z,zx,zy
    def __call__(self,target):
        _,j=self.tree.query(np.c_[target.real,target.imag]);x=self.x[j].copy()
        for _ in range(36):
            z,dx,dy=self.at(x);e=target-z;old=abs(e)
            if old.max()<1.e-10:break
            det=(dx.conj()*dy).imag
            if np.any(abs(det)<1.e-10):raise ArithmeticError('harmonic inverse derivative')
            step=((e.conj()*dy).imag+1j*(dx.conj()*e).imag)/det
            pending=np.flatnonzero(old>1.e-11)
            for line in range(16):
                if not len(pending):break
                trial=x[pending]+(.65**line)*step[pending]
                ok=(abs(trial)<=1.+1.e-11)&(abs(self.at(trial)[0]-target[pending])<old[pending])
                x[pending[ok]]=trial[ok];pending=pending[~ok]
        err=abs(target-self.at(x)[0]).max()
        if err>2.e-8:raise ArithmeticError('actual inverse residual '+str(err))
        return x,err


def position(ref,raw,cfg,x):
    r,t=abs(x),np.angle(x)
    out=[]
    for a in range(0,len(r),2000):
        s=slice(a,a+2000)
        w=free.World(ref,r[s],t[s],cfg)
        F=w.evaluate(raw['pose'],raw['coefficients'])
        old=core.make_columns(ref,r[s],t[s],16,6)
        out.append(F[:,0]+core.delta(F,old,raw['base_coefficients'])[:,0])
    return np.concatenate(out)


def compensate(X,phase):
    F=X.copy();c,s=np.cos(phase),np.sin(phase)
    F[:,0]=c*X[:,0]+s*X[:,2];F[:,2]=-s*X[:,0]+c*X[:,2]
    return F


def mirror(X):
    Y=X.copy();Y[:,1]=-.81-Y[:,1]
    return Y


def align(X,Y,ids,w,sign):
    x=X[ids];y=Y[ids];cx=w@x;cy=w@y
    M=(x-cx).T@(w[:,None]*(y-cy))
    U,_,V=np.linalg.svd(M)
    mult=sign*np.linalg.det(U@V)
    A=U@np.diag([1.,1.,mult])@V
    t=cy-cx@A
    d=np.sum((x@A+t-y)**2,axis=1)
    return np.dot(w,d),A,t


def lower(X,Y,sign,seeds):
    ids=np.unique(seeds);w=np.ones(len(ids))/len(ids)
    best=(0.,ids.copy(),w.copy())
    for _ in range(125):
        val,A,t=align(X,Y,ids,w,sign)
        if val>best[0]:best=val,ids.copy(),w.copy()
        residual=np.linalg.norm(X@A+t-Y,axis=1)**2
        j=int(residual.argmax())
        if residual[j]-val<1.e-9:break
        if j not in ids:
            ids=np.r_[ids,j];w=np.r_[w,0.]
        k=int(np.flatnonzero(ids==j)[0])
        def weights(a):
            v=(1-a)*w;v[k]+=a;return v
        line=minimize_scalar(lambda a:-align(X,Y,ids,weights(a),sign)[0],bounds=(0.,.65),
                             method='bounded',options={'xatol':1.e-9})
        if -line.fun<=val+1.e-12:break
        w=weights(line.x)
    return float(np.sqrt(best[0])),best[1],best[2]


def main():
    cp,refp,wp,out=map(Path,sys.argv[1:]);cfg=json.loads(cp.read_text());out.mkdir(exist_ok=True)
    if hashlib.sha256(wp.read_bytes()).hexdigest()!=cfg['world_sha']:raise ValueError('physical state')
    ref=disk.FastProfile(refp,cfg['reference_parameters']);raw=np.load(wp)
    eta=1/64;records=[]
    for n,m in cfg['mark_meshes']:
        mesh,N=disk.polar_mesh(ref,n,m);F=disk.actual(ref,cfg,raw,*mesh[:2])
        _,v=disk.functional(mesh,N,m,disk.inner_disk(m),F,False,return_solution=True)
        inverse=Inverse(mesh,N,m,v)
        rs=np.unique(np.r_[np.geomspace(.0004,.15,30),np.linspace(.04,.985,48)])
        M=cfg['mark_angles'];t=np.arange(M)*2*np.pi/M
        q=(rs[:,None]*np.exp(1j*t)).ravel();sx,er=inverse(q);zz,er2=inverse(q*np.exp(1j*(np.pi+eta)))
        X=position(ref,raw,cfg,sx)
        half=np.roll(X.reshape(len(rs),M,3),-M//2,axis=1).reshape(-1,3)
        Y=compensate(half,np.pi);Z=compensate(position(ref,raw,cfg,zz),np.pi+eta)
        center=np.linalg.norm(X.reshape(len(rs),M,3).mean(axis=1)[:,::2],axis=1)
        bary=np.linalg.norm((X[:,::2]+half[:,::2])/2,axis=1)
        S,_,As,_=core.shell(48);S=S[np.abs(S[:,1]+.405)<1.e-7]
        if len(S)<4:
            T=np.arange(48)*2*np.pi/48;S=np.stack((As*np.cos(T),np.full(48,-.405),As*np.sin(T)),axis=1)
        xx=np.vstack((X,mirror(X),S));yy=np.vstack((Y,mirror(Z),S))
        ii=int(np.argmax(bary));k=ii//M*M+(ii+M//2)%M
        anchors=np.r_[2*len(X)+np.arange(0,len(S),max(1,len(S)//8))]
        seeds=np.r_[ii,k,ii+len(X),k+len(X),anchors,0,len(X)]
        plus,i1,w1=lower(xx,yy,1,seeds);minus,i2,w2=lower(xx,yy,-1,seeds)
        result=dict(radial=n,angles=m,material_marks=len(xx),inverse_error=float(max(er,er2)),
                    max_ring_centroid=float(center.max()),max_antipodal_centroid=float(bary.max()),
                    positive_witness=plus,negative_witness=minus,
                    threshold_diameter=min(plus,minus)/.3)
        print('ACTUAL_HARMONIC_ORBIT_AND_BOTH_SIGNED_RIGID_WITNESSES',json.dumps(result),flush=True)
        records.append(result)
        np.savez_compressed(out/'actual-harmonic-material-orbits-and-rigid-witnesses.npz',results=json.dumps(records),
                            pids=i1,pweights=w1,mids=i2,mweights=w2,X=xx[np.r_[i1,i2]],Y=yy[np.r_[i1,i2]],
                            radial=rs,angles=M,potential=v,grid_n=n,grid_m=m,world=cfg['world_sha'])
if __name__=='__main__':
    main()
