"""Positive Monge--Ampere disk with locked n=2 trace; higher modes really change the disk."""
import argparse,json
from pathlib import Path
import numpy as np
from numpy.polynomial import Chebyshev
from scipy.optimize import brentq
from r940_focus_the_actual_second_angular_mode_of_isometric_positive_disks_and_develop_their_full_nonlinear_rims import Profile,Focused

def points(r,th):
    return np.stack([r*np.cos(th),r*np.sin(th)],axis=-1)

class Basis:
    def __init__(self,a,X,modes,orders):
        self.x=X=np.reshape(X,(-1,2)); n=len(X);I=np.eye(2)
        W=(X[:,0]+1j*X[:,1])/a; s=np.abs(W)**2
        ds=2*X/a**2;ss=2*I/a**2
        F=[];Id=[]
        for mode in modes:
            h=np.real(W**mode)
            h1=(mode/a*W**(mode-1)) if mode else 0*W
            h2=(mode*(mode-1)/a**2*W**(mode-2)) if mode>=2 else 0*W
            dh=np.column_stack([h1.real,-h1.imag])
            ddh=np.empty((n,2,2));ddh[:,0,0]=h2.real;ddh[:,1,1]=-h2.real
            ddh[:,0,1]=ddh[:,1,0]=-h2.imag
            for j in range(-1,orders):
                if j<0:
                    if mode not in (4,6,8,10,12):continue
                    A=np.ones(n);Ap=App=np.zeros(n)
                else:
                    c=Chebyshev.basis(j,domain=[0,1]);cv=c(s);cp=c.deriv(1)(s);cpp=c.deriv(2)(s)
                    A=(1-s)*cv;Ap=(1-s)*cp-cv;App=(1-s)*cpp-2*cp
                hv=h*A;dg=dh*A[:,None]+(h*Ap)[:,None]*ds
                hh=ddh*A[:,None,None]+Ap[:,None,None]*(dh[:,:,None]*ds[:,None,:]+ds[:,:,None]*dh[:,None,:])
                hh+=(h*App)[:,None,None]*ds[:,:,None]*ds[:,None,:]+(h*Ap)[:,None,None]*ss
                F.append(np.column_stack([hv,dg,hh[:,0,0],hh[:,0,1],hh[:,1,1]]));Id.append((mode,j))
        self.F=np.stack(F,axis=2);self.ids=Id
        self.free=np.array([i for i,k in enumerate(Id) if k[1]>=0]);self.bdry=np.array([Id.index((n,-1)) for n in (4,6,8,10,12)])
        self.h=1-np.sum(X*X,axis=1)
        self.w=-2*X/self.h[:,None]
        self.bM=self.cov(self.F[:,:,self.free])
    def cov(self,j):
        w=self.w
        x,y=j[:,1],j[:,2]
        wx=w[:,0].reshape((-1,)+(1,)*(x.ndim-1))
        wy=w[:,1].reshape((-1,)+(1,)*(x.ndim-1))
        return np.stack([j[:,3]-wx*x+wy*y,j[:,4]-wx*y-wy*x,j[:,5]+wx*x-wy*y],axis=1)
    def raw(self,t,B):
        T=np.array([np.exp(t),np.exp(-t)])
        A=self.x*T
        D=1-T.sum()*np.sum(self.x*A,axis=1)
        s=np.sqrt(D)
        h=4/(3*B*T.sum())*(s**3-1)
        g=-4/B*s[:,None]*A
        H=-4/B*(s[:,None,None]*np.diag(T)-T.sum()*A[:,:,None]*A[:,None,:]/s[:,None,None])
        return np.column_stack([h,g,H[:,0,0],H[:,0,1],H[:,1,1]])
    def evaluate(self,c,t,B):
        jet=self.raw(t,B)+(self.F@c)
        lo=(2/B*self.h)**2
        M=self.cov(jet);m,n,k=M.T;mu=1-(jet[:,1]**2+jet[:,2]**2)/lo
        e=(m*k-n*n)*B**2/16-mu
        return jet,M,mu,e
    def solve(self,eph,t,B):
        c=np.zeros(len(self.ids));c[self.bdry]=eph
        for itr in range(12):
            jet,M,mu,e=self.evaluate(c,t,B)
            if e@e<1e-22:break
            m,n,k=M.T
            D=self.bM
            de=B**2/16*(k[:,None]*D[:,0]+m[:,None]*D[:,2]-2*n[:,None]*D[:,1]) 
            lo=(2/B*self.h)**2;grad=self.F[:,1:3,self.free]
            de+=2*np.einsum('ni,nij->nj',jet[:,1:3],grad)/lo[:,None]
            scale=np.maximum(1e-14,np.linalg.norm(de,axis=0))
            v=np.linalg.lstsq(de/scale,-e,rcond=1e-12)[0]/scale
            for factor in [1,.5,.25,.125,.0625,.03125]:
                c1=c.copy();c1[self.free]+=factor*v
                j1,M1,u1,e1=self.evaluate(c1,t,B)
                if u1.min()>0 and M1[:,0].max()<0 and (e1@e1)<(e@e)*(1-1e-12):
                    c=c1;break
            else:break
        return c,itr+1

