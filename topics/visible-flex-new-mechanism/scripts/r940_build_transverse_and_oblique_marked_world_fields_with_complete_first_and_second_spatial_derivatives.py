"""World deformations from anchored Cartesian splines or jointly corrected Fourier modes."""
import numpy as np
from numpy.polynomial.legendre import leggauss

nodes,weights=leggauss(3)


class Dictionary:
    def first(self,data,v):
        return data[1]*(v@self.u.T)+data[2]*(v@self.e)[:,None]

    def second(self,data,v,w):
        return data[3]*(v@self.u.T)*(w@self.u.T)+data[4]*((v@self.e)*(w@self.e))[:,None]

    def load(self,data,S):
        return np.einsum('nij,kj,nk->ki',S,self.u,data[1],optimize=True)+np.einsum('nij,j,nk->ki',S,self.e,data[2],optimize=True)

    def chord(self,x,y,n,g):
        d=y-x;dn=d@n
        br=np.array(self.breaks(x,y));br=np.unique(np.r_[0.,br[(br>0)&(br<1)],1.])
        p=np.zeros(self.dim);rem=p.copy()
        for a,b in zip(br[:-1],br[1:]):
            t=(a+b+(b-a)*nodes)/2;w=(b-a)*weights/2
            ds=np.tile(d,(3,1));data=self.data(x+t[:,None]*d,g)
            p+=w@self.first(data,ds);rem+=(w*(1-t))@self.second(data,ds,ds)
        return d,dn*n,p,rem+dn*self.first(self.data(x[None,:],g),n[None,:])[0]

    def prepare(self,raw,g):
        X,T,n,N=raw;data=self.data(X,g);u=T[:,0];v=T[:,1]
        jet=np.stack((data[0],self.first(data,u),self.first(data,v),self.first(data,n),self.second(data,u,u),self.second(data,u,v),self.second(data,v,v)),axis=1)
        form=-.5*(T@N.swapaxes(1,2)+N@T.swapaxes(1,2));orientation=np.sign(np.einsum('ni,ni->n',np.cross(u,v),n))
        return raw,jet,form,orientation


def deformed(pack,c):
    (X,T,n,N),j,b,sign=pack
    if not np.any(c):return X,T,n,N
    j=j@c;U=T+j[:,1:3];m=np.cross(U[:,0],U[:,1]);den=np.linalg.norm(m,axis=1)
    if np.any(den<=0):raise ArithmeticError('deformed tangent lost rank')
    m*= (sign/den)[:,None];fac=((n+j[:,3])*m).sum(1)
    if np.any(fac<=0):raise ArithmeticError('lost physical orientation')
    B=fac[:,None,None]*b
    for l,(i,k) in enumerate(((0,0),(0,1),(1,1)),4):
        h=(j[:,l]*m).sum(1);B[:,i,k]+=h
        if i!=k:B[:,k,i]+=h
    return X+j[:,0],U,m,-B@np.linalg.solve(U@U.swapaxes(1,2),U)


