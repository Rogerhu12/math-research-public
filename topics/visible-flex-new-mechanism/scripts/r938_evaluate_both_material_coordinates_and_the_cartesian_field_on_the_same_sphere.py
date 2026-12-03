"""Free increasing two-coordinate registration, Cartesian corrections, and full six-jet inversion."""
import numpy as np
from fractions import Fraction
from scipy.interpolate import BSpline
from scipy.spatial import cKDTree
import r938_make_one_position_and_one_fixed_rotational_metric_for_two_moving_material_coordinates as atlas

ORD=atlas.ORD
dot=atlas.dot


class Fields:
    def __init__(self,opt):
        a,b=opt['field_interval'];self.low=a;self.high=b
        self.knots=np.r_[[a]*4,opt['field_breaks'],[b]*4]
        n=len(self.knots)-4;self.nr=n-6;self.bas=BSpline(self.knots,np.eye(n)[:,3:-3],3,extrapolate=False)
        m=opt['field_modes'];self.k=[1+2*np.arange(m),1+2*np.arange(m),2*np.arange(m),2*np.arange(m),2+2*np.arange(m)]
        self.sin=[False,True,False,False,True];self.nm=m;self.size=5*self.nr*m
        self.eye=np.eye(2);self.opt=opt

    def tensor(self,t,u,axis,i,j):
        t,u=np.broadcast_arrays(t,u);active=(t>self.low)&(t<self.high)
        B=self.bas(np.clip(t,self.low,self.high),nu=i)*active[...,None]
        F=atlas.phase(u,self.k[axis],j,self.sin[axis])
        return (B[...,None]*F[...,None,:]).reshape(*t.shape,-1)

    def jets(self,c,t,u,axes=(0,1,2,3,4),first=False):
        t,u=np.broadcast_arrays(t,u);ss=t.shape;t=t.ravel();u=u.ravel();n=3 if first else 6
        coef=c.reshape(5,self.nr,self.nm);out=np.zeros((n,len(t),len(axes)))
        for lo in range(0,len(t),1536):
            ix=slice(lo,min(lo+1536,len(t)));ts=t[ix];us=u[ix];on=(ts>self.low)&(ts<self.high)
            B=[self.bas(np.clip(ts,self.low,self.high),nu=i)*on[:,None] for i in range(2 if first else 3)]
            for col,a in enumerate(axes):
                F=[atlas.phase(us,self.k[a],j,self.sin[a]) for j in range(2 if first else 3)]
                RB=[v@coef[a] for v in B]
                for h,(i,j) in enumerate(ORD[:n]):out[h,ix,col]=np.einsum('ij,ij->i',RB[i],F[j])
        return out.reshape(n,*ss,len(axes))

    def cert(self,c,room):
        # Convex-hull bounds for the whole spatial field and both rows of the registration derivative.
        C=c.reshape(5,self.nr,self.nm);al=np.max(np.sum(abs(C),axis=2),axis=1)
        G=[]
        for i in (3,4):
            full=np.pad(C[i],((3,3),(0,0)))
            der=3*np.diff(full,axis=0)/(self.knots[4:-1]-self.knots[1:-4])[:,None]
            G.append([float(np.max(np.sum(abs(der),axis=1))),float(np.max(np.sum(abs(C[i])*self.k[i],axis=1)))])
        norm=float(np.linalg.norm(al[:3]));lip=float(np.linalg.norm(G))
        return dict(position_uniform_upper=norm,radial_label_displacement_upper=float(al[3]),
            angular_label_displacement_upper=float(al[4]),jacobian_increment_entry_upper=G,
            jacobian_increment_frobenius_upper=lip,positive_degree_one=lip<1.,
            rendering_within_parent_origin_ball=norm<=room,arithmetic='Floating coefficient hull; undirected rounding.')

    def exact_certificate(self,c,room):
        q=Fraction.from_float;C=np.asarray(c).reshape(5,self.nr,self.nm)
        coeff=[[[q(float(x)) for x in row] for row in a] for a in C]
        size=[max(sum(map(abs,row)) for row in a) for a in coeff]
        limit=q(float(room));d=self.knots
        sq=Fraction(0)
        for a in (3,4):
            zero=[Fraction(0)]*self.nm;full=[zero]*3+coeff[a]+[zero]*3
            rt=max(sum(3*abs(x-y)/(q(float(d[i+4]))-q(float(d[i+1]))) for x,y in zip(v,u,strict=True))
                   for i,(v,u) in enumerate(zip(full[1:],full[:-1],strict=True)))
            au=max(sum(abs(x)*int(k) for x,k in zip(row,self.k[a],strict=True)) for row in coeff[a])
            sq+=rt*rt+au*au
        ball=sum(x*x for x in size[:3])
        return dict(squared_jacobian_increment_upper=str(sq),positive_degree_one=sq<1,
            squared_spatial_displacement_upper=str(ball),exact_spatial_room=str(limit),
            whole_origin_control_pass=ball<limit*limit)

    def positive(self,c,room):
        # Proposals start in the feasible set. Back off the entire finite increment together.
        rep=self.cert(c,room)
        return rep['position_uniform_upper']<.9999999*room and rep['jacobian_increment_frobenius_upper']<self.opt['derivative_ceiling']

    def inverse(self,c,target_t,target_u):
        target_t,target_u=np.broadcast_arrays(target_t,target_u);t=target_t.copy();u=target_u.copy()
        for _ in range(12):
            J=self.jets(c,t,u,(3,4),True);e=np.stack((t-target_t,u-target_u),axis=-1)+J[0]
            if float(abs(e).max())<2.e-13:break
            D=np.moveaxis(J[1:3],0,-1)+np.eye(2);delta=np.linalg.solve(D,e[...,None])[...,0]
            t-=delta[...,0];u-=delta[...,1]
        J=self.jets(c,t,u,(3,4));e=np.stack((t-target_t,u-target_u),axis=-1)+J[0]
        err=float(abs(e).max())
        if err>2.e-11:raise ValueError('New material latitude inverse did not converge')
        return t,u,J,err


