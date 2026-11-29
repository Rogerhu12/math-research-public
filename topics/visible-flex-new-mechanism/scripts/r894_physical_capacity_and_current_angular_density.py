"""Dirichlet capacity, periodic unconstrained conjugate, and the physical exterior derivative dX wedge dV."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import cho_factor,cho_solve
from r885_complete_named_scientific_operands import aid

ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))

def quadrature(cuts,nrad,nangle,shift=0.):
    x,w=np.polynomial.legendre.leggauss(nrad)
    a=np.asarray(cuts)[:-1,None];b=np.asarray(cuts)[1:,None]
    u=((b-a)*x/2+(a+b)/2).reshape(-1)
    qr=((b-a)*w/2).reshape(-1)
    phi=2*np.pi*(np.arange(nangle)+shift)/nangle
    return u,phi,np.repeat(qr*2*np.pi/nangle,nangle)

class Space:
    def __init__(self,breaks,angular):
        self.breaks=np.asarray(breaks,float);self.band=int(angular)
        self.k=np.r_[[0.]*6,self.breaks[1:-1],[1.]*6]
        if self.breaks[0]!=0 or self.breaks[-1]!=1 or np.any(np.diff(self.breaks)<=0):
            raise ValueError('invalid complete capacity partition')
        self.nr=len(self.k)-6;self.na=2*self.band+1
        self.b=BSpline(self.k,np.eye(self.nr),5,axis=0,extrapolate=False)
        self.xx=np.arange(self.nr*self.na).reshape(self.nr,self.na)[1:-1].ravel()
        self.yy=np.arange(1,self.nr*self.na)

    def row(self,u,phi,i=0,j=0):
        u,phi=np.broadcast_arrays(u,phi)
        h=self.b(u,nu=i)
        a=[np.ones(phi.shape) if j==0 else np.zeros(phi.shape)]
        for k in range(1,self.band+1):
            x=k*phi+j*np.pi/2
            a.extend((k**j*np.cos(x),k**j*np.sin(x)))
        return (h[...,None]*np.stack(a,axis=-1)[...,None,:]).reshape(u.shape+(self.nr*self.na,))

    def parts(self,u,phi,c,orders=ORD):
        u,phi=np.broadcast_arrays(u,phi)
        out=[]
        for i,j in orders:
            z=self.row(u,phi,i,j)@c
            if i+j==0:
                z[...,0]+=u;z[...,1]+=phi
            elif (i,j)==(1,0):z[...,0]+=1.
            elif (i,j)==(0,1):z[...,1]+=1.
            out.append(z)
        return out

def metric(six):
    a,b=six[...,1,:],six[...,2,:]
    aa=(a*a).sum(axis=-1);ab=(a*b).sum(axis=-1);bb=(b*b).sum(axis=-1)
    det=(np.cross(a,b)**2).sum(axis=-1)
    if det.min()<=0 or not np.isfinite(det).all():raise ValueError('singular physical metric')
    h=np.stack([aa,ab,ab,bb],axis=-1).reshape(aa.shape+(2,2))
    inv=np.stack([bb,-ab,-ab,aa],axis=-1).reshape(aa.shape+(2,2))/det[...,None,None]
    return h,inv,np.sqrt(det)[...,None,None]*inv

def pd(matrix,rhs):
    scale=np.sqrt(np.diag(matrix))
    if np.any(scale<=0):raise ValueError('singular elliptic basis column')
    norm=matrix/scale[:,None]/scale[None,:]
    fact=cho_factor(norm,check_finite=True)
    x=cho_solve(fact,rhs/scale,check_finite=True)/scale
    return x,dict(eigenvalues=np.linalg.eigvalsh(norm),residual=float(np.linalg.norm(matrix@x-rhs)))

def derivative_rows(sp,u,phi):
    return np.stack((sp.row(u,phi,1,0),sp.row(u,phi,0,1)),axis=-2)

def fit(book,world,params,level):
    breaks=np.asarray(level['basis']);sp=Space(breaks,level['band'])
    cuts=np.unique(np.r_[breaks,world.cuts,world.rawcuts])
    u,phi,w=quadrature(cuts,level['gauss'],level['angles'])
    key=[world.tag(params),level,aid(cuts)]
    # The same individual field unit can also serve an independent diagnostic.
    slices=[]
    for j in range(0,len(u),level['radial_block']):
        up=u[j:j+level['radial_block']]
        vv,aa=np.meshgrid(up,phi,indexing='ij')
        loc=world.material_cut_coordinates(book,vv,aa);U,T=loc['u'],loc['phi']
        Y=world.read(book,params,U,T)['six']
        ww=w[j*len(phi):(j+len(up))*len(phi)]*loc['jacobian'].ravel()
        def local():
            _,_,A=metric(Y);A=A.reshape(-1,2,2);Z=derivative_rows(sp,U.ravel(),T.ravel())
            AZ=A@Z;WAZ=ww[:,None,None]*AZ
            K=Z.reshape(len(ww)*2,-1).T@WAZ.reshape(len(ww)*2,-1)
            return dict(K=K,radial=-WAZ[:,0,:].sum(axis=0),angular=-WAZ[:,1,:].sum(axis=0),
                        area_x=float(ww@A[:,0,0]),A=A)
        slices.append(book.unit('true_metric_weak_capacity_piece',[key,j],local))
    def first():
        K=sum(r['K'] for r in slices);b=sum(r['radial'] for r in slices)
        c=np.zeros((sp.nr*sp.na,2))
        c[sp.xx,0],info=pd(K[np.ix_(sp.xx,sp.xx)],b[sp.xx])
        # True discrete energy of precisely the represented X=u+sum c f.
        v=c[:,0];energy=sum(r['area_x'] for r in slices)-2*(v@b)+v@K@v
        if not energy>0:raise ArithmeticError('nonpositive discrete capacity')
        return dict(c=c,capacity=float(energy),B=float(2*np.pi/energy),K=K,stats=info)
    one=book.unit('one_complete_free_modulus_physical_capacity',key,first)
    terms=[]
    for n,r in enumerate(slices):
        j=n*level['radial_block'];up=u[j:j+level['radial_block']]
        vv,aa=np.meshgrid(up,phi,indexing='ij')
        loc=world.material_cut_coordinates(book,vv,aa);U,T=loc['u'],loc['phi'];ww=w[j*len(phi):(j+len(up))*len(phi)]*loc['jacobian'].ravel()
        def second_piece():
            Z=derivative_rows(sp,U.ravel(),T.ravel())
            dX=Z@one['c'][:,0];dX[:,0]+=1
            flux=(r['A']@dX[...,None])[...,0];goal=one['B']*np.stack((-flux[:,1],flux[:,0]),axis=-1)
            rhs=(r['A']@(goal-np.array([0.,1.]))[...,None])[...,0]
            return np.einsum('i,ink,in->k',ww,Z,rhs,optimize=True)
        terms.append(book.unit('free_neumann_conjugate_actual_piece',[key,j],second_piece))
    def second():
        c=one['c'].copy()
        c[sp.yy,1],info=pd(one['K'][np.ix_(sp.yy,sp.yy)],sum(terms)[sp.yy])
        # The remaining common constant is the unique physical inner anchor.
        anchor=float(sp.parts(0.,0.,c,[(0,0)])[0][1]);c[::sp.na,1]-=anchor
        return dict(c=c,B=one['B'],capacity=one['capacity'],X_stats=one['stats'],y_stats=info)
    return sp,book.unit('one_anchored_periodic_conjugate_over_the_whole_cap',key,second)

def energy_and_curl(six,parts,B):
    h,inv,A=metric(six)
    a,b,c,d,e,f=[six[...,i,:] for i in range(6)]
    grad=np.stack((parts[1][...,0],parts[2][...,0]),axis=-1)
    gy=np.stack((parts[1][...,1],parts[2][...,1]),axis=-1)
    normal=(inv@grad[...,None])[...,0]
    V=(normal*grad).sum(axis=-1)
    flux=(A@grad[...,None])[...,0];star=B*np.stack((-flux[...,1],flux[...,0]),axis=-1)
    det=grad[...,0]*gy[...,1]-grad[...,1]*gy[...,0]
    def physical(k,i,j):
        w=e if k==0 else f
        v=d if k==0 else e
        dh00=2*(b*v).sum(axis=-1);dh01=(v*c+b*w).sum(axis=-1);dh11=2*(c*w).sum(axis=-1)
        return (2*(parts[i][...,0]*normal[...,0]+parts[j][...,0]*normal[...,1])-
             dh00*normal[...,0]**2-2*dh01*normal[...,0]*normal[...,1]-dh11*normal[...,1]**2)
    Vr=physical(0,3,4);Va=physical(1,4,5)
    num=grad[...,0]*Va-grad[...,1]*Vr
    return dict(V=V,gradV=np.stack((Vr,Va),axis=-1),wedge=num,J=det,
                dy=gy,scaled_star_dX=star,coframe=gy-star,
                logV_angle=np.divide(num,V*det,out=np.full_like(V,np.nan),where=(V>0)&(det!=0)),
                cap_tensor=h)
