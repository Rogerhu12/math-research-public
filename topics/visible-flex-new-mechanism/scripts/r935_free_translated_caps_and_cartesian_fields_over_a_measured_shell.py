"""A complete Cartesian correction, including free cap translations, over a measured spatial parent."""
from types import SimpleNamespace
from copy import copy
import numpy as np
from scipy.interpolate import BPoly
from scipy.spatial import cKDTree
from r885_complete_named_scientific_operands import aid
from r935_independent_cap_axes_and_full_cartesian_wings import angular_mode,rotation,ramp
from r935_actual_long_shoulder_cartesian_curvature_contacts_and_image import Mesh as Geometry
from r935_right_invariant_frame_with_free_cap_displacements import Rates
from r935_continuous_phase_contacts_between_two_cap_axes import all_phases


class EndTable:
    def __init__(self,t,a,b):
        x=t.x;lo=int(np.searchsorted(x,a));hi=int(np.searchsorted(x,b))
        if x[lo]!=a or x[hi]!=b:raise ValueError('missing endpoint knots')
        self.low=t.c[0,lo].copy();self.high=t.c[-1,hi-1].copy()
        c=t.c.copy();c[:,:lo]=self.low;c[:,hi:]=self.high
        c[:3,lo]=self.low;c[-3:,hi-1]=self.high
        self.c=c;self.t=BPoly(c,x);self.a=a;self.b=b
    def __call__(self,y,nu=0):
        y=np.asarray(y,float);f=self.t(y,nu=nu)
        left=self.low if nu==0 else np.zeros_like(self.low)
        right=self.high if nu==0 else np.zeros_like(self.high)
        return np.where((y<=self.a)[...,None,None],left,
                        np.where((y>=self.b)[...,None,None],right,f))


class ConstantTailRates(Rates):
    def table(self,q,jac=False):
        key=(q[:self.npose].tobytes(),jac,'shared literal tail')
        if key not in self.cache:
            self.cache[key]=EndTable(super().table(q,jac),self.points[0],self.points[-1])
            while len(self.cache)>18:self.cache.popitem(last=False)
        return self.cache[key]


class Design:
    def __init__(self,c):
        self.c=c;self.n=1+len(c['cells'])*len(c['modes']);self.side_count=3*self.n;self.count=2*self.side_count
    def jet(self,y,p):
        h=ramp(y,*self.c['cap_translation_ramp']);z=np.zeros_like(y)
        out=[np.stack((h[:,0],h[:,1],z,h[:,2],z,z),axis=-1)]
        for a,b in self.c['cells']:
            x=np.clip((y-a)/(b-a),0.,1.);e=x*(1-x);d=1-2*x
            v=64*e**3;vy=192*e**2*d/(b-a);vyy=384*(e*d*d-e*e)/(b-a)**2
            for j in self.c['modes']:
                g,gp,gpp=angular_mode(p,j)
                out.append(np.stack((v*g,vy*g,v*gp,vyy*g,vy*gp,v*gpp),axis=-1))
        return np.stack(out,axis=1)


class Body:
    def __init__(self,parent,design,q):
        self.parent=parent;self.book=parent.book;self.base=parent.base;self.basis=design;self.q=np.asarray(q,float)
        if self.q.shape!=(2,design.n,3) or not np.isfinite(q).all():raise ValueError('wrong two physical wing fields')
    def tag(self):return ['reconstructed normal-phase space and two independently translated caps',self.parent.tag(),self.basis.c,aid(self.q)]
    def trial(self,delta):return Body(self.parent,self.basis,self.q+np.asarray(delta).reshape(self.q.shape))
    def end(self,side):
        R,c=self.parent.end(side);return R,c+self.q[side,0]


