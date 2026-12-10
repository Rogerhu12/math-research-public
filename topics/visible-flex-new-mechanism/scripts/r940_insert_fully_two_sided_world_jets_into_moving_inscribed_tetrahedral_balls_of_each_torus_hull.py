"""Interior balls of tetrahedra made of true surface points give signed flat-core world changes at any regular site."""
import numpy as np
from moving_convex_hull_segments import SegmentFields
from initial_material_disk_graph import polar
from joint_period_physical_torus_step import points


def tetrahedron(vertices):
    area=[]
    for k in range(4):
        a,b,c=np.delete(vertices,k,axis=0)
        area.append(np.linalg.norm(np.cross(b-a,c-a)))
    area=np.array(area)
    total=area.sum()
    if total==0:return np.mean(vertices,axis=0),0.
    radius=abs(np.dot(vertices[1]-vertices[0],np.cross(vertices[2]-vertices[0],vertices[3]-vertices[0])))/total
    return area@vertices/total,radius


class BallFields(SegmentFields):
    def __init__(self,raw,records):
        self.raw=raw
        self.m=26*len(records)
        self.parts={}
        self.dense={}
        self.sites=np.empty(0,dtype=np.int64)
        F=raw[0]
        for j,(c,E,n,balls) in enumerate(records):
            e,f=E
            B=np.array([np.outer(e,e),np.outer(f,f),(np.outer(e,f)+np.outer(f,e))/2])
            for side,(O,R,beta,gain) in enumerate(balls):
                if R<=0:continue
                z=F-c
                ix=np.flatnonzero(np.einsum('na,na->n',z,z)<R*R)
                if not len(ix):continue
                x=z[ix]
                v=(x*x).sum(1)/R**2
                y=np.clip((1-v)/.75,0.,1.)
                chi=y**3*(10-15*y+6*y*y)
                first=np.where(v<.25,0.,-30*y*y*(1-y)**2/.75)
                sec=np.where(v<.25,0.,60*y*(1-y)*(1-2*y)/.75**2)
                dx=2*x/R**2
                dc=first[:,None]*dx
                hc=sec[:,None,None]*dx[:,:,None]*dx[:,None,:]+2*first[:,None,None]*np.eye(3)/R**2
                origin=O-c
                def save(k,shift,D,H):
                    M=dc[:,:,None,None]*D[:,None,:,:]
                    v=gain*chi[:,None]*shift
                    f=gain*(dc[:,:,None]*shift[:,None,:]+chi[:,None,None]*D)
                    s=gain*(hc[:,:,:,None]*shift[:,None,None,:]+M+M.swapaxes(1,2)+chi[:,None,None,None]*H)
                    self.parts[26*j+13*side+k]=(ix,v,f,s)
                zero=np.zeros((1,3,3))
                hzero=np.zeros((1,3,3,3))
                save(0,origin[None],zero,hzero)
                k=1
                for mat in B:
                    for sign in (-1.,1.):
                        J=sign*beta*mat/R
                        save(k,origin[None]+x@J,J[None],hzero)
                        k+=1
                for mat in B:
                    u=x@mat
                    for sign in (-1.,1.):
                        a=sign*beta/R**2
                        H=2*a*mat[:,:,None]*n
                        J=2*a*u[:,:,None]*n
                        save(k,origin[None]+a*(u*x).sum(1)[:,None]*n,J,H[None])
                        k+=1
        if self.parts:self.sites=np.unique(np.concatenate([p[0] for p in self.parts.values()]))
        self.local={k:np.searchsorted(self.sites,p[0]) for k,p in self.parts.items()}


class MovingBalls:
    def __init__(self,A,labels):
        self.A=A
        self.labels=labels
        self.p=labels[0]
        self.cache={}
        self.cloud=points((9,11),.326)
        self.group_size=26
        a=np.arange(3)*2*np.pi/3
        self.triangle=np.stack((np.cos(a),np.sin(a)),axis=1)

    def anchors(self,t,width):
        key=(float(t),float(width))
        if key in self.cache:return self.cache[key]
        A=self.A
        nom=float(A.D)*width
        labels=self.labels
        X,T,n,_=A.frame(t,np.vstack((labels,A.protected,self.cloud)),True)
        N=len(labels)
        M=len(A.protected)
        marks=X[N:N+M]
        pool=X[N+M:]
        O=pool.mean(0)
        Y=pool-O
        cov=Y.T@Y/len(Y)
        diam=2*np.linalg.norm(Y,axis=1).max()
        ball=max(0.,np.linalg.eigvalsh(cov)[0]/diam) if diam else 0.
        qs=[]
        frames=[]
        nominals=[]
        for j,c in enumerate(X[:N]):
            sep=np.linalg.norm(X[:N]-c,axis=1)
            sep[j]=np.inf
            size=min(nom,.36*np.linalg.norm(marks-c,axis=1).min(),.36*sep.min())
            E,_=polar(T[j],n[j])
            v=self.triangle@E@np.linalg.pinv(T[j])
            qs.append((labels[j]+3.6*size*v)%1.)
            frames.append(E)
            nominals.append(size)
        true=A.frame(t,np.vstack(qs),True)[0].reshape(N,3,3)
        records=[]
        for j,c in enumerate(X[:N]):
            tri=true[j]
            # The apex direction may be kept at the true surface normal. At
            # small radius it is transverse to the moving base triangle.
            balls=[]
            for sign in (-1.,1.):
                center,radius=tetrahedron(np.vstack((tri,O+sign*ball*n[j])))
                R=min(nominals[j],.45*radius)
                beta=R
                length=np.linalg.norm(center-c)
                gain=(R/(R+length+beta))*min(1.,(R/(.15*nom))**3) if R else 0.
                balls.append((center,R,beta,gain))
            records.append((c,frames[j],n[j],balls))
        self.cache[key]=records
        return records

    def field(self,t,q,width,registered=True):
        return BallFields(self.A.frame(t,q,registered),self.anchors(t,width))


