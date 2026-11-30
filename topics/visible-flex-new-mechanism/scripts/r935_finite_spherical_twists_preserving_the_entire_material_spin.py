"""Finite rotations of a spherical frame, with no restriction on the rotation angle or inverse longitude."""
import numpy as np

from r935_registered_equatorial_Gauss_frame_on_both_parts_of_the_shoulder import rotate
from r935_cauchy_evolution_in_the_actual_nonround_waist_normal_angle import WaistCauchy


def dot(x,y):return np.sum(x*y,axis=-1)


class Twist:
    def __init__(self,axis,lo,hi,skew=0.):
        self.axis=np.asarray(axis,float);self.axis/=np.linalg.norm(self.axis)
        self.lo=float(lo);self.hi=float(hi);self.skew=float(skew)
        if not 0<self.hi-self.lo<=2 or not -1<=self.lo<self.hi<=1:raise ValueError('invalid spherical support')
        r=np.linalg.norm(self.axis[:2]);pole=-self.axis[2]
        if not (self.lo>r or self.hi<-r) or self.lo<=pole<=self.hi:
            raise ValueError('spherical support touches a prescribed waist or terminal normal')
    def profile(self,q):
        h=self.hi-self.lo;t=np.clip((q-self.lo)/h,0.,1.)
        a=t*(1-t);b=256*a**4;bt=1024*a**3*(1-2*t)
        btt=1024*(3*a**2*(1-2*t)**2-2*a**3)
        w=1+self.skew*(2*t-1)
        return h*b*w/4,(bt*w+2*self.skew*b)/4,(btt*w+4*self.skew*bt)/(4*h)

    def apply(self,frame,amount):
        P,T,N,Py,Ty,Pp,Tp=frame
        f,fp,fpp=self.profile(N@self.axis);q=N@self.axis
        eta=amount*fp;sig=amount*(f-q*fp)
        cs=np.cos(sig)[...,None];sn=np.sin(sig)[...,None]
        U=cs*P+sn*T;V=-sn*P+cs*T
        newP=rotate(self.axis,eta,U);newT=rotate(self.axis,eta,V);newN=rotate(self.axis,eta,N)
        def deriv(pi,ti):
            ni=np.cross(pi,T)+np.cross(P,ti);eta_i=amount*fpp*(ni@self.axis)
            sig_i=-q*eta_i
            ui=cs*pi+sn*ti+sig_i[...,None]*V;vi=-sn*pi+cs*ti-sig_i[...,None]*U
            return (rotate(self.axis,eta,ui)+eta_i[...,None]*np.cross(self.axis,newP),
                    rotate(self.axis,eta,vi)+eta_i[...,None]*np.cross(self.axis,newT))
        return (newP,newT,newN,*deriv(Py,Ty),*deriv(Pp,Tp))

    def column(self,frame,D,m):
        P,T,N,Py,Ty,Pp,Tp=frame
        q=N@self.axis;f,fp,fpp=self.profile(q);g=f-q*fp
        B=fp[...,None]*self.axis+g[...,None]*N
        axis_tan=self.axis-q[...,None]*N
        def deriv(pi,ti):
            ni=np.cross(pi,T)+np.cross(P,ti)
            Bi=g[...,None]*ni+(fpp*(ni@self.axis))[...,None]*axis_tan
            return Bi,np.cross(Bi,P)+np.cross(B,pi)
        By,dPy=deriv(Py,Ty);Bp,dPp=deriv(Pp,Tp)
        dc=-dot(T,Bp)-(D/m)[:,None]*dot(P,By)
        return np.cross(B,P),dPy,dPp,np.cross(B,T),dc



