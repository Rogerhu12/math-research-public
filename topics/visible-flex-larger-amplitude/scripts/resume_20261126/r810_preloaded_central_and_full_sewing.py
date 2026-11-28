#!/usr/bin/env python3
"""R810 physical central frames, full rectifying developments, and both real cap collars."""
from functools import lru_cache
import numpy as np
from scipy.interpolate import BPoly
from r742_tilted_disk_two_jets import J,unary,cap_s7,gather
import r808_central_rectifying_frame_and_pose as rect
from r808_balanced_two_caps_and_whole_graph import Guide as PlainGuide,material,XR,cast,ORIGIN
from r809_prebent_polynomial_waist_cap_guide_and_cauchy_coefficients import Guide as PreGuide,initial,angles
from r808_four_quarters_cauchy_full_metric import native,reference_field

@lru_cache(maxsize=48)
def guide_at(phase,order,prebent):return (PreGuide if prebent else PlainGuide)(phase,order)

def profile_jets(x,o,prebent):
    if not prebent:return x,0*x
    a=initial(o);v=a.profiles[1].values(XR-x.v)[0];b,k=angles(XR-x.v,1,0.,0.);si,co=np.sin(b),np.cos(b)
    return unary(x,-v[...,0],co,k*si),unary(x,v[...,1]-a.Y0,-si,k*co)

def reference(s,o,prebent):
    shape=np.shape(s);f=np.asarray(s).ravel();(x,_),(z,_)=material.section(J(f,s=1.),o);p,h=profile_jets(x,o,prebent)
    return np.stack([np.stack((getattr(p,k),np.zeros_like(f),getattr(z,k)),axis=-1) for k in ('v','s','ss')],axis=-2).reshape(shape+(3,3))

def initial_jets(ch,s,u,o,prebent):
    f=reference_field(ch,s,u,o)
    if not prebent:return f
    x=J(*(f[:,i,0] for i in range(6)));y=J(*(f[:,i,1] for i in range(6)));z=J(*(f[:,i,2] for i in range(6)))
    p,h=profile_jets(x,o,True);return gather((p,y+h,z),len(s))

class Arc(rect.Arc):
    def __init__(self,side,o,count,n,prebent):
        super().__init__(side,o,count,n);self.prebent=prebent
        if prebent:
            from scipy.optimize import brentq
            extra=[];xcut=XR-initial(o).profiles[1].x;a,b=self.s[0],self.s[-1]
            def qx(s):return float(material.section(J(np.asarray(s)),o)[0][0].v)
            low,hi=sorted((qx(a),qx(b)))
            for x in xcut:
                if low<x<hi:extra.append(brentq(lambda s:qx(s)-x,a,b,xtol=3e-14))
            self.s=np.unique(np.r_[self.s,extra]);self.s=self.s[np.r_[True,np.diff(self.s)>3e-12]];self.s[-1]=b
        q=reference(self.s,o,prebent);v=q[:,1];speed=np.linalg.norm(v,axis=1);self.r0=q[:,0];self.t0=v/speed[:,None];self.n0=np.cross(rect.Y,self.t0)
        self.k0=np.einsum('ij,ij->i',self.n0,q[:,2])/speed**2;self.dq=np.diff(self.r0,axis=0);ds=np.diff(self.s)
        g,w=material.rule(o);xx=self.s[:-1,None]+ds[:,None]*(1+g)/2
        vv=reference(xx,o,prebent)[...,1,:];self.h=ds*(np.linalg.norm(vv,axis=2)@w)/2
        self.r=np.r_[0.,np.cumsum(self.h)]; self.ctrl=rect.Control(self.r[-1],n)
        d2=np.einsum('ij,ij->i',v,q[:,2])/speed;self.map=BPoly.from_derivatives(self.s,list(zip(self.r,speed,d2)))
        mid=(self.s[1:]+self.s[:-1])/2;q=reference(mid,o,prebent);v=q[:,1];vlen=np.linalg.norm(v,axis=1);self.tm=v/vlen[:,None]
        self.rm=self.map(mid);self.km=np.einsum('ij,ij->i',np.cross(rect.Y,self.tm),q[:,2])/vlen**2
    def targets(self,g):
        d=g.relative_moved_pose()[1] if self.prebent else g.d
        R0,R1=(g.Q,rect.I) if self.side==0 else (rect.I,g.Q);d0,d1=(d,np.zeros(3)) if self.side==0 else (np.zeros(3),d)
        p=self.r0[-1]-ORIGIN;return R0,d0,R0.T@R1,R0.T@((R1-R0)@p+d1-d0)