def symmetric_root(A):
    a,V=np.linalg.eigh(A)
    if min(a)<=0:raise ArithmeticError('positive Gram required for the center prescription')
    return (V*np.sqrt(a))@V.T


def actual_center_path(W,clock,width,limit):
    # Each selected material center has one fixed reference and one fraction
    # of the contraction for the entire trial. The comparison after changing
    # the initial surface is still its own actually induced G0.
    base=[]
    for t in clock:
        F,T,n,N=W.A.frame(t,W.labels,True)
        g=T@T.swapaxes(1,2)
        b=-(T@N.swapaxes(1,2)+N@T.swapaxes(1,2))/2
        base.append((g,b,W.anchors(t,width)))
    common=np.mean([row[0] for row in base],axis=0)
    X=np.zeros((len(clock),26*len(W.labels)))
    fractions=[]
    def components(A):return np.array([A[0,0],A[1,1],A[0,1]+A[1,0]])
    for j in range(len(W.labels)):
        feasible=False
        for k in range(17):
            tau=2.**(-k)
            attempt=[]
            for g,b,records in base:
                G=g[j]
                B=b[j]
                h=(1-tau)*G+tau*common[j]
                root=symmetric_root(G)
                inv=np.linalg.inv(root)
                hr=symmetric_root(h)
                delta=symmetric_root(inv@h@inv)-np.eye(2)
                S=inv@B@inv
                ev,axes=np.linalg.eigh(S)
                rates=(1-tau)*ev+tau*np.clip(ev,-.97/W.A.r,.97/W.A.r)
                desired=hr@((axes*rates)@axes.T)@hr
                curvature=inv@(desired-B)@inv
                row=[]
                for side,(O,R,beta,gain) in enumerate(records[j][3]):
                    a=np.zeros(26)
                    if gain<=0 or beta<=0:
                        row.append((np.inf,a))
                        continue
                    coeff=np.r_[components(delta)*R/(gain*beta),components(curvature)*R**2/(2*gain*beta)]
                    for mode,v in enumerate(coeff):a[13*side+1+2*mode+int(v>0)]=abs(v)
                    row.append((a.sum(),a))
                cost,a=min(row,key=lambda p:p[0])
                if cost>limit*(1.-1e-8):break
                attempt.append(a)
            if len(attempt)==len(clock):
                X[:,26*j:26*j+26]=np.stack(attempt)
                fractions.append([j,tau])
                feasible=True
                break
        if not feasible:fractions.append([j,0.])
    error=[0.,0.]
    for it,t in enumerate(clock):
        field=W.field(t,W.labels,width)
        _,U,new_normal,DN=field.shape(X[it])
        newg=U@U.swapaxes(1,2)
        newb=-(U@DN.swapaxes(1,2)+DN@U.swapaxes(1,2))/2
        oldg,oldb,_=base[it]
        for j,tau in fractions:
            target=(1-tau)*oldg[j]+tau*common[j]
            hroot=symmetric_root(target)
            inv=np.linalg.inv(symmetric_root(oldg[j]))
            shape=inv@oldb[j]@inv
            ev,axis=np.linalg.eigh(shape)
            rates=(1-tau)*ev+tau*np.clip(ev,-.97/W.A.r,.97/W.A.r)
            targetb=hroot@((axis*rates)@axis.T)@hroot
            rinv=np.linalg.inv(hroot)
            error[0]=max(error[0],np.linalg.norm(rinv@(newg[j]-target)@rinv,ord=2))
            error[1]=max(error[1],W.A.r*np.linalg.norm(rinv@(newb[j]-targetb)@rinv,ord=2))
    if max(error)>2e-7:raise ArithmeticError(('material center physical reconstruction',error))
    return X,dict(fractions=fractions,preinteger_center_residuals=list(map(float,error)))