class Mesh(Geometry):
    def __init__(self,S,g,beta):
        parent=S.book.unit('incoming complete closed field in the stationary annulus image frame',
                         [S.parent.tag(),g.id,float(beta)],lambda:S.parent.mesh(g,beta))
        self.surface=S;self.grid=g;self.beta=float(beta);self.basis=S.basis
        for k in ('bottom','core','waist','reflect','iy','ip','upper','lower','np','nr','ncore','nlow','faces'):
            setattr(self,k,getattr(parent,k))
        self.y=np.ones(len(parent.Y));self.y[parent.waist]=0.;self.y[parent.core]=g.y[parent.iy[parent.core]]
        self.p=g.p[parent.ip]+self.beta;self.Y=parent.Y.copy()
        for side in range(2):
            ids=np.flatnonzero(self.bottom==bool(side))
            self.Y[ids]+=np.einsum('nkj,ki->nji',self.basis.jet(self.y[ids],self.p[ids]),S.q[side])
        p=(2*self.nr-1)*self.np;nc=len(parent.full['caps'][0]['six'])
        up=self.Y[:self.nr*self.np].reshape(self.nr,self.np,6,3)
        self.full=dict(parent.full,V=self.Y,core=dict(parent.full['core'],six=up[self.nlow:self.nlow+self.ncore]),
            known=dict(parent.full['known'],low=up[:self.nlow],high=up[self.nlow+self.ncore:]),
            lower_raw_six=self.Y[self.nr*self.np:p],
            caps=[dict(parent.full['caps'][0],six=self.Y[p:p+nc]),dict(parent.full['caps'][1],six=self.Y[p+nc:])])
        self.seam=parent.seam;self.duplicates=len(self.Y)-len(np.unique(self.Y[:,0],axis=0))
        T=self.Y[:,1:3];W=np.cross(T[:,0],T[:,1]);self.area=np.linalg.norm(W,axis=1)
        if not np.isfinite(self.Y).all() or np.min(self.area)<=0:raise ValueError('singular complete spatial correction')
        self.g=T@T.swapaxes(1,2);self.normal=W/self.area[:,None];self.tree=cKDTree(self.Y[:,0])
    def labels(self,i):return dict(super().labels(i),physical_hemisphere=-1 if self.bottom[i] else 1)
    def columns(self,ids):
        ids=np.asarray(ids,int);n=self.basis.side_count
        out=np.zeros((len(ids),2*n,6,3))
        for s in range(2):
            take=np.flatnonzero(self.bottom[ids]==bool(s));i=ids[take]
            if len(i):
                h=self.basis.jet(self.y[i],self.p[i]);a=h[:,:,None,:,None]*np.eye(3)[None,None,:,None,:]
                out[take,s*n:(s+1)*n]=a.reshape(len(i),n,6,3)
        return out


def contacts(C,D):
    P=copy(C);P.surface=SimpleNamespace(q=[C.surface.end(s) for s in range(2)],basis=SimpleNamespace(end=lambda q:q))
    return all_phases(P,D)


def tracked(C,i,beta,part,jac):
    Y=C.Y[i].copy();J=C.columns([i])[0] if jac else None
    if part:
        s=part-1;R,t=C.surface.end(s);k=R[:,2];Y[0]-=t
        Y=rotation(Y,k,np.asarray(beta));Y[0]+=t
        if jac:
            M=np.zeros((C.basis.count,3));first=s*C.basis.side_count;M[first:first+3]=np.eye(3)
            J[:,0]-=M;J=rotation(J,k,np.asarray(beta));J[:,0]+=M
    return Y,J


def shape_scope(S):
    return dict(phase_images='stationary annulus and caps turning about their actual placed axes',
                translations_of_cap_coordinate_origins=[S.end(s)[1].tolist() for s in (0,1)],
                axis_directions=[S.end(s)[0][:,2].tolist() for s in (0,1)],
                relief_only_image_change_absolute_upper='5/4096 + 3e-15',
                conditional_on_embedding_and_other_C21_joins=True,positive_delta_E_certified=False)
def actual_witness(C,D,dD,record,jac):
    i,j,t=record['witness_at'];sg=record['sign'];tau=.1*D
    Y,J=tracked(C,i,t,record['source_group'],jac);Z,V=tracked(C,j,t,record['target_group'],jac)
    diff=Z[0]-Y[0];W=np.cross(Y[1],Y[2]);a=np.linalg.norm(W);n=W/a
    nd=n@diff;dd=diff@diff;value=2*sg*nd/tau-dd/tau**2
    if not jac:return float(value),None
    dw=np.cross(J[:,1],Y[2])+np.cross(Y[1],J[:,2]);dn=(dw-(dw@n)[:,None]*n)/a
    delta=V[:,0]-J[:,0]
    slope=2*sg*(dn@diff+delta@n)/tau-2*delta@diff/tau**2+.1*dD*(2*dd/tau**3-2*sg*nd/tau**2)
    return float(value),slope


