"""Analytic material six-jets of the closed unequal-packet position with exact transverse metric."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
SPEC=importlib.util.spec_from_file_location('native',HERE/'3f95_strong_unequal_packet_seed.py')
N=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(N)
EXPECTED='69d46e4e2fed01107898f8d8c40547b06c911d81c83733b61d30fd2e83f97b41'


class Rule:
    """Gauss primitives shared between the frozen reference and every real position phase."""
    def __init__(self,s,x,y,order):
        self.seed=s; self.x=np.atleast_1d(np.asarray(x,float));self.y=np.atleast_1d(np.asarray(y,float))
        self.a,self.ap,self.app,self.appp=s._taper(self.x);self.quad=s._integration(order)
        nodes,weights,self.primitive,_,_=self.quad
        self.nodes=nodes
        edge=4*s.WIDTH
        self.knots=np.unique(np.r_[-edge,s.Y_KNOTS,self.y[(self.y>-edge)&(self.y<edge)],edge])
        self.half=np.diff(self.knots)/2
        self.off=self.knots[:-1]+self.half
        self.yn=(self.off[:,None]+self.half[:,None]*nodes).ravel()
        self.all_y=np.r_[self.yn,self.knots]
        self.knot_id=np.searchsorted(self.knots,self.y.clip(-edge,edge))
        self.w=(self.half[:,None]*weights).ravel()
        self.ordered=self.w.size
        self.w/=self.w.sum()
        self.indices=np.repeat(np.arange(len(self.half)),order)
        self.mass=self.half[:,None]*weights
        loc=np.minimum(abs(self.all_y)/s.WIDTH,4.)
        self.num=np.minimum(loc.astype(int),3)
        self.p,self.dp=s._pulse(np.clip(loc-self.num,0,1))
        self.q=4*self.p*(1-self.p)
        self.dp/=s.WIDTH

    def spline_primitive(self,nodal):
        """Integrate each nodal field from its left edge and return all material Gauss nodes and endpoints."""
        n=len(self.x);k=len(self.half);order=len(self.nodes);dim=nodal.shape[-1]
        f=nodal.reshape(n,k,order,dim)
        inc=np.einsum('ki,nkic->nkc',self.mass,f,optimize=False)
        at=np.concatenate((np.zeros((n,1,dim)),np.cumsum(inc,axis=1)),axis=1)
        interior=at[:,:-1,None,:]+self.half[None,:,None,None]*np.einsum('ij,nkjc->nkic',self.primitive,f,optimize=False)
        return np.concatenate((interior.reshape(n,-1,dim),at),axis=1)

    def native(self,t):
        s=self.seed;a=self.a[:,None];p=self.ap[:,None];j=self.app[:,None]
        b=s._compensator(self.a,t,self.quad)
        f=s._force(self.all_y,self.a,t,b)
        gamma=self.spline_primitive(f[:,:self.ordered,:8]);gamma[:,:,0]-=4*s.WIDTH
        h=s._Q(gamma,f)
        U=self.spline_primitive(h[:,:self.ordered])
        Y,Z,Ya,Za,Yaa,Zaa=np.moveaxis(gamma[:,:,:6],-1,0)
        T,Ta,Taa=np.moveaxis(h,-1,0)
        Ty=gamma[:,:,2]*f[:,:,8]+gamma[:,:,3]*f[:,:,9]+f[:,:,2]*f[:,:,0]+f[:,:,3]*f[:,:,1]
        w=-p*T;wx=-j*T-p*p*Ta;wxx=-self.appp[:,None]*T-3*p*j*Ta-p**3*Taa
        wy=-p*Ty
        b,b1,b2,_=b.T[:,:,None];q=self.q[None,:];speed=1+b*q
        vx=b1*p*q;vxx=(b2*p*p+b1*j)*q
        vy=b*4*(1-2*self.p)*self.dp*np.sign(self.all_y)
        g=np.stack((w*w+b*q*(2+b*q),2*(w*wx+speed*vx),
                    2*(wx*wx+w*wxx+vx*vx+speed*vxx),2*(w*wy+speed*vy)),axis=0)
        # The first component is g_yy-1 to avoid cancellation at the flat join.
        use=np.arange(len(self.knots))+self.ordered
        base=U[:,use]
        x=self.x[:,None]-p*base[:,:,0]
        Xx=1-j*base[:,:,0]-p*p*base[:,:,1]
        Xxx=-self.appp[:,None]*base[:,:,0]-3*p*j*base[:,:,1]-p**3*base[:,:,2]
        return g,(w,wx,wxx,wy),(x,Xx,Xxx)

    def target(self):
        g=None
        for t in self.seed.FROZEN_PHASES:
            row=self.native(t)[0]
            g=row.copy() if g is None else g+row
        return g/len(self.seed.FROZEN_PHASES)

    def phase(self,t,g):
        s=self.seed;a=self.a;v=(self.p*np.sign(self.all_y)*s.cosines(t)[self.num])[None,:]
        vy=(self.dp*s.cosines(t)[self.num])[None,:]
        _,(w,wx,wxx,wy),(x,Xx,Xxx)=self.native(t)
        z=g[0]-w*w;L=np.sqrt(1+z);Lm=z/(1+L)
        Lx=(g[1]/2-w*wx)/L
        Lxx=(g[2]/2-wx*wx-w*wxx-Lx*Lx)/L
        Ly=(g[3]/2-w*wy)/L
        k=self.ordered
        ordinary=a>0
        beta=np.full(a.shape,s.THETA)
        for i in np.flatnonzero(ordinary):
            ai=a[i];vk=v[0,:k]
            lo=.0405391;hi=.0406609
            def residual(z):
                tau=ai*z*vk/2
                return np.dot(self.w,Lm[i,:k]/(ai*ai)-2*L[i,:k]*(np.sin(tau)/ai)**2)
            if not (residual(lo)>0>residual(hi)):
                raise ArithmeticError(('closing bracket',self.x[i],ai,residual(lo),residual(hi)))
            for _ in range(45):
                z0=(lo+hi)/2
                if residual(z0)>0:lo=z0
                else:hi=z0
            beta[i]=(lo+hi)/2
        angle=(a*beta)[:,None];q=angle*v;c=np.cos(q);sn=np.sin(q)
        def avg(H):return H[:,:k]@self.w
        den=avg(L*v*sn);at1=np.zeros_like(a);at2=np.zeros_like(a)
        at1[ordinary]=avg(Lx*c)[ordinary]/den[ordinary]
        b=at1[:,None]*v
        at2[ordinary]=avg((Lxx-L*b*b)*c-2*Lx*b*sn)[ordinary]/den[ordinary]
        b2=at2[:,None]*v
        f=np.stack((L*c,L*sn,Lx*c-L*b*sn,Lx*sn+L*b*c,
                    (Lxx-L*b*b)*c-(2*Lx*b+L*b2)*sn,
                    (Lxx-L*b*b)*sn+(2*Lx*b+L*b2)*c),axis=-1)
        V=self.spline_primitive(f[:,:k])[:,self.ordered:];V[:,:,0]-=4*s.WIDTH
        knot=np.arange(len(self.knots))+k
        pack=lambda x,y,z:np.stack((x,y,z),axis=-1)
        u=f[:,knot]
        P=pack(x,V[:,:,0],V[:,:,1]);S=pack(Xx,V[:,:,2],V[:,:,3]);U=pack(w[:,knot],u[:,:,0],u[:,:,1])
        A=pack(Xxx,V[:,:,4],V[:,:,5]);B=pack(wx[:,knot],u[:,:,2],u[:,:,3])
        D=pack(wy,(Ly*c-L*angle*vy*sn),(Ly*sn+L*angle*vy*c))[:,knot]
        dep=np.max(abs(P[:,-1,:]-np.stack((self.x,np.full_like(self.x,4*s.WIDTH),0*self.x),axis=-1)))
        GG=(U*U).sum(axis=-1)-1-g[0][:,knot]
        if dep>3e-11 or np.max(abs(GG))>2e-14:raise ArithmeticError(('physical G/closing check',dep,float(np.max(abs(GG)))))
        out=[e[:,self.knot_id,:].copy() for e in (P,S,U,A,B,D)]
        outside=abs(self.y)>=4*s.WIDTH
        if np.any(outside):
            for e in out:e[:,outside]=0
            out[0][:,outside,0]=self.x[:,None];out[0][:,outside,1]=self.y[outside]
            out[1][:,outside,0]=1;out[2][:,outside,1]=1
        return tuple(out),beta


class Surface:
    def __init__(self,order=12):
        if hashlib.sha256(Path(N.__file__).read_bytes()).hexdigest()!=EXPECTED:raise ValueError('native identity')
        self.s=N.build();self.order=order
    def evaluate(self,x,y,t,held=False):
        R=Rule(self.s,x,y,self.order);g=R.target();j,b=R.phase(t,g)
        if held:
            C=Rule(self.s,[0.],[self.s.H_CENTER],self.order);q,bt=C.phase(t,C.target());cen=q[0][0,0]
            j[0][:]-=cen
            ang=-bt[0]*np.cos(t);co=np.cos(ang);sn=np.sin(ang)
            for p in j:
                yy=p[:,:,1].copy();zz=p[:,:,2].copy();p[:,:,1]=co*yy-sn*zz;p[:,:,2]=sn*yy+co*zz
            j[0][:,:,1]+=self.s.H_CENTER
        return j


def fixture():
    a=Surface(10);b=Surface(14);xx=np.array([0.,.03,.111,.148,.259,.337,.401,.42]);yy=np.array([-.0388,-.009431,0,.0047,.01018,.02317,.0369,.0388])
    y=a.evaluate(xx,yy,.62);z=b.evaluate(xx,yy,.62)
    qerr=max(float(np.max(abs(c-d))) for c,d in zip(y,z))
    fd=[];h=3e-7
    for dx,dy,idx in ((h,0.,(1,3,4)),(0.,h,(2,4,5))):
        A=a.evaluate(xx+dx,yy+dy,.62);B=a.evaluate(xx-dx,yy-dy,.62)
        for k,j in enumerate(idx):
            fd.append(float(np.max(abs((A[k]-B[k])/(2*h)-y[j])[:,1:-1])))
    hold=a.evaluate([-.109,.108],[.00465,.00485,.00505],.16,True)[0]
    hold1=a.evaluate([-.109,.108],[.00465,.00485,.00505],2.31,True)[0]
    H=float(abs(hold-hold1).max())
    if not(qerr<1e-6 and max(fd)<5e-5 and H<1e-12):raise ArithmeticError((qerr,fd,H))
    return dict(native=EXPECTED,orders_10_14=qerr,position_and_derivative_fd=fd,grip=H)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--fixture',action='store_true');args=p.parse_args()
    if args.fixture:print(json.dumps(fixture()))
