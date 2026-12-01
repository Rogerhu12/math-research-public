"""Simultaneous independent position, tangent and curvature corrections at both ends of real contacts."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import linprog
from r938_quadratic_transverse_ambient_shears_of_the_attained_seven_update_helical_field import physical_weight,dyadic_axes
from r938_global_projective_slab_transforms_of_the_helical_surface_and_its_two_ordered_short_moments import Slabs,SlabEnd
from r938_joint_terminal_cartesian_tangents_curvature_and_ordered_contacts_of_the_nonlinear_helical_motion import Moments
from r938_a_transverse_reference_chart_and_the_full_turned_back_bending_sphere import compose,prod
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box


def chart(Y,s):
    E,F,_=np.asarray(s['axes']);x=Y.copy();x[:,0]-=s['center']
    u=x@E/s['radius'];v=x@F/s['radius'];a=prod(u,u)+prod(v,v)
    h=np.maximum(0.,1.-a[:,0]);c=compose(a,h**4,-4*h**3,12*h*h)
    return s['radius']*np.stack((c,prod(c,u),prod(c,v),prod(c,prod(u,u))/2,
                    prod(c,prod(u,v)),prod(c,prod(v,v))/2),axis=2)


def components(x,d):
    u,v=x.T;i,j=d.T;o=np.ones(len(x));z=np.zeros(len(x))
    val=np.column_stack((o,u,v,u*u/2,u*v,v*v/2))
    der=np.column_stack((z,i,j,u*i,u*j+v*i,v*j))
    sec=np.column_stack((z,z,z,i*i,2*i*j,j*j))
    a=2*(u*i+v*j);b=2*(i*i+j*j);h=np.maximum(1-u*u-v*v,0.)
    c=h**4;cp=-4*h**3;cpp=12*h*h
    return c[:,None]*der+(cp*a)[:,None]*val,(c[:,None]*sec+2*(cp*a)[:,None]*der+
                  (cpp*a*a+cp*b)[:,None]*val)


_GL,_WEIGHT=leggauss(6)
def integral(x,step,u):
    # Forward at x and derivative direction u. Physical chord parameter step may be
    # tiny: straight-line integrals use normalized u throughout. Each active
    # polynomial has degree at most ten; six Gauss nodes integrate every segment.
    A=np.einsum('nd,nd->n',step,step);B=2*np.einsum('nd,nd->n',x,step);C=np.sum(x*x,axis=1)-1.
    disc=B*B-4*A*C;ok=(A>0)&(disc>0)
    root=np.sqrt(np.maximum(0.,disc))
    q=-.5*(B+np.copysign(root,B));a=np.zeros_like(A);b=np.zeros_like(A)
    np.divide(q,A,out=a,where=ok);np.divide(C,q,out=b,where=ok&(q!=0.))
    cuts=np.sort(np.column_stack((np.zeros(len(x)),np.clip(a,0.,1.),np.clip(b,0.,1.),np.ones(len(x)))),axis=1)
    first=np.zeros((len(x),6));left=first.copy();right=first.copy()
    for lo,hi in zip(cuts.T[:-1],cuts.T[1:],strict=True):
        span=hi-lo
        if not np.any(span):continue
        # Discard segments outside the support before evaluating six polynomials on them.
        mid=x+((lo+hi)/2)[:,None]*step
        ids=np.flatnonzero((span>0)&(np.sum(mid*mid,axis=1)<1.))
        if not len(ids):continue
        for node,weight in zip(_GL,_WEIGHT,strict=True):
            t=lo[ids]+(1+node)*span[ids]/2
            d,h=components(x[ids]+t[:,None]*step[ids],u[ids]);w=weight*span[ids]/2
            first[ids]+=w[:,None]*d;left[ids]+=(w*(1.-t))[:,None]*h;right[ids]+=(w*t)[:,None]*h
    return first,left,right


def moments(P,Q,length,m,s):
    F=np.asarray(s['axes'])[:2].T/s['radius'];p=(P-s['center'])@F;q=(Q-s['center'])@F
    u=m[:,0]@F;d=length[:,None]*u
    av,front,_=integral(p,d,u)
    # The reverse endpoint is the actual physical Q, even if an inherited
    # quadrature U differs slightly from the exact normalized chord.
    _,_,back=integral(q-d,d,u)
    a=components(p,m[:,1]@F)[0];b=components(q,m[:,2]@F)[0]
    return s['radius']*np.stack((av,a+front,b+back),axis=1)


def columns(Y,ms,m,s):
    i=m.short.starts;j=m.short.ends;length=np.asarray([e[-1] for e in m.short.edges])
    return chart(Y,s),[moments(Y[i,0],Y[j,0],length,v,s) for v in ms]


def apply(Y,ms,m,t,s):
    w=physical_weight(t,s)
    if not w:return Y,ms
    B,S=columns(Y,ms,m,s);n=np.asarray(s['axes'][2]);q=w*np.asarray(s['coefficients'])
    return Y+(B@q)[:,:,None]*n,[x+(b@q)[:,:,None]*n for x,b in zip(ms,S,strict=True)]


class ContactPatchPath(Slabs):
    def __init__(self,parent,old,received,slabs):
        super().__init__(parent,old,received);self.slabs=slabs;self.groups=[]
        self.retained={};self.trial=[]
    def actual(self,e,h):
        k=e,h;entry=self.retained.get(k)
        if entry is None:t,phys,Y,ms=super().actual(e,h);j=0
        else:j,t,phys,Y,ms=entry
        for group in self.groups[j:]:
            for s in group:Y,ms=apply(Y,ms,self.mesh,phys,s)
        self.retained[k]=(len(self.groups),t,phys,Y,ms)
        for s in self.trial:Y,ms=apply(Y,ms,self.mesh,phys,s)
        return t,phys,Y,ms

    def prototype(self,e,h,label,kind,window,radius,turn):
        _,_,Y,_=self.actual(e,h);i=list(map(tuple,self.mesh.labels)).index(tuple(label))
        T=Y[i,1:3];normal=np.cross(*T);normal/=np.linalg.norm(normal)
        wh=self.mesh.W[i]@T;vals,R=np.linalg.eigh(wh@wh.T)
        axis=R[:,0 if kind==3 else 1]@wh;axis/=np.linalg.norm(axis)
        if kind in (0,3):v=normal+turn*axis
        elif kind==1:v=normal
        else:v=normal+.28*turn*axis
        return dict(axes=dyadic_axes(v),center=Y[i,0].tolist(),radius=float(radius),window=list(window),
                    label=list(label),kind=kind,coefficients=[0.]*6)

    def observe(self,e,h,proposals=None):
        if proposals is None:return super().observe(e,h)
        t,phys,Y,ms=self.actual(e,h);m=self.mesh;saved=m.short.tables
        try:
            m.phase=t;m.fields={(t,m.seed):Y};m.primitives={t:Y}
            m.cache=m.actual_key=m.derivative_key=m.frenet_key=m.registration_key=None
            m.short.tables=[Moments(v) for v in ms]
            rec,packet=m.sample(self.parent.zero,1.,self.parent.radius_for_observation)
            row=dict(rec,time=phys,geometric_time=t,physical_time=phys,edge=int(e),fraction=float(h))
            if t==1.:row['both_parities']=m.parity(packet)
            n=len(proposals);B=[];S=[[] for _ in ms];axes=[]
            for s in proposals:
                w=physical_weight(phys,s)
                if w:b,short=columns(Y,ms,m,s)
                else:b=np.zeros((len(Y),6,6));short=[np.zeros((*v.shape[:2],6)) for v in ms]
                B.append(b);axes.append(w*np.asarray(s['axes'][2]))
                for z,part in zip(S,short,strict=True):z.append(part)
            full=np.concatenate(B,axis=2);self.parent.B=full
            self.parent.Bshort=[np.concatenate(v,axis=2) for v in S]
            def contract(J):return np.einsum('qkd,qd->qk',J.reshape(n,6,3),axes).ravel()
            cuts=[(k,v,contract(J)) for k,v,J in self.parent.cuts(packet,row,ms,1.) if k<3]
            T=Y[:,1:3];W=m.W;A=W@T;ev,R=np.linalg.eigh(A@A.swapaxes(1,2))
            for idx in np.argsort(ev[:,0])[:6]:
                v=R[idx,:,0]@W[idx]
                j=-2*np.outer(v@full[idx,1:3],v@T[idx]);cuts.append((3,float(1.-ev[idx,0]),contract(j)))
            return row,cuts
        finally:
            m.short.tables=saved;m.phase=m.cache=m.actual_key=m.derivative_key=m.frenet_key=m.registration_key=None


class PatchEndpoint(SlabEnd):
    def __init__(self,parent,controls,received,slabs):
        super().__init__(parent,controls,received);self.slabs=slabs;self.groups=[]

    def values(self,label,unused=None):
        initial,P=super().values(label);P=list(P)
        for group in self.groups:
            for s in group:
                w=physical_weight(1.,s)
                if not w:continue
                if w!=1.:raise ValueError('terminal weights must be identically zero or one')
                E,F,n=s['axes'];c=s['center'];r=Box(s['radius'])
                def dot(e):return sum((x-y)*v for x,y,v in zip(P,c,e,strict=True))/r
                u=dot(E);v=dot(F);g=(1.-u.sq()-v.sq()).clip(0.,1.);u2=u.sq();v2=v.sq()
                z=s['coefficients'];p=z[0]+z[1]*u+z[2]*v+z[3]*u2/2+z[4]*u*v+z[5]*v2/2
                d=r*g.sq().sq()*p
                P=[x+d*y for x,y in zip(P,n,strict=True)]
        return initial,P


def joint(cuts,peaks,kind,trust):
    if not cuts:return None,dict(reason='no moving physical row')
    n=len(cuts[0][2]);A=[];rhs=[];sc=np.ones(n)
    for k,v,J in cuts:
        row=np.zeros(n+4);row[:n]=J/peaks[k];row[n+k]=-1.;A.append(row);rhs.append(-v/peaks[k]);sc=np.maximum(sc,abs(row[:n]))
    A=np.array(A);A[:,:n]/=sc
    cost=np.ones(4);cost[kind]=2.5
    sol=linprog(np.r_[np.zeros(n),cost],A_ub=A,b_ub=rhs,
                bounds=[(-trust*z,trust*z) for z in sc]+[(0.,1.012)]*4,method='highs')
    return (sol.x[:n]/sc if sol.success else None),dict(status=int(sol.status),message=sol.message,rows=len(A))
