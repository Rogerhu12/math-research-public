"""Reduce finite R937 physical point sets in the complete time circle to interval-free spatial minima."""
import numpy as np
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import cdist
from r937_curvature_and_two_ordered_contact_derivatives import dot,peak_ids


def rz(X):
    return np.stack((np.hypot(X[:,0],X[:,1]),X[:,2]),axis=1)


def farthest(a,b):
    # Only hull vertices are needed to maximize a Euclidean norm on two compact polytopes.
    h=ConvexHull(a).vertices;k=ConvexHull(b).vertices
    best=-1.
    for j in range(0,len(h),192):
        ids=h[j:j+192];dist=cdist(a[ids],b[k]);i,l=np.unravel_index(np.argmax(dist),dist.shape)
        if dist[i,l]>best:best=float(dist[i,l]);pair=[int(ids[i]),int(k[l])]
    return best,pair


def jacrz(x,z):
    r=np.hypot(x[:,0],x[:,1]);v=x[:,:2]/np.maximum(r[:,None],1e-300)
    if np.any((r==0)&np.any(z[:,:2]!=0,axis=(1,2))):
        raise ArithmeticError('radial derivative at a swept axial centre is not resolved')
    return np.stack([np.einsum('ni,nij->nj',v,z[:,:2]),z[:,2]],axis=1)