class Corrected(Focused):
    def __init__(self,p,N,steps,colloc,orders,mmax):
        super().__init__(p,N,steps)
        self.modes=np.arange(0,mmax+1,2);self.orders=orders
        ns,nt=colloc
        a=(1-np.cos(np.pi*(np.arange(ns)+.5)/ns))/2
        th=(np.arange(nt)+.5)*np.pi/(2*nt)
        rr,pp=np.meshgrid(p.a*np.sqrt(a),th,indexing='ij')
        self.B0=Basis(p.a,points(rr,pp),self.modes,orders)
        rr,pp=np.meshgrid(np.linspace(0,p.a,2*ns+1),(np.arange(2*nt)+.31)*np.pi/(4*nt),indexing='ij')
        self.check=Basis(p.a,points(rr,pp),self.modes,orders)
        self.edge=Basis(p.a,p.a*self.ur,self.modes,orders)
        self.solved={}
    def solve(self,t,eps):
        self.c,its=self.B0.solve(eps,t,self.B)
        jet,M,mu,e=self.check.evaluate(self.c,t,self.B)
        self.stats=dict(MA_full_peak=float(abs(e).max()),vertical_normal_sq_min=float(mu.min()),newton_steps=its)
        if mu.min()<=0 or M[:,0].max()>=0 or np.max(np.abs(e))>.03:
            raise ArithmeticError('positive disk Darboux check failed')
        z,m,u,e=self.edge.evaluate(self.c,t,self.B)
        H=np.stack([m[:,0],m[:,1],m[:,1],m[:,2]],axis=-1).reshape(-1,2,2)
        form=-H/np.sqrt(u)[:,None,None]/((2/self.B)*(1-self.a**2))**2
        self.k=np.einsum('ni,nij,nj->n',self.et,form,self.et)
        self.m=np.einsum('ni,nij,nj->n',self.et,form,self.ur)
    def initial(self,t):
        base=super().initial(t)
        base[:,0]=self.k;base[:,1]=self.m
        if getattr(self,'true_frame',None) is not None:base[:,2:]=self.true_frame
        return base
    def response(self,t,eps):
        self.solve(t,eps);self.true_frame=None
        m=self.run(t,[],False)
        return 2*np.mean(m[:,None]*np.sin(self.theta[:,None]*np.array([2,4,6,8,10,12,14,16])),axis=0)
    def develop_polar_rays(self,t,nr):
        # First and second forms are symmetrical on the two coordinate axes.  Use one
        # common apex frame. All ray positions are obtained by integrating one field.
        N=self.N;a=self.a
        at=np.tile(np.array([0.,0.,1.]),(N,1))
        E=np.column_stack([self.ur,np.zeros(N)]);V=np.column_stack([self.et,np.zeros(N)])
        P=np.zeros((N,3))
        F=np.stack([P,E,V,at],axis=1)
        def rhs(F,r):
            b=Basis(a,r*self.ur,self.modes,self.orders)
            jet,m,u,e=b.evaluate(self.c,t,self.B)
            mm=np.stack([m[:,0],m[:,1],m[:,1],m[:,2]],axis=-1).reshape(-1,2,2)
            f=2/self.B*(1-r*r)
            S=-mm/(f*f*np.sqrt(u)[:,None,None])
            k=np.einsum('ni,nij,nj->n',self.ur,S,self.ur)[:,None];v=np.einsum('ni,nij,nj->n',self.ur,S,self.et)[:,None]
            E,V,N=F[:,1],F[:,2],F[:,3]
            return f*np.stack([E,-k*N,-v*N,k*E+v*V],axis=1)
        err=0.;frames=[]
        for i in range(nr):
            h=a/nr;r=i*h
            b=rhs(F,r);d=rhs(F+h*b/2,r+h/2);e=rhs(F+h*d/2,r+h/2);g=rhs(F+h*e,r+h)
            F+=h*(b+2*d+2*e+g)/6
            rad=r+h
            z=2/self.B*(1-rad*rad)*rad
            di=self.R*self.derivative(F[:,0])
            err=max(err,float(np.linalg.norm(di-z*F[:,2],axis=1).max()))
            if (i+1)%max(1,nr//12)==0:frames.append(F.copy())
        self.stats['polar_independent_Xtheta']=err
        # The outward extension uses E=angular and V=radial.
        self.true_frame=np.column_stack([F[:,0],F[:,2],F[:,1],F[:,3]])
        return np.array(frames)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('cfg');ap.add_argument('out',type=Path);args=ap.parse_args()
    cfg=json.loads(Path(args.cfg).read_text());args.out.mkdir(exist_ok=True)
    R=cfg['R'];a,V,Y,lo,hi=cfg['model']
    def fn(z):p=Profile(a,R,V,Y,z);return p.integrate()
    Z=brentq(fn,lo,hi,xtol=3e-13);p=Profile(a,R,V,Y,Z);p.integrate()
    out=[]
    for lev,(N,steps,ns,nt,rord,mmax) in enumerate(cfg['grids']):
        run=Corrected(p,N,steps,(ns,nt),rord,mmax)
        previous=None
        powers=np.arange(2,7)
        for ip,t in enumerate(cfg['phases']):
            eps=np.zeros(5) if previous is None else previous[1]*(t/previous[0])**powers
            try:
                try:original=run.response(t,np.zeros(5))
                except ArithmeticError:original=np.full(8,np.nan)
                resp=run.response(t,eps)
                for iteration in range(8):
                    delta=2e-6*.4**np.arange(5)
                    D=np.column_stack([(run.response(t,eps+np.eye(5)[i]*delta[i])[1:6]-resp[1:6])/delta[i] for i in range(5)])
                    scale=np.maximum(np.linalg.norm(D,axis=0),1e-12)
                    v=np.linalg.lstsq(D/scale,-resp[1:6],rcond=1e-8)[0]/scale
                    norm=abs(v).max();v*=min(1,.025/max(norm,1e-13))
                    for w in [1,.5,.25,.125,.0625]:
                        try:rr=run.response(t,eps+w*v)
                        except ArithmeticError:continue
                        if np.linalg.norm(rr[1:6])<np.linalg.norm(resp[1:6])*(1-1e-5):
                            eps+=w*v;resp=rr;break
                    else:break
                    if abs(resp[1:6]).max()<5e-10:break
                if abs(resp[1:6]).max()<5e-5:
                    previous=(t,eps.copy())
                run.solve(t,eps)
                capworld=run.develop_polar_rays(t,cfg['ray_steps'])
                diag,fields=run.run(t,[],True)
                rec=dict(level=lev,t=t,shape_coefficients=eps.tolist(),fixed_profile=Z,base=p.report(),original=original.tolist(),
                         corrected=resp.tolist(),**run.stats,**diag)
                np.savez_compressed(args.out/f'corrected-positive-{lev}-{ip}.npz',cap=capworld,annulus=fields,
                                   interior=run.c,height_modes=eps,Z=Z,model=cfg['model'],t=t)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:rec=dict(level=lev,t=t,failed=str(e))
            out.append(rec);print('POSITIVE_DARBOUX_AND_ACTUAL_REMAINING_REFLECTION',json.dumps(rec),flush=True)
            (args.out/'summary.json').write_text(json.dumps(out,indent=2))
if __name__=='__main__':main()
