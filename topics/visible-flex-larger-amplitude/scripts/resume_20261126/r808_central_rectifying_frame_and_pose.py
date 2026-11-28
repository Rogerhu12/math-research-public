#!/usr/bin/env python3
"""Two actual rectangular central strips; position and frame shoots on the polynomial-waist material circle."""
import numpy as np
from scipy.interpolate import BSpline, BPoly
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation
from r742_tilted_disk_two_jets import J, unary, gather, cap_s7
from r808_balanced_two_caps_and_whole_graph import material,cast,ORIGIN,Y

I=np.eye(3)

def reference(s,o):
    (x,_),(z,_)=material.section(J(np.asarray(s),s=1.),o)
    return np.stack([np.stack((getattr(x,k),np.zeros_like(x.v),getattr(z,k)),axis=-1) for k in ('v','s','ss')],axis=-2)

def domains(o):
    Q=material.quarter(o); edge=material.anchor(o)
    return 4*Q,[(edge,2*Q-edge),(2*Q+edge,4*Q-edge)]

# The R792 exponential-coordinate interval Jacobian.
def cross_matrix(w):
    a,b,c=w.T;z=np.zeros_like(a)
    return np.stack((z,-c,b,c,z,-a,-b,a,z),axis=-1).reshape(-1,3,3)
def left_jac(w):
    z=np.linalg.norm(w,axis=1);a=np.empty_like(z);b=np.empty_like(z);small=z<.001
    x=z[small]**2;a[small]=.5-x/24+x*x/720;b[small]=1/6-x/120+x*x/5040
    q=z[~small];a[~small]=2*(np.sin(q/2)/q)**2;b[~small]=(q-np.sin(q))/q**3
    h=cross_matrix(w)
    return I+a[:,None,None]*h+b[:,None,None]*(h@h)

class Control:
    def __init__(self,ell,n):
        self.n=n; t=np.linspace(0.,1,n+6); t=ell*(1-np.cos(np.pi*t))/2
        self.b=BSpline(np.r_[np.zeros(3),t,np.full(3,ell)],np.pad(np.eye(n),((4,4),(0,0))),3)
        self.db=self.b.derivative(); self.d=self.db.c[:len(self.db.t)-self.db.k-1]
    def words(self,x):
        n=self.n;raw=x[n:]; b=.447/.975; u=b*self.d@raw; scale=(1+np.sum(u**8))**(-1/8)
        ds=-scale**9*b*(u**7@self.d)
        return x[:n],raw*scale,scale*np.eye(n)+np.outer(raw,ds)
    def values(self,r,x):
        k,e,je=self.words(x); bs=self.b(r)
        return bs@k,bs@e,bs,bs@je

