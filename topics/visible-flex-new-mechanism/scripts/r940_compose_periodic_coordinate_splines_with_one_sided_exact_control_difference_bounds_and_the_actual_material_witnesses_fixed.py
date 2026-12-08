"""Periodic degree-five material coordinate changes with exact rational monotonicity bounds on both submaps."""
from fractions import Fraction
import numpy as np
from scipy.sparse import csr_matrix
from fixed_mark_charts import clock


def cardinal(n,x,d):
    """Uniform cardinal basis at x. The local recursion also works over exact fractions."""
    y=(x%1)*n;k=int(y);u=y-k;v=[u*0+1]
    for j in range(1,d+1):
        saved=u*0;next_v=[]
        for r in range(j):
            q=v[r]/j
            next_v.append(saved+(r+1-u)*q);saved=(u+j-r-1)*q
        next_v.append(saved);v=next_v
    return [(k-d+i)%n for i in range(d+1)],v


def table(n,x,d):
    y=np.mod(x,1.)*n;j=np.floor(y).astype(int);u=y-j;v=np.ones((len(y),1))
    for k in range(1,d+1):
        saved=np.zeros(len(y));a=[]
        for l in range(k):
            q=v[:,l]/k;a.append(saved+(l+1-u)*q);saved=(u+k-l-1)*q
        v=np.stack([*a,saved],axis=1)
    return (j[:,None]-d+np.arange(d+1))%n,v


class LocalCardinal:
    def __init__(self,shape,anchors,degree=5):
        self.nx,self.ny=map(int,shape);self.n=self.nx*self.ny;self.degree=degree;self.anchors=anchors
        if min(shape)<=degree:raise ValueError('the number of controls must exceed the spline degree')
        self.anchor_matrix=self.tables(anchors.z,False,False)[0]
        self.rational=[]
        for x,y in anchors.rational:
            ix,a=cardinal(self.nx,x,degree);iy,b=cardinal(self.ny,y,degree)
            self.rational.append([(i*self.ny+j,u*v) for i,u in zip(ix,a) for j,v in zip(iy,b)])

    def tables(self,z,anchored=False,derivative=True):
        z=np.asarray(z);n=len(z);nx,ny=self.nx,self.ny;d=self.degree
        def make(ix,wx,iy,wy):
            ids=ix[:,:,None]*ny+iy[:,None,:];v=wx[:,:,None]*wy[:,None,:]
            return csr_matrix((v.ravel(),(np.repeat(np.arange(n),v.shape[1]*v.shape[2]),ids.ravel())),shape=(n,self.n))
        ix,wx=table(nx,z[:,0],d);iy,wy=table(ny,z[:,1],d)
        P=make(ix,wx,iy,wy);out=[P]
        if derivative:
            jx,vx=table(nx,z[:,0],d-1);jy,vy=table(ny,z[:,1],d-1)
            out.extend([nx*(make(jx,vx,iy,wy)-make((jx-1)%nx,vx,iy,wy)),
                        ny*(make(ix,wx,jy,vy)-make(ix,wx,(jy-1)%ny,vy))])
        if anchored:
            phi,dphi=self.anchors.bump(z)
            corrections=[phi,dphi[:,:,0],dphi[:,:,1]]
            out=[a-csr_matrix(corrections[j])@self.anchor_matrix for j,a in enumerate(out)]
        return out

    def scalar(self,z,C,t,axis):
        ans=np.zeros(len(z));g=np.zeros((len(z),2));normal=None;endpoint=None
        for i,w in clock(t,len(C)):
            if i in (0,len(C)-1):
                if endpoint is None:endpoint=self.tables(z,True)
                M=endpoint
            else:
                if normal is None:normal=self.tables(z,False)
                M=normal
            a=C[i,axis].ravel()
            ans+=w*(M[0]@a)
            for j in range(2):g[:,j]+=w*(M[j+1]@a)
        return ans,g

    def apply(self,z,J,C,t,a,order=(0,1)):
        z=np.array(z,copy=True);J=np.array(J,copy=True)
        for axis in order:
            v,g=self.scalar(z,C,t,axis)
            J[:,axis]+=a*np.einsum('pb,pbj->pj',g,J)
            z[:,axis]=(z[:,axis]+a*v)%1.
        return z,J

    def slope_floor(self,C):
        """Uniform exact lower bounds on the individual scalar axial derivatives at all times."""
        C=np.asarray(C).reshape(len(C),2,self.nx,self.ny);out=[None,None]
        for j in range(len(C)):
            for axis,n in enumerate([self.nx,self.ny]):
                raw=[Fraction.from_float(float(x)) for x in C[j,axis].ravel()]
                q=np.array(raw,dtype=object).reshape(self.nx,self.ny)
                minimum=n*min((q-np.roll(q,1,axis=axis)).ravel())
                if j in (0,len(C)-1):
                    v=max([Fraction(0)]+[abs(sum(raw[i]*a for i,a in row)) for row in self.rational])
                    minimum-=6*v/self.anchors.rq
                if out[axis] is None or minimum<out[axis]:out[axis]=minimum
        return out

    def certify(self,C,step):
        a=Fraction.from_float(float(step))
        if a<0:raise ValueError('apply the sign to the input coefficients before the axial derivative bound')
        slack=[1+a*x for x in self.slope_floor(C)]
        if min(slack)<=0:raise ValueError('a monotone fiber has no positive lower derivative in this certificate')
        return slack