class Swept:
    def __init__(self,cloud,rad=None):
        self.g=cloud;self.mv=np.flatnonzero(cloud.labels[:,0]!=3);self.st=np.flatnonzero(cloud.labels[:,0]==3)
        P=cloud.P;groups=[]
        for tag,ids in [('moving',self.mv),('stationary',self.st)]:
            d,p=farthest(P[ids],P[ids]);groups.append((d,tag,ids[p]))
        a=rz(P[self.mv]);b=rz(P[self.st]);b[:,0]*=-1
        d,p=farthest(a,b)
        groups.append((d,'mixed',np.array([self.mv[p[0]],self.st[p[1]]])))
        self.D,self.dtag,self.end=max(groups,key=lambda row:row[0]);self.tau=.03*self.D if rad is None else rad
        self.score=[];self.records=[]
        for part,targets in [('moving',self.mv),('stationary',self.st)]:
            others=self.st if part=='moving' else self.mv
            same=cKDTree(P[targets]);other=cKDTree(rz(P[others]));idx=np.arange(len(targets))
            for sign in (-1,1):
                centers=P[targets]+sign*self.tau*cloud.N[targets]
                dist,j=same.query(centers,k=2);sel=(j[:,0]==idx).astype(int)
                self.add(part+'-same',targets,targets[j[idx,sel]],sign,False)
                _,near=other.query(rz(centers))
                self.add(part+'-to-other',targets,others[near],sign,True)
    def add(self,tag,i,j,sign,mixed):
        P,N=self.g.P,self.g.N;X=P[i]+sign*self.tau*N[i];Y=P[j]
        d=rz(X)-rz(Y) if mixed else X-Y
        val=dot(d,d)-self.tau**2
        self.score.append((tag,i,j,sign,mixed,val))
        k=int(np.argmin(val));s=i[k];t=j[k]
        angle=None
        if mixed:
            a=X[k] if tag.startswith('moving') else Y[k];b=Y[k] if tag.startswith('moving') else X[k]
            angle=float((self.g.beta+np.arctan2(a[1],a[0])-np.arctan2(b[1],b[0]))%(2*np.pi))
        self.records.append(dict(tag=tag,sign=sign,source=self.g.label(s),target=self.g.label(t),
                                 full_turn_alignment=angle,clearance=float(val[k])))
    def endrate(self):
        i,j=self.end;g=self.g;A=g.columns(self.end)[:,0];d=g.P[self.end]
        if self.dtag=='mixed':
            v=rz(d);v[1,0]*=-1;dv=jacrz(d,A);dv[1,0]*=-1
            return .03*((v[0]-v[1])@(dv[0]-dv[1]))/self.D
        return .03*((d[0]-d[1])@(A[0]-A[1]))/self.D
    def report(self):
        return dict(D=self.D,diameter_source=self.dtag,
                    diameter_pair=[self.g.label(i) for i in self.end],
                    tau=self.tau,k=float(np.max(abs(self.g.curves))*self.tau),
                    ball=min(r['clearance'] for r in self.records),both_orders_and_signs=self.records,
                    scope='all rotations of the finite physical sites; the untested continuous spatial domain is open')
    def rows(self,k):
        dt=self.endrate();groups=[];g=self.g
        self.probes=[]
        for tag,ids,jj,s,mixed,v in self.score:
            if tag=='stationary-same':continue
            # In each LP the chord weights are fixed positive numbers. The true signed squared
            # clearance and the actual swept diameter are reevaluated after every trial.
            src=g.P[ids];dst=g.P[jj]
            d=rz(src)-rz(dst) if mixed else src-dst
            weight=np.maximum(1.e-10,dot(d,d))
            bad=np.unique(np.r_[peak_ids(-v,k),peak_ids(-v/weight,k)])
            i,j=ids[bad],jj[bad];A=g.columns(i);B=g.columns(j)[:,0]
            h=g.P[i]+s*self.tau*g.N[i]
            dh=A[:,0]+s*(self.tau*g.normal_columns(i,A)+g.N[i,:,None]*dt)
            if mixed:
                z=rz(h)-rz(g.P[j]);dz=jacrz(h,dh)-jacrz(g.P[j],B)
            else:z=h-g.P[j];dz=dh-B
            grad=(2*self.tau*dt-2*np.einsum('ni,nij->nj',z,dz))/weight[bad,None]
            self.probes.append((tag,i,j,s,mixed,weight[bad]))
            groups.append(('continuous_time_signed_ball',-v[bad]/weight[bad],grad))
        # Extreme normal curvature also uses the same full-motion diameter bound.
        val=(abs(g.curves)*self.tau).ravel();flat=peak_ids(val,k)
        ix,kind=np.unravel_index(flat,g.curves.shape);e=g.v[ix,:,kind]
        A=g.columns(ix);nprime=g.normal_columns(ix,A);cur=g.curves[ix,kind]
        sq=np.stack((e[:,0]**2,2*e[:,0]*e[:,1],e[:,1]**2),axis=1)
        H=np.einsum('na,nai->ni',sq,g.Y[ix,3:]);dH=np.einsum('na,naij->nij',sq,A[:,3:])
        U=np.einsum('na,nai->ni',e,g.T[ix]);dU=np.einsum('na,naij->nij',e,A[:,1:3])
        z=np.einsum('ni,nij->nj',H,nprime)+np.einsum('ni,nij->nj',g.N[ix],dH)-2*cur[:,None]*np.einsum('ni,nij->nj',U,dU)
        self.kprobe=(ix,e,np.sign(cur))
        groups.append(('continuous_time_curvature',val[flat]-1,np.sign(cur)[:,None]*(self.tau*z+cur[:,None]*dt)))
        return groups
    def frozen(self,field):
        # Independent analytic evaluation of the same selected sites. The real radial axis can
        # have a fixed zero horizontal component. No derivatives of square-root at an axis are assumed.
        def polar(x):
            return np.stack((np.sqrt(x[:,0]**2+x[:,1]**2),x[:,2]),axis=1)
        P=field.P;x=P[self.end]
        if self.dtag=='mixed':
            x=polar(x);x[1,0]*=-1
        d=x[0]-x[1];tau=.03*np.sqrt(dot(d,d));out=[]
        for tag,i,j,s,mixed,w in self.probes:
            h=P[i]+s*tau*field.N[i];z=polar(h)-polar(P[j]) if mixed else h-P[j]
            out.append((tau*tau-dot(z,z))/w)
        ix,e,sign=self.kprobe
        sq=np.stack((e[:,0]**2,2*e[:,0]*e[:,1],e[:,1]**2),axis=1)
        H=np.einsum('na,nai->ni',sq,field.Y[ix,3:]);T=np.einsum('na,nai->ni',e,field.T[ix])
        out.append(sign*tau*dot(H,field.N[ix])/dot(T,T)-1)
        return np.concatenate(out)
