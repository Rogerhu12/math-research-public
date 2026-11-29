"""R854 full original real world rows and independent one-sided envelope directions.

Each scalar stores its true center, an active linear selection, and both one-sided
derivatives along the supplied parameter direction. Complete ties stay visible.
"""
import numpy as np
from r761_unrestricted_frame_and_solid import cap_fields
from r854_material_physical_row_variation import positive_barrier


class Scalar:
    __slots__=('v','d','left','right')
    def __init__(self,v,d=0.,left=None,right=None):
        self.v,self.d=map(float,(v,d))
        self.left=self.d if left is None else float(left)
        self.right=self.d if right is None else float(right)
    def __add__(self,b):
        s=as_scalar(b)
        return Scalar(self.v+s.v,self.d+s.d,self.left+s.left,self.right+s.right)
    __radd__=__add__
    def __mul__(self,k):
        return Scalar(self.v*k,self.d*k,self.left*k,self.right*k)
    __rmul__=__mul__
    def __neg__(self):return self*(-1.)
    def __sub__(self,b):return self+(-as_scalar(b))
    def __rsub__(self,b):return -self+b


def as_scalar(q):
    return q if isinstance(q,Scalar) else Scalar(q)


def maximum(*items):
    items=list(map(as_scalar,items));v=max(p.v for p in items)
    active=[p for p in items if p.v==v]
    return Scalar(v,active[0].d,min(p.left for p in active),max(p.right for p in active))


def minimum(*args):return -maximum(*[-as_scalar(arg) for arg in args])


def sample_max(v,d,left=None,right=None):
    v,d=np.broadcast_arrays(v,d);m=float(np.max(v));mask=v==m
    l=d if left is None else np.broadcast_to(left,v.shape)
    h=d if right is None else np.broadcast_to(right,v.shape)
    return Scalar(m,d[mask].flat[0],np.min(l[mask]),np.max(h[mask]))


def hypot(*args):
    x=list(map(as_scalar,args));a=np.array([p.v for p in x]);n=float(np.linalg.norm(a))
    if n==0:
        # Zero is a single common linear supporting selection, while actual
        # two-sided norm slopes may differ (the negative side has negative slope).
        return Scalar(0.,0.,-np.linalg.norm([p.left for p in x]),np.linalg.norm([p.right for p in x]))
    def der(key):return float(a@np.array([getattr(p,key) for p in x])/n)
    return Scalar(n,der('d'),der('left'),der('right'))


def translation_caps(original,translated,C0,C,dC):
    """Actual center read from old directed caps; derivatives refer to their real envelope formulas."""
    dx,dy,dz=[Scalar(x-a,v) for x,a,v in zip(C,C0,dC,strict=True)]
    rad=hypot(dx,dy)
    rates={'max_radius_upper':rad,'minimum_z_lower':dz,'maximum_z_upper':dz,
           'actual_cylinder_tube_margin_lower':-rad,
           'actual_slant_wall_tube_margin_lower':-rad+(.845/.29)*dz}
    result=[]
    for i,side in enumerate(translated):
        if original[i]['side']!=side['side']:raise ValueError("different true cap order")
        h={}
        for key in ('max_radius_upper','minimum_z_lower','maximum_z_upper','both_plane_normal_lower',
                    'actual_cylinder_tube_margin_lower','actual_slant_wall_tube_margin_lower',
                    'principal_curvature_upper','normalized_metric_operator_upper'):
            v=rates.get(key,Scalar(0.)) if i==0 else Scalar(0.)
            h[key]=Scalar(float(side[key]),v.d,v.left,v.right)
        result.append(h)
    return result


