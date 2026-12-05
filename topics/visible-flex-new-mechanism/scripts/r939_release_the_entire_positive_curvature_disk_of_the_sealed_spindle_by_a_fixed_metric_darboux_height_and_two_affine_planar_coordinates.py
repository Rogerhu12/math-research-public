"""Solve the fixed-metric height equation on the complete terminal positive disk, then fit both planar coordinates to its flat connection and its Gram tensor."""
import argparse
import json
import time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.optimize import minimize

import r939_fit_three_relative_second_forms_on_the_entire_actual_spindle_metric_with_its_two_moving_rim_frames_and_reconstruct_a_single_cartesian_annulus as base

arc=base.arc;g=base.g;TAU=base.TAU;diag=base.diag
ROOT=1.+.83*1.10/1.24
sc=lambda z:z[...,None]
dot=lambda a,b:np.sum(a*b,axis=-1)


def smooth(x,slope):
    t=np.clip(x,0.,1.);active=(x>0)&(x<1)
    return [t**3*(10+t*(-15+6*t)),30*t*t*(1-t)**2*slope*active,
            60*t*(1-t)*(1-2*t)*slope*slope*active]


def times_x(B,d):
    z,v,a=d
    Z,V,A=diag(z),diag(v),diag(a)
    return [Z@B[0],Z@B[1]+V@B[0],Z@B[2],Z@B[3]+2*V@B[1]+A@B[0],Z@B[4]+V@B[2],Z@B[5]]


def multiply(a,b):
    return [a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]]


