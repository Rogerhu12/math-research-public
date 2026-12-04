"""Construct signed, finite-curvature meridians on the two actual mirrors of the larger marked waist."""
from functools import lru_cache
import numpy as np
from numpy.polynomial import Polynomial
from scipy.interpolate import BSpline, PchipInterpolator
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation


@lru_cache(None)
def gauss(order):
    x,w=np.polynomial.legendre.leggauss(order)
    return (x+1)/2,w/2


def intervals(edges,order):
    x,w=gauss(order)
    delta=np.diff(edges)
    return edges[:-1,None]+delta[:,None]*x,delta[:,None]*w


def cumulative(q):
    return np.concatenate((np.zeros_like(q[:1]),np.cumsum(q,axis=0)),axis=0)


class TurningMirror:
    def __init__(self, angle, nend, bend, end_speed, nc, margin):
        y=Polynomial([0,1])
        bump=(4*y*(1-y))**3
        self.angle=angle;self.nend=nend;self.end_speed=end_speed;self.margin=margin
        self.theta=angle*y*(3-y*y)/2+bend*bump+end_speed*nend*y**3*(y-1)
        self.dtheta=self.theta.deriv()
        self.roots=np.sort([z.real for z in self.dtheta.roots() if abs(z.imag)<1e-8 and 1e-10<z.real<1-1e-10])
        self.nc=nc
        breaks=np.linspace(0,1,nc-2)
        self.basis=BSpline(np.r_[np.zeros(3),breaks,np.ones(3)],np.eye(nc),3)
        self.edges=np.unique(np.r_[np.linspace(0,1,161),breaks,self.roots])

    def fields(self,y):
        a=self.dtheta(y)
        base=(1+self.margin)*np.hypot(a,.015*(4*y*(1-y))**2)
        return base,self.basis(y)

    def map(self,sites,order):
        edges=np.unique(np.r_[self.edges,sites]);y,weight=intervals(edges,order)
        base,B=self.fields(y);w=np.concatenate((base[:,:,None],B),axis=-1)*weight[:,:,None]
        ang=self.theta(y)
        V=np.stack((np.ones_like(ang),np.cos(ang),np.sin(ang)),axis=-1)
        return cumulative(np.einsum('ijk,ijl->ikl',w,V))[np.searchsorted(edges,sites)]

    def state(self,c,r,sites,order):
        y=np.unique(np.r_[np.linspace(0,1,257),self.edges])
        G=self.map(y,order)
        M=np.einsum('j,ijk->ik',np.r_[1,c],G)
        inv=PchipInterpolator(M[:,0],y,extrapolate=False)
        z=inv(sites*M[-1,0]);z[sites==0]=0;z[sites==1]=1
        # One physical-arclength Newton correction uses the complete integral, including the true turning roots.
        for _ in range(2):
            V=np.einsum('j,ijk->ik',np.r_[1,c],self.map(z,order))
            base,B=self.fields(z);speed=base+B@c
            z=np.clip(z-(V[:,0]-sites*M[-1,0])/speed,0,1)
        V=np.einsum('j,ijk->ik',np.r_[1,c],self.map(z,order))
        base,B=self.fields(z)
        return dict(y=z,theta=self.theta(z),n=self.dtheta(z)/(r*(base+B@c)),position=r*V[:,1:],
                    length=r*M[-1,0],arc_error=r*max(abs(V[:,0]-sites*M[-1,0])))


