"""A physical radius correction with a strong inward direction even close to the enclosing sphere."""
from fractions import Fraction as Q
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import lsq_linear
from scipy.sparse import csr_matrix,eye,vstack
import r938_register_the_low_curvature_wide_meridian_image_by_two_free_labels_over_its_full_material_annulus as label
import r938_rebuild_each_fixed_world_meridian_of_the_wide_outer_collar_from_its_two_end_tangents_and_curvatures as chord

base,space,fit=label.previous.base,label.space,label.fit
cyl=space.cyl


def basis(edges,clamped):
    t=np.r_[np.repeat(edges[0],3),edges,np.repeat(edges[-1],3)]
    n=len(t)-4;co=np.eye(n)
    if clamped:co=co[:,3:-3]
    return BSpline(t,co,3,extrapolate=False)


class Image:
    def __init__(self,parent,z,op):
        self.parent=parent;self.parent_z=z
        for name in ('base','C','L','radius','lam','br','ref','dyadic_source_deviation'):
            setattr(self,name,getattr(parent,name))
        x=np.array(op['radial_breaks']);y=np.array(op['angular_sine_squared_breaks'])
        if min(np.diff(x))<=0 or min(np.diff(y))<=0 or (x[0],x[-1],y[0],y[-1])!=(0,1,0,1):
            raise ValueError('Nondegenerate tensor-product domain required')
        self.rad=basis(x,True);self.ang=basis(y,False)
        self.shape=(self.rad.c.shape[1],self.ang.c.shape[1]);self.size=int(np.prod(self.shape))
        self.n=2*self.size;self.bound=op['coefficient_upper']
        if not 0<self.bound<1:raise ValueError('The inward fraction must leave a positive radius')

    def certificate(self,c):
        lo=min(map(Q.from_float,map(float,c)));hi=max(map(Q.from_float,map(float,c)));cap=Q.from_float(float(self.bound))
        return dict(passed=bool(len(c)==self.n and lo>=0 and hi<=cap),min_exact=str(lo),max_exact=str(hi),
            inherited_radius=str(Q.from_float(float(self.radius))),radius_ratio_to_fixed_bounds=[str(1-cap),str(1+cap)])

    def factors(self,V):
        a,b=V['a'],V['phi'];x=np.clip(a[0]/self.L,0.,1.);p=b[0]
        y=np.sin(p)**2;yp=np.sin(2*p);ypp=2*np.cos(2*p)
        rr=[self.rad(x,nu=i)/self.L**i for i in range(3)];aa=[self.ang(y),self.ang(y,nu=1)*yp[...,None],
            self.ang(y,nu=2)*yp[...,None]**2+self.ang(y,nu=1)*ypp[...,None]]
        return rr,aa

    def bundle(self,V):
        r=V['radius'];E=V['eta']
        M=cyl.chain(E,*cyl.ceiling(E[0],self.radius,self.lam));inv=np.exp(-M[0])
        e=cyl.chain(M,inv,-inv,inv);room=-cyl.multiply(r,e);room[0]+=1.
        return cyl.multiply(r,room),-r

    def radial_basis(self,V,only=False):
        rr,aa=self.factors(V);a,b=V['a'],V['phi']
        weights=self.bundle(V)
        sp=np.stack([(rr[i][...,None]*aa[j][...,None,:]).reshape(*a[0].shape,self.size) for i,j in cyl.JETS])
        sp=fit.angles(sp,a,b)
        sels=(0,1,3) if only else range(6)
        return np.stack([np.concatenate([cyl.multiply(w[...,None],sp)[j] for w in weights],axis=-1) for j in sels])

    def components(self,x,u,c,world):
        _,V=self.parent.fields(x,u,self.parent_z,world);a,b=V['a'],V['phi'];rr,aa=self.factors(V);weights=self.bundle(V)
        r=V['radius'].copy()
        for coeff,w in zip(c.reshape(2,*self.shape),weights,strict=True):
            f=np.stack([np.einsum('...r,rv,...v->...',rr[i],coeff,aa[j],optimize=True) for i,j in cyl.JETS])
            r+=cyl.multiply(w,space.compose(f,a,b))
        if np.min(r[0])<=0:raise ValueError('Nonpositive physical radius')
        p=b[0];cs=np.cos(p);sn=np.sin(p);co=cyl.chain(b,cs,-sn,-cs);si=cyl.chain(b,sn,cs,-sn)
        def power(e):return cyl.chain(r,r[0]**e,e*r[0]**(e-1),e*(e-1)*r[0]**(e-2))
        X=np.stack((cyl.multiply(r,co),cyl.multiply(r,si),cyl.multiply(V['eta'],power(self.lam))),axis=-1)
        m=np.stack((co,si,self.lam*cyl.multiply(V['eta'],power(self.lam-1))),axis=-1)
        return X,dict(V,radius=r),m

    def fields(self,x,u,c,world=False):
        X,V,_=self.components(x,u,c,world);return X,V

    def jets(self,x,u,c):
        X,V=self.fields(x,u,c);p=V['phi'];E=V['eta']
        return X,dict(azimuth_u=p[2],height_s_at_fixed_azimuth=E[1]-E[2]*p[1]/p[2],height=E[0])

    def with_derivatives(self,x,u,c,world):
        X,V,m=self.components(x,u,c,world)
        _,old=self.parent.fields(x,u,self.parent_z,world)
        ds=self.radial_basis(old)
        J=np.stack([cyl.multiply(m[...,i,None],ds) for i in range(3)],axis=-2)
        return X,np.moveaxis(J,-1,0)