def registered(J,Z):
    """d(X o Psi^-1) and all true material Hessians at the inverse image."""
    D=np.moveaxis(Z[1:3],0,-1)+np.eye(2);K=np.linalg.inv(D)
    V=np.moveaxis(J[1:3],0,-1)@K;out=[J[0],V[...,0],V[...,1]]
    for i,j in ((0,0),(0,1),(1,1)):
        a,b=K[...,0,i],K[...,1,i];f,g=K[...,0,j],K[...,1,j]
        coef=np.stack((a*f,a*g+b*f,b*g),axis=-1)
        real=np.einsum('...k,k...j->...j',coef,J[3:]);other=np.einsum('...k,k...j->...j',coef,Z[3:])
        out.append(real-(V@other[...,None])[...,0])
    return np.stack(out)


def source_and_fixed_latitude(g,base,I,F,c):
    t,u=np.broadcast_arrays(g['t'][:,None],g['theta']);K=base.copy()
    active=(t>F.low)&(t<F.high);maxerr=0.
    if not np.any(active):return base,K,maxerr
    t0=t[active];u0=u[active];Y=F.jets(c,t0,u0,(0,1,2))
    src=base.copy();src[:,active]+=Y
    oldt,oldu,Z,maxerr=F.inverse(c,t0,u0)
    if oldt.min()<I.edges[1] or oldt.max()>I.edges[2]:raise ValueError('Moved coordinate left the evaluable exact interior')
    moved=I.inside(oldt,oldu)+F.jets(c,oldt,oldu,(0,1,2))
    K[:,active]=registered(moved,Z)
    return src,K,maxerr


def geometry(J):
    T,U=J[1:3];A=np.stack((T,U),axis=-1)
    C=np.cross(U,T);area=np.linalg.norm(C,axis=-1)
    if np.min(area)<=1e-12:raise ValueError('Nonregular physical sampling chart')
    N=C/area[...,None];G=A.swapaxes(-1,-2)@A
    B=np.stack((dot(N,J[3]),dot(N,J[4]),dot(N,J[4]),dot(N,J[5])),axis=-1).reshape(G.shape)
    W=np.linalg.inv(np.linalg.cholesky(G));k,V=np.linalg.eigh(W@B@W.swapaxes(-1,-2))
    return A,G,N,area,k,W.swapaxes(-1,-2)@V


def metric(J,H):
    A=np.stack((J[1],J[2]),axis=-1)/H[...,None,:]
    g=A.swapaxes(-1,-2)@A;e=np.linalg.eigvalsh(g)
    return np.max(abs(e-1),axis=-1),g,e


def normal_balls(points,normals,r):
    mirror=np.array([1.,1.,-1.]);X=np.vstack((points,points*mirror));N=np.vstack((normals,normals*mirror))
    tree=cKDTree(X);ans=[]
    for side in (-1,1):
        d,idx=tree.query(X+side*r*N,k=1);i=int(np.argmin(d));j=int(idx[i])
        delta=X[j]-X[i];s=float(dot(delta,delta))
        ans.append(dict(sign=side,margin=float(d[i]-r),chord_squared=s,source=i,target=j,
            sampled_ratio=2*r*abs(float(dot(N[i],delta)))/s if s>1e-22 else None))
    return ans