class Arc:
    def __init__(self,side,o,count,n):
        self.side=side; self.o=o; P,dom=domains(o); a,b=dom[side]; self.a=a; self.b=b
        Q=P/4; base=np.array(material.SC); seams=np.unique(np.concatenate([j*Q+(base if j%2==0 else Q-base) for j in range(4)]))
        self.ctrl=Control(b-a,n); stations=np.sort(np.r_[np.linspace(a,b,count+1),a+self.ctrl.b.t,seams[(seams>a)&(seams<b)]])
        self.s=stations[np.r_[True,np.diff(stations)>1e-12]]; self.s[0]=a;self.s[-1]=b
        q=reference(self.s,o);self.r0=q[:,0];self.t0=q[:,1];self.n0=np.cross(Y,self.t0)
        self.k0=np.einsum('ij,ij->i',self.n0,q[:,2]);self.h=np.diff(self.s);self.r=self.s-a
        self.rm=(self.r[1:]+self.r[:-1])/2; q=reference(self.rm+a,o);self.tm=q[:,1]
        self.km=np.einsum('ij,ij->i',np.cross(Y,self.tm),q[:,2]); self.dq=np.diff(self.r0,axis=0)
    def curvatures(self,r,k0,x):
        k,e,b,je=self.ctrl.values(r,x)
        return k0+k,e,b,je
    def integrate(self,x,jac=False):
        c=self.ctrl;k,eta,b,je=self.curvatures(self.rm,self.km,x);dk=k-self.km
        w=self.h[:,None]*(dk[:,None]*Y+(eta*k)[:,None]*self.tm)
        ro=Rotation.from_rotvec(w).as_matrix();half=Rotation.from_rotvec(w*.5).as_matrix()
        A=np.empty((len(self.r),3,3));A[0]=I
        for j,R in enumerate(ro):A[j+1]=A[j]@R
        amid=A[:-1]@half;ch=np.einsum("ijk,ik->ij",amid,self.dq)
        displacement=np.vstack((np.zeros(3),np.cumsum(ch-self.dq,axis=0)))
        if not jac:return A,displacement
        # Every interval's oriented screw and midpoint subincrement act on all remaining chords.
        n=c.n;dw=np.concatenate(((Y+eta[:,None]*self.tm)[:,:,None]*b[:,None,:],
                               (k[:,None]*self.tm)[:,:,None]*je[:,None,:]),axis=2)*self.h[:,None,None]
        full=A[:-1]@left_jac(w)@dw;mid=.5*(A[:-1]@left_jac(.5*w)@dw)
        rest=np.cumsum(ch[::-1],axis=0)[::-1]-ch
        jp=np.sum(np.cross(full.transpose(0,2,1),rest[:,None,:])+np.cross(mid.transpose(0,2,1),ch[:,None,:]),axis=0).T
        jw=full.sum(axis=0)
        jr=np.stack([np.cross(jw.T,A[-1,:,i]).T for i in range(3)],axis=1)
        return A,displacement,np.vstack((jp,jr.reshape(9,2*n)))
    def targets(self,guide):
        R0,R1=(guide.Q,I) if self.side==0 else (I,guide.Q)
        d0,d1=(guide.d,np.zeros(3)) if self.side==0 else (np.zeros(3),guide.d)
        q=self.r0[-1]-ORIGIN
        return R0,d0,R0.T@R1,R0.T@((R1-R0)@q+d1-d0)
    def shoot(self,guide,x0,it,penalty):
        start,d0,R1,dgoal=self.targets(guide); eye=np.eye(len(x0)); last=[None,None,None]
        def obj(x):
            if last[0] is not None and np.array_equal(last[0],x):return last[1:]
            R,d,j=self.integrate(x,True);rr=np.r_[d[-1]-dgoal,(R[-1]-R1).ravel()]
            last[:]=[x.copy(),np.r_[rr,penalty*x],np.vstack((j,penalty*eye))];return last[1:]
        if not guide.phase:return x0*0.,[0,0,0.,0.]
        ans=least_squares(lambda x:obj(x)[0],x0,jac=lambda x:obj(x)[1],max_nfev=it,ftol=1e-12,gtol=1e-12,xtol=1e-12)
        return ans.x,[int(ans.status),int(ans.nfev),float(ans.cost),float(ans.optimality)]

def spline(sp,j):
    vals=[sp(j.v,i) for i in range(3)]
    return tuple(unary(j,*v) for v in zip(*[a.T for a in vals]))

def rigid(p,R,d):
    return tuple(ORIGIN[j]+d[j]+sum(R[j,k]*(p[k]-ORIGIN[k]) for k in range(3)) for j in range(3))