def bounded_fit(mats,rhs,lo,hi,op):
    A=vstack(mats,format='csr');b=np.concatenate(rhs)
    col=np.maximum(np.sqrt(A.power(2).sum(axis=0).A.ravel()),op['column_floor'])
    scaled=A.multiply(1/col).tocsr()
    sol=lsq_linear(scaled,b,bounds=(np.asarray(lo)*col,np.asarray(hi)*col),method='trf',lsq_solver='lsmr',
        lsmr_tol=op['lsmr_tol'],tol=op['fit_tol'],max_iter=op['fit_iterations'],lsmr_maxiter=op['lsmr_iterations'])
    v=sol.x/col
    if not np.isfinite(v).all():raise ArithmeticError('The bounded solver returned a nonfinite proposal')
    return np.clip(v,lo,hi),dict(status=int(sol.status),message=sol.message,rows=int(A.shape[0]),columns=int(A.shape[1]),
        iterations=int(sol.nit),residual_before=float(np.linalg.norm(b)),residual_after=float(np.linalg.norm(A@v-b)),
        optimality=float(sol.optimality))


def physical_seed(s,x,u,definition,op):
    _,V=s.parent.fields(x,u,s.parent_z,True);original=V['radius'][[0,1,3]];want=original.copy();reports=[]
    for piece in definition:
        target,_,_,valid,rec=chord.targets(s.parent,s.parent_z,x,u,piece['interval'],piece,op)
        active=(x>=piece['interval'][0])&(x<=piece['interval'][1])
        for i in range(3):want[i][np.ix_(active,valid)]=target[i][np.ix_(active,valid)]
        reports.append(rec)
    J=s.radial_basis(V,True);mats=[];rhs=[]
    for j,w in enumerate(op['seed_jet_weights']):
        mats.append(csr_matrix(w*J[j].reshape(-1,s.n)));rhs.append(w*(want[j]-original[j]).ravel())
    mats.append(op['seed_ridge']*eye(s.n,format='csr'));rhs.append(np.zeros(s.n))
    c,rep=bounded_fit(mats,rhs,np.zeros(s.n),np.full(s.n,s.bound),op)
    rep['angular_meridian_targets']=reports
    return c,rep


def correction(work,c,op,index):
    s=work.s;B=work.B;groups={};mat=[];rhs=[]
    def add(tag,v,A,w):
        v=np.asarray(v).ravel();A=A.reshape(s.n,-1).T
        top=np.max(abs(v));weights=w*np.sqrt(1/len(v)+(abs(v)/max(top,1e-14))**6/max(1.,np.sum((abs(v)/max(top,1e-14))**6)))
        mat.append(csr_matrix(A*weights[:,None]));rhs.append(-v*weights)
        groups[tag]=groups.get(tag,0)+len(v)
    # Physical sphere-center penetrations and curvatures are measured on the frozen world grid.
    Y,J=s.with_derivatives(work.x,work.u,c,True)
    for tag,v,A in fit.collar.signed_rows(work,Y,J,work.choose(Y)):
        if tag!='curvature':continue
        ii=v>-.10
        if np.any(ii):add(tag,np.maximum(0.,v[ii]),A[:,ii],op['physical_fit_weights'][index][0])
    for side,v,A,_ in label.previous.constrained.distance_rows(work,Y,J):
        good=v>0
        if good.any():add('ball_'+str(side),v[good],A[:,good],op['physical_fit_weights'][index][1])
    # Six-jet damping suppresses oscillations between the selected signed rays.
    for j,sigma in enumerate(op['derivative_penalties']):
        D=np.moveaxis(J[:,j],0,-1).reshape(-1,s.n)
        mat.append(csr_matrix(D)*(sigma/np.sqrt(len(D))));rhs.append(np.zeros(len(D)))
    del J
    W,J=s.with_derivatives(work.x,work.u,c,False)
    for tag,v,A in fit.collar.signed_rows(work,W,J,work.choose(W)):
        if tag not in ('gram','phase'):continue
        good=v>0
        if good.any():add(tag,v[good],A[:,good],op['physical_fit_weights'][index][2])
    mat.append(op['physical_ridge']*eye(s.n,format='csr'));rhs.append(np.zeros(s.n))
    d,rec=bounded_fit(mat,rhs,-c,s.bound-c,op)
    rec['groups']=groups
    return d,rec
