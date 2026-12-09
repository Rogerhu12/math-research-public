"""Exact disk derivatives and outward mixed-curvature evolution in a shared metric."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares

def disk(x,t,B):
    tt=np.array([np.exp(t),np.exp(-t)])
    tx=x*tt
    I=np.eye(2)
    q=np.sum(x*tx,axis=-1)
    sq=np.sqrt(1-tt.sum()*q)
    b=1-np.sum(x*x,axis=-1)/3
    ph=(2/B)*(b[...,None]*x-(2/3)*q[...,None]*tx)
    z=4/(3*B*tt.sum())*(sq**3-1)
    X=np.concatenate([ph,z[...,None]],axis=-1)
    DX=np.zeros(x.shape[:-1]+(2,3))
    DDX=np.zeros(x.shape[:-1]+(2,2,3))
    for i in range(2):
        DX[...,i,:2]=(2/B)*(b[...,None]*I[i]-(2/3)*x[...,i,None]*x-
                    (4/3)*tx[...,i,None]*tx-(2/3)*q[...,None]*tt[i]*I[i])
        DX[...,i,2]=-4/B*sq*tx[...,i]
        for j in range(2):
            DDX[...,i,j,:2]=(2/B)*(-(2/3)*(x[...,j,None]*I[i]+x[...,i,None]*I[j]+
                    I[i,j]*x)-(4/3)*(tt[i]*I[i,j]*tx+tx[...,i,None]*tt[j]*I[j]+
                    tx[...,j,None]*tt[i]*I[i]))
            DDX[...,i,j,2]=-4/B*(sq*tt[i]*I[i,j]-tt.sum()*tx[...,i]*tx[...,j]/sq)
    G=np.einsum('...ij,...kj->...ik',DX,DX)
    N=np.cross(DX[...,0,:],DX[...,1,:])
    N/=np.linalg.norm(N,axis=-1)[...,None]
    II=-np.einsum('...ijh,...h->...ij',DDX,N)
    return X,DX,G,N,II

def radius_and_scale(period,mass):
    a=np.sqrt(mass/(4*np.pi+mass))
    R=period/(2*np.pi)
    return a,2*a*(1-a*a)/R,R

class Development:
    def __init__(self,cfg,N,steps,width):
        self.N=N;self.steps=steps;self.V=width
        self.theta=2*np.pi*np.arange(N)/N
        co,si=np.cos(self.theta),np.sin(self.theta)
        self.ur=np.column_stack([co,si]); self.et=np.column_stack([-si,co])
        self.a,self.B,self.R=radius_and_scale(cfg['period'],cfg['mass'])
        a=self.a
        self.j1=(1-3*a*a)/(self.R*(1-a*a))
        self.K0=self.B**2/(1-a*a)**4
        self.j2=-self.K0
        self.j3=-2*(self.j1+self.j2*width)/width**2
        self.freq=1j*np.fft.fftfreq(N,d=1/N)/self.R
        self.freq[N//2]=0
        self.shapes=[(0,0),(0,1),(4,0),(4,1),(8,0),(8,1)]
        self.modes=np.asarray([np.cos(k*self.theta) for k,j in self.shapes])
    def derivative(self,f):
        return np.fft.ifft(self.freq[:,None]*np.fft.fft(f,axis=0),axis=0).real
    def metric(self,v,coeff):
        V=self.V;x=v/V
        # Each control matches the incoming Cauchy 2-jet and has J_v(V)=0.
        poly=np.polynomial.Polynomial
        bs=[poly([0,0,0,1,-2,1]),poly([0,0,0,4,-3])]
        c=np.array([coeff[i]*self.modes[i] for i in range(len(coeff))])
        xyz=[]
        for d in range(3):
            weights=np.array([bs[j].deriv(d)(x) for k,j in self.shapes])
            xyz.append(V**(2-d)*(weights@c))
        J=1+self.j1*v+self.j2*v*v/2+self.j3*v**3/6+xyz[0]
        Jv=self.j1+self.j2*v+self.j3*v*v/2+xyz[1]
        K=-(self.j2+self.j3*v+xyz[2])/J
        return J,Jv,K
    def initial(self,t):
        a,B,R=self.a,self.B,self.R
        X,D,G,N,II=disk(a*self.ur,t,B)
        f=2/B*(1-a*a)
        E=np.einsum('ni,nij->nj',self.et,D)/f
        V=np.einsum('ni,nij->nj',self.ur,D)/f
        k=np.einsum('ni,nij,nj->n',self.et,II,self.et)/f**2
        m=np.einsum('ni,nij,nj->n',self.et,II,self.ur)/f**2
        return np.column_stack([k,m,X,E,V,N])
    def rhs(self,S,metric):
        k,m=S[:,0],S[:,1]
        J,Jv,K=metric
        if not np.isfinite(S).all() or k.min()<.015 or k.max()>5 or abs(m).max()>4 or J.min()<.2:
            raise ArithmeticError('Cauchy field leaves numerical domain')
        n=(K+m*m)/k
        deriv=self.derivative(np.column_stack([m,n]))
        E,V,N=S[:,5:8],S[:,8:11],S[:,11:14]
        return np.column_stack([deriv[:,0]/J+Jv/J*(n-k),deriv[:,1]/J-2*Jv/J*m,V,
             -m[:,None]*N,-n[:,None]*N,m[:,None]*E+n[:,None]*V])
    def run(self,t,c,saved=False):
        S=self.initial(t)
        h=self.V/self.steps
        history=[S.copy()] if saved else []
        # Precomputed at fixed depth for all trial phases.
        key=tuple(c)
        if getattr(self,'key',None)!=key:
            self.met=[self.metric(i*h/2,c) for i in range(2*self.steps+1)]
            self.key=key
        maxcurv=0.;maxgram=0.;maxjet=0.
        for i in range(self.steps):
            j=2*i
            f=self.rhs(S,self.met[j]);g=self.rhs(S+h*f/2,self.met[j+1])
            k=self.rhs(S+h*g/2,self.met[j+1]);m=self.rhs(S+h*k,self.met[j+2])
            S=S+h*(f+2*g+2*k+m)/6
            if saved and (i+1)%max(1,self.steps//20)==0:
                history.append(S.copy())
                J,Jv,K=self.met[j+2]
                a,b=S[:,0],S[:,1];d=(K+b*b)/a
                maxcurv=max(maxcurv,float(np.max((abs(a+d)+np.hypot(a-d,2*b))/2)))
                Xs=self.derivative(S[:,2:5])
                Vs=self.derivative(S[:,8:11])
                E,V,N=S[:,5:8],S[:,8:11],S[:,11:14]
                maxgram=max(maxgram,float(np.max(abs(np.sum(Xs*Xs,axis=1)/J**2-1))),
                         float(np.max(abs(np.sum(Xs*V,axis=1)/J))),float(np.max(abs(np.sum(V*V,axis=1)-1))))
                maxjet=max(maxjet,float(np.linalg.norm(Vs-Jv[:,None]*E+(J*b)[:,None]*N,axis=1).max()))
        if not saved:return S[:,1]
        X=S[:,2:5]; V=S[:,8:11]
        model=V.mean(axis=0);model/=np.linalg.norm(model)
        return dict(maximum_m=float(abs(S[:,1]).max()),rms_m=float(np.sqrt(np.mean(S[:,1]**2))),
             maximum_principal_curvature=maxcurv,maximum_gram=maxgram,independent_Vs_residual=maxjet,
             rim_transverse_variation=float(np.linalg.norm(V-model,axis=1).max()),
             peak_width_from_emergent_midplane=float(np.ptp(X@model)),minimum_k=float(S[:,0].min()),
             max_Jv_at_exit=float(abs(self.met[-1][1]).max()),
             antipodal_chord_range=[float(x) for x in [np.min(np.linalg.norm(X-np.roll(X,self.N//2,axis=0),axis=1)),np.max(np.linalg.norm(X-np.roll(X,self.N//2,axis=0),axis=1))]]),np.array(history)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('cfg');ap.add_argument('out',type=Path); args=ap.parse_args()
    cfg=json.loads(Path(args.cfg).read_text());args.out.mkdir(exist_ok=True)
    a,B,R=radius_and_scale(cfg['period'],cfg['mass'])
    rr,th=np.meshgrid(np.linspace(0,a,101),2*np.pi*np.arange(384)/384,indexing='ij')
    xy=np.stack([rr*np.cos(th),rr*np.sin(th)],axis=-1)
    out=dict(a=a,B=B,R=R,disks=[],strips=[])
    for t in cfg['disk_parameters']:
        X,D,G,N,II=disk(xy,t,B)
        f2=(2/B)**2*(1-rr*rr)**2
        ks=np.linalg.eigvalsh(II/f2[...,None,None])
        curvature=np.max(np.abs(ks))
        out['disks'].append(dict(t=t,maximum_curvature=float(curvature),radius_times_curvature=float(.82*curvature),
            min_normal_vertical=float(N[...,2].min()),true_rim_height_span=float(np.ptp(X[-1,:,2])),
            maximum_Gram=float(abs(G/f2[...,None,None]-np.eye(2)).max())))
    print('COMPLETE_EXPLICIT_DONORS',json.dumps(out['disks']),flush=True)
    def save():
        (args.out/'summary.json').write_text(json.dumps(out,indent=2))
    save()
    for iv,V in enumerate(cfg['widths']):
        coarse=Development(cfg,cfg['N'],cfg['steps'],V)
        z=np.zeros(6)
        def residual(c):
            pieces=[]
            for t in cfg['shoot_parameters']:
                try: v=coarse.run(t,c)
                except ArithmeticError: v=10*np.ones(coarse.N)
                pieces.append(v/np.sqrt(coarse.N))
            return np.concatenate(pieces)
        b=residual(z)
        # Three damped Gauss-Newton steps in actual common metric controls.
        for step in range(cfg['optimization_steps']):
            Q=np.column_stack([(residual(z+np.eye(6)[i]*.0001)-b)/.0001 for i in range(6)])
            U,d,Vh=np.linalg.svd(Q,full_matrices=False)
            move=-(Vh.T*(d/(d*d+.00001**2)))@(U.T@b)
            move*=min(1,.20/max(.0000001,abs(move).max()))
            accepted=False
            for factor in [1,.5,.25,.125,.0625]:
                zz=z+factor*move
                if abs(zz).max()>1.5:continue
                bb=residual(zz)
                if np.linalg.norm(bb)<np.linalg.norm(b)*(1-1e-5):
                    z,b=zz,bb;accepted=True;break
            if not accepted:break
            print('TRUE_COMPLETE_CONTROL',iv,step,z.tolist(),float(np.linalg.norm(b)),flush=True)
        for lev,(N,st) in enumerate(cfg['checks']):
            test=Development(cfg,N,st,V)
            for typ,coef in [('original',np.zeros(6)),('selected',z)]:
                for i,t in enumerate(cfg['check_parameters']):
                    try:
                        rep,history=test.run(t,coef,True)
                        record=dict(width=V,mesh=[N,st],kind=typ,t=t,controls=coef.tolist(),**rep)
                        if lev==len(cfg['checks'])-1 and typ=='selected':
                            np.savez_compressed(args.out/f'outward-{iv}-{i}.npz',field=history,controls=coef,t=t,width=V)
                    except ArithmeticError as e:
                        record=dict(width=V,mesh=[N,st],kind=typ,t=t,controls=coef.tolist(),failed=str(e))
                    out['strips'].append(record);print('ACTUAL_FREE_REFLECTION_RIM',json.dumps(record),flush=True)
                    save()

if __name__=='__main__':main()