def geometry(curves,ends,ranges,tilt):
    # Variables are the two nonnegative extra speed densities, 1/r, H/r, and the largest density.
    m=curves[0].nc;v=2*m+3
    A=[];b=[];E=[];d=[]
    def row():return np.zeros(v)
    def eq(z,k):E.append(z);d.append(k)
    def le(z,k):A.append(z);b.append(k)
    maps=[]
    ys=np.linspace(0,1,33)
    for i,C in enumerate(curves):
        G=C.map(ys,12);maps.append(G);J=slice(i*m,(i+1)*m)
        for k in (1,2):
            a=row();a[J]=G[-1,1:,k]
            if k==1:a[-3]=-ends[i,0]
            else:a[-3]=ends[i,1];a[-2]=-1
            eq(a,-G[-1,0,k])
        a=row();a[i*m]=1;a[i*m+1]=-1;eq(a,0)
        a=row();a[(i+1)*m-1]=1;a[-3]=-C.end_speed
        eq(a,-(1+C.margin)*abs(C.dtheta(1.)))
        for j in range(m):
            a=row();a[i*m+j]=1;a[-1]=-1;le(a,0)
        for cs,sn in zip(np.cos(np.arange(80)*np.pi/40),np.sin(np.arange(80)*np.pi/40)):
            for g in G[::2]:
                a=row();a[J]=cs*g[1:,1]-sn*g[1:,2];a[-2]=sn
                le(a,5-(cs*g[0,1]-sn*g[0,2]))
    a=row();a[:m]=maps[0][-1,1:,0];a[m:2*m]=-maps[1][-1,1:,0]
    eq(a,maps[1][-1,0,0]-maps[0][-1,0,0])
    obj=row();obj[-1]=1;obj[-2]=tilt[0];obj[-3]=tilt[1]
    obj[:m]+=tilt[2]*np.cos(np.linspace(0,2*np.pi,m));obj[m:2*m]-=tilt[2]*np.cos(np.linspace(0,2*np.pi,m))
    opt=linprog(obj,A_ub=A,b_ub=b,A_eq=E,b_eq=d,bounds=[(.001,None)]*(2*m)+[(1/ranges[1],1/ranges[0]),(3.45,5.),(0,None)],method='highs')
    if not opt.success:return None
    r=1/opt.x[-3]
    return np.reshape(opt.x[:2*m],(2,m)),r,r*opt.x[-2]


def nodal_weights(knots,x):
    i=np.clip(np.searchsorted(knots,x,side='right')-1,0,len(knots)-2)
    f=(x-knots[i])/(knots[i+1]-knots[i])
    ans=np.zeros((len(x),len(knots)))
    ans[np.arange(len(x)),i]=1-f;ans[np.arange(len(x)),i+1]=f
    return ans


