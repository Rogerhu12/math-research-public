"""Solve the full nonlinear height Darboux equation on a smooth physical polar disk."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.linalg import solve
from scipy.special import eval_jacobi, roots_legendre
from new_metric_cut import true_cut

R=.295
W=.06395095586840946
METRIC='5458177c31c8ef1fb522b349ec4c27723be15da036ed19292850b141bc38a17b'
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def write(path,obj):path.write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n')

def power(s,d):
    if d<0:return np.zeros_like(s)
    return s**d

def regular_basis(s,m,n):
    # Zernike radial factors guarantee Cartesian smoothness at the pole for every finite trial.
    p=m//2;xx=2*s-1;so=power(s,p);dso=p*power(s,p-1);ddso=p*(p-1)*power(s,p-2)
    cols=[[],[],[]]
    for j in range(n):
        scale=np.sqrt(m+2*j+1.)
        g=eval_jacobi(j,0,m,xx)
        dg=(j+m+1)*eval_jacobi(j-1,1,m+1,xx) if j else np.zeros_like(s)
        ddg=(j+m+1)*(j+m+2)*eval_jacobi(j-2,2,m+2,xx) if j>=2 else np.zeros_like(s)
        for row,v in zip(cols,[so*g,dso*g+so*dg,ddso*g+2*dso*dg+so*ddg]):row.append(scale*v)
    return [np.stack(v,axis=1) for v in cols]

class Discretization:
    def __init__(self,s,weights,modes,n,angles,*,radius=R,slope=W):
        R,W=radius,slope
        self.r=R*np.sqrt(s)[:,None];self.modes=modes;self.orders=2*np.arange(modes+1)
        self.n=n;self.angles=angles
        r=self.r[:,0];x=r/R;w=W*x*(15-10*x*x+3*x**4)/8;wp=(15*W/(8*R))*(1-x*x)**2
        self.w=w[:,None];self.wp=wp[:,None];self.E=1+self.w**2
        self.k=self.w*self.wp/(self.r*self.E)
        theta=2*np.pi*np.arange(angles)/angles
        self.co=np.cos(self.orders[:,None]*theta);self.si=np.sin(self.orders[:,None]*theta)
        self.proj=self.co.T*np.r_[1.,np.full(modes,2.)]/angles
        self.val=[];self.dr=[];self.drr=[];self.test=[];self.lift=[]
        for m in self.orders:
            T,dt,ddt=regular_basis(s,m,n);self.test.append((weights[:,None]*T).T)
            v=(1-s[:,None])*T;d=(1-s[:,None])*dt-T;dd=(1-s[:,None])*ddt-2*dt
            self.val.append(v);self.dr.append(2*r[:,None]*d/R**2)
            self.drr.append(2*d/R**2+4*s[:,None]*dd/R**2)
            p=m//2
            self.lift.append([power(s,p),2*r/R**2*p*power(s,p-1),
                2*p*power(s,p-1)/R**2+4*s*p*(p-1)*power(s,p-2)/R**2])
        self.val=np.array(self.val);self.dr=np.array(self.dr);self.drr=np.array(self.drr);self.lift=np.array(self.lift)
    def fields(self,b,H):
        V,Vr,Vrr=[np.einsum('mij,mj->im',base,b)+self.lift[:,j,:].T*H for j,base in enumerate([self.val,self.dr,self.drr])]
        fr=self.w+Vr@self.co;frr=self.wp+Vrr@self.co
        ft_r=(-V*self.orders)@self.si/self.r
        frt_r=(-Vr*self.orders)@self.si/self.r
        ftt_rr=(-V*self.orders**2)@self.co/self.r**2
        a=frr-self.w*self.wp/self.E*fr
        bmix=frt_r-ft_r/self.r
        c=ftt_rr+fr/(self.r*self.E)
        D=1-fr**2/self.E-ft_r**2
        F=a*c-bmix**2-self.k*D
        return F,(a,bmix,c,fr,ft_r,D),[V,Vr,Vrr]
    def residual(self,b,H):
        F,fs,h=self.fields(b,H);modal=F@self.proj
        return np.stack([test@modal[:,k] for k,test in enumerate(self.test)]),F,fs,h
    def jacobian(self,fields,*,boundary=False):
        a,b,c,fr,ft_r,D=fields;r=self.r;E=self.E
        coeff=[c,a/(E*r)-c*self.w*self.wp/E+2*self.k*fr/E,-a/r**2,
               2*b/r,-2*b/r**2-2*self.k*ft_r/r]
        f=[np.fft.rfft(v,axis=1)/self.angles for v in coeff]
        ms=self.orders;cols=1 if boundary else self.n
        J=np.empty((len(ms),self.n,len(ms),cols));sc=np.where(ms,2.,1.)
        bases=[self.lift[:,2,:,None],self.lift[:,1,:,None],self.lift[:,0,:,None]] if boundary else [self.drr,self.dr,self.val]
        for j,m in enumerate(ms):
            plus=m+ms;minus=m-ms;d=abs(minus)
            cm=[(v[:,d].real+v[:,plus].real)*sc/2 for v in f[:3]]
            sm=[(-v[:,d].imag*np.sign(minus)-v[:,plus].imag)*sc/2 for v in f[3:]]
            radial=[cm[0],cm[1]+m*sm[0],m*m*cm[2]+m*sm[1]]
            for k,test in enumerate(self.test):
                op=sum(w[:,k,None]*v[j] for w,v in zip(radial,bases))
                J[k,:,j,:]=test@op
        return J.reshape(len(ms)*self.n,-1)

def gauss(m,n,nr,na,*,radius=R,slope=W):
    q,w=roots_legendre(nr);return Discretization((q+1)/2,w/2,m,n,na,radius=radius,slope=slope)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ['config','port','out']:p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--modes',type=int,default=24);p.add_argument('--radial',type=int,default=16)
    p.add_argument('--parent',type=Path);args=p.parse_args()
    assert digest(args.config)==METRIC
    m,n=args.modes,args.radial;assert m>=24
    port=true_cut(args.port);H0=np.zeros(m+1);H0[1:25]=port['H'][:24]
    nr=max(2*n+2*m+16,80);na=8*m+8
    dis=gauss(m,n,nr,na);fine=gauss(m,n,nr+16,na*2)
    grid=Discretization(np.r_[np.linspace(1e-8,1e-3,17),np.linspace(.002,1,300)],np.ones(317),m,n,na*2)
    args.out.mkdir(parents=True,exist_ok=True)
    b=np.zeros((m+1,n))
    if args.parent:
        with np.load(args.parent) as z:
            assert z['metric'].item()==METRIC and z['cut'].item()==port['cartesian_sha256'] and z['scale'].item()==1.
            old=z['b'];b[:old.shape[0],:old.shape[1]]=old
        scales=[1.]
    else:scales=[.25,.5,.75,1.]
    pole=Discretization(np.array([0.]),np.array([1.]),m,n,na)
    records=[]
    for scale in scales:
        H=H0*scale;history=[]
        for it in range(12):
            F,_,fields,_=dis.residual(b,H);norm=float(abs(F).max());history.append(norm)
            if norm<3e-13:break
            J=dis.jacobian(fields)
            if it==0 and scale==scales[0]:
                rng=np.random.default_rng(7);v=rng.normal(size=b.shape)/(1+np.arange(n))**2
                v/=np.linalg.norm(v);eps=1e-7
                fd=(dis.residual(b+eps*v,H)[0]-dis.residual(b-eps*v,H)[0])/(2*eps)
                exact=(J@v.ravel()).reshape(b.shape)
                err=float(np.linalg.norm(fd-exact)/np.linalg.norm(exact));assert err<1e-7,err
            step=solve(J,-F.ravel()).reshape(b.shape)
            for j in range(18):
                trial=b+2**(-j)*step;G,_,trialfields,_=dis.residual(trial,H)
                if np.min(trialfields[-1])>0 and np.min(trialfields[2])>0 and abs(G).max()<norm:
                    b=trial;break
            else:raise RuntimeError('Line search failed '+str((scale,history)))
        else:raise RuntimeError('Newton limit '+str(history))
        F,full,fields,fv=fine.residual(b,H);_,probe,fs,gv=grid.residual(b,H)
        a,mix,c,fr,ft,D=fs;w=grid.w;E=grid.E
        # Eigenvalues of g^{-1/2} Hess_g(f) g^{-1/2}/sqrt(1-|df|²_g).
        hr=a/E/np.sqrt(D);ht=c/np.sqrt(D);cross=mix/np.sqrt(E*D)
        delta=np.hypot(hr-ht,2*cross)
        K=float(max(np.max(abs(hr+ht+delta)),np.max(abs(hr+ht-delta)))/2)
        pole_second=np.array([pole.drr[j,0]@b[j]+pole.lift[j,2,0]*H[j] for j in range(m+1)])
        wp0=15*W/(8*R);d0=wp0+pole_second[0];d2=pole_second[1]
        center_darboux=d0*d0-d2*d2-wp0*wp0
        K=max(K,abs(d0+d2),abs(d0-d2))
        Fgap=max(float(abs(full).max()),float(abs(probe).max()),abs(float(center_darboux)))
        slopes=gv[1][-1].tolist();seconds=gv[2][-1].tolist()
        A=c*grid.r*E/w
        entry=dict(scale=scale,history=history,test_residual=float(abs(F).max()),full_darboux_sampled=Fgap,
            center_darboux=float(center_darboux),center_principal_curvatures=[float(d0-d2),float(d0+d2)],
            sampled_minimum_A=min(float(A.min()),float((d0-abs(d2))/wp0)),sampled_minimum_horizontal_metric=float(D.min()),sampled_maximum_principal_curvature=K,
            cut_slope=slopes,cut_second=seconds,source_slope_gap=float(np.max(abs(np.asarray(slopes[1:25])-scale*np.asarray(port['Hr'][:24])))),
            modes=m,radial_basis=n,overresolved_radial=len(grid.r),overresolved_angles=grid.angles)
        tag=str(scale).replace('.','p');file=args.out/('state-'+tag+'.npz')
        np.savez_compressed(file,b=b,H=H,scale=scale,metric=METRIC,cut=port['cartesian_sha256'])
        entry['state_sha256']=digest(file);records.append(entry);write(args.out/'return.json',records)
        print(json.dumps({k:v for k,v in entry.items() if k not in ('cut_slope','cut_second')}),flush=True)
        print(json.dumps(dict(scale=scale,first_four_slopes=slopes[1:5])),flush=True)

if __name__=='__main__':main()
