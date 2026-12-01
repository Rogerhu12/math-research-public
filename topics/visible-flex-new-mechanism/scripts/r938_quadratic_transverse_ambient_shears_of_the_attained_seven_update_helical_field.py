"""Invertible quadratic ambient shears of actual coordinates, with both directed near-chord moments."""
import numpy as np
from scipy.optimize import linprog
from r938_joint_terminal_cartesian_tangents_curvature_and_ordered_contacts_of_the_nonlinear_helical_motion import Moments
from r938_time_local_affine_spatial_coordinates_and_independent_material_disks_of_the_nonlinear_helical_shell import weights
from r938_a_transverse_reference_chart_and_the_full_turned_back_bending_sphere import prod
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box


def dyadic_axes(normal):
    i=int(np.argmax(abs(normal)))
    n=np.rint(64*np.asarray(normal)/abs(normal[i])).astype(np.int64)
    seed=np.eye(3,dtype=np.int64)[int(np.argmin(abs(n)))]
    e=np.cross(n,seed);f=np.cross(n,e)
    def dyadic(x):
        k=int(max(abs(x))).bit_length()
        return np.ldexp(x.astype(float),-k)
    return [dyadic(v).tolist() for v in (e,f,n)]


def column_jets(Y,spec):
    E,F,_=np.asarray(spec['axes']);a=np.asarray(spec['center']);s=spec['scale']
    v=Y@E;w=Y@F;v[:,0]-=a@E;w[:,0]-=a@F
    return np.stack((v,w,prod(v,v)/s,prod(v,w)/s,prod(w,w)/s),axis=2)


def column_moments(P,Q,h,table,spec):
    E,F,_=np.asarray(spec['axes']);c=np.asarray(spec['center']);s=spec['scale']
    U,front,back=np.moveaxis(table,1,0)
    ue=U@E;uf=U@F
    half=np.stack((0.*ue,0.*uf,ue*ue/s,ue*uf/s,uf*uf/s),axis=1)
    def first(P,T):
        e=(P-c)@E;f=(P-c)@F;a=T@E;b=T@F
        return np.stack((a,b,2*e*a/s,(e*b+f*a)/s,2*f*b/s),axis=1)
    return np.stack((first(P,U)+h[:,None]*half,first(P,front)+half,first(Q,back)+half),axis=1)


def physical_weight(time,spec):
    return float(weights(time,np.asarray([spec['window']]))[0])


def shear(shape,measured,mesh,time,spec,differential=False):
    w=physical_weight(time,spec)
    if not w:return shape,measured,None,None
    B=column_jets(shape,spec)
    i=mesh.short.starts;j=mesh.short.ends
    length=np.asarray([e[-1] for e in mesh.short.edges])
    short=[column_moments(shape[i,0],shape[j,0],length,x,spec) for x in measured]
    if differential:return shape,measured,B,short
    v=np.asarray(spec['axes'][2]);q=w*np.asarray(spec['controls'])
    return shape+(B@q)[:,:,None]*v,[x+(b@q)[:,:,None]*v for x,b in zip(measured,short,strict=True)],None,None