class Strip:
    def __init__(self,arc,word,guide):
        self.arc=arc; self.start,self.d0,goal,dgoal=arc.targets(guide); R,d,jac=arc.integrate(word,True)
        r=arc.r; c=arc.ctrl; k,e,_,_=arc.curvatures(r,arc.k0,word); ew=c.words(word)[1]
        self.eta=BSpline(c.b.t,c.b.c@ew,c.b.k);ep,epp=self.eta(r,1),self.eta(r,2)
        t=np.einsum('ijk,ik->ij',R,arc.t0); n=np.einsum('ijk,ik->ij',R,arc.n0); b=R[:,:,1]
        self.g=BPoly.from_derivatives(r,list(zip(arc.r0+d,t,k[:,None]*n)))
        self.ruler=BPoly.from_derivatives(r,list(zip(b+e[:,None]*t,ep[:,None]*t,epp[:,None]*t+(ep*k)[:,None]*n)))
        # Repair the true terminal rigid motion on an open collar. Both its real spatial derivatives
        # and the collar's resulting Gram are retained in the closed field, independently of solve status.
        self.goal=goal;self.delta0=dgoal;self.target=arc.r0[-1];self.rend=r[-1]
        self.start_ref=arc.r0[0];self.station=arc.b-.12*(arc.b-arc.a)
        self.defect=[float(np.linalg.norm(d[-1]-dgoal)),float(np.linalg.norm(R[-1]-goal))]
        twist=jac[3:].reshape(3,3,-1); rotjac=sum(np.cross(R[-1,:,i],twist[:,i,:].T).T for i in range(3))/2
        self.svd=np.linalg.svd(np.vstack((jac[:3],rotjac)),compute_uv=False).tolist()
        self.minimum_D=1-.447*float(np.max(abs(c.d@ew)))
    def local(self,s,y):
        S=s-self.arc.a; r0=np.clip(S.v,0.,self.rend);lo=np.zeros_like(r0); hi=np.full_like(r0,self.rend)
        for _ in range(8):
            f=r0+y.v*self.eta(r0)-S.v;D=1+y.v*self.eta(r0,1);lo=np.where(f<0,r0,lo);hi=np.where(f>0,r0,hi)
            trial=r0-f/D;r0=np.where((trial>=lo)&(trial<=hi),trial,(lo+hi)/2)
        mask=np.abs(r0+y.v*self.eta(r0)-S.v)>3e-13
        if np.any(mask):
            a,b=lo[mask],hi[mask];sv,yv=S.v[mask],y.v[mask]
            for _ in range(53):
                mid=(a+b)/2;left=mid+yv*self.eta(mid)<sv;a=np.where(left,mid,a);b=np.where(left,b,mid)
            r0[mask]=(a+b)/2
        e,ep,epp=[self.eta(r0,i) for i in range(3)];D=1+y.v*ep;rs=(S.s-y.s*e)/D;ra=(S.a-y.a*e)/D
        def dd(q,z,a,b,ya,yb):return (q-z*e-ep*(ya*b+yb*a)-y.v*epp*a*b)/D
        r=J(r0,rs,ra,dd(S.ss,y.ss,rs,rs,y.s,y.s),dd(S.sa,y.sa,rs,ra,y.s,y.a),dd(S.aa,y.aa,ra,ra,y.a,y.a))
        g=spline(self.g,r);v=spline(self.ruler,r);free=[g[j]+y*v[j] for j in range(3)]
        (x,_),(z,_)=material.section(s,self.arc.o); P=(x,y,z)
        goal=tuple(self.target[j]+self.delta0[j]+sum(self.goal[j,k]*(P[k]-self.target[k]) for k in range(3)) for j in range(3))
        # Merely setting the final collar to another pose would make a seam. Blend the residual
        # with the continuation of the actual computed end/frame errors, instead of killing interior shape.
        f=cap_s7((s-self.station)/(.08*(self.arc.b-self.arc.a)))
        return rigid(tuple(a+f*(b-a) for a,b in zip(free,goal)),self.start,self.d0)

class Sphere:
    def __init__(self,guide,arcs,words):
        self.guide=guide;self.o=guide.order;self.strips=[Strip(a,w,guide) for a,w in zip(arcs,words)]
    def center(self,s,y):
        P,dom=domains(self.o);labels=np.mod(s.v,P);(x,_),(z,_)=material.section(s,self.o);p=(x,y,z)
        moved=(labels<dom[0][0])|(labels>dom[1][1]);w=rigid(p,self.guide.Q,self.guide.d)
        vals=[[np.where(moved,a,b) for a,b in zip(cast(p1,s.v.shape).parts(),cast(p2,s.v.shape).parts())] for p1,p2 in zip(w,p)]
        for strip,(a,b) in zip(self.strips,dom):
            idx=(labels>=a)&(labels<=b)
            if not np.any(idx):continue
            def sub(j):return J(*(item[idx] for item in cast(j,s.v.shape).parts()))
            sj=sub(s);sj.v=labels[idx];v=strip.local(sj,sub(y))
            for j in range(3):
                for k,arr in enumerate(cast(v[j],sj.v.shape).parts()):vals[j][k][idx]=arr
        return tuple(J(*vs) for vs in vals)
    def field(self,ch,s,u):
        f=self.guide.field(ch,s,u)
        if not self.guide.phase or ch.startswith(('cap','normal')):return f
        s,u=np.broadcast_arrays(np.asarray(s,float),np.asarray(u,float));sh=s.shape;j=J(s.ravel(),s=1.);v=J(u.ravel(),a=1.)
        y=v if ch=='center' else (1 if ch.endswith('+') else -1)*(material.B+material.mer(v,self.o)[0])
        (x,_),(z,_)=material.section(j,self.o); old=self.guide.physical(x,y,z);new=self.center(j,y)
        gate=J(1.) if ch=='center' else 1-cap_s7(v/(material.L0-.015))
        return f+gather([gate*(a-b) for a,b in zip(new,old)],s.size).reshape(sh+(6,3))
