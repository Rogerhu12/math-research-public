"""Develop the same non-radial metric from each actual moving positive-curvature inlet."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.signal import resample
import flat

D=flat.angle_derivative
periodic=flat.periodic
def principal(s):
    v=(s[:,0]+s[:,2])/2
    return np.abs(v)+np.hypot((s[:,0]-s[:,2])/2,s[:,1])
def shape(t):
    return (1-t)**2*(1+2*t)
def six(P,p,S,G):
    X,E,T,N=[G[:,i] for i in range(4)]
    n,m,k=S.T
    return np.stack([X,E,P[:,None]*T,n[:,None]*N,p[:,None]*T+(P*m)[:,None]*N,
                     -(P*p)[:,None]*E+D(P)[:,None]*T+(P**2*k)[:,None]*N])
def rotation(t):
    a=np.cos(t);b=np.sin(t)
    return np.array([[a,-b,0],[b,a,0],[0,0,1]])
def inlet(rim,N,tau):
    u=np.arange(N)*2*np.pi/N
    shift=round(tau*N/(2*np.pi))
    if abs(shift*2*np.pi/N-tau)>1e-10:raise ValueError('input phase node')
    Q=rotation(-tau)
    source=resample(rim['six'][0],N,axis=0)
    axes=resample(rim['frame'],N,axis=0)
    X=np.roll(source,-shift,axis=0)@Q.T
    axes=Q@np.roll(axes,-shift,axis=0)
    G=np.concatenate([X[:,None],np.swapaxes(axes,1,2)],axis=1)
    P,p,c,w,K=(float(rim[v]) for v in ('P','Ps','c','w','K'))
    V=np.stack([np.full(N,P),np.full(N,p),c*np.sin(2*(u+tau)),.4*w+c*np.cos(2*(u+tau))/w],axis=1)
    return u,G,V,K
def actual(rim,N,tau,width):
    u,G,V,K0=inlet(rim,N,tau)
    h=1+.25*np.cos(u)+.125*np.sin(2*u)
    def K(t):
        return K0*shape(t)*(1-t*h/4)
    def pack(V,G):
        return np.r_[V.ravel(),G.ravel()]
    def unpack(v):
        return v[:4*N].reshape(N,4),v[4*N:].reshape(N,4,3)
    def rhs(t,y):
        V,G=unpack(y);P,p,m,k=V.T;K1=K(t)
        if min(k)<.001 or not np.isfinite(y).all():raise ArithmeticError('lost true entry')
        n=(K1+m*m)/k
        dV=np.stack([p,-K1*P,(D(n)-2*p*m)/P,(D(m)+p*(n-k))/P],axis=1)
        return width*pack(dV,flat.twotwist(n,m,k,G,P,p))
    times=np.linspace(0,1,17)
    sol=solve_ivp(rhs,(0.,1.),pack(V,G),method='DOP853',rtol=3e-12,atol=4e-13,
                  max_step=1/28,t_eval=times)
    if not sol.success:raise ArithmeticError(sol.message)
    fields=[]
    for t,y in zip(times,sol.y.T):
        V,G=unpack(y);P,p,m,k=V.T
        S=np.stack([(K(t)+m*m)/k,m,k],axis=1)
        fields.append(dict(P=P,p=p,S=S,G=G,six=six(P,p,S,G),t=t))
    return u,fields
def develop(u,f,zgrid):
    P=f['P'];p=f['p'];m,k=f['S'][:,1:].T;G=f['G'];beta=m/k
    betau=D(beta);A=p*(1+beta**2)-betau
    # theta(v)=pmean*v+periodic(v) develops the entire metric circle in its
    # actual Euclidean covering plane, including nontrivial rotation holonomy.
    freq=np.fft.fftfreq(len(u),1/len(u))
    b=np.fft.fft(p-p.mean())
    b[1:]/=1j*freq[1:]
    b[0]=0;b[len(u)//2]=0
    correction=np.fft.ifft(b).real
    cp=periodic(u,correction)
    theta=lambda v:p.mean()*v+cp(v)
    entrance_theta=theta(u)
    grid=periodic(u,np.column_stack([P,p]))
    def rhs(z,state):
        v,l=state.reshape(2,-1)
        d=theta(v)-entrance_theta
        co=np.cos(d);si=np.sin(d)
        sr=co-beta*si
        if sr.min()<.99:raise ArithmeticError(('outward derivative',sr.min()))
        vals=grid(v);metric=vals[:,0]+z*vals[:,1]
        return np.r_[(-si-beta*co)/(metric*sr),1/sr]
    sol=solve_ivp(rhs,(0.,max(zgrid)),np.r_[u,0*u],t_eval=zgrid,method='DOP853',
                  max_step=.025,rtol=2e-12,atol=1e-13)
    if not sol.success:raise ArithmeticError(sol.message)
    inputs=periodic(u,np.column_stack([P,p,beta,A,k,G.reshape(len(u),12)]))
    fields=[]
    for z,row in zip(zgrid,sol.y.T):
        v,l=row.reshape(2,-1)
        # A lifted material envelopment of degree one. Nonuniform cubic
        # interpolation of the periodic inverse displacement preserves all true labels.
        if np.diff(np.r_[v,v[0]+2*np.pi]).min()<=0:raise ArithmeticError(('nonmonotone angle',z))
        vx=np.r_[v,v[0]+2*np.pi]
        inverse=CubicSpline(vx,np.r_[u-v,u[0]-v[0]],bc_type='periodic')
        feet=u+inverse(u)
        ll=CubicSpline(vx,np.r_[l,l[0]],bc_type='periodic')(u)
        vals=inputs(feet);P0,p0,b0,A0,k0=vals[:,:5].T
        F,E,T,normal=np.moveaxis(vals[:,5:].reshape(len(u),4,3),1,0)
        X=F+ll[:,None]*(E-b0[:,None]*T)
        jac=P0+ll*A0
        if jac.min()<=0:raise ArithmeticError(('folded ruling',z))
        ang=theta(u)-theta(feet)
        co=np.cos(ang);si=np.sin(ang)
        Es=co[:,None]*E+si[:,None]*T;Et=-si[:,None]*E+co[:,None]*T
        nx=b0*co+si;ny=co-b0*si;h=k0*P0/jac
        S=np.stack([h*nx**2,h*nx*ny,h*ny**2],axis=1)
        Pz=P+z*p
        Gz=np.stack([X,Es,Et,normal],axis=1)
        fields.append(dict(P=Pz,p=p,S=S,G=Gz,six=six(Pz,p,S,Gz),z=z,feet=feet,jac=jac))
    return fields

def field_read(f):
    X=f['six'];P=f['P'];j=np.stack([X[1],X[2]/P[:,None]],axis=2)
    return dict(kappa=float(principal(f['S']).max()),gram=float(abs(j.swapaxes(1,2)@j-np.eye(2)).max()),
                angular=float(np.max(np.linalg.norm(D(X[0])-X[2],axis=1))))
def main(folder,odir):
    odir=Path(odir);odir.mkdir(exist_ok=True,parents=True)
    rim=np.load(Path(folder)/'d025-c040-circle-3.npz')
    zgrid=np.array([0.,.001,.003,.01,.03,.10,.30,.60,1.])
    phases=np.arange(5)*np.pi/8
    output=[]
    for width in (.003,.012,.032):
        previous=None
        for N in (192,384,768):
            fields=[];p0=None;basis=None
            for tau in phases:
                u,thin=actual(rim,N,tau,width)
                wide=develop(u,thin[-1],zgrid)
                P=np.stack([v['P'] for v in thin+wide])
                if p0 is None:p0=P
                pdiff=float(np.max(abs(P-p0)))
                E=thin[-1];G=np.stack([v['G'] for v in thin+wide])
                s=round(tau*N/(2*np.pi))
                if basis is None:basis=G.copy()
                rotated=np.roll(basis,-s,axis=1)@rotation(-tau).T
                defects=np.linalg.norm(G-rotated,axis=-1).max(axis=1)
                far=field_read(wide[-1])
                gap,diam=flat.lower_screen(wide[-1]['G'][:,0],wide[-1]['G'][:,3])
                if previous is not None:
                    delta=np.linalg.norm(G[:,::2,0]-previous[len(fields)][:,:,0],axis=-1).max()
                else:delta=None
                rec=dict(width=width,N=N,tau=float(tau),P_shared=pdiff,exit_kmin=float(E['S'][:,2].min()),
                         curvature_thin=max(field_read(v)['kappa'] for v in thin),final=far,
                         pure_shift_X_error=float(defects[-1,0]),pure_shift_N_error=float(defects[-1,3]),
                         refined_X_difference=None if delta is None else float(delta),
                         lid_screen=gap,diameter_screen=diam,min_jac=float(min(v['jac'].min() for v in wide)),
                         metrics_at_position_angular_check=max(field_read(v)['angular'] for v in thin))
                output.append(rec);fields.append(G)
                if N==768:
                    positions=np.stack([v['six'] for v in thin+wide])
                    S=np.stack([v['S'] for v in thin+wide])
                    np.savez_compressed(odir/f'width-{width}-phase-{round(tau*8/np.pi)}.npz',
                                        six=positions,G=G,S=S,shared_P=P,u=u,z=zgrid,time=tau,
                                        transition=np.array([v['t'] for v in thin]),feet=np.stack([v['feet'] for v in wide]))
                print('NONRADIAL_SAME_METRIC',json.dumps(rec),flush=True)
            previous=fields
    (odir/'nonradial-registered-fields.json').write_text(json.dumps(output,allow_nan=False,indent=2))
if __name__=='__main__':main(*sys.argv[1:])