class Strip(rect.Strip):
    def local(self,s,y):
        (x,_),(z,_)=material.section(s,self.arc.o);p,h=profile_jets(x,self.arc.o,self.arc.prebent);y=y+h
        S=unary(s,*[self.arc.map(s.v,j) for j in range(3)]);a=np.zeros_like(S.v);b=np.full_like(a,self.rend);r=np.clip(S.v,0,self.rend)
        for _ in range(8):
            f=r+y.v*self.eta(r)-S.v;D=1+y.v*self.eta(r,1);a=np.where(f<0,r,a);b=np.where(f>0,r,b)
            trial=r-f/D;r=np.where((trial>=a)&(trial<=b),trial,(a+b)/2)
        mask=np.abs(r+y.v*self.eta(r)-S.v)>3e-13
        if np.any(mask):
            lo,hi=a[mask],b[mask];yy=y.v[mask];xx=S.v[mask]
            for _ in range(53):
                mid=(lo+hi)/2;left=mid+yy*self.eta(mid)<xx;lo=np.where(left,mid,lo);hi=np.where(left,hi,mid)
            r[mask]=(lo+hi)/2
        e,ep,epp=[self.eta(r,j) for j in range(3)];D=1+y.v*ep;rs=(S.s-y.s*e)/D;ra=(S.a-y.a*e)/D
        def dd(q,z0,a,b,ya,yb):return (q-z0*e-ep*(ya*b+yb*a)-y.v*epp*a*b)/D
        R=J(r,rs,ra,dd(S.ss,y.ss,rs,rs,y.s,y.s),dd(S.sa,y.sa,rs,ra,y.s,y.a),dd(S.aa,y.aa,ra,ra,y.a,y.a))
        g=rect.spline(self.g,R);ruler=rect.spline(self.ruler,R);free=[a+y*b for a,b in zip(g,ruler)]
        orig=(p,y,z);goal=tuple(self.target[j]+self.delta0[j]+sum(self.goal[j,k]*(orig[k]-self.target[k]) for k in range(3)) for j in range(3))
        f=cap_s7((s-self.station)/(.08*(self.arc.b-self.arc.a)))
        return rect.rigid(tuple(a+f*(b-a) for a,b in zip(free,goal)),self.start,self.d0)

class Sphere(rect.Sphere):
    def __init__(self,g,arcs,words):
        self.guide=g;self.o=g.order;self.prebent=arcs[0].prebent;self.strips=[Strip(a,w,g) for a,w in zip(arcs,words)]
    def center(self,s,y):
        P,dom=rect.domains(self.o);sv=np.mod(s.v,P);(x,_),(z,_)=material.section(s,self.o);p,h=profile_jets(x,self.o,self.prebent);base=(p,y+h,z)
        d=self.guide.relative_moved_pose()[1] if self.prebent else self.guide.d;other=rect.rigid(base,self.guide.Q,d);left=(sv<dom[0][0])|(sv>dom[1][1])
        vals=[[np.where(left,a,b) for a,b in zip(cast(m,s.v.shape).parts(),cast(f,s.v.shape).parts())] for m,f in zip(other,base)]
        for st,(a,b) in zip(self.strips,dom):
            ind=(sv>=a)&(sv<=b)
            if not np.any(ind):continue
            def sub(j):return J(*(v[ind] for v in cast(j,s.v.shape).parts()))
            sj=sub(s);sj.v=sv[ind];tmp=st.local(sj,sub(y))
            for j in range(3):
                for k,h in enumerate(cast(tmp[j],sj.v.shape).parts()):vals[j][k][ind]=h
        return tuple(J(*a) for a in vals)