class ShearPath:
    def __init__(self,parent,old):
        self.parent=parent;self.old=old;self.mesh=parent.mesh;self.changes=[]

    def actual(self,e,h):
        t,phys,y,m=self.parent.current(e,h);w=weights(phys,self.parent.temporal_supports)
        if np.any(w):
            q=np.einsum('i,ijk->jk',w,self.old);a,b=q[:3],q[3:]
            y=y+y@a+self.parent.local@b
            m=[x+x@a+B@b for x,B in zip(m,self.parent.local_short,strict=True)]
        for spec in self.changes:
            y,m,_,_=shear(y,m,self.mesh,phys,spec)
        return t,phys,y,m

    def observe(self,e,h,proposal=None):
        t,phys,Y,ms=self.actual(e,h);m=self.mesh;tables=m.short.tables
        try:
            m.phase=t;m.fields={(t,m.seed):Y};m.primitives={t:Y}
            m.cache=m.actual_key=m.derivative_key=m.frenet_key=m.registration_key=None
            m.short.tables=[Moments(v) for v in ms]
            rec,packet=m.sample(self.parent.zero,1.,self.parent.radius_for_observation)
            row=dict(rec,time=phys,geometric_time=t,physical_time=phys,edge=int(e),fraction=float(h))
            if t==1.:row['both_parities']=m.parity(packet)
            cuts=[]
            if proposal is not None and physical_weight(phys,proposal):
                _,_,B,Bs=shear(Y,ms,m,phys,proposal,True)
                self.parent.B=B;self.parent.Bshort=Bs
                u=np.asarray(proposal['axes'][2]);w=physical_weight(phys,proposal)
                for k,value,J in self.parent.cuts(packet,row,ms,1.):
                    if k<3:cuts.append((k,value,w*(J@u)))
            return row,cuts
        finally:
            m.short.tables=tables
            m.phase=m.cache=m.actual_key=m.derivative_key=m.frenet_key=m.registration_key=None

    def proposal(self,e,h,label,kind,window,scale,orientation):
        _,_,Y,_=self.actual(e,h)
        idx=list(map(tuple,self.mesh.labels)).index(tuple(label))
        tangent=Y[idx,1:3]
        n=np.cross(*tangent);n/=np.linalg.norm(n)
        W=self.mesh.W[idx];_,d=np.linalg.eigh((W@tangent)@(W@tangent).T)
        u=d[:,1]@(W@tangent);u/=np.linalg.norm(u)
        low=d[:,0]@(W@tangent);low/=np.linalg.norm(low)
        axes=(n+(.25 if orientation%2 else 0.)*low if kind==1 else
              u+(-1 if orientation%2 else 1)*n if kind==0 else n+(.5 if orientation%2 else -.5)*u)
        return dict(axes=dyadic_axes(axes),center=Y[idx,0].tolist(),scale=scale,window=list(window),
                    controls=[0.]*5,source_label=list(label),family=kind)


def direction(cuts,scales,family,trust):
    if not cuts:return None,dict(message='no affected physical rows')
    data=[];limits=[]
    for g,val,der in cuts:
        row=np.zeros(8);row[:5]=der/scales[g];row[5+g]=-1
        data.append(row);limits.append(-val/scales[g])
    A=np.asarray(data);col=np.maximum(1.,np.max(abs(A[:,:5]),axis=0));A[:,:5]/=col
    costs=np.ones(3);costs[family]=2.4
    z=linprog(np.r_[np.zeros(5),costs],A_ub=A,b_ub=limits,
              bounds=[(-trust*s,trust*s) for s in col]+[(0.,1.006)]*3,method='highs')
    return (z.x[:5]/col if z.success else None),dict(status=z.status,rows=len(cuts),message=z.message)


class ShearedEnd:
    def __init__(self,parent,controls,changes):
        self.parent=parent;self.old=controls;self.changes=changes;self.cache={}

    def values(self,label,unused=None):
        key=tuple(label)
        if key not in self.cache:self.cache[key]=self.parent.values(key,self.old)
        X,P=self.cache[key];P=list(P)
        for z in self.changes:
            w=physical_weight(1.,z)
            if not w:continue
            # All terminal weights are exactly zero or one for the windows used.
            if w!=1.:raise ValueError('terminal shear requires exact unit window value')
            E,F,u=z['axes'];c=z['center'];s=z['scale']
            def along(A):return sum((x-Box(b))*v for x,b,v in zip(P,c,A,strict=True))
            a,b=along(E),along(F);cols=(a,b,a.sq()/s,a*b/s,b.sq()/s)
            offset=sum(x*q for x,q in zip(cols,z['controls'],strict=True))
            P=[x+offset*v for x,v in zip(P,u,strict=True)]
        return X,P

    def pair(self,labels,unused=None):
        from fractions import Fraction
        from r938_outward_endpoint_images_and_moving_material_chords_of_the_complete_helical_time_field import norm
        a,b=[self.values(key) for key in labels]
        lens=[norm([x-y for x,y in zip(a[i],b[i],strict=True)]) for i in (0,1)]
        return max(Fraction(0),(Fraction(float(lens[0].lo))-Fraction(float(lens[1].hi)))/2,
                   (Fraction(float(lens[1].lo))-Fraction(float(lens[0].hi)))/2)