class SignedRadius:
    def __init__(self,curves,b,r,Pj,vj,Kj,ne):
        self.r=r;self.curves=curves;self.b=b;self.Pj=Pj;self.vj=vj;self.Kj=Kj
        self.end_n=np.array([C.nend for C in curves])
        zeros=[0.,1.]
        for C,c in zip(curves,b):
            z=np.unique(np.r_[C.roots,1.]);G=C.map(z,20)
            G=np.einsum('j,ijk->ik',np.r_[1,c],G)
            zeros.extend((G[:-1,0]/G[-1,0]).tolist())
        self.knots=np.unique(np.r_[zeros,np.linspace(0,1,ne),.002,.005,.995,.998])
        self.wend=Pj*Kj/np.prod(self.end_n)
        # Each sign crossing is a node. Both meridians use the same physical arclength.
        st=[C.state(c,r,(self.knots[1:]+self.knots[:-1])/2,12) for C,c in zip(curves,b)]
        self.opp=st[0]['n']*st[1]['n']<0

    def integrals(self,x,order):
        edges=np.unique(np.r_[x,self.knots]);t,w=intervals(edges,order)
        pars=t.flatten()
        st=[C.state(c,self.r,pars,order) for C,c in zip(self.curves,self.b)]
        R=st[0]['length'];prod=(st[0]['n']*st[1]['n']).reshape(t.shape)
        terms=nodal_weights(self.knots,pars).reshape((*t.shape,-1))
        block=R*(w*prod)[:,:,None]*terms
        ix=np.searchsorted(edges,x)
        M=cumulative(block.sum(axis=1))[ix]
        I=cumulative((block*(R*t)[:,:,None]).sum(axis=1))[ix]
        return R,M,(R*x)[:,None]*M-I

    def solve(self,x):
        R,M,D=self.integrals(x,10);T=nodal_weights(self.knots,x);m=T.shape[1]
        axes=[C.state(c,self.r,x,14) for C,c in zip(self.curves,self.b)]
        nk=np.stack([a['n'] for a in axes],axis=1)
        area=[];rhs=[]
        for n in nk.T:
            for sign in (-1,1):
                area.extend(np.column_stack((D+sign*self.r*n[:,None]*T,-R*x)))
                rhs.extend(R*x)
        # A physical radius stays positive. The slack scales only the curvature inequalities.
        area.extend(np.column_stack((D,np.zeros(len(x)))));rhs.extend((R-.01)*x)
        E=np.array([M[-1],D[-1]])
        bounds=[(-12,12)]*m+[(0,None)]
        for i in np.where(self.opp)[0]:
            bounds[i]=(0,12);bounds[i+1]=(0,12)
        bounds[0]=(0,0);bounds[1]=(R*self.knots[1],R*self.knots[1]);bounds[-1]=(self.wend,self.wend)
        obj=np.zeros(m+1);obj[-1]=1
        # Bound oscillation in the nullspace with a secondary total-variation objective.
        ans=linprog(obj,A_ub=area,b_ub=rhs,A_eq=np.column_stack((E,np.zeros(2))),b_eq=[1+self.vj,R-self.Pj],bounds=bounds)
        if not ans.success:return None
        target=ans.x[-1];bounds[-1]=(0,target+1e-8)
        DV=np.diff(np.eye(m),axis=0);base=np.array(area)
        U=np.zeros((len(base),m-1))
        I=np.eye(m-1);z=np.zeros(m-1)
        extra=np.block([[DV,z[:,None],-I],[-DV,z[:,None],-I]])
        A=np.vstack((np.column_stack((base,U)),extra))
        eq=np.column_stack((E,np.zeros((2,m))))
        ret=linprog(np.r_[np.zeros(m+1),np.ones(m-1)],A_ub=A,b_ub=np.r_[rhs,np.zeros(2*(m-1))],A_eq=eq,b_eq=[1+self.vj,R-self.Pj],bounds=bounds+[(0,None)]*(m-1))
        return (ret.x[:m] if ret.success else ans.x[:m]),target

    def read(self,x,w,order):
        R,M,D=self.integrals(x,order);T=nodal_weights(self.knots,x)
        axes=[C.state(c,self.r,x,order) for C,c in zip(self.curves,self.b)]
        n=np.stack([a['n'] for a in axes],axis=1);P=R*x-D@w;v=1-M@w
        if np.min(P[1:])<=0:raise ValueError('Nonpositive radius away from the pole')
        ratio=np.empty_like(P);ratio[0]=1;ratio[1:]=(T[1:]@w)/P[1:]
        ell=ratio[:,None]*n[:,::-1];K=ratio*np.prod(n,axis=1)
        return dict(x=x,rho=R*x,P=P,v=v,K=K,ell=ell,n=n,theta=np.stack([a['theta'] for a in axes],axis=1),
                    pos=np.stack([a['position'] for a in axes],axis=1),arc_error=[a['arc_error'] for a in axes],
                    lengths=[a['length'] for a in axes])


