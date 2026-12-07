"""Möbius finite polynomial wave trials for the rationalized Hamilton system."""
from pathlib import Path
import argparse
import json
import numpy as np
from material_middle_columns import PhysicalCoefficients, approximate_labels, physical_start

class PolynomialWave(PhysicalCoefficients):
    def __init__(self,folder,metric,N,c):
        super().__init__(folder,metric,N,c)
        self.y=2*np.pi*np.arange(N)/N
        self.x=np.unwrap(np.arctan2((1-.43**2)*np.sin(self.y),
                           (1+.43**2)*np.cos(self.y)+.86))
        n=np.arange(self.scalar.jets.shape[1])[:,None]
        self.jac=3*(1+.43**2+.86*np.cos(self.y))/(1-.43**2)
        jj=-3*.86*np.sin(self.y)*self.jac/(1-.43**2)
        co=np.cos(n*self.y);si=np.sin(n*self.y)
        self.basis=np.concatenate([co,-n*si*self.jac,-n*n*co*self.jac**2-n*si*jj],axis=1)
        self.bubbles=self.project(np.stack([self.scalar.ca.c,self.scalar.cb.c]))
        self.last=-1
        self.freq=np.fft.fftfreq(N)*N

    def angle(self,v):
        return self.jac*np.fft.ifft(1j*self.freq*np.fft.fft(v)).real

    def label(self,notes,sections):
        rough=approximate_labels(self,notes,sections)
        return [(h,(self.jac+self.angle(h-self.y))/3) for h,_ in rough]

    def coefficients(self,t):
        (v,a,aa),(p,pa,_),q=self.field(t)
        w,u,k,_,=self.metric(t);J=w*w
        v=v+self.shift
        C=aa+u*p-J;M=pa-u*a;B=q-u*p-J
        T=2*J*v-p*p-a*a;Tt=2*J*(p+2*u*v)-2*(p*q+a*pa)
        Ta=2*J*a-2*(p*pa+a*aa);f=B*C-M*M-k*T
        return np.stack([M/C,-1/C,-k*T/C,1.5*Ta/T,-u+1.5*Tt/T,-J*(3*f/T+2*k),
                         T/J,C/J,np.full_like(T,w)]),float(k)

def polynomial_probe(P,L,side,order,cap,start_panel=None,end_panel=None,trial_dir=None,initial_numerator=None):
    t0=P.ends[side]
    if initial_numerator is None:
        initial=physical_start(P,L,side,[order])[:,0]
        W,_,_,_,_,_,w,*_=P.at(t0,True)
        initial[1]*=w*w*W**1.5
    else:
        initial=np.asarray(initial_numerator)
        if initial.shape!=(2,P.N) or not np.all(np.isfinite(initial)):
            raise ValueError('expected two complete real material Cauchy rows')
    grid=P.clock if side==0 else P.clock[::-1];mask=np.abs(P.freq)<=cap
    def proj(v):return np.fft.ifft(np.fft.fft(v)*mask).real
    def rhs(z,K):
        h,p=z;M,negC,kTC,ta,tb,pot,*_=K
        dh=P.angle(h);flux=kTC*dh-M*p
        return np.stack([M*dh+negC*p,-P.angle(flux)+ta*flux+tb*p+pot*h])
    def measure(err,K):
        W,C,w=K[6:];A=-C/W**1.5;D=-1/(w*w*C*np.sqrt(W));wt=3/P.jac
        rh,rp=err
        return np.sqrt(np.mean(wt*(.65*rh*rh+D*P.angle(rh)**2+
                                   (rp/(w*w*W**1.5))**2/A)))
    state=proj(initial);K,k=P.coefficients(t0);lhs=proj(rhs(state,K))
    handle=None
    if trial_dir is not None:
        trial_dir.mkdir(exist_ok=True,parents=True)
        handle=(trial_dir/f'j{order}-cut{cap}-side{side}.bin').open('wb')
    def record(clock,z,dz):
        if handle is None: return
        cf=np.fft.rfft(np.concatenate([z,dz]),axis=-1)[:,:cap+1].real/P.N
        cf[:,1:]*=2
        handle.write(np.array([clock],dtype='<f8').tobytes());handle.write(cf.astype('<f8').tobytes())
    record(t0,state,lhs)
    peak=0.;peak_at=None;ell=0.;steps=0;ratios=[.21132486540518713,.5,.7886751345948129]
    peak_each=[0.]*3
    for i,(a,b) in enumerate(zip(grid,grid[1:])):
        dt0=b-a;M,negC,kTC=K[:3]
        speed=max(1.,np.max(P.jac*(abs(M)+np.sqrt(np.maximum(0.,negC*(-kTC))))))
        count=max(1,int(np.ceil(abs(dt0)*cap*speed/.66)))
        for k0 in range(count):
            dt=dt0/count;t=a+k0*dt
            mid,_=P.coefficients(t+dt/2);nxt,_=P.coefficients(t+dt)
            k1=lhs;k2=proj(rhs(state+dt*k1/2,mid));k3=proj(rhs(state+dt*k2/2,mid))
            k4=proj(rhs(state+dt*k3,nxt));slope=(k1+2*k2+2*k3+k4)/6
            new=state+dt*slope;k5=proj(rhs(new,nxt))
            cellmax=0.
            if (start_panel is None or i>=start_panel) and (end_panel is None or i<end_panel):
                for j,f in enumerate(ratios):
                    z=state+dt*(f*(1-f)**2*k1+f*f*(3-2*f)*slope-f*f*(1-f)*k5)
                    dz=(1-4*f+3*f*f)*k1+6*f*(1-f)*slope+f*(3*f-2)*k5
                    coeff=mid if j==1 else P.coefficients(t+f*dt)[0]
                    value=measure(dz-rhs(z,coeff),coeff)
                    peak_each[j]=max(peak_each[j],value);cellmax=max(cellmax,value)
                    if value>peak:peak=value;peak_at=t+f*dt
                ell+=abs(dt)*cellmax
            state=new;K=nxt;lhs=k5;steps+=1
            record(b if k0+1==count else a+(k0+1)*dt,state,lhs)
    if handle is not None:handle.close()
    return dict(side=side,order=order,materialMobiusModes=cap,angles=P.N,steps=steps,
                fractions=ratios,peaks=peak_each,peak=peak,peakTime=peak_at,midpointsMaxL1=ell,
                projectionAtStart=float(np.max(np.abs(initial-proj(initial)))),
                floating=True)

if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('folder',type=Path);a.add_argument('notes',type=Path);a.add_argument('metric',type=Path)
    a.add_argument('output',type=Path);a.add_argument('--sections',type=Path);a.add_argument('--order',type=int,default=10)
    a.add_argument('--angles',type=int,default=1024);a.add_argument('--cut',type=int,default=180)
    a.add_argument('--c',type=float,default=-1.0058324694667465e-11)
    a.add_argument('--trial-dir',type=Path)
    a.add_argument('--sides',type=int,nargs='+',default=[0,1]);a=a.parse_args()
    P=PolynomialWave(a.folder,a.metric,a.angles,a.c);L=P.label(a.notes,a.sections)
    data=[]
    for s in a.sides:
        row=polynomial_probe(P,L,s,a.order,a.cut,trial_dir=a.trial_dir);data.append(row)
        a.output.write_text(json.dumps(data,indent=2)+'\n');print(json.dumps(row),flush=True)
