"""Physical metric linearization, both current and initial Cartesian contributions, and shape gradients."""
import numpy as np
from scipy.spatial import cKDTree


def geometry(j,r):
    r=np.asarray(r,float)[...,None]
    f=np.stack((j[...,1,:],j[...,2,:]/r),axis=-2)
    second=np.stack((j[...,3,:],j[...,4,:]/r,j[...,5,:]/(r*r)),axis=-2)
    g=f@np.swapaxes(f,-2,-1)
    chol=np.linalg.cholesky(g);inv=np.linalg.inv(chol);it=np.swapaxes(inv,-1,-2)
    cr=np.cross(f[...,0,:],f[...,1,:]);area=np.linalg.norm(cr,axis=-1)
    if not np.all(np.isfinite(area)) or np.min(area)<=1e-10:
        raise ArithmeticError("vanishing or nonfinite true Cartesian surface area")
    n=cr/area[...,None];iv=np.sum(second*n[...,None,:],-1)
    ii=make_sym(iv[...,0],iv[...,1],iv[...,2])
    k,ev=np.linalg.eigh(inv@ii@it)
    pv=it@ev
    return f,second,g,inv,n,area,k,pv


def make_sym(a,b,c):
    return np.stack((np.stack((a,b),-1),np.stack((b,c),-1)),-2)


def dg(f,df):
    r=df@np.swapaxes(f,-1,-2)
    return r+np.swapaxes(r,-1,-2)


def pack(g):
    return np.stack((g[...,0,0],np.sqrt(2.)*g[...,1,0],g[...,1,1]),-1)


def unpack(y):
    return make_sym(y[...,0],y[...,1]/np.sqrt(2.),y[...,2])


def cholesky_lower(x):
    z=np.tril(x).copy();z[...,0,0]*=.5;z[...,1,1]*=.5
    return z


def relative(g,ref):
    inv=np.linalg.inv(np.linalg.cholesky(ref))
    s=inv@g@np.swapaxes(inv,-1,-2)
    return s-np.eye(2)


def du(j,r):
    return np.stack((j[...,1,:],j[...,2,:]/r[...,None]),-2)


def normal_adj(f,n,area,grad):
    tang=(grad-n*np.sum(n*grad,-1,keepdims=True))/area[...,None]
    return np.stack((np.cross(f[...,1,:],tang),np.cross(tang,f[...,0,:])),-2)


def principal_rows(f,second,g,n,area,k,pv,r):
    rows=[]
    for i in (0,1):
        v=pv[...,i]
        h=v[...,None]*v[...,None,:]
        kg=k[...,i,None,None]
        lin=-2*kg*(h@f)
        weights=np.stack((h[...,0,0],2*h[...,1,0],h[...,1,1]),-1)
        lin+=normal_adj(f,n,area,np.sum(weights[...,None]*second,axis=-2))
        row=np.zeros(f.shape[:-2]+(6,3))
        row[...,1,:]=lin[...,0,:];row[...,2,:]=lin[...,1,:]/r[...,None]
        row[...,3,:]=weights[...,0,None]*n
        row[...,4,:]=weights[...,1,None]*n/r[...,None]
        row[...,5,:]=weights[...,2,None]*n/r[...,None]**2
        rows.append(row)
    return np.stack(rows,-3)


class MetricRows:
    """At each allowed training shift, pull a trial and the actual initial metric to the same material label."""
    def __init__(self,g,ref,shifts,ref_moves,extreme):
        self.inv=np.linalg.inv(np.linalg.cholesky(ref));self.it=np.swapaxes(self.inv,-1,-2)
        self.shifts=tuple(int(i) for i in shifts);self.moves=ref_moves
        self.s=np.stack([self.inv@np.roll(g,k,axis=1)@self.it for k in self.shifts])
        defect=self.s-np.eye(2);ev=np.linalg.eigvalsh(defect);self.size=np.max(abs(ev),axis=-1)
        self.packed=pack(defect);self.peak=float(np.max(self.size))
        self.count=self.size.size
        take=min(self.count,max(16,int(.012*self.count)))
        order=np.argsort(self.size,axis=None)[-take:]
        self.weight=np.full(self.size.shape,1/self.count)
        self.weight.flat[order]+=extreme**2/take
        self.weight=np.sqrt(self.weight)

    def value(self):
        return self.weight[...,None]*self.packed

    def mat(self,v):
        p=np.stack([self.inv@np.roll(v,k,axis=1)@self.it for k in self.shifts])
        if self.moves:
            c=cholesky_lower(self.inv@v@self.it)
            p-=c@self.s+self.s@np.swapaxes(c,-1,-2)
        return self.weight[...,None]*pack(p)

    def adj(self,h):
        w=unpack(h*self.weight[...,None])
        ans=sum(np.roll(self.it@a@self.inv,-k,axis=1) for a,k in zip(w,self.shifts))
        if self.moves:
            c=-2*np.sum(w@self.s,axis=0)
            d=make_sym(.5*c[...,0,0],.5*c[...,1,0],.5*c[...,1,1])
            ans+=self.it@d@self.inv
        return ans


