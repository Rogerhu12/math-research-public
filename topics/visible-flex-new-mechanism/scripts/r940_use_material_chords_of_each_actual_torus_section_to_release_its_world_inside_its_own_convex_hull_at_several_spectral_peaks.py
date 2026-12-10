"""Convex-hull-preserving world changes from actual chords of each surface, with inexpensive exact two-jets."""
import numpy as np
from initial_hull_graph_fields import GraphFields
from initial_material_disk_graph import polar


class SegmentFields(GraphFields):
    def __init__(self,raw,anchors):
        self.raw=raw
        F=raw[0]
        self.m=sum(3*len(row[3])+1 for row in anchors)
        N=len(F)
        self.parts={}
        self.dense={}
        self.sites=np.empty(0,dtype=np.int64)
        k=0
        for c,rad,E,ends,gain in anchors:
            if rad<=0:
                k+=3*len(ends)+1
                continue
            z=F-c
            sel=np.flatnonzero(np.einsum('ni,ni->n',z,z)<rad**2)
            dirs=len(ends)
            if not len(sel):
                k+=3*dirs+1
                continue
            x=z[sel]
            w=1.-np.einsum('na,na->n',x,x)/rad**2
            chi=w**4
            dc=-8*(w**3/rad**2)[:,None]*x
            hc=48*(w**2/rad**4)[:,None,None]*x[:,:,None]*x[:,None,:]-8*(w**3/rad**2)[:,None,None]*np.eye(3)
            fields=[(np.zeros(3),-np.eye(3))]
            curves=[]
            for e,(a,b) in zip(E,ends):
                v=a-c
                v*=min(1.,3*rad/max(np.linalg.norm(v),1e-100))
                u=b-c
                u*=min(1.,3*rad/max(np.linalg.norm(u),1e-100))
                for sign in (1.,-1.):fields.append(((v+u)/2,sign*np.outer(e,(u-v)/(2*rad))-np.eye(3)))
                curves.append((e,(v+u)/2))
            for shift,D in fields:
                diff=shift+x@D
                value=gain*chi[:,None]*diff
                first=gain*(dc[:,:,None]*diff[:,None,:]+chi[:,None,None]*D)
                M=dc[:,:,None,None]*D[None,None,:,:]
                second=gain*(hc[:,:,:,None]*diff[:,None,None,:]+M+M.swapaxes(1,2))
                self.parts[k]=(sel,value,first,second)
                k+=1
            for direction,mid in curves:
                # The center differential of every parabolic target is zero.
                # Exchanging its weight with the constant target changes the
                # entire second form at the same site with the metric fixed.
                z=x@direction/rad
                base=.5*(1-z*z)[:,None]*mid-x
                db=-np.eye(3)[None,:,:]-z[:,None,None]*np.outer(direction,mid)[None,:,:]/rad
                h=-np.einsum('a,b,c->abc',direction,direction,mid)/rad**2
                value=gain*chi[:,None]*base
                first=gain*(dc[:,:,None]*base[:,None,:]+chi[:,None,None]*db)
                M=dc[:,:,None,None]*db[:,None,:,:]
                second=gain*(hc[:,:,:,None]*base[:,None,None,:]+M+M.swapaxes(1,2)+chi[:,None,None,None]*h)
                self.parts[k]=(sel,value,first,second)
                k+=1
        if self.parts:
            self.sites=np.unique(np.concatenate([p[0] for p in self.parts.values()]))
        self.local={k:np.searchsorted(self.sites,p[0]) for k,p in self.parts.items()}

    def expand(self,order):
        if order not in self.dense:
            matrix=np.zeros((self.m,len(self.raw[0]))+(3,)*order)
            for k,p in self.parts.items():matrix[k,p[0]]=p[order]
            self.dense[order]=matrix
        return self.dense[order]

    @property
    def V(self):return self.expand(1)

    @property
    def dV(self):return self.expand(2)

    @property
    def ddV(self):return self.expand(3)

    def shape(self,coef):
        indices=[i for i in np.flatnonzero(coef) if i in self.parts]
        if not indices:return self.raw
        sites=self.sites
        n=len(sites)
        X,T,normal,N=(q[sites] for q in self.raw)
        delta=np.zeros((n,3))
        J=np.broadcast_to(np.eye(3),(n,3,3)).copy()
        D2=np.zeros((n,3,3,3))
        for i in indices:
            p=self.parts[i]
            z=self.local[i]
            a=coef[i]
            delta[z]+=a*p[1]
            J[z]+=a*p[2]
            D2[z]+=a*p[3]
        U=T@J
        v=np.cross(U[:,0],U[:,1])
        length=np.linalg.norm(v,axis=1)
        if np.min(length)<=0:raise ArithmeticError('a world chord control lost immersion')
        sign=np.sign(np.sum(np.cross(T[:,0],T[:,1])*normal,axis=1))
        m=sign[:,None]*v/length[:,None]
        b=-(T@N.swapaxes(1,2)+N@T.swapaxes(1,2))/2
        first=np.einsum('na,nab,nb->n',normal,J,m)
        second=np.einsum('nia,nabc,njb,nc->nij',T,D2,T,m)
        DN=-(first[:,None,None]*b+second)@np.linalg.solve(U@U.swapaxes(1,2),U)
        result=tuple(q.copy() for q in self.raw)
        for q,new in zip(result,(X+delta,U,m,DN)):q[sites]=new
        return result


def directions():
    d=np.arange(6)*np.pi/6
    return np.column_stack((np.cos(d),np.sin(d)))


class MovingSegments:
    def __init__(self,parent,labels):
        self.A=parent
        self.labels=np.asarray(labels)
        self.p=self.labels[0]
        self.cache={}
        # The radius is defined from the same physical time slice. The material
        # labels are fixed dyadics, while centers and supporting chords move.
        self.axes=directions()
        self.group_size=1+3*len(self.axes)

    def anchors(self,t,width):
        key=(float(t),float(width))
        if key not in self.cache:
            A=self.A
            rad=float(A.D)*width
            labels=self.labels
            X,T,n,_=A.frame(t,np.vstack((labels,A.protected)),True)
            marks=X[len(labels):]
            keys=[]
            sample=[]
            for j,c in enumerate(X[:len(labels)]):
                sep=np.linalg.norm(X[:len(labels)]-c,axis=1)
                sep[j]=np.inf
                R=min(rad,.36*np.linalg.norm(marks-c,axis=1).min(),.36*sep.min())
                gain=min(1.,(8*R/rad)**2)
                E,_=polar(T[j],n[j])
                axes=self.axes@E
                # The endpoint labels follow the current normalized coframe. Every
                # target is consequently a physical point of this very time slice.
                tangent=axes@np.linalg.pinv(T[j])
                sample.extend(((labels[j]-2.8*R*tangent)%1.,(labels[j]+2.8*R*tangent)%1.))
                keys.append((c,R,axes,gain))
            Y=A.frame(t,np.vstack(sample),True)[0]
            ret=[]
            for j,(c,R,axes,gain) in enumerate(keys):
                naxis=len(axes)
                i=2*naxis*j
                ret.append((c,R,axes,list(zip(Y[i:i+naxis],Y[i+naxis:i+2*naxis])),gain))
            self.cache[key]=ret
        return self.cache[key]

    def field(self,t,q,width,registered=True):
        return SegmentFields(self.A.frame(t,q,registered),self.anchors(t,width))