def bases(x,u,cut,n):
    X,U=np.meshgrid(x,u,indexing='ij');X=X.ravel();U=U.ravel();r=(ROOT-X)/(ROOT-cut);dr=-1./(ROOT-cut)
    cs=np.cos(U);sn=np.sin(U)
    p=r*cs;q=r*sn;a=dr*cs;b=dr*sn;c=-q;d=p
    knots=np.r_[[-1.55]*3,np.linspace(-1.55,1.55,n-2),[1.55]*3]
    S=BSpline(knots,np.eye(len(knots)-4),3)
    P=[S(np.clip(p,-1.55,1.55),i) for i in range(3)]
    Q=[S(np.clip(q,-1.55,1.55),i) for i in range(3)]
    def one(k,h):return sparse.csr_matrix(np.einsum('si,sj->sij',P[k],Q[h]).reshape(len(X),-1))
    B=one(0,0);bp,bq=one(1,0),one(0,1);pp,pq,qq=one(2,0),one(1,1),one(0,2)
    def apply2(l,m,s,t):return diag(l*s)@pp+diag(l*t+m*s)@pq+diag(m*t)@qq
    raw=[B,diag(a)@bp+diag(b)@bq,diag(c)@bp+diag(d)@bq,apply2(a,b,a,b),
         apply2(a,b,c,d)-diag(b)@bp+diag(a)@bq,apply2(c,d,c,d)-diag(p)@bp-diag(q)@bq]
    outer=smooth((X-cut+.18)/.15,1/.15)
    # Separate free radial levels resolve the narrow changing curvature
    # between the boundary and the old cap. Three omitted endpoint controls
    # at either end keep this entire block away from the retained polar disk.
    inner=np.asarray([cut-.18,cut-.10,cut-.045,cut,.5*(1+cut),cut+.62*(1-cut),
              cut+.72*(1-cut),cut+.81*(1-cut),cut+.88*(1-cut),cut+.935*(1-cut),cut+.972*(1-cut),1.])
    rk=np.r_[np.full(5,inner[0]),inner,np.ones(5)]
    rs=BSpline(rk,np.eye(len(rk)-6),5)
    allowed=(x>inner[0])&(x<1.)
    rb=[rs(np.clip(x,inner[0],1.),j)[:,3:-3]*allowed[:,None] for j in range(3)]
    # The periodic cubic's second derivative is piecewise linear.
    nang=22;dist=(u[:,None]/TAU*nang-np.arange(nang)+nang/2)%nang-nang/2
    au=[base.angle(u,nang),base.angle(u,nang,1),np.where(abs(dist)<1,-2+3*abs(dist),np.maximum(0.,2-abs(dist)))*(nang/TAU)**2]
    free=[sparse.kron(base.sp(rb[i]),base.sp(au[j]),format='csr') for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
    v=r*r+1.
    dirichlet=[(1-r*r)/v, -4*r*dr/v**2,(-4/v**2+16*r*r/v**3)*dr**2]
    def pack(z):
        a=times_x(raw,z);b=times_x(free,z)
        return [sparse.hstack((j,k),format='csr') for j,k in zip(a,b)]
    return pack(outer),pack(multiply(outer,dirichlet))


class Geometry:
    def __init__(self,W):
        F=base.flatten(W);G=F['G'];self.L=np.linalg.cholesky(G);self.C=np.linalg.inv(self.L)
        self.K=F['det']/np.linalg.det(G);self.ga=F['ga'];self.area=np.sqrt(np.linalg.det(G))

    def differential(self,field):
        z=field.reshape(6,-1);l=z[3:]-np.einsum('kin,in->kn',self.ga,z[1:3])
        raw=np.stack((l[0],l[1],l[1],l[2]),axis=1).reshape(-1,2,2)
        H=self.C@raw@self.C.transpose(0,2,1);p=np.einsum('nij,jn->ni',self.C,z[1:3])
        return p,H[:,[0,0,1],[0,1,1]]

    def operators(self,B):
        C=self.C;ga=self.ga
        P=[diag(C[:,i,0])@B[1]+diag(C[:,i,1])@B[2] for i in (0,1)]
        Q=[B[i+3]-diag(ga[i,0])@B[1]-diag(ga[i,1])@B[2] for i in range(3)]
        H=[diag(C[:,i,0]*C[:,j,0])@Q[0]+diag(C[:,i,0]*C[:,j,1]+C[:,i,1]*C[:,j,0])@Q[1]+diag(C[:,i,1]*C[:,j,1])@Q[2] for i,j in ((0,0),(0,1),(1,1))]
        return P,H


def eig(h):
    return np.linalg.eigh(h[:,[0,1,1,2]].reshape(-1,2,2))


def cap_frame(hard,t,W0,Y):
    u=TAU*(np.arange(129)+.281)/129
    x=ROOT-np.array([.02,.13,.26,.40,.54,.70,.825])*1.10/1.24
    W=hard.get(True,t,x,u)
    N=g.unit(np.cross(W[2],W[1])).reshape(-1,3)
    az=TAU*np.arange(24)/24
    dirs=[N.reshape(len(x),len(u),3).mean(axis=1),N.mean(axis=0)[None,:]]
    for z in np.linspace(-.45,1.,12):
        dirs.append(np.column_stack((np.sqrt(1-z*z)*np.cos(az),np.sqrt(1-z*z)*np.sin(az),z*np.ones_like(az))))
    dirs=g.unit(np.vstack(dirs));C=Geometry(W0).C
    T=C@Y[1:3].reshape(2,-1,3).transpose(1,0,2)
    tangent=Y[2,0]/np.linalg.norm(W0[2,0],axis=1)[:,None]
    best=None
    for axes in np.array_split(dirs,12):
        slope=np.max(abs(tangent@axes.T),axis=0);normal=np.min(N@axes.T,axis=0)
        val=np.sum((T@axes.T)**2,axis=1)
        q=np.quantile(val,.98,axis=0);top=np.max(val,axis=0)
        for i,direction in enumerate(axes):
            key=(bool(normal[i]>.065 and slope[i]<.996),bool(normal[i]>.065),
                 .55*normal[i]+.8*min(0.,.96-q[i])+1.6*min(0.,.96-slope[i])-.18*top[i])
            if best is None or key>best[0]:best=(key,direction,float(normal[i]),float(slope[i]),float(q[i]),float(top[i]))
    key,e,m0,t0,q98,maximum=best
    aux=np.array([1.,0.,0.]) if abs(e[0])<.85 else np.array([0.,1.,0.])
    v=g.unit(np.cross(e,aux));w=np.cross(e,v)
    return np.stack((v,w,e),axis=1),dict(minimum_cap_normal=m0,absolute_boundary_tangential_height_slope=t0,gradient_squared_q98=q98,gradient_squared_max=maximum)


def residual(p,h,K):
    lam=1-dot(p,p);f=h[:,0]*h[:,2]-h[:,1]**2-K*lam
    return f,lam


def fit_quad(A,y,c,bound,damp):
    G=(A.T@A).tocsc();b=A.T@y
    D=damp*(1+G.diagonal())
    G=G+diag(D);gc=G@c-b
    lim=list(zip(-bound,bound))
    def fun(v):
        a=G@v
        return .5*v@a-gc@v,a-gc
    ans=minimize(fun,c,method='L-BFGS-B',jac=True,bounds=lim,options=dict(maxiter=180,ftol=1.e-13,gtol=2.e-8,maxcor=20))
    return ans.x


class Disk:
    def __init__(self,x,u,W,Y,axis,cut,n):
        self.x=x;self.u=u;self.W=W;self.Y=Y;self.axis=axis
        self.G=Geometry(W);self.K=self.G.K
        self.b,self.z=bases(x,u,cut,n)
        self.bp,self.bh=self.G.operators(self.b);self.zp,self.zh=self.G.operators(self.z)
        self.shape=Y.shape;self.F=(Y.reshape(6,-1,3)@axis)
        A=self.G.area.reshape(len(x),len(u))
        self.w=np.sqrt(np.maximum(1.e-9,A*np.gradient(x)[:,None])/(A*np.gradient(x)[:,None]).mean()).ravel()
        self.sg=float(np.sign(np.median(self.G.differential(self.F[:,:,2])[1].reshape(len(x),len(u),3)[x>1.,:,0])))
        self.sg=self.sg if self.sg else -1.
        self.z0=self.G.differential(self.F[:,:,2])
        self.uv0=[self.G.differential(self.F[:,:,j]) for j in (0,1)]
        self.bounds=np.r_[np.full(n*n,.0196),np.full(self.b[0].shape[1]-n*n,.24)]
        self.n=n

    def height(self,c,jac=True):
        P,H=self.zp,self.zh;a=self.z0[0]+np.stack([p@c for p in P],axis=1)
        h=self.z0[1]+np.stack([p@c for p in H],axis=1)
        f,lam=residual(a,h,self.K);v,V=eig(self.sg*h)
        w=self.w/(.65+abs(self.K));m=self.w
        vals=[w*f,4*m*np.minimum(lam-.018,0.),1.6*m*np.minimum(v[:,0]-.025,0.)]
        A=[]
        if jac:
            dl=-2*(diag(a[:,0])@P[0]+diag(a[:,1])@P[1])
            A=[diag(w)@(diag(h[:,2])@H[0]-2*diag(h[:,1])@H[1]+diag(h[:,0])@H[2]-diag(self.K)@dl),
               diag(4*m*(lam<.018))@dl]
            ray=V[:,:,0]
            A.append(diag(1.6*m*self.sg*(v[:,0]<.025))@(diag(ray[:,0]**2)@H[0]+diag(2*ray[:,0]*ray[:,1])@H[1]+diag(ray[:,1]**2)@H[2]))
        good=lam>.015
        Kflat=-f[good]/lam[good]**2
        flux=np.sum((self.w[good]**2)*np.sqrt(lam[good])*Kflat)/np.sum(self.w**2)
        stats=dict(darboux_peak=float(abs(f).max()),darboux_rms=float(np.sqrt(np.mean((w*f)**2))),minimum_horizontal_determinant=float(lam.min()),
              invalid_metric=int(np.sum(lam<=0.)),elliptic_minimum=float(v.min()),wrong_branch=int(np.sum(v[:,0]<=0.)),flat_K_peak_on_guarded=float(abs(Kflat).max()) if len(Kflat) else None,
              signed_flat_curvature_per_reference_area_on_guarded=float(flux),active_guard_count=int(good.sum()))
        return (sparse.vstack(A,format='csr') if jac else None),np.concatenate(vals),stats,(a,h,lam)

    def planar(self,c,hdata,jac=True):
        p,h,lam=hdata;nv=self.b[0].shape[1]
        a=[];second=[];B,H=self.bp,self.bh
        for j in (0,1):
            d=c[nv*j:nv*(j+1)]
            a.append(self.uv0[j][0]+np.stack([k@d for k in B],axis=1))
            second.append(self.uv0[j][1]+np.stack([k@d for k in H],axis=1))
        G=np.einsum('ni,nj->nij',p,p)
        for aa in a:G+=np.einsum('ni,nj->nij',aa,aa)
        L=np.linalg.eigvalsh(G);w=self.w
        v=[w*(G[:,i,j]-(1. if i==j else 0.))*(1. if i==j else np.sqrt(2)) for i,j in ((0,0),(0,1),(1,1))]
        A=[]
        if jac:
            for i,j in ((0,0),(0,1),(1,1)):
                A.append(sparse.hstack([diag(w*(1. if i==j else np.sqrt(2)))@(diag(aa[:,i])@B[j]+diag(aa[:,j])@B[i]) for aa in a],format='csr'))
        good=lam>.015;raw=[]
        Hess=diag(p[:,0])@B[0]+diag(p[:,1])@B[1] if jac else None
        Hcoef=.28*w*good/np.maximum(.09,lam)
        for j in (0,1):
            pp=dot(p,a[j]);r=lam[:,None]*second[j]+pp[:,None]*h
            raw.append(float(np.sqrt(np.mean((r[good]/lam[good,None])**2))) if np.any(good) else None)
            for k in range(3):
                v.append(Hcoef*r[:,k])
                if jac:
                    col=diag(Hcoef)@(diag(lam)@H[k]+diag(h[:,k])@Hess)
                    zz=sparse.csr_matrix(col.shape);A.append(sparse.hstack((col,zz) if j==0 else (zz,col),format='csr'))
        k=int(np.argmin(abs(self.x-(ROOT-.16))))*len(self.u)
        if lam[k]>.018:
            h=np.eye(2)-np.outer(p[k],p[k]);val,V=np.linalg.eigh(h);root=(V*np.sqrt(np.maximum(0.,val)))@V.T
            U,sv,Vh=np.linalg.svd(np.array([self.uv0[j][0][k] for j in (0,1)])@root)
            target=U@Vh@root;strong=np.sqrt(len(self.w))*.35
            for j in (0,1):
                v.extend([np.atleast_1d(strong*(self.b[0][k]@c[nv*j:nv*(j+1)])),
                          strong*(a[j][k]-target[j])])
                if jac:
                    ar=sparse.vstack([self.b[0][k],B[0][k],B[1][k]],format='csr')*strong
                    zz=sparse.csr_matrix(ar.shape);A.append(sparse.hstack((ar,zz) if j==0 else (zz,ar),format='csr'))
        det=a[0][:,0]*a[1][:,1]-a[0][:,1]*a[1][:,0]
        return (sparse.vstack(A,format='csr') if jac else None),np.concatenate(v),dict(mu=[float(L.min()),float(L.max())],
                      covariant_planar_hessian_rms_on_guarded=raw,projected_jac_range=[float(det.min()),float(det.max())])

    def material(self,z,xy):
        B=self.b;nv=B[0].shape[1]
        delta=np.stack([np.stack((b@xy[:nv],b@xy[nv:],a@z),axis=1) for b,a in zip(B,self.z)])
        return self.Y+(delta@self.axis.T).reshape(self.shape)


def holonomy(D,z):
    _,_,_,(p,h,lam)=D.height(z,False)
    G=D.G;L=G.L;C=G.C;raw=L@h[:,[0,1,1,2]].reshape(-1,2,2)@L.transpose(0,2,1)
    dh=np.einsum('nij,nj->ni',L,p);grad=np.einsum('nji,nj->ni',C,p)
    kxx=np.einsum('ni,ni->n',L[:,0],L[:,0])-dh[:,0]**2
    correct=(lam>.015)&(kxx>1.e-10)
    w=np.zeros_like(lam)
    w[correct]=G.area[correct]*np.sqrt(lam[correct])/kxx[correct]*(G.ga[1,1,correct]-grad[correct,1]*raw[correct,0,1]/lam[correct])
    q=np.all(correct.reshape(len(D.x),len(D.u)),axis=1)
    loop=TAU*np.mean(w.reshape(len(D.x),len(D.u)),axis=1)[q]
    turns=np.arctan2(np.sin(loop),np.cos(loop))
    return dict(fully_regular_loops=int(q.sum()),radii=list(map(float,D.x[q])),parallel_rotation_radians=turns.tolist(),
                max_unwrapped_modulo_two_pi=float(np.max(abs(turns))) if len(turns) else None)


def second_form_check(D,z,Y):
    _,_,_,(p,h,lam)=D.height(z,False);good=lam>.015
    if not np.any(good):return dict(guarded_points=0)
    V=Y.reshape(6,-1,3)@D.axis
    N=g.unit(np.cross(V[2],V[1]))[good]
    grads,Hess=zip(*[D.G.differential(V[:,:,j]) for j in range(3)])
    k=np.eye(2)-p[good,:,None]*p[good,None,:];C=np.linalg.inv(np.linalg.cholesky(k))
    J=np.stack([grads[j][good] for j in (0,1)],axis=1)
    stretch=np.linalg.svd(J@C.transpose(0,2,1),compute_uv=False)
    corrected=[];energy=np.zeros(np.sum(good))
    for i in (0,1):
        E=Hess[i][good]+sc(dot(grads[i][good],p[good])/lam[good])*h[good]
        corrected.append(E)
        Ek=C@E[:,[0,1,1,2]].reshape(-1,2,2)@C.transpose(0,2,1)
        energy+=np.sum(Ek**2,axis=(1,2))
    left=sum(sc(N[:,j])*Hess[j][good] for j in range(3))
    right=sc(N[:,0])*corrected[0]+sc(N[:,1])*corrected[1]+sc(N[:,2]/lam[good])*h[good]
    return dict(guarded_points=int(np.sum(good)),planar_stretch=[float(stretch.min()),float(stretch.max())],
                actual_normal_second_form_identity=float(abs(left-right).max()),flat_Hessian_tensor_upper_sample=float(np.sqrt(energy.max())))


class Graft:
    def __init__(self,a,c,src,hard,t,model):
        self.src=src;self.hard=hard;self.t=t;self.model=model
        with np.load(a.input/'aligned_parent'/c['disk_darboux']['collars'][str(t)]) as f:
            self.grid=f['x'];self.u=f['u'];self.controls=f['C']
        self.F=arc.spec.integ.Harmonic(self.u)
        Y=hard.get(False,t,np.array([0.]),self.u)[:,0];W=src.read([0.],self.u)[:,0]
        self.state=dict(t=t,base=Y-W,controls=self.controls)
    def diff(self,x,u):
        W=self.src.read(x,u);Y=base.collar.reconstruct(W,x,u,self.F,self.grid,self.state,self.hard)
        return Y-self.model.eval(x,u,W)
    def eval(self,x,u,W):
        Y=self.model.eval(x,u,W);end=.0017
        take=(x>=0.)&(x<=end)
        if np.any(take):Y[:,take]=base.collar.reconstruct(W[:,take],x[take],u,self.F,self.grid,self.state,self.hard)
        take=(x>end)&(x<end+.080)
        if np.any(take):
            v=x[take]-end;s=np.tanh(v/.00045);d=.00045*s;d1=1-s*s;d2=-2*s*d1/.00045
            R=np.zeros_like(Y[:,take])
            for k,weight in ((1,6.),(2,-8.),(3,3.)):
                raw=self.diff(end-k*d,u);f=raw.copy()
                vel=(-k*d1)[:,None,None];acc=(-k*d2)[:,None,None]
                f[1]=raw[1]*vel;f[3]=raw[3]*vel**2+raw[1]*acc;f[4]=raw[4]*vel
                R+=weight*f
            gate=smooth(1-v/.080,-1/.080)
            V=[q[:,None,None] for q in gate];f=R.copy()
            f[0]=V[0]*R[0];f[1]=V[0]*R[1]+V[1]*R[0];f[2]=V[0]*R[2]
            f[3]=V[0]*R[3]+2*V[1]*R[1]+V[2]*R[0];f[4]=V[0]*R[4]+V[1]*R[2];f[5]=V[0]*R[5]
            Y[:,take]+=f
        return Y


def reduce(fun,c,bounds,steps):
    A,r,stats,*_=fun(c,True);cost=float(np.linalg.norm(r))
    trace=[dict(cost=cost,diagnostics=stats)]
    for j in range(steps):
        v=fit_quad(A,r,c,bounds,.0002)
        best=None
        for h in (1.,.63,.36,.17,.065,.025):
            trial=c+h*(v-c);_,p,st,*_=fun(trial,False);m=float(np.linalg.norm(p))
            if m<cost-1.e-8 and (best is None or m<best[0]):best=m,h,trial,st
        if best is None:break
        cost,h,c,stats=best;trace.append(dict(cost=cost,amplitude=h,diagnostics=stats))
        A,r,stats,*_=fun(c,True)
    return c,trace


def run(a,c):
    start=time.perf_counter();cfg=c['disk_darboux'];src=base.Cache(base.collar.Native(base.collar.original.Source(a,c)))
    hard=base.transport.CachedHard(a,c);nr=cfg['control_axis']
    probe=np.unique(np.r_[np.linspace(.54,.92,41),.95,.98,.996,1.,np.linspace(1.03,ROOT-.002,21)])
    up=TAU*(np.arange(127)+.291)/127;W=src.read(probe,up)
    geo=base.flatten(W);K=(geo['det']/np.linalg.det(geo['G'])).reshape(len(probe),len(up));n=geo['n'].reshape(len(probe),len(up),3)
    good=(K.min(axis=1)>.20)&(n[:,:,2].min(axis=1)>.07)
    suffix=np.logical_and.accumulate(good[::-1])[::-1];valid=np.flatnonzero(suffix&(probe<.975))
    if len(valid)==0:raise ValueError(('no positively curved upper disk on the chosen reference chart',K.min(axis=1),n[:,:,2].min(axis=1)))
    cut=float(probe[valid[0]])
    def layout(nx,nu,shift):
        x=np.unique(np.r_[cut,(1.-cut)*(np.arange(nx)+shift)/nx+cut,.996,.9991,1.,1.+(ROOT-1.)*(np.arange(nx)+shift)/nx,ROOT-.0017])
        u=TAU*(np.arange(nu)+shift)/nu
        return x,u,src.read(x,u)
    work=layout(24,77,.317);held=layout(35,103,.571)
    with np.load(a.input/'sweep_parent'/c['sweep_parent']['field']['name']) as f:whole=(f['x'],f['u'],f['W'])
    out=dict(status='in progress',positive_disk_start=cut,pole_material_x=ROOT,
      scan=dict(x=probe.tolist(),K_min=K.min(axis=1).tolist(),K_max=K.max(axis=1).tolist(),reference_normal_z_min=n[:,:,2].min(axis=1).tolist()),
      retained_cap_displacement_bound=.0196*np.sqrt(3.),times=[])
    def save():
        out['seconds']=time.perf_counter()-start;(a.out/'summary.json').write_text(json.dumps(out,allow_nan=False)+'\n')
    save()
    for row in cfg['poses']:
        t=row['t'];model=base.transport.World(hard,t,TAU*np.arange(640)/640,*row['parameters'])
        flat=[(x,u,w,model.eval(x,u,w)) for x,u,w in (work,held)]
        e,margin=cap_frame(hard,t,flat[0][2],flat[0][3])
        D,T=[Disk(x,u,w,b,e,cut,nr) for x,u,w,b in flat]
        zero=np.zeros(len(D.bounds));z=zero.copy();uv=np.r_[zero,zero]
        rec=dict(t=t,cap_normal_margin=margin,output_frame=e.tolist(),before=[])
        rng=np.random.default_rng(71082);direction=.013*rng.normal(size=len(z));eps=1.e-6
        jac,_,_,data=D.height(z,True)
        d0=(D.height(z+eps*direction,False)[1]-D.height(z-eps*direction,False)[1])/(2*eps)
        # The determinant block is smooth even at a repeated elliptic eigenvalue.
        npoint=len(D.w);dz=(jac@direction)[:npoint]
        rec['darboux_derivative_error']=float(np.max(abs(d0[:npoint]-dz)/(1+abs(dz))))
        tangent=.013*rng.normal(size=len(uv));jac=D.planar(uv,data,True)[0]
        d0=(D.planar(uv+eps*tangent,data,False)[1]-D.planar(uv-eps*tangent,data,False)[1])/(2*eps);dp=jac@tangent
        rec['planar_derivative_error']=float(np.max(abs(d0-dp)/(1+abs(dp))))
        if max(rec['darboux_derivative_error'],rec['planar_derivative_error'])>5.e-5:
            raise ArithmeticError(('physical disk first variation',rec['darboux_derivative_error'],rec['planar_derivative_error']))
        for F in (D,T):
            _,_,hs,hh=F.height(z,False);_,_,ps=F.planar(uv,hh,False);rec['before'].append(dict(height=hs,planar=ps,holonomy=holonomy(F,z)))
        if not out['times']:
            X=held[2];own=Disk(held[0],held[1],X,X,np.eye(3),cut,nr)
            _,_,hs,hh=own.height(z,False);_,_,ps=own.planar(uv,hh,False);out['exact_reference_replay']=dict(height=hs,planar=ps,
                holonomy=holonomy(own,z),true_spectrum=g.report(np.stack((X,own.material(z,uv)))))
        z,trace=reduce(D.height,z,D.bounds,cfg['height_steps'])
        rec['height_steps']=trace
        _,_,_,hh=D.height(z,False)
        uv,trace=reduce(lambda v,j:D.planar(v,hh,j),uv,np.tile(D.bounds,2),cfg['planar_steps'])
        rec['planar_steps']=trace;rec['readings']=[]
        for i,F in enumerate((D,T)):
            Y=F.material(z,uv);_,_,hs,hh=F.height(z,False);_,_,ps=F.planar(uv,hh,False)
            sr=g.report(np.stack((F.W,Y)));sr.update(height=hs,planar=ps,holonomy=holonomy(F,z),
                cap_displacement_sample=float(np.linalg.norm(Y[0,F.x>=1]-F.Y[0,F.x>=1],axis=-1).max()),
                file=arc.spec.save_npz(a.out/f'actual-darboux-whole-disk-{t}-{i}.npz',x=F.x,u=F.u,W=Y))
            du=Y-F.Y;idx=np.flatnonzero(abs(F.x-cut)<1.e-12)[0]
            edge=base.flatten(F.W[:,idx:idx+1]);inverse=np.linalg.inv(edge['G'])
            nu=inverse[:,0,:]/np.sqrt(inverse[:,0,0])[:,None]
            dn=np.einsum('ni,inj->nj',nu,du[1:3,idx])
            sr['flat_connection_shape_identity']=second_form_check(F,z,Y)
            sr['old_boundary_height_error']=float(np.max(abs(du[0,idx]@e[:,2])))
            sr['old_boundary_height_normal_derivative_shift']=float(np.max(abs(dn@e[:,2])))
            sr['old_boundary_tangent_shift']=float(np.max(np.linalg.norm(du[2,idx],axis=1)))
            sr['old_polar_cap']=g.report(np.stack((F.W[:,F.x>=1.],Y[:,F.x>=1.])))
            sr['positive_free_part']=g.report(np.stack((F.W[:,F.x<1.],Y[:,F.x<1.])))
            rec['readings'].append(sr)
        x,u,W=whole;body=Graft(a,c,src,hard,t,model)
        F=Disk(x,u,W,body.eval(x,u,W),e,cut,nr);Y=F.material(z,uv)
        sr=base.transport.graph.full(Y,W,x,u);sr['file']=arc.spec.save_npz(a.out/f'full-tapered-spindle-with-variable-positive-disk-{t}.npz',x=x,u=u,W=Y)
        rec['complete']=sr
        rec['coefficients']=arc.spec.save_npz(a.out/f'disk-darboux-and-flat-coordinates-{t}.npz',height=z,planar=uv,axis=e,positive_cut=np.array(cut),n=np.array(nr))
        out['times'].append(rec);save()
    out['status']='complete';save()


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('input','out','config'):p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True);run(a,json.loads(a.config.read_bytes()))