def world_margins(F,dF,C,dC,theta,zerr,caps):
    """The two inserted real rigid rings must already be in F and dF."""
    F=np.asarray(F);dF=np.asarray(dF)
    if F.shape!=dF.shape or F.ndim!=3 or F.shape[-1]!=3:raise ValueError("complete world ring positions required")
    s=abs(np.sin(theta));ct=np.cos(theta);weak=.335*ct-.56*s+.04499
    xyz=[Scalar(a,b) for a,b in zip(C,dC,strict=True)]
    off=hypot(*xyz[:2]);Z=xyz[2]
    rho=np.linalg.norm(F[...,:2],axis=-1);nz=rho>0
    dr=np.zeros_like(rho);dr[nz]=np.sum(F[...,:2][nz]*dF[...,:2][nz],axis=-1)/rho[nz]
    speed=np.linalg.norm(dF[...,:2],axis=-1)
    left=np.where(nz,dr,-speed);right=np.where(nz,dr,speed)
    z,dz=F[...,2],dF[...,2]
    ra=sample_max(rho,dr,left,right)
    za=-sample_max(-z,-dz);zb=sample_max(z,dz)
    pegs=[(off+.075+.0336*s,Z-.075*s,Z+.0336*ct+.075*s),
          (off+.043+.28*s,Z-.043*s,Z+.28*ct+.043*s)]
    def diameter(pieces):
        R=maximum(*[p[0] for p in pieces]);lo=minimum(*[p[1] for p in pieces]);hi=maximum(*[p[2] for p in pieces])
        mixed=[.04501+hypot(r+k,maximum(v-o,o-v,h-o,o-h))
               for r,v,h in pieces for k,o in ((.285,-.045),(.56,-.335))]
        return maximum(hypot(2*R,hi-lo),*mixed)
    dbase=maximum(max(.57,np.hypot(.845,.29))+.09002,diameter([(ra,za,zb),*pegs]))+2*zerr
    shsupport=weak-maximum(sample_max(s*rho-ct*z,s*dr-ct*dz,s*left-ct*dz,s*right-ct*dz),
                           *[s*pr-ct*pl for pr,pl,_ in pegs])-zerr
    caprad=maximum(ra,*[c['max_radius_upper'] for c in caps])
    caplo=minimum(za,*[c['minimum_z_lower'] for c in caps])-zerr
    caphi=maximum(zb,*[c['maximum_z_upper'] for c in caps])+zerr
    allpieces=[(caprad,caplo,caphi),*[(r,v-zerr,h+zerr) for r,v,h in pegs]]
    diam=maximum(dbase,diameter(allpieces))
    support=minimum(shsupport,*[weak-s*pr+ct*pl for pr,pl,_ in allpieces])
    margins=[support,1.12*s-.3*diam,1.-diam,.201-.2*diam]
    for c in caps:
        margins.extend((c['both_plane_normal_lower'],c['actual_cylinder_tube_margin_lower'],
                        c['actual_slant_wall_tube_margin_lower'],1.-.03*c['principal_curvature_upper']))
    return margins


def world_barriers(margins,weight):
    q=np.array([p.v for p in margins])
    v,s=positive_barrier(-q,np.ones_like(q),.0002)
    out={'rows':weight*v,'margins':q}
    for k in ('d','left','right'):
        out[k]=-weight*s*np.array([getattr(p,k) for p in margins])
    # If this is nonzero, keep signed directions or an epigraph; never qualify the
    # selected common row as a true two-sided derivative just by matrix multiplication.
    out['nondifferentiable_in_this_direction']=out['left']!=out['right']
    return out


def length_rows(S,dS,center,dcenter,theta,weight=1.,nphi=16,ndirs=16):
    """Parameter-independent end rotations; both source families have fixed theta."""
    t=2*np.pi*np.arange(nphi)/nphi;ei=cap_fields(t,theta)[0];eo=cap_fields(t,0.)[0]
    b=2*np.pi*np.arange(ndirs)/ndirs
    plane=np.stack((np.cos(b),np.zeros_like(b),np.sin(b)),axis=1)
    z=1-2*(np.arange(ndirs)+.5)/ndirs;ang=np.arange(ndirs)*np.pi*(3-np.sqrt(5.))
    sphere=np.stack((np.sqrt(1-z*z)*np.cos(ang),np.sqrt(1-z*z)*np.sin(ang),z),axis=1)
    v=np.vstack((plane,sphere,-sphere,np.eye(3),-np.eye(3)))
    A=np.arccos(np.clip(ei@v.T,-1.,1.));B=np.arccos(np.clip(eo@v.T,-1.,1.));rho=.03
    if rho*np.max(abs(A-B))>=S:raise ValueError("two true tangent cones do not meet")
    mid=(A+B-S/rho)/2;active=mid>0
    cap=np.where(active,rho*(np.sin(A)+np.sin(B)-2*np.sin(np.where(active,mid,0.))),
                 S-rho*(A-np.sin(A)+B-np.sin(B)))
    dcap=np.where(active,np.cos(mid),1.)*dS
    gap=(.22*eo-.075*ei-center)@v.T-cap
    dgap=-(dcenter@v.T)[None,:]-dcap
    y,dy=positive_barrier((gap+.0002)/.145,dgap/.145,.0005)
    return weight*y.ravel()/np.sqrt(gap.size),weight*dy.ravel()/np.sqrt(gap.size)