def quarter(A,r):
    theta=A['theta'][1:];pos=A['pos'][1:];P=A['P'][1:];v=A['v'][1:];K=A['K'][1:];B=1/r;Q=np.pi/2
    definite=K>0
    a=np.where(definite,np.sign(A['n'][1:,0])*(B+K/B)/2,0.)
    d=np.where(definite,(B-K/B)/2,B)
    s=np.sin(theta);c=np.cos(theta);dx=np.column_stack((-pos[:,0,0],pos[:,1,0],pos[:,0,1]-pos[:,1,1]))
    dn=np.column_stack((-s[:,0],s[:,1],c[:,1]-c[:,0]));dt=np.column_stack((c[:,0],-c[:,1],s[:,1]-s[:,0]))
    cols=np.stack((dn-a[:,None]*dx,dt+(v/P)[:,None]*dx),axis=2)
    body=np.column_stack((0*P,P*a,v));nu=np.linalg.norm(body,axis=1)
    R=Rotation.from_rotvec(-Q*body).as_matrix()
    def U(q):
        t=np.atleast_1d(q)[None,:];z=nu[:,None]*t
        return (t*np.sinc(z/np.pi))[:,:,None]*[1.,0.,0.]+(.5*t*t*np.sinc(z/(2*np.pi))**2)[:,:,None]*np.cross(body,[1.,0.,0.])[:,None,:]
    t,wt=gauss(32);nodes=U(Q*t);mean=np.einsum('j,ijk->ik',wt,nodes);std=np.sqrt(np.einsum('j,ijk,ijk->i',wt,nodes-mean[:,None],nodes-mean[:,None]))
    F=[]
    for i,(er,et) in enumerate(((np.array([1.,0.,0]),[0,1.,0]),(np.array([0,1.,0]),[-1.,0,0]))):
        ez=np.array([0.,0.,1.]);N=s[:,i,None]*er+c[:,i,None]*ez;T=-c[:,i,None]*er+s[:,i,None]*ez
        F.append(np.stack((np.broadcast_to(et,N.shape),T,N),axis=2))
    G=F[1]@R;Fdiff=G-F[0];end=(dx/P[:,None]-np.einsum('ijk,ik->ij',G,U(Q)[:,0])+np.einsum('ijk,ik->ij',Fdiff,mean))/std[:,None]
    L=np.concatenate((Fdiff,end[:,:,None]),axis=2);mid=np.mean(theta,axis=1);diff=(theta[:,1]-theta[:,0])/2
    dot=(Q/2*np.sinc(Q*nu/(2*np.pi))*(np.sin(mid)*P*a+np.cos(mid)*v)+np.cos(diff)*np.cos(Q*nu/2))/np.sqrt(2)
    # If the rotation budget covers the entire Spin sphere the endpoint condition is automatic.
    return np.stack((np.linalg.norm(dx,axis=1)/(Q*P)-1,
        np.linalg.svd(cols,compute_uv=False)[:,0]/(Q*P)-d,
        (np.cos(np.minimum(Q*P*d/2,np.pi))-dot)/np.maximum(P**2,.001),
        np.linalg.svd(L,compute_uv=False)[:,0]/(Q*P)-d))


def world(A,H,hard):
    pos=A['pos'];theta=A['theta'];xx=[];nn=[]
    for i in range(2):
        for sign in (-1,1):
            p=np.zeros((len(theta),3));p[:,2]=H-pos[:,i,1];p[:,i]=sign*pos[:,i,0];xx.append(p)
            n=np.zeros_like(p);n[:,2]=np.cos(theta[:,i]);n[:,i]=sign*np.sin(theta[:,i]);nn.append(n)
    xx.append(hard[0]);nn.append(hard[1]);x=np.vstack(xx);n=np.vstack(nn);flip=[1,1,-1]
    return np.vstack((x,x*flip)),np.vstack((n,n*flip))


def balls(x,n,r):
    tree=cKDTree(x);gap=[]
    for sign in (-1,1):
        distance,idx=tree.query(x+sign*r*n,k=16)
        target=x[idx];different=np.linalg.norm(target-x[:,None],axis=2)>2e-8
        chosen=np.min(np.where(different,distance,np.inf),axis=1)
        val=r-chosen;j=int(np.argmax(val))
        gap.append(dict(penetration=float(val[j]),source=j))
    return gap
