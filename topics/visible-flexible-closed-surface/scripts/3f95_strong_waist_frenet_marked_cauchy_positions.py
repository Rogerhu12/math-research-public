"""Physical six material jets and true outer Cauchy trace for the finite R446 deformation."""
import argparse
import hashlib
import importlib.util
import json
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def load(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod


C=load('3f95_strong_waist_moving_collar_complete_positions')
M=C.W.M
R0=51/50
L=np.pi/3
TIMEMAX=.477
times=M.times
old_science=C.sha(C.__file__)


def smooth(z):
    if np.ndim(z)==0:
        if z<=0:return 0.
        if z>=1:return 1.
        return z**5*(126+z*(-420+z*(540+z*(-315+70*z))))
    t=np.clip(z,0.,1.)
    val=t**5*(126+t*(-420+t*(540+t*(-315+70*t))))
    slope=630*t**4*(1-t)**4
    second=2520*t**3*(1-t)**3*(1-2*t)
    return val,slope,second


class Frenet(M.MarkedCollar):
    def __init__(self,B):
        super().__init__()
        self.B=float(B)
        if not 0<=B<=TIMEMAX+1e-14:raise ValueError('B outside R446')
        k=self.roll.k;lam=self.roll.lam
        w=np.sqrt(1+(3/64)**2)
        self.start_frame=np.array([[0.,-1/w,(3/64)/w],[1.,0.,0.],[0.,(3/64)/w,1/w]])
        self.start_gamma=self.roll.ode.sol(0.)[1:]-self.roll.center
        initial=np.r_[0.,self.start_frame.ravel(),np.zeros(3)]
        sign=np.diag([1.,1.,-1.])
        def solve(A,dense):
            def rhs(u,y):
                xi=y[0];ell=np.sin(3*xi)/64;d=3*np.cos(3*xi)/64
                c=np.cos(ell);ws=np.hypot(c,d)
                beta0=-k*((c*c+2*d*d)*np.sin(ell)-9*c*ell)/(lam*ws**3)
                chi=smooth((min(u,L-u)-.09)/.23)
                beta=beta0+chi*(A*beta0+4*self.B*np.cos(3*u))
                omega=-lam*beta
                F=y[1:10].reshape(3,3);T,N,H=F.T
                return np.r_[k/ws,np.column_stack((k*N,-k*T+omega*H,-omega*N)).ravel(),R0*T]
            sol=solve_ivp(rhs,(0,L),initial,method='DOP853',rtol=8e-14,atol=2e-15,
                          dense_output=dense,max_step=.014)
            if not sol.success:raise ArithmeticError(sol.message)
            q=sol.y[1:10,-1].reshape(3,3)@sign@self.start_frame.T
            return sol,q
        self.A=0. if self.B==0 else brentq(lambda a:np.trace(solve(a,False)[1]),-.07,.04,xtol=6e-13)
        self.sol,Q=solve(self.A,True)
        self.Q=Q
        self.rotations=np.stack([np.linalg.matrix_power(Q,j) for j in range(7)])
        end=self.sol.y[-3:,-1]
        self.trans=np.vstack((np.zeros(3),np.cumsum(self.rotations[:6]@end,axis=0)))
        if np.max(np.abs(self.rotations[6]-np.eye(3)))>2e-12 or np.max(abs(self.trans[-1]))>3e-12:
            raise ArithmeticError('true shooting did not close')

    def frame(self,angles,derivatives=True):
        angles=np.asarray(angles)
        a=angles%(2*np.pi)
        num=np.minimum(np.floor(a/L).astype(int),5)
        u=np.clip(a-num*L,0.,L)
        val=self.sol.sol(u.ravel()).T.reshape(u.shape+(13,))
        xi=val[...,0]
        Q=self.rotations[num]
        F=Q@val[...,1:10].reshape(u.shape+(3,3))
        T,N=F[...,0],F[...,1]
        H=F[...,2]*np.where(num%2, -1.,1.)[...,None]
        p=self.start_gamma+self.trans[num]+(Q@val[...,10:,None])[...,0]
        J=M.F.Jet
        x=J(xi,1.,0.)
        l=(3*x).sin()/64;d=(3*x).cos()*(3/64);dd=-9*l
        c=l.cos();at=l.sin();w=(c*c+d*d).sqrt()
        k,lam=self.roll.k,self.roll.lam
        b0=-k*((c*c+2*d*d)*at+c*dd)/(lam*w*w*w)
        rate=k/w.x
        b1=rate*b0.d
        b2=rate**2*(b0.dd-b0.d*w.d/w.x)
        gv,g1,g2=smooth((np.minimum(u,L-u)-.09)/.23)
        g1=g1*np.where(u<L/2,1.,-1.)/.23
        g2=g2/.23**2
        q=3*u
        z=self.A*b0.x+4*self.B*np.cos(q)
        z1=self.A*b1-12*self.B*np.sin(q)
        z2=self.A*b2-36*self.B*np.cos(q)
        side=np.where(num%2,-1.,1.)
        beta=side*(b0.x+gv*z)
        bp=side*(b1+g1*z+gv*z1)
        bpp=side*(b2+g2*z+2*g1*z1+gv*z2)
        if not derivatives:return beta,bp
        e=(-N+lam*H)/k;n=np.cross(e,T)
        eu=T+times(lam*beta,n)
        na=-lam*(times(beta,e)+T)
        euu=k*N+lam*(times(bp,n)+times(beta,na))
        naa=-lam*(times(bp,e)+times(beta,eu)+k*N)
        return p,T,N,e,n,beta,bp,bpp,eu,na,euu,naa

    def bare(self,r,u):
        rr,angle=np.meshgrid(np.asarray(r),np.asarray(u),indexing='ij')
        if rr.min()<1-2e-14 or rr.max()>R0+2e-14:raise ValueError('Frenet annulus range')
        a=angle.copy()
        for _ in range(35):
            beta,bp=self.frame(a,False)
            disc=R0*R0+(1+beta*beta)*(rr-R0)*(rr+R0)
            if np.min(disc)<=0:raise ArithmeticError('negative ruling discriminant')
            v=(rr-R0)*(rr+R0)/(R0+np.sqrt(disc));den=R0+v*(1-bp+beta*beta)
            err=a+np.arctan2(-beta*v,R0+v)-angle
            if np.max(abs(err))<1e-14:break
            # The exact inverse is increasing. Limit Newton overshoots around the small-J sectors.
            a-=np.clip(err*(R0+v*(1+beta**2))/den,-.04,.04)
        else:raise ArithmeticError('ruling inverse')
        p,T,N,e,n,beta,bp,bpp,eu,na,euu,naa=self.frame(a)
        st,ct=np.sin(angle-a),np.cos(angle-a)
        er=times(ct,e)+times(st,T);et=-times(st,e)+times(ct,T)
        gr=beta*ct+st;gu=rr*(ct-beta*st);cur=self.roll.lam/den
        base=[p+times(v,e-times(beta,T)),er,times(rr,et),times(cur*gr**2,n),
              et+times(cur*gr*gu,n),-times(rr,er)+times(cur*gu**2,n)]
        def inv(dx,dy):
            da=(beta*dx+dy)/den
            return da,dx-v*beta*da
        ar,vr=inv(ct,st);au,vu=inv(-rr*st,rr*ct)
        qxx=-R0+v*(2*bp-1);qxy=v*(beta-bpp)
        def second(dx,dy,ai,vi,aj,vj):
            ab=ai*aj;cross=ai*vj+vi*aj
            return inv(dx-qxx*ab-beta*cross,dy-qxy*ab-(1-bp)*cross)[0]
        arr=second(0.,0.,ar,vr,ar,vr);aru=second(-st,ct,ar,vr,au,vu);auu=second(-rr*ct,-rr*st,au,vu,au,vu)
        nod=[n,times(ar,na),times(au,na),times(ar**2,naa)+times(arr,na),
             times(ar*au,naa)+times(aru,na),times(au**2,naa)+times(auu,na)]
        return base,nod


@lru_cache(maxsize=32)
def actual_collar(b):
    return Frenet(float(b))


def actual_seam(f,angles):
    k,lam=f.roll.k,f.roll.lam
    p,T,N,e,n,b,bp,bpp,eu,nu,euu,nuu=f.frame(angles)
    A=times(lam*b*b/R0,n)
    Au=(lam/R0)*(times(2*b*bp,n)+times(b*b,nu))
    Auu=(lam/R0)*(times(2*(bp**2+b*bpp),n)+times(4*b*bp,nu)+times(b*b,nuu))
    return ([p,R0*T,R0*k*N],[e,eu,euu],[A,Au,Auu]),(p,e,T,n,(lam/R0)*np.stack((b*b,b,np.ones_like(b)),axis=-1))


# Keep established physical shoulder assembly and original complete target with a separately identified new motion.
C.W.MovingCollar=actual_collar
C.seam=actual_seam
C.END_TIME=TIMEMAX
C.__file__=__file__


class Family(C.PhaseFamily):
    def __init__(self,archive):
        super().__init__(archive)
        self.identity.update(parent_geometry_kernel=old_science,frenet_law='R446-FS-periodic-B-in-[0,477/1000]',
                             frenet_proof_source='9235f159b4d2b88d9eee9738168fda8b8240afd6')
        self.physical=C.H.S.identity(self.identity)


def load_family(archive):
    return Family(archive)


def fixture():
    u=np.array([0.,.13,.26,.37,.47,.53,.81,1.1,2.02,2*np.pi/3,3.6,4.1,5.83])
    r=np.array([1.003,1.0098,1.0117,1.018])
    ref=actual_collar(0.);prior=M.MarkedCollar()
    x0=np.stack(ref.six(r,u,0.,True,True));true=np.stack(prior.six(r,u,0.,True,True))
    gap=float(np.max(abs(x0-true)));records=[]
    for b in [TIMEMAX/2,TIMEMAX]:
        f=actual_collar(b);x=np.stack(f.six(r,u,0.,True,True))
        eps=.00000045;xp=np.stack(f.six(r+eps,u,0.,True,True));xm=np.stack(f.six(r-eps,u,0.,True,True))
        yp=np.stack(f.six(r,u+eps,0.,True,True));ym=np.stack(f.six(r,u-eps,0.,True,True))
        fd=max(float(np.max(abs((t[i]-s[i])/(2*eps)-x[j]))) for t,s,i,j in
               ((xp,xm,0,1),(xp,xm,1,3),(xp,xm,2,4),(yp,ym,0,2),(yp,ym,2,5)))
        j0=np.moveaxis(x0[1:3],0,-2);g=j0@j0.swapaxes(-1,-2);inv=np.linalg.inv(np.linalg.cholesky(g))
        jt=np.moveaxis(x[1:3],0,-2);gram=float(np.max(abs(np.linalg.eigvalsh(inv@(jt@jt.swapaxes(-1,-2))@inv.swapaxes(-1,-2)-np.eye(2)))))
        trace=actual_seam(f,u)[0];cuff=f.bare([R0],u)[0]
        seam=max(float(np.max(abs(cuff[i][0]-p))) for i,p in enumerate((trace[0][0],trace[1][0],trace[0][1],trace[2][0],trace[1][1],trace[0][2])))
        if fd>2e-5 or gap>8e-11 or gram>3e-11 or seam>3e-12:raise ArithmeticError((b,fd,gap,gram,seam))
        records.append(dict(B=b,A=f.A,position_six_FD=fd,initial_six_gap=gap,marked_metric=gram,outer_six=seam))
    print(json.dumps(dict(stage='R446-true-physical-six-jets',records=records)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('directory',nargs='?',type=Path);p.add_argument('--fixture',action='store_true')
    p.add_argument('--mode',type=int,default=36);p.add_argument('--cells',type=int,default=80);p.add_argument('--end',type=float,default=1.04)
    p.add_argument('--angles',type=int,default=160);p.add_argument('--time-intervals',type=int,default=4);p.add_argument('--observe',type=int,default=0)
    a=p.parse_args()
    if a.fixture:
        fixture()
    else:
        path=a.directory/'physical.npz' if a.observe else C.produce(a.directory,a.mode,a.angles,a.cells,a.end,a.time_intervals)
        f=Family(path);C.observe(f,3*a.cells+1,a.observe or 263,2*a.time_intervals+1);C.complete(f,25,61,5)
