"""One global projective slab with a positive orientation-preserving extension and simultaneous physical metric strains."""
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from r938_quadratic_transverse_ambient_shears_of_the_attained_seven_update_helical_field import (
    ShearPath,ShearedEnd,physical_weight,dyadic_axes)
from r938_joint_terminal_cartesian_tangents_curvature_and_ordered_contacts_of_the_nonlinear_helical_motion import Moments
from r938_a_transverse_reference_chart_and_the_full_turned_back_bending_sphere import compose,prod
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box,down,up


def profile(z):
    z=np.asarray(z);v=np.abs(z);u=np.clip(v-1.,0.,1.)
    H=np.sign(z)*(np.minimum(v,1.)+u-u**4*(2.5+u*(-3.+u)))
    d=1.-u**3*(10.+u*(-15.+6.*u))
    dd=-30.*np.sign(z)*u*u*(1.-u)**2
    return H,d,dd


def divided(z,dz):
    # Integrals of H', (1-t)H'' and tH'' are split at every breakpoint.
    # Their polynomial degree is at most five on each resulting subinterval.
    active=dz!=0.;den=np.where(active,dz,1.)
    cuts=np.sort(np.column_stack((np.zeros(len(z)),*[np.where(active,np.clip((b-z)/den,0.,1.),0.)
                            for b in (-2.,-1.,1.,2.)],np.ones(len(z)))),axis=1)
    result=np.zeros((len(z),3));root=np.sqrt(3./5)
    for lo,hi in zip(cuts.T[:-1],cuts.T[1:],strict=True):
        delta=hi-lo
        if not np.any(delta):continue
        for a,w in ((.5*(1.-root),5./18),(.5,4./9),(.5*(1.+root),5./18)):
            t=lo+delta*a;_,d,dd=profile(z+t*dz)
            result[:,0]+=delta*w*d;result[:,1]+=delta*w*(1-t)*dd;result[:,2]+=delta*w*t*dd
    return result.T


def spacematrix(q):
    b=np.asarray(q,dtype=float)
    return np.array([[b[0],b[3],b[4]],[b[3],b[1],b[5]],[b[4],b[5],b[2]]])


def moments(P,Q,h,table,axis,alpha,derivative=False):
    U,F,G=np.moveaxis(table,1,0);b=U@axis
    z0=P@axis;z1=Q@axis;dz=h*b
    # With true moments z1=z0+dz. Each inherited GL approximation gets its own
    # forward and reverse expansion from the actual endpoint, avoiding division by h.
    def quantities(z,delta,reverse):
        start=z-delta if reverse else z;za=start;zb=start+delta if not reverse else z
        v0,t0,_=profile(za);v1,t1,_=profile(zb);v,front,back=divided(start,delta)
        if derivative:return -v0,-v1,-v,-(back if reverse else front),-(t1 if reverse else t0)
        f0=1./(1.+alpha*v0);f1=1./(1.+alpha*v1)
        d=-alpha*f0*f1*v;f,first,r=(f1,t1,back) if reverse else (f0,t0,front)
        dd=f0*f1*(-alpha*r+f*(alpha**2)*first*v)
        return f0,f1,d,dd,-alpha*first*f*f
    f0,f1,d,ff,df=quantities(z0,dz,False)
    out=f1[:,None]*U+P*(d*b)[:,None]
    front=f0[:,None]*F+P*(df*(F@axis))[:,None]+U*(d*b)[:,None]+P*(ff*b*b)[:,None]
    _,f1,d,gg,df=quantities(z1,dz,True)
    back=f1[:,None]*G+Q*(df*(G@axis))[:,None]+U*(d*b)[:,None]+Q*(gg*b*b)[:,None]
    return np.stack((out,front,back),axis=1)


def transform(Y,tables,mesh,t,spec,linearize=False):
    w=physical_weight(t,spec)
    if not w:return Y,tables,None,None
    origin=np.asarray(spec['origin']);axis=np.asarray(spec['axis'])/spec['scale']
    R=Y.copy();R[:,0]-=origin
    z=R@axis;H,H1,H2=profile(z[:,0])
    alpha=w*spec['controls'][6];B=spacematrix(spec['controls'][:6])
    if abs(spec['controls'][6])>.5 or np.max(np.sum(np.abs(B),axis=1))>=1.:raise ValueError('nonpositive projective step budget')
    A=np.eye(3)+w*B
    if linearize:f,fp,fpp=-H,-H1,-H2
    else:
        f=1./(1.+alpha*H);fp=-alpha*H1*f*f;fpp=2*alpha**2*H1**2*f**3-alpha*H2*f*f
    V=compose(z,f,fp,fpp)
    shape=np.stack([prod(R[:,:,j],V) for j in range(3)],axis=-1)
    i=mesh.short.starts;j=mesh.short.ends;h=np.asarray([s[-1] for s in mesh.short.edges])
    short=[moments(R[i,0],R[j,0],h,s,axis,alpha,linearize) for s in tables]
    if linearize:
        # Scalar basis times independent XYZ columns; the lower three diagonal
        # entries in the ensuing derivative give the one true projective parameter.
        return Y,tables,np.concatenate((R,shape),axis=2),[np.concatenate((u,b),axis=2) for u,b in zip(tables,short,strict=True)]
    shape=shape@A.T;shape[:,0]+=origin
    return shape,[b@A.T for b in short],None,None


