"""Six true material position jets of the R449 finite marked collar and its outer Cauchy development."""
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
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(name+'.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


F = load('3f95_strong_waist_frenet_marked_cauchy_positions')
C, M, R0, L, times = F.C, F.M, F.R0, F.L, F.times
JET = M.F.Jet
digest = C.sha
proof_source = Path(__file__).with_name('3f95_strong_waist_positive_variable_collar.cjs')


class Collar(M.MarkedCollar):
    def __init__(self, tau):
        super().__init__()
        if not 0 <= tau <= 1:
            raise ValueError('phase outside the exact R449 interval')
        self.floor = (1+tau)/10
        self.parameter = tau
        k, lam = self.roll.k, self.roll.lam
        initial = np.r_[0., np.eye(3).ravel(), R0, 0., 0.]
        def ode(b, dense):
            def rhs(u,y):
                xi = y[0]
                l = np.sin(3*xi)/64
                d = 3*np.cos(3*xi)/64
                c = np.cos(l)
                w = np.hypot(c,d)
                beta0 = -k*((c*c+2*d*d)*np.sin(l)-9*c*l)/(lam*w**3)
                g = F.smooth((u-.04)/.11)
                v = lam*(1-g+self.floor*g)
                t = lam*((1-g)*beta0+g*b*np.sin(3*u))
                axes = y[1:10].reshape(3,3)
                e, tangent, n = axes.T
                return np.r_[k/w,np.column_stack((tangent+t*n,-e+v*n,-t*e-v*tangent)).ravel(),R0*tangent]
            result = solve_ivp(rhs,(0,L),initial,method='DOP853',rtol=4e-14,atol=1e-15,max_step=.019,dense_output=dense)
            if not result.success:
                raise ArithmeticError(result.message)
            return result
        middle = 3.85*self.floor-.08
        def residual(b):
            return ode(b,False).y[1:10,-1].reshape(3,3)[1,1]-.5
        self.root = brentq(residual,middle-.035,middle+.035,xtol=4e-11)
        self.sol = ode(self.root,True)
        T0 = np.array([0.,1.,0.])
        t = self.sol.y[1:10,-1].reshape(3,3)[:,1]
        horizontal = t - t[1]*T0
        horizontal /= np.linalg.norm(horizontal)
        s = np.dot(t,horizontal)
        axis = np.cross(T0,horizontal)
        self.register = np.stack((-horizontal,T0,axis))
        # First marked point has registered height zero; the common mirror axis is vertical.
        self.center = horizontal*(t@self.sol.y[-3:,-1])/s + axis*(1.01*axis[0])
        self.mat = []
        normal = np.array([-np.sin(L),.5,0.])
        mirror = np.eye(3)-2*np.outer(normal,normal)
        for j in range(6):
            angle=2*(j//2)*L
            rot=np.array([[np.cos(angle),-np.sin(angle),0.],[np.sin(angle),np.cos(angle),0.],[0.,0.,1.]])
            self.mat.append(rot@(mirror if j%2 else np.eye(3))@self.register)
        self.mat=np.stack(self.mat)

    def fold(self,angles):
        x=np.asarray(angles)%(2*np.pi)
        j=np.minimum((x/L).astype(int),5)
        w=x-j*L
        return j,np.where(j%2,L-w,w),np.where(j%2,-1.,1.)

    def coefficients(self,u,xi,side):
        k = self.roll.k
        xx=JET(xi,1.,0.)
        l=(3*xx).sin()/64
        d=(3*xx).cos()*(3/64)
        w=(l.cos()*l.cos()+d*d).sqrt()
        beta0=-k*((l.cos()*l.cos()+2*d*d)*l.sin()-9*l.cos()*l)/(self.roll.lam*w*w*w)
        rate=k/w.x
        original=JET(beta0.x,beta0.d*rate,(beta0.dd-beta0.d*w.d/w.x)*rate**2)
        gate,first,second=F.smooth(np.atleast_1d((u-.04)/.11))
        gate=JET(gate.reshape(u.shape),first.reshape(u.shape)/.11,second.reshape(u.shape)/.11**2)
        angle=JET(u,1.,0.)
        dens=1+(self.floor-1)*gate
        b=((1-gate)*original+gate*self.root*(3*angle).sin())/dens
        v=dens*self.roll.lam
        return JET(side*b.x,b.d,side*b.dd),JET(v.x,side*v.d,v.dd)

    def all_data(self,angles,frame=True):
        j,u,side=self.fold(angles)
        y=self.sol.sol(u.ravel()).T.reshape(u.shape+(13,))
        b,v=self.coefficients(u,y[...,0],side)
        if not frame:
            return b,v
        m=self.mat[j]
        h=m@y[...,1:10].reshape(u.shape+(3,3))
        e,t,n=h[...,0],times(side,h[...,1]),h[...,2]
        p=(m@(y[...,10:]-self.center)[...,None])[...,0]
        eu=t+times(v.x*b.x,n)
        tu=-e+times(v.x,n)
        nu=-times(v.x,times(b.x,e)+t)
        euu=tu+times(v.d*b.x+v.x*b.d,n)+times(v.x*b.x,nu)
        nuu=-times(v.d,times(b.x,e)+t)-times(v.x,times(b.d,e)+times(b.x,eu)+tu)
        return p,t,tu,e,n,b,v,eu,nu,euu,nuu

    def frame(self,angles,derivatives=True):
        if not derivatives:
            b,_=self.all_data(angles,False)
            return b.x,b.d
        p,t,tu,e,n,b,v,eu,nu,euu,nuu=self.all_data(angles)
        return p,t,tu,e,n,b.x,b.d,b.dd,eu,nu,euu,nuu

    def bare(self,r,u):
        rr,angle=np.meshgrid(np.asarray(r),np.asarray(u),indexing='ij')
        if np.min(rr)<1-2e-14 or np.max(rr)>R0+2e-14:
            raise ValueError('R449 material annulus 1..1.02')
        a=angle.copy()
        for _ in range(30):
            beta,bp=self.frame(a,False)
            delta=(rr-R0)*(rr+R0)
            v=delta/(R0+np.sqrt(R0**2+(1+beta**2)*delta))
            den=R0+v*(1-bp+beta**2)
            residual=a+np.arctan2(-beta*v,R0+v)-angle
            if np.max(abs(residual))<9e-15:break
            a-=np.clip(residual*(R0+v*(1+beta**2))/den,-.05,.05)
        else:
            raise ArithmeticError('material inverse failed')
        p,t,tu,e,n,b,la,eu,nu,euu,nuu=self.all_data(a)
        st,ct=np.sin(angle-a),np.cos(angle-a)
        er,et=times(ct,e)+times(st,t),-times(st,e)+times(ct,t)
        gr,gu=b.x*ct+st,rr*(ct-b.x*st)
        cur=la.x/den
        bare=[p+times(v,e-times(b.x,t)),er,times(rr,et),times(cur*gr**2,n),
              et+times(cur*gr*gu,n),-times(rr,er)+times(cur*gu**2,n)]
        def inverse(dx,dy):
            d=(b.x*dx+dy)/den
            return d,dx-v*b.x*d
        ar,vr=inverse(ct,st)
        au,vu=inverse(-rr*st,rr*ct)
        qxx=-R0+v*(2*b.d-1);qxy=v*(b.x-b.dd)
        def second(dx,dy,ai,vi,aj,vj):
            h=ai*aj
            cross=ai*vj+vi*aj
            return inverse(dx-qxx*h-b.x*cross,dy-qxy*h-(1-b.d)*cross)[0]
        arr=second(0.,0.,ar,vr,ar,vr)
        aru=second(-st,ct,ar,vr,au,vu)
        auu=second(-rr*ct,-rr*st,au,vu,au,vu)
        norm=[n,times(ar,nu),times(au,nu),times(ar*ar,nuu)+times(arr,nu),
              times(ar*au,nuu)+times(aru,nu),times(au*au,nuu)+times(auu,nu)]
        return bare,norm


@lru_cache(maxsize=32)
def state(parameter):
    return Collar(float(parameter))


def seam(collar,u):
    p,t,tu,e,n,b,v,eu,nu,euu,nuu=collar.all_data(np.asarray(u))
    z=v*b*b/R0
    a=times(z.x,n)
    au=times(z.d,n)+times(z.x,nu)
    auu=times(z.dd,n)+2*times(z.d,nu)+times(z.x,nuu)
    shape=v.x[...,None]/R0*np.stack((b.x*b.x,b.x,np.ones_like(b.x)),axis=-1)
    return ([p,R0*t,R0*tu],[e,eu,euu],[a,au,auu]),(p,e,t,n,shape)


# Bind the general radial shoulder producer and all six native charts to this actual rim.
C.END_TIME=1.
C.seam=seam
C.W.MovingCollar=state
C.__file__=__file__


class Family(C.PhaseFamily):
    def __init__(self,path):
        super().__init__(path)
        self.identity.update(collar_law='R449-positive-variable-ruling',directed_source=digest(proof_source),
                             physical_evaluator=digest(__file__),outer_metric='R395 away from four true stationary labels')
        self.physical=C.H.S.identity(self.identity)


def load_family(archive):
    return Family(archive)


def fixture():
    u=np.array([0.,.0011,.043,.077,.122,.164,.41,L-.004,L+.006,2*L+.00088,2.9,4.6,5.71])
    rr=np.array([1.003,1.0098,1.0114,1.018])
    old=M.MarkedCollar();results=[];chords=[]
    for ph in (0.,.5,1.):
        c=state(ph);x=np.stack(c.six(rr,u,0.,True))
        du=4.5e-7
        xp=c.six(rr+du,u,0.,True);xm=c.six(rr-du,u,0.,True)
        yp=c.six(rr,u+du,0.,True);ym=c.six(rr,u-du,0.,True)
        fd=max(np.max(abs((p[i]-m[i])/(2*du)-x[j])) for p,m,i,j in
               ((xp,xm,0,1),(xp,xm,1,3),(xp,xm,2,4),(yp,ym,0,2),(yp,ym,1,4),(yp,ym,2,5)))
        peak=0.
        for up in (False,True):
            z=np.stack(c.six(rr,u,0.,up));t0=np.stack(old.six(rr,u,0.,up))
            J=np.moveaxis(z[1:3],0,-2);J0=np.moveaxis(t0[1:3],0,-2)
            inv=np.linalg.inv(np.linalg.cholesky(J0@J0.swapaxes(-1,-2)))
            peak=max(peak,np.max(abs(np.linalg.eigvalsh(inv@(J@J.swapaxes(-1,-2))@inv.swapaxes(-1,-2)-np.eye(2)))))
        edge=seam(c,u)[0];jets=c.bare([R0],u)[0]
        gap=max(np.max(abs(z[0]-ref)) for z,ref in zip(jets,(edge[0][0],edge[1][0],edge[0][1],edge[2][0],edge[1][1],edge[0][2])))
        pts=c.six([1.01],[0.,2*L],0.,True)[0][0]
        chords.append(float(np.linalg.norm(pts[1]-pts[0])))
        if max(fd/2e-5,peak/2e-11,gap/4e-12)>=1:
            raise ArithmeticError(('R449 real six jets',float(fd),float(peak),float(gap)))
        results.append(dict(parameter=ph,root=c.root,gram=peak,seam=gap,six_fd=fd,chord=chords[-1]))
    if not 5.1770e-6<chords[0]-chords[-1]<5.2108e-6:
        raise ArithmeticError(chords)
    print(json.dumps(dict(stage='R449-real-all-sector-position-derivatives',data=results)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('directory',nargs='?',type=Path);p.add_argument('--fixture',action='store_true')
    p.add_argument('--mode',type=int,default=72);p.add_argument('--cells',type=int,default=60)
    p.add_argument('--angles',type=int,default=304);p.add_argument('--end',type=float,default=1.035)
    p.add_argument('--intervals',type=int,default=4)
    a=p.parse_args()
    if a.fixture:fixture()
    else:
        path=C.produce(a.directory,a.mode,a.angles,a.cells,a.end,a.intervals)
        f=Family(path);C.observe(f,2*a.cells+1,263,2*a.intervals+1);C.complete(f,43,107,9)