class ChordRows:
    """Kept real ordered normal chords to adjacent and separate sheets; complete all-pairs are terminal."""
    def __init__(self,points,normals,f,area,anchors,limit,strength):
        self.shape=points.shape[:-1];self.limit=float(limit)
        p=points.reshape(-1,3);nn=normals.reshape(-1,3);count=len(p)
        self.count=count;self.f=f.reshape(-1,2,3);self.n=nn;self.area=area.reshape(-1)
        records=[]
        for ia,(extra,en) in enumerate(anchors):
            P=np.concatenate((p,extra),axis=0);N=np.concatenate((nn,en),axis=0)
            ind=np.arange(len(P));near=cKDTree(P).query(P,k=min(10,len(P)))[1]
            head=np.repeat(ind,near.shape[1]-1);tail=near[:,1:].reshape(-1)
            # A fixed spread of distant offsets and true active-to-rigid nearest points.
            heads=[head];tails=[tail]
            for delta in (13,37,71,count//3+1):
                heads.append(ind);tails.append((ind+delta)%len(P))
            exidx=cKDTree(extra).query(p,k=min(4,len(extra)))[1].reshape(count,-1)
            u=np.repeat(np.arange(count),exidx.shape[1]);v=count+exidx.reshape(-1)
            heads.extend((u,v));tails.extend((v,u))
            ij=np.unique(np.stack((np.concatenate(heads),np.concatenate(tails)),1),axis=0)
            u,v=ij.T;dx=P[v]-P[u];d2=np.sum(dx*dx,-1)
            keep=((u<count)|(v<count))&(d2>1e-17)
            u,v,dx,d2=u[keep],v[keep],dx[keep],d2[keep]
            w=2*np.sum(dx*N[u],-1)/d2
            take=np.argsort(abs(w))[-min(72,len(w)):]
            u,v,dx,d2,w=u[take],v[take],dx[take],d2[take],w[take]
            dd=2*(N[u]-w[:,None]*dx)/d2[:,None]
            dn=2*dx/d2[:,None]
            records.append((u,v,dd,dn,w,ia))
        self.rec=records;total=sum(len(v[0]) for v in records)
        self.scale=strength/np.sqrt(max(1,total))
        self.peak=max(float(np.max(abs(v[4]))) for v in records)
        self.val=np.concatenate([self.scale*np.maximum(abs(x[4])-limit,0) for x in records])

    def mat(self,dj,r):
        dp=dj[...,0,:].reshape(-1,3);df=du(dj,r).reshape(-1,2,3)
        t=np.cross(df[:,0],self.f[:,1])+np.cross(self.f[:,0],df[:,1])
        varied=(t-self.n*np.sum(self.n*t,-1,keepdims=True))/self.area[:,None]
        out=[]
        for i,j,dd,dn,w,_ in self.rec:
            a=i<self.count;b=j<self.count
            dx=np.zeros_like(dd);dx[a]-=dp[i[a]];dx[b]+=dp[j[b]]
            ans=np.sum(dd*dx,-1);ans[a]+=np.sum(dn[a]*varied[i[a]],-1)
            out.append(self.scale*(abs(w)>self.limit)*np.sign(w)*ans)
        return np.concatenate(out)

    def adj(self,h,r):
        dp=np.zeros((self.count,3));dn0=np.zeros_like(dp);at=0
        for i,j,dd,dn,w,_ in self.rec:
            v=self.scale*(abs(w)>self.limit)*np.sign(w)*h[at:at+len(w)];at+=len(w)
            a=i<self.count;b=j<self.count
            np.add.at(dp,i[a],-v[a,None]*dd[a]);np.add.at(dp,j[b],v[b,None]*dd[b])
            np.add.at(dn0,i[a],v[a,None]*dn[a])
        df=normal_adj(self.f,self.n,self.area,dn0).reshape(self.shape+(2,3))
        out=np.zeros(self.shape+(6,3));out[...,0,:]=dp.reshape(self.shape+(3,))
        out[...,1,:]=df[...,0,:];out[...,2,:]=df[...,1,:]/r[...,None]
        return out
