"""Develop a supported two-rim Cartesian field in original material coordinates. All strains and principal curvatures use that position."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import r938_join_two_genuine_wide_ports_through_a_free_horizontal_latitude_with_one_common_spatial_two_jet as geom

def inner(A,B):
    return np.sum(A*B,axis=-1)

def tensor(A,B):
    return np.einsum('...a,...b->...ab',A,B)

class Field:
    def __init__(self,source,cap,length,knots,modes):
        self.source=source;self.cap=cap;self.L=length;self.modes=modes
        t=np.r_[np.zeros(6),knots,np.ones(6)];deg=5;n=len(t)-deg-1
        self.B=BSpline(t,np.eye(n)[:,3:-3],deg);self.cols=n-6
        self.labels=[(c,2*k+int(c<2)) for c in range(3) for k in range(modes+int(c==2))]
        self.size=self.cols*len(self.labels)
    def tables(self,y,u):
        l=geom.left_traces(self.source,1/512,u,1.);r=geom.right_traces(self.cap,1.,u)
        hard=geom.controls(l,r,self.L)
        profile=[geom.basis(y,5,j)@hard.reshape(6,-1)/self.L**j for j in range(3)]
        profile=[z.reshape(len(y),3,len(u),3) for z in profile]
        raw=[];columns=[]
        for j,k in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            raw.append(profile[j][:,k])
            rad=self.B(y,nu=j)/self.L**j
            V=np.zeros((len(u),len(self.labels),3))
            for i,(c,f) in enumerate(self.labels):
                angle=f*u+k*np.pi/2
                V[:,i,c]=f**k*(np.sin(angle) if c==1 else np.cos(angle))
            columns.append(np.einsum('ir,jhc->ijrhc',rad,V).reshape(len(y)*len(u),self.size,3))
        return np.stack(raw).reshape(6,-1,3),columns
    def evaluate(self,y,u,p):
        raw,D=self.tables(y,u)
        z=raw+np.stack([np.einsum('nmc,m->nc',v,p) for v in D])
        return z.reshape(6,len(y),len(u),3)

class Layout:
    def __init__(self,field,y,u,p,ps,hard,B):
        self.y=y;self.u=u;self.base,self.D=field.tables(y,u);self.P=np.repeat(p,len(u))
        self.c=np.repeat(ps/p,len(u));self.hard=hard;self.B=B
        self.nu=len(u);self.nr=len(y);self.size=field.size
    def field(self,c):
        return self.base+np.stack([np.einsum('nmc,m->nc',v,c) for v in self.D])
    def measure(self,c,jac=False):
        W=self.field(c);X,T,U,A,M,C=W
        V=np.linalg.norm(U,axis=-1)
        H=np.maximum(V,1e-10);e=U/H[:,None];w=inner(C,e)
        K=(C-w[:,None]*e)/H[:,None]**2
        F=inner(T,e);b=self.c+inner(T,K);a_ell=inner(e,M)/H+inner(T,K)
        cross=np.cross(U,T);area=np.linalg.norm(cross,axis=-1)
        if area.min()<1e-8 or V.min()<1e-8:raise ArithmeticError('degenerate actual chart')
        N=cross/area[:,None];B0=np.stack((T,U/self.P[:,None]),axis=-1)
        I=np.einsum('nki,nkj->nij',B0,B0)
        vals,vecs=np.linalg.eigh(I)
        sm=np.sqrt(np.maximum(vals,1e-18))
        log=np.log(sm);L=np.linalg.cholesky(I);Ci=np.linalg.inv(L)
        II=np.zeros_like(I);II[:,0,0]=inner(N,A);II[:,1,1]=inner(N,C)/self.P**2
        II[:,0,1]=II[:,1,0]=inner(N,M)/self.P
        kk,Q=np.linalg.eigh(Ci@II@Ci.transpose(0,2,1))
        rays=Ci.transpose(0,2,1)@Q
        Z=np.linalg.norm(X,axis=1)
        data=dict(metric=log.ravel(),shear=F,speed=np.linalg.norm(T,axis=1)-1,latitude=b,angular_shear_rate=a_ell,
            determinant=area,curv=kk.ravel()/self.B,radius=Z-1.49)
        signs=np.array([[1.,1.,1.],[1.,1.,-1.]])
        hard,normal=self.hard
        base=np.vstack((X,hard));norm=np.vstack((N,normal));n=len(base)
        cloud=np.concatenate([base*sg for sg in signs]);normals=np.concatenate([norm*sg for sg in signs])
        tree=cKDTree(cloud);ii=np.arange(len(cloud));slot=1/self.B;contact=[];active=[]
        for sg in (-1.,1.):
            centers=cloud+sg*slot*normals
            dist,ix=tree.query(centers,k=3)
            dist=np.where(ix==ii[:,None],np.inf,dist)
            kk0=dist.argmin(axis=1);near=ix[ii,kk0];dd=dist[ii,kk0]
            keep=((ii%n<len(X))|(near%n<len(X)))&(dd>1e-11)
            src=ii[keep];tar=near[keep];d=dd[keep]
            contact.append(1-d/slot);active.append((src,tar,d,sg))
        data['contact']=np.concatenate(contact)
        if not jac:return data,W
        J={};dX,dT,dU,dA,dM,dC=self.D
        dV=inner(e[:,None],dU);de=(dU-dV[:,:,None]*e[:,None])/H[:,None,None]
        dnraw=np.cross(dU,T[:,None])+np.cross(U[:,None],dT)
        dN=(dnraw-inner(dnraw,N[:,None])[:,:,None]*N[:,None])/area[:,None,None]
        dK=(dC-e[:,None]*(inner(dC,e[:,None])+inner(C[:,None],de))[:,:,None]-w[:,None,None]*de)/H[:,None,None]**2
        dK-=2*K[:,None]*dV[:,:,None]/H[:,None,None]
        J['shear']=inner(dT,e[:,None])+inner(T[:,None],de)
        J['speed']=inner(T[:,None],dT)/np.maximum(np.linalg.norm(T,axis=1)[:,None],1e-10)
        J['latitude']=inner(dT,K[:,None])+inner(T[:,None],dK)
        J['angular_shear_rate']=J['latitude']+(inner(de,M[:,None])+inner(e[:,None],dM))/H[:,None]-inner(e,M)[:,None]*dV/H[:,None]**2
        J['radius']=inner(X[:,None],dX)/np.maximum(Z[:,None],1e-10)
        mv=[];kv=[]
        for j in range(2):
            def vectors(v):
                a=v[:,0];b=v[:,1]/self.P
                S=T*a[:,None]+U*b[:,None];dS=dT*a[:,None,None]+dU*b[:,None,None]
                return a,b,S,dS
            _,_,S,dS=vectors(vecs[:,:,j])
            mv.append(inner(S[:,None],dS)/np.maximum(sm[:,j:j+1]**2,1e-16))
            a,h,S,dS=vectors(rays[:,:,j]);acc=A*a[:,None]**2+2*M*(a*h)[:,None]+C*h[:,None]**2
            dacc=dA*a[:,None,None]**2+2*dM*(a*h)[:,None,None]+dC*h[:,None,None]**2
            kv.append((inner(acc[:,None],dN)+inner(N[:,None],dacc)-2*kk[:,j,None]*inner(S[:,None],dS))/self.B)
        J['metric']=np.stack(mv,axis=1).reshape(-1,self.size);J['curv']=np.stack(kv,axis=1).reshape(-1,self.size)
        def displacement(ids,D):
            k=ids%n;v=np.zeros((len(ids),self.size,3));use=k<len(X)
            v[use]=D[k[use]]*signs[ids[use]//n,None,:];return v
        dv=[]
        for src,tar,dd,sg in active:
            a=(cloud[tar]-cloud[src]-sg*slot*normals[src])/dd[:,None]
            dy=displacement(tar,dX)-displacement(src,dX)-sg*slot*displacement(src,dN)
            dv.append(-inner(a[:,None],dy)/slot)
        J['contact']=np.concatenate(dv)
        return data,W,J

spec={'metric':(1.,0.,True),'shear':(.7,0.,True),'speed':(.55,0.,True),
      'latitude':(.19,0.,True),'angular_shear_rate':(.23,0.,True),'curv':(1.8,1.,True),
      'radius':(10.,0.,False),'contact':(2.6,0.,False)}

def quality(data):
    parts={}
    for k,(weight,level,unsigned) in spec.items():
        v=data[k];q=abs(v) if unsigned else v
        parts[k]=float(max(0.,q.max()-level))
    weighted=np.array([spec[k][0]*v for k,v in parts.items()])
    return float(.7*weighted.max()+.3*weighted.sum()),parts

def step(layout,c,tol,rowcap):
    data,W,J=layout.measure(c,True);H=[];h=[];groups=len(spec);n=layout.size
    for j,(k,(weight,level,both)) in enumerate(spec.items()):
        value=data[k];D=J[k]
        for sign in ((-1,1) if both else (1,)):
            v=sign*value-level
            choose=np.argsort(v)[-rowcap:]
            mat=np.zeros((len(choose),n+groups+1));mat[:,:n]=sign*D[choose]
            mat[:,n+j]=-1.;H.append(mat);h.append(-v[choose])
        a=np.zeros((1,n+groups+1));a[0,n+j]=weight;a[0,-1]=-1.;H.append(a);h.append([0.])
    # Constrain the combined physical displacement, first derivatives and both slots of its covariant Hessian.
    d=list(layout.D);P=layout.P[:,None,None];c0=layout.c[:,None,None]
    trust=(d[0],d[1],d[2]/P,d[3],(d[4]-c0*d[2])/P,d[5]/P**2+c0*d[1])
    limits=[.065,.29,.29,1.65,1.65,1.65]
    bound=np.array([(-tol,tol)]*n+[(0,None)]*(groups+1),dtype=object).tolist()
    obj=np.r_[np.zeros(n),[.3*spec[k][0] for k in spec],.7]
    seen=set();v=None
    for it in range(6):
        res=linprog(obj,A_ub=np.vstack(H),b_ub=np.concatenate(h),bounds=bound,method='highs')
        if not res.success:raise ArithmeticError(res.message)
        v=res.x[:n];pool=[]
        for j,(D,limit) in enumerate(zip(trust,limits)):
            q=np.einsum('nmc,m->nc',D,v)*np.sqrt(3)/limit
            ids=np.argsort(abs(q).ravel())[-22:]
            for idx in ids:
                sign=float(np.sign(q.ravel()[idx]));key=(j,int(idx),sign)
                if abs(q.ravel()[idx])>1+1e-8 and key not in seen:pool.append((key,sign*D[idx//3,:,idx%3],limit/np.sqrt(3)))
        if not pool:break
        for key,row,limit in pool:seen.add(key);H.append(np.r_[row,np.zeros(groups+1)][None,:]);h.append([limit])
    trustmax=max(np.max(abs(np.einsum('nmc,m->nc',D,v)))*np.sqrt(3)/limit for D,limit in zip(trust,limits))
    return v/max(1.,trustmax),dict(exchanges=it+1,predicted=float(res.fun),trust=float(trustmax),constraints=sum(map(len,h)))