class Fourier(Dictionary):
    def __init__(self,marks,D):
        self.D=D;marks=np.unique(marks,axis=0);p=max(1,len(marks)*(len(marks)-1)//2)
        axes=np.array([(p*p,j*p,j*j) for j in range(-p,p+1)]+[(i,j,k) for i in range(-2,3) for j in range(-2,3) for k in range(1,4)],float)
        axes/=np.linalg.norm(axes,axis=1)[:,None];proj=marks@axes.T
        self.axis_index=int(np.argmax(np.diff(np.sort(proj,axis=0),axis=0).min(0))) if len(marks)>1 else 0
        self.e=axes[self.axis_index];z=marks@self.e;i=np.argsort(z);self.z=z[i];self.ordered=marks[i]
        if len(z)>1 and np.min(np.diff(self.z))<=0:raise ArithmeticError('unseparated projected witnesses')
        modes=[]
        for q in np.ndindex(7,7,7):
            k=np.array(q)-3;w=k[k!=0]
            if len(w) and w[0]>0 and k@k<=9:modes.append(k)
        self.ints=np.repeat(np.array(modes,dtype=np.int64),2,axis=0)
        self.om=2*np.pi*self.ints/(3*D);self.norm=np.linalg.norm(self.om,axis=1);self.u=self.om/self.norm[:,None]
        self.a=np.tile([0.,np.pi/2],len(modes));self.dim=len(self.om);self.A=self.raw(self.ordered)[0]
        self.un=np.linalg.svd(self.u,compute_uv=False)[0]

    def raw(self,X):
        a=X@self.om.T+self.a;s=np.sin(a)
        return s/self.norm,np.cos(a),-s*self.norm

    def card(self,X):
        z=X@self.e
        if len(self.z)==1:
            a=np.broadcast_to(self.A[0],(len(X),self.dim));return a,np.zeros_like(a),np.zeros_like(a)
        j=np.clip(np.searchsorted(self.z,z,'right')-1,0,len(self.z)-2);h=self.z[j+1]-self.z[j];t=np.clip((z-self.z[j])/h,0,1)
        v=t**3*(10.-15*t+6*t*t);d=30*t*t*(1-t)**2/h;dd=60*t*(1-t)*(1-2*t)/h**2
        a=self.A[j+1]-self.A[j];return self.A[j]+v[:,None]*a,d[:,None]*a,dd[:,None]*a

    def data(self,X,g):
        a,d,h=self.raw(X);v,b,w=self.card(X)
        return a-g*v,d,-g*b,h,-g*w

    def breaks(self,x,y):
        delta=(y-x)@self.e
        return (self.z-x@self.e)/delta if delta else np.array([])

    def chord(self,x,y,n,g):
        d=y-x;s=d@n;t=d@self.om.T;a=x@self.om.T+self.a
        z=np.sin(t)-t;small=abs(t)<.01;u=t[small];z[small]=u**3*(-1/6+u*u*(1/120-u*u/5040))
        rem=(-2*np.sin(a)*np.sin(t/2)**2+np.cos(a)*z)/self.norm
        v=np.cos(a)*(t/self.norm)+rem;dz=d@self.e
        if dz and g:
            pts=self.breaks(x,y);pts=np.unique(np.r_[0.,pts[(pts>0)&(pts<1)],1.])
            for a,b in zip(pts[:-1],pts[1:]):
                t=(a+b+(b-a)*nodes)/2;w=(b-a)*weights/2
                _,first,second=self.card(x+t[:,None]*d)
                v-=g*dz*(w@first);rem-=g*dz**2*((w*(1-t))@second)
        return d,s*n,v,rem+s*self.first(self.data(x[None,:],g),n[None,:])[0]

    def budget(self,c,g):
        w,v=np.linalg.eigh(c.T@c);z=v[:,-1];s=np.sqrt(max(float(w[-1]),0))
        value=self.un*s;grad=self.un*(c@z)[:,None]*z/max(s,1e-25)
        if len(self.z)>1 and g:
            a=15*np.diff(self.A,axis=0)/(8*np.diff(self.z)[:,None]);q=a@c;j=np.argmax(np.linalg.norm(q,axis=1))
            size=np.linalg.norm(q[j]);value+=g*size;grad+=g*a[j,:,None]*q[j]/max(size,1e-25)
        return value,grad


class Planes(Dictionary):
    def __init__(self,marks,D):
        self.D=D;self.e=np.zeros(3);self.edges=[];self.starts=[];directions=[];bounds=[]
        self.poly=np.array([[0,1,0,-6,8,-3],[0,0,0,-4,7,-3],[0,0,.5,-1.5,1.5,-.5],[0,0,0,.5,-1,.5]])
        self.dp=self.poly[:,1:]*np.arange(1,6);self.ddp=self.dp[:,1:]*np.arange(1,5)
        self.scales=[];self.live=[]
        for j in range(3):
            fixed=np.unique(marks[:,j]);edge=[fixed[0]-D/4]
            for x in np.r_[fixed,fixed[-1]+D/4]:
                length=x-edge[-1]
                if length<=0:continue
                edge.extend(np.linspace(edge[-1],x,max(1,int(np.ceil(length/(D/4))))+1)[1:])
            edge=np.array(edge);width=np.diff(edge);scale=np.maximum(width[:-1],width[1:]);self.scales.append(scale)
            self.live.append(np.minimum(width[:-1],width[1:])>.001*D)
            self.starts.append(len(directions));self.edges.append(edge)
            for k in range(len(edge)-2):
                directions.extend([np.eye(3)[j],np.eye(3)[j]])
        self.u=np.array(directions);self.dim=len(self.u);self.bounds=[]
        from math import comb
        for j,ed in enumerate(self.edges):
            for i,h in enumerate(np.diff(ed)):
                p=np.zeros((5,self.dim))
                for side,node in enumerate((i,i+1)):
                    if node==0 or node==len(ed)-1 or not self.live[j][node-1]:continue
                    a=self.starts[j]+2*(node-1);sc=self.scales[j][node-1]
                    p[:,a]=self.dp[side];p[:,a+1]=h/sc*self.dp[side+2]
                B=np.array([sum((comb(k,d)/comb(4,d)*p[d] for d in range(k+1)),np.zeros(self.dim)) for k in range(5)])
                self.bounds.extend([(j,b) for b in B])
        self.gradrows=[np.stack([b for a,b in self.bounds if a==j]) for j in range(3)]

    def breaks(self,x,y):
        zz=[(ed-x[j])/(y[j]-x[j]) for j,ed in enumerate(self.edges) if y[j]!=x[j]]
        return np.concatenate(zz) if zz else np.array([])

    def data(self,X,g):
        out=np.zeros((3,len(X),self.dim));zero=np.zeros_like(out[0])
        for j,ed in enumerate(self.edges):
            z=X[:,j];i=np.clip(np.searchsorted(ed,z,'right')-1,0,len(ed)-2);h=ed[i+1]-ed[i];t=np.clip((z-ed[i])/h,0,1)
            inside=(z>=ed[0])&(z<=ed[-1]);power=np.stack([t**k for k in range(6)],axis=1)
            for side in range(2):
                node=i+side;ix=np.flatnonzero(inside&(node>0)&(node<len(ed)-1));ix=ix[self.live[j][node[ix]-1]];a=self.starts[j]+2*(node[ix]-1);sc=self.scales[j][node[ix]-1]
                for k in range(2):
                    v=power[ix]@self.poly[side+2*k];d=power[ix,:5]@self.dp[side+2*k];dd=power[ix,:4]@self.ddp[side+2*k]
                    factor=h[ix]*(h[ix]/sc if k else 1.)
                    out[0,ix,a+k]=factor*v;out[1,ix,a+k]=factor*d/h[ix];out[2,ix,a+k]=factor*dd/h[ix]**2
        return out[0],out[1],zero,out[2],zero

    def budget(self,c,g):
        dv=[]
        for rows in self.gradrows:
            v=rows@c;i=int(np.argmax(np.linalg.norm(v,axis=1)));dv.append((rows[i],v[i]))
        norm=np.sqrt(sum(v@v for _,v in dv))
        return norm,sum((row[:,None]*v[None,:] for row,v in dv),np.zeros_like(c))/max(norm,1.e-25)