class SheetTwist(Twist):
    """A finite spherical motion on one of the two sides of the central maximum of D_s."""
    def __init__(self,axis,lo,hi,skew,first,side,maximum):
        super().__init__(axis,lo,hi,skew)
        horizontal=np.linalg.norm(self.axis[:2])
        seam_lower=self.axis[2]*maximum-horizontal*np.sqrt(1-maximum**2)
        if (self.axis[2]<=0 or not self.hi<seam_lower or not self.lo>horizontal
                or side not in ('towards-waist','towards-cap')):
            raise ValueError('the finite motion is not supported away from the entire joining normal circle')
        self.seam_gap=float(seam_lower-self.hi)
        self.mask=first if side=='towards-waist' else ~first

    def apply(self,frame,amount):
        new=super().apply(frame,amount)
        return tuple(np.where(self.mask[...,None],a,b) for a,b in zip(new,frame,strict=True))

    def column(self,frame,D,m):
        u,uy,up,t,c=super().column(frame,D,m)
        K=self.mask[...,None]
        return u*K,uy*K,up*K,t*K,c*self.mask

class SphericalFrame:
    def __init__(self,W,original,c):
        for name in ('d','dy','b','by','m','D','p','y','maximum'):setattr(self,name,getattr(original,name))
        collar=WaistCauchy(W,original,c);self.start,self.report=collar.data()
        self.twists=[];self.labels=[];self._key=None;self._frame=None
        self.sheet_gaps=[]
        for side,tilt_fraction,phase,lo,hi,skew in c['sheet_profiles']:
            tilt=tilt_fraction*self.maximum;angle=phase*np.pi
            axis=[np.sin(tilt)*np.cos(angle),np.sin(tilt)*np.sin(angle),np.cos(tilt)]
            tw=SheetTwist(axis,lo*self.maximum,hi*self.maximum,skew,original.first,side,self.maximum)
            self.twists.append(tw);self.labels.append([side,tilt_fraction,phase,lo,hi,skew])
            self.sheet_gaps.append(tw.seam_gap)
        self.local_count=len(self.twists)
        for z,tilt,phase,lo,hi,skew in c['spherical_profiles']:
            angle=phase*np.pi;axis=[np.sin(tilt)*np.cos(angle),np.sin(tilt)*np.sin(angle),z*np.cos(tilt)]
            self.twists.append(Twist(axis,lo,hi,skew));self.labels.append([z,tilt,phase,lo,hi,skew])
        if not self.twists:raise ValueError('no movable spherical support')

    def parts(self,q):
        q=np.ascontiguousarray(q,dtype=float).ravel()
        if not np.isfinite(q).all() or len(q)%len(self.twists):raise ValueError('incomplete sequence of actual finite spherical motions')
        key=q.tobytes()
        if key==self._key:return self._frame
        H=self.start;global_used=False
        for block in q.reshape(-1,len(self.twists)):
            if global_used and np.any(block[:self.local_count]):
                raise ValueError('sheet controls must precede the common spherical motions')
            global_used|=bool(np.any(block[self.local_count:]))
            for t,a in zip(self.twists,block,strict=True):
                if a:H=t.apply(H,a)
        self._key=key;self._frame=H;return H

    def frames(self,q,unused_angle):
        H=self.parts(q);P,T,N,Py,Ty,Pp,Tp=H
        r=Pp-self.d[...,None]*T-(self.D/self.m)[:,None,None]*Ty
        c=dot(r,N)
        return P,Py,Pp,T,c,N,dict(cauchy=self.report,
            maximum_spin_and_frame_roundoff_at_knots=float(max(np.max(abs(dot(T,Py))),
                np.max(abs(dot(T,Pp)-self.d)),np.max(abs(dot(P,T))),np.max(abs(dot(P,P)-1)))),
            maximum_tangent_part_of_normal_curl=float(np.max(np.linalg.norm(r-c[...,None]*N,axis=-1))),
            ordered_axis_controls=np.asarray(q).reshape(-1,len(self.twists)).tolist(),axis_descriptors=self.labels,
            sheet_normal_separation_at_the_unaltered_seam=self.sheet_gaps)