class Slabs(ShearPath):
    def __init__(self,parent,old,received):
        super().__init__(parent,old);self.received=received;self.slabs=[]

    def actual(self,e,h):
        self.changes=self.received
        t,phys,Y,ms=super().actual(e,h)
        for spec in self.slabs:Y,ms,_,_=transform(Y,ms,self.mesh,phys,spec)
        return t,phys,Y,ms

    def observe(self,e,h,proposal=None):
        if proposal is None:return super().observe(e,h)
        t,phys,Y,ms=self.actual(e,h);m=self.mesh;saved=m.short.tables
        try:
            m.phase=t;m.fields={(t,m.seed):Y};m.primitives={t:Y}
            m.cache=m.actual_key=m.derivative_key=m.frenet_key=m.registration_key=None
            m.short.tables=[Moments(v) for v in ms]
            rec,packet=m.sample(self.parent.zero,1.,self.parent.radius_for_observation)
            row=dict(rec,time=phys,geometric_time=t,physical_time=phys,edge=int(e),fraction=float(h))
            if t==1.:row['both_parities']=m.parity(packet)
            _,_,B,short=transform(Y,ms,m,phys,proposal,True);cuts=[]
            if B is not None:
                self.parent.B=B;self.parent.Bshort=short;w=physical_weight(phys,proposal)
                for k,value,J in self.parent.cuts(packet,row,ms,1.):
                    if k>=3:continue
                    a=J[:3];j=np.array((a[0,0],a[1,1],a[2,2],a[0,1]+a[1,0],a[0,2]+a[2,0],a[1,2]+a[2,1],np.trace(J[3:6])))
                    cuts.append((k,value,w*j))
            return row,cuts
        finally:
            m.short.tables=saved;m.phase=m.cache=m.actual_key=m.derivative_key=m.frenet_key=m.registration_key=None

    def proposal(self,e,h,label,family,window,scale,visit):
        _,_,Y,_=self.actual(e,h);i=list(map(tuple,self.mesh.labels)).index(tuple(label))
        T=Y[i,1:3];n=np.cross(*T);n/=np.linalg.norm(n)
        W=self.mesh.W[i];v,U=np.linalg.eigh((W@T)@(W@T).T)
        tangent=U[:,1]@(W@T);tangent/=np.linalg.norm(tangent)
        # A displaced projective center produces a first-derivative change at the actual peak too.
        axis=(n,tangent,n+tangent,n-tangent)[visit%4]
        a=dyadic_axes(axis)[2]
        shift=(0.,.5,-.5)[(visit//2)%3]
        return dict(axis=a,origin=(Y[i,0]+shift*scale*n).tolist(),scale=float(scale),window=list(window),
                    source_label=list(label),family=family,controls=[0.]*7)


def direction(cuts,peaks,family,trust):
    if not cuts:return None,dict(reason='no whole-shape rows')
    data=[];upper=[]
    for kind,value,J in cuts:
        row=np.zeros(10);row[:7]=J/peaks[kind];row[7+kind]=-1.;data.append(row);upper.append(-value/peaks[kind])
    A=np.asarray(data);f=np.maximum(1.,np.max(np.abs(A[:,:7]),axis=0));A[:,:7]/=f
    g=np.ones(3);g[family]=2.5
    limits=np.r_[np.full(6,min(.13,trust)),min(.5,3*trust)]*f
    sol=linprog(np.r_[np.zeros(7),g],A_ub=A,b_ub=upper,
                bounds=[(-v,v) for v in limits]+[(0.,1.01)]*3,method='highs')
    return (sol.x[:7]/f if sol.success else None),dict(status=int(sol.status),message=sol.message,rows=len(data))


def exact_h(x):
    s=1 if x>=0 else -1;t=abs(x);u=min(Fraction(1),max(Fraction(0),t-1))
    return s*(min(t,1)+u-u**4*(Fraction(5,2)-3*u+u*u))


def hbox(z):
    a=exact_h(Fraction(float(z.lo)));b=exact_h(Fraction(float(z.hi)))
    return Box(down(float(a)),up(float(b)))


class SlabEnd(ShearedEnd):
    def __init__(self,parent,controls,received):
        super().__init__(parent,controls,received);self.slabs=[]

    def values(self,label,unused=None):
        P0,P=super().values(label);P=list(P)
        for spec in self.slabs:
            w=physical_weight(1.,spec)
            if not w:continue
            if w!=1.:raise ValueError('the terminal profile must have exactly zero or one time weight')
            o=spec['origin'];r=[x-Box(c) for x,c in zip(P,o,strict=True)]
            z=sum(r[i]*Box(spec['axis'][i]) for i in range(3))/Box(spec['scale'])
            den=Box(1.)+Box(spec['controls'][6])*hbox(z)
            d=[v/den for v in r];B=spacematrix(spec['controls'][:6])
            P=[Box(o[i])+d[i]+sum(d[j]*Box(B[i,j]) for j in range(3)) for i in range(3)]
        return P0,P
