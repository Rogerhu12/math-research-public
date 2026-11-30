"""Complete XYZ search on the original 48-phase metric with elliptic Hessian cuts.

The physical parent remains the frozen cooriented finite polynomial. The target
is never replaced by the initial-position metric. Extra branch cuts are search
conditions necessary for an exact graph on one chosen elliptic sign branch;
they do not give a lower bound for a merely C0-small Gram defect. Acceptance of
this new search may trade Gram error for a decrease of the explicitly reported
combined objective. It is not a continuation of the monotone-Gram certificate.
"""
import argparse
import hashlib
import json
import subprocess
import tempfile
from collections import Counter
from scipy.sparse import kron, eye
from scipy.sparse.linalg import splu, LinearOperator, cg
import importlib.util
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline

HERE = Path(__file__).resolve().parent
SEED = '69d46e4e2fed01107898f8d8c40547b06c911d81c83733b61d30fd2e83f97b41'
KERNEL = 'c1f78499e0d33f08854a34a073cac0e2cd6eb121f64402e5f26717aed785cce7'
BACKGROUNDS = []
BASE_SHA = '1483a7b2c312b24854e846fbcf36cbf5b2d9f8644370487901ae381a0ed9f0ff'
TRANSVERSE_SHA = '4973f98798a7c269d8697cd0e30d32a3aa7915dfbf43205a737113eb65fcd2c2'
REPRESENTATION = 'cooriented degree4/order5 parent; full-width common grip translation before own registration'


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def bases(t, x):
    f = BSpline(t, np.eye(len(t) - 6), 5, extrapolate=False)
    return [np.nan_to_num(f(x, nu=d)[:, 3:-3]) for d in range(3)]



def native_metric_geometry(native,x,y,order):
    """R144 Gauss and connection from the same actual 48 native six-jets."""
    total=None
    for count,jets in enumerate(native.iter_phases(x,y,native.FROZEN_PHASES,order),1):
        _,v,u,a,b,c=jets
        dot=lambda p,q:np.sum(p*q,axis=-1)
        rows=np.stack((dot(v,v),dot(v,u),dot(u,u),dot(a,c)-dot(b,b),
                       dot(a,v),dot(a,u),dot(b,v),dot(b,u),dot(c,v),dot(c,u)))
        if total is None:total=rows
        else:total+=rows
    if count!=48:raise ArithmeticError('changed fixed complete metric')
    e,f,g,d,av,au,bv,bu,cv,cu=total/count
    det=e*g-f*f
    if np.any(det<=0):raise ArithmeticError('native metric not positive')
    lower=np.array([[av,au],[bv,bu],[cv,cu]])
    inverse=np.array([[g,-f],[-f,e]])/det
    gamma=np.einsum('abxy,kbxy->kaxy',inverse,lower)
    kdet=d-av*gamma[2,0]-au*gamma[2,1]+bv*gamma[1,0]+bu*gamma[1,1]
    return np.stack((e,f,g),axis=-1),gamma,kdet/det


def run(o):
    seedpath = HERE / '3f95_strong_unequal_packet_seed.py'
    kernelpath = HERE / '3f95_root_packet_full_xyz_v5.py'
    if sha(seedpath) != SEED or sha(kernelpath) != KERNEL:
        raise ValueError('changed physical input or kernel')
    root = module('true_unequal_kernel', kernelpath)
    native = module('unequal_native', seedpath)
    native.HERE = HERE if sha(HERE / '3f95_strong_packet_physical_seed.py') == '391960258c8ba130031f325af3ae610e7a11c4ce49cc977decbbc0cd0929a070' else HERE.parent / 'strong-dev'
    root.seed = native.build()
    bp=HERE/'3f95_strong_unequal_packet_cooriented_polynomial.cjs'
    tp=HERE/'3f95_strong_unequal_packet_cooriented_first_moment.cjs'
    if sha(bp)!=BASE_SHA or sha(tp)!=TRANSVERSE_SHA:
        raise ValueError('different actual non-reflected physical base')
    E = module('elastic_held', HERE / '3f95_root_packet_whole_held_green_v2.py')
    K = module('signed_unequal_price', HERE / '3f95_root_cooriented_elliptic_exchange.py')
    K.progress = E.W.emit
    # PoseElastic below includes the true relative-shell degree of freedom.
    saved = []
    for j, path in enumerate(o.background):
        if sha(path) != BACKGROUNDS[j]:
            raise ValueError('different actual physical parent')
        with np.load(path, allow_pickle=False) as z:
            if str(z['seed']) != SEED or list(map(str, z['background'])) != BACKGROUNDS[:j]:
                raise ValueError('different marked background chain')
            saved.append({k: z[k].copy() for k in ('C', 'tx', 'ty', 'modes')})
    if saved:
        raise ValueError('the non-reflected base is not an additive legacy field')

    class Basis:
        pass

    b = Basis()
    b.m = o.modes

    def knots(lo, hi, n, joins, extra):
        q = np.unique(np.round(np.r_[np.linspace(lo, hi, n + 1), extra], 15))
        inner = [float(v) for v in q if lo < v < hi and v not in joins]
        return np.r_[[lo] * 6, sorted(inner + list(joins) * 3), [hi] * 6]

    native_x=.111+.309*np.unique(np.r_[.04,.46,.54,.96,np.arange(1,8)/8])
    b.tx = knots(-.420, .420, o.x, [-.111, .111], np.r_[0.,native_x,-native_x])
    b.ty = knots(-.0388, .0388, o.y, [.00464, .00506], np.r_[root.seed.Y_KNOTS,-.012,.022])
    b.shape = (len(b.tx) - 12, len(b.ty) - 12, 2 * b.m + 1, 3)
    # The previous XY-even/Z-odd mask forced reflected endpoint graphs.
    # Release that artificial restriction while preserving the exact same g.
    b.mask = np.ones((2 * b.m + 1, 3))
    ix, iy = np.arange(b.shape[0]) + 3, np.arange(b.shape[1]) + 3
    b.allowed = ((b.tx[ix + 6, None] <= -.111) | (b.tx[ix, None] >= .111)
                 | (b.ty[None, iy + 6] <= .00464) | (b.ty[None, iy] >= .00506))
    b.local_shape=b.shape
    b.local_allowed=b.allowed.copy()
    b.shape=(b.shape[0]+1,b.shape[1]+1,*b.shape[2:])
    b.allowed=np.pad(b.allowed,((0,1),(0,1)),constant_values=False)
    b.allowed[-1,-1]=True
    mask = b.allowed[:, :, None, None] * b.mask[None, None, :, :]
    project = lambda q: q * mask

    def smooth(z):
        u=np.clip(z,0.,1.);inside=(z>0)&(z<1)
        return (u**3*(10-15*u+6*u*u),
                inside*30*u*u*(1-u)**2,
                inside*60*u*(1-u)*(1-2*u))

    def grip_window(x,axis):
        x=np.asarray(x)
        if axis==0:
            z=(.420-abs(x))/.309;sgn=-np.sign(x)/.309
            v,d,dd=smooth(z)
            return v,d*sgn,dd*sgn*sgn
        out=[np.ones_like(x),np.zeros_like(x),np.zeros_like(x)]
        for chosen,z,scale in [(x<.00464,(x+.0388)/.04344,1/.04344),
                               (x>.00506,(.0388-x)/.03374,-1/.03374)]:
            v,d,dd=smooth(z)
            for k,q in enumerate((v,d*scale,dd*scale*scale)):
                out[k][chosen]=q[chosen]
        return tuple(out)

    def augmented(t,x,axis):
        ordinary=bases(t,x);special=grip_window(x,axis)
        return [np.c_[a,z] for a,z in zip(ordinary,special)]

    def field_bound(q):
        return (root.field_bound(q[:-1,:-1])+
                float(np.sum(np.linalg.norm(q[-1,-1],axis=-1))))

    def grip_translation(q,t):
        return root.time_basis(np.atleast_1d(t),b.m)@q[-1,-1]

    class PoseElastic:
        def __init__(self,basis,projection):
            self.b=basis;self.project=projection
            inner=Basis()
            for name in ('tx','ty','m','mask'):
                setattr(inner,name,getattr(basis,name))
            inner.shape=basis.local_shape;inner.allowed=basis.local_allowed
            localmask=inner.allowed[:,:,None,None]*inner.mask[None,None,:,:]
            self.inner=E.Elastic(inner,lambda q:q*localmask)
            # Resolve genuine small normal bends; the actual curvature guard remains.
            X,Y=E.masses(inner.tx,BSpline),E.masses(inner.ty,BSpline)
            normal=(kron(X[1][1],Y[0][0])+kron(X[0][0],Y[1][1]))
            Hess=(kron(X[2][2],Y[0][0])+2*kron(X[1][1],Y[1][1])
                  +kron(X[0][0],Y[2][2]))
            nz=(normal+o.normal_smoothing**2*Hess+eye(self.inner.n)*1e-8).tocsc()
            restricted=splu(nz[self.inner.idx,:][:,self.inner.idx])
            self.inner.nz=[restricted,restricted]
            self.tw=1/(1+.12*np.floor((np.arange(basis.shape[2])+1)/2)**2)
        def inverse(self,row):
            # A linear positive inverse, before any column normalization.
            r=self.project(row)
            local=r[:-1,:-1]
            n=self.inner.n;idx=self.inner.idx;nt=local.shape[2]
            a=local.reshape(n,nt,3)[idx]
            xy=np.concatenate((a[:,:,0],a[:,:,1]),axis=0)
            out=np.zeros((n,nt,3));nn=len(idx)
            for lu,nz in zip(self.inner.lu,self.inner.nz):
                sol=lu.solve(xy)
                out[idx,:,0]+=sol[:nn]*self.inner.old.tw
                out[idx,:,1]+=sol[nn:]*self.inner.old.tw
                out[idx,:,2]+=400*nz.solve(a[:,:,2])*self.inner.old.tw
            result=np.zeros_like(r)
            result[:-1,:-1]=out.reshape(local.shape)
            result[-1,-1]=r[-1,-1]*self.tw[:,None]*np.array([1.,1.,400.])
            return self.project(result)
        def make(self,row,weight):
            r=self.project(row);d=np.zeros_like(r)
            local=self.inner.make(r[:-1,:-1],1.)
            if local is not None:d[:-1,:-1]=local
            p=r[-1,-1];v=p*self.tw[:,None]*np.array([1.,1.,400.])
            prod=float(np.sum(p*v))
            if prod>1e-24:d[-1,-1]=v/prod
            d=self.project(d);prod=float(np.sum(r*d))
            if prod<=1e-20:return None
            return d*(weight/prod)

    K.Riesz=PoseElastic

    def complete_metric_directions(root,basis,grids,current,project,inverse):
        if o.newton_iterations<=0:return []
        g=grids[0]
        equation=root.Eq(g,current,0.,8.,1.)
        forward=lambda v:equation.apply(project(v.reshape(current.shape)).ravel())
        backward=lambda v:project(equation.back(v).reshape(current.shape)).ravel()
        rhs=backward(equation.rhs)
        damp=o.newton_damping**2
        def normal(v):
            return backward(forward(v))+damp*v
        A=LinearOperator((current.size,current.size),matvec=normal,dtype=float)
        M=LinearOperator(A.shape,matvec=lambda v:inverse.inverse(v.reshape(current.shape)).ravel(),dtype=float)
        count=[0]
        def callback(v):
            count[0]+=1
            if count[0]%20==0:
                E.W.emit('actual-complete-metric-CG-progress',iterations=count[0])
        E.W.emit('begin-actual-complete-metric-CG',unknowns=current.size,
                 observations=len(equation.rhs),maxiter=o.newton_iterations)
        value,info=cg(A,rhs,M=M,rtol=1e-8,atol=1e-15,
                      maxiter=o.newton_iterations,callback=callback)
        direction=project(value.reshape(current.shape))
        lin=float(np.linalg.norm(forward(direction.ravel())-equation.rhs)
                  /max(np.linalg.norm(equation.rhs),1e-30))
        amount=field_bound(direction)
        scale=min(1.,.001/max(amount,1e-30))
        E.W.emit('actual-complete-metric-CG-direction',iterations=count[0],status=int(info),
                 linear_relative=lin,C0=amount,scale=scale)
        if not np.all(np.isfinite(direction)):raise ArithmeticError('complete metric linear solve')
        return [direction*scale]
    K.extra_directions=complete_metric_directions

    c = np.zeros(b.shape)
    original=None
    def insert_axis(coeff,old,new,axis):
        old_counts,new_counts=Counter(map(float,old)),Counter(map(float,new))
        if any(old_counts[v]>new_counts[v] for v in old_counts):
            raise ValueError('refinement may not remove an original material knot')
        sp=BSpline(old,np.moveaxis(coeff,axis,0),5,axis=0)
        for value,count in sorted(new_counts.items()):
            more=count-old_counts[value]
            if more:sp=sp.insert_knot(value,more)
        if not np.array_equal(sp.t,new):raise ValueError('different exact refined knot multiset')
        return np.moveaxis(sp.c,0,axis)

    if o.current:
        with np.load(o.current,allow_pickle=False) as z:
            if (str(z['seed'])!=SEED or list(map(str,z['background']))!=BACKGROUNDS
                    or str(z['base_source'])!=BASE_SHA or str(z['representation'])!=REPRESENTATION):
                raise ValueError('different true parent or frozen metric')
            parent=z['C'].copy();ot=z['tx'].copy();oy=z['ty'].copy();om=int(z['modes'])
        if om>b.m or parent.shape!=(len(ot)-11,len(oy)-11,2*om+1,3):
            raise ValueError('wrong parent spatial or temporal dimensions')
        if np.any(parent[-1,:-1]) or np.any(parent[:-1,-1]):
            raise ValueError('unregistered parent grip representation')
        if np.array_equal(ot,b.tx) and np.array_equal(oy,b.ty) and om==b.m:
            c=parent
        else:
            full=np.pad(parent[:-1,:-1],((3,3),(3,3),(0,0),(0,0)))
            full=insert_axis(full,ot,b.tx,0)
            full=insert_axis(full,oy,b.ty,1)
            c[:-1,:-1,:2*om+1]=full[3:-3,3:-3]
            c[-1,-1,:2*om+1]=parent[-1,-1]
            original=(parent,ot,oy,om)
        if c.shape!=b.shape or np.any(c[~b.allowed]):
            raise ValueError('refinement changed the exact holding support')

    def grid(which):
        xx = np.unique(np.r_[b.tx, *[z['tx'] for z in saved],
                             *[-z['tx'] for z in saved]])
        yy = np.unique(np.r_[b.ty, *[z['ty'] for z in saved]])
        x = np.unique(np.r_[np.linspace(-.42, .42, 61 + 20 * which),
                            (xx[:-1] + xx[1:]) / 2, -.111, .111,
                            root.seed.FLAT + root.seed.LENGTH * np.r_[.04, .46, .54, .96],
                            -root.seed.FLAT - root.seed.LENGTH * np.r_[.04, .46, .54, .96]])
        y = np.unique(np.r_[np.linspace(-.0388, .0388, 91 + 24 * which),
                            (yy[:-1] + yy[1:]) / 2, root.seed.Y_KNOTS,
                            .00485, -.00485, .0194, -.0194])
        nt = 24 + 7 * which
        t = np.unique(np.r_[np.pi * (np.arange(nt) + .193 * which) / nt,
                            0., np.pi, 2.653433247750411])
        if which == 0:
            x = np.unique(np.r_[np.linspace(-.42,.42,61),-.111,.111,-.25314,.25314,
                root.seed.FLAT+root.seed.LENGTH*np.r_[.04,.46,.54,.96],
                -root.seed.FLAT-root.seed.LENGTH*np.r_[.04,.46,.54,.96]])
            y = np.unique(np.r_[np.linspace(-.0388,.0388,81),root.seed.Y_KNOTS,
                .00464,.00506,.00485,-.00485,.0194,-.0194])
            t = np.unique(np.r_[np.pi*np.arange(18)/18,0.,np.pi,2.653433247750411])
        added=np.array([u+l for u,w in [(96/97,1/4000),(19965/20000,1/800)] for l in (-w,0.,w)])*.0097
        y=np.unique(np.r_[y,added,-added,-.012,.022,.0096,-.0096,
                         -.0388+.0776*(np.arange(512)+.5)/512])
        x=np.unique(np.r_[x,.252,-.252,.12276775,-.12276775])
        y=np.unique(np.r_[y,.0023086,-.0023086])
        E.W.emit('prepare-unequal-full-held-grid', grid=which, axes=[len(x),len(y),len(t)])
        # The target contains the OLD 48 native forms, not the new base.
        g=object.__new__(root.Grid)
        g.b,g.x,g.y,g.t,g.shape=b,x,y,t,b.shape
        target=[];connections=[];gaussian=[]
        for start in range(0,len(x),o.chunk):
            xx=x[start:start+o.chunk]
            metric,connection,kg=native_metric_geometry(root.seed,xx,y,o.order)
            target.append(metric);connections.append(connection);gaussian.append(kg)
            E.W.emit('prepared-original-fixed-metric-chunk',grid=which,start=start,count=len(xx))
        with tempfile.TemporaryDirectory(prefix='cooriented-physical-') as scratch:
            spec=Path(scratch)/'material.json';data=Path(scratch)/'sixjets.bin'
            spec.write_text(json.dumps(dict(x=x.tolist(),y=y.tolist(),t=t.tolist(),
                degree=4,order=5)))
            E.W.emit('begin-actual-polynomial-six-jets',grid=which,degree=4,order=5)
            subprocess.run(['node',str(bp),'--batch',str(spec),str(data),'--binary'],check=True)
            raw=np.fromfile(data,dtype='<f8')
            expected=len(t)*len(x)*len(y)*18
            if raw.size!=expected or not np.all(np.isfinite(raw)):
                raise ArithmeticError('invalid actual polynomial six jets')
            raw=raw.reshape(len(t),len(x),len(y),6,3)
            actual=tuple(np.ascontiguousarray(raw[:,:,:,j,:]) for j in range(6))
            del raw
        E.W.emit('prepared-actual-polynomial-six-jets',grid=which)
        g.target=np.concatenate(target,axis=0)
        g.gamma=np.concatenate(connections,axis=2);g.Kg=np.concatenate(gaussian,axis=0)
        px=np.unique([0,len(x)//3,len(x)//2,len(x)-1]);py=np.unique([0,len(y)//3,len(y)//2,len(y)-1])
        check=root.seed.frozen_metric(x[px],y[py],o.order)
        metric_difference=float(np.max(abs(check-g.target[px[:,None],py[None,:]])))
        if metric_difference>5e-11:raise ArithmeticError('changed original complete metric')
        E.W.emit('actual-original-target-connection-check',grid=which,difference=metric_difference,
                 gaussian_range=[float(g.Kg.min()),float(g.Kg.max())],positive=int(np.count_nonzero(g.Kg>1e-5)))
        e,f,gg=np.moveaxis(g.target,-1,0);kk=f/e;zz=gg-f*f/e
        if min(e.min(),zz.min())<=0:raise ArithmeticError('target not positive')
        g.W=np.zeros((*e.shape,3,3));g.W[...,0,0]=1/e
        g.W[...,1,0]=-np.sqrt(2)*kk/np.sqrt(e*zz);g.W[...,1,1]=np.sqrt(2)/np.sqrt(e*zz)
        g.W[...,2,0]=kk*kk/zz;g.W[...,2,1]=-2*kk/zz;g.W[...,2,2]=1/zz
        g.base=actual
        i0=int(np.argmin(abs(t)))
        if abs(t[i0])>1e-13:raise ArithmeticError('initial physical phase absent')
        z=g.base[5][i0,...,2]-g.gamma[2,0]*g.base[1][i0,...,2]-g.gamma[2,1]*g.base[2][i0,...,2]
        g.elliptic_sense=np.where(z>=0,1.,-1.)
        frames = np.ones((len(x), 3))
        frames[:, 0] = np.sign(x)
        for z in saved:
            g.X, g.Y = bases(z['tx'], abs(x)), bases(z['ty'], y)
            g.T = root.time_basis(t, int(z['modes']))
            g.base = tuple(p + g.component(z['C'], dx, dy) * frames[None, :, None, :]
                           * np.sign(x)[None, :, None, None] ** dx
                           for p, (dx, dy) in zip(g.base, ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))))
        g.X,g.Y,g.T=augmented(b.tx,x,0),augmented(b.ty,y,1),root.time_basis(t,b.m)
        return g

    fit_indices=(o.fit_indices if o.fit_indices is not None else ((0,1) if o.joint_grids else (0,)))
    if not len(fit_indices) or min(fit_indices)<0:raise ValueError('invalid actual fit grids')
    gs=([grid(o.observe_index)] if o.observe_dir else [grid(j) for j in fit_indices])
    g0=gs[0]
    baseline_metric=max(float(g.residual(np.zeros(b.shape))[3].max()) for g in gs)
    baseline_branch=max(K.elliptic_stats(g,np.zeros(b.shape))['worst'] for g in gs)
    branch_scale=o.elliptic_weight*baseline_metric/max(baseline_branch,1e-14)
    for g in gs:g.elliptic_scale=branch_scale
    E.W.emit('actual-fixed-metric-elliptic-search',metric=baseline_metric,branch=baseline_branch,
             branch_scale=branch_scale,initial_phase_sense=True,exact_limit_condition_only=True)
    # This checks the new differential on the actual curved, fixed-metric input.
    rng=np.random.default_rng(415)
    perturb=project(rng.normal(size=c.shape)*1e-10)
    checks=[]
    for xx,yy,tt in ((.252,.0096,.0),(.12276775,.0023086,1.3),(-.252,-.0096,np.pi)):
        loc=(int(np.argmin(abs(g0.t-tt))),int(np.argmin(abs(g0.x-xx))),
             int(np.argmin(abs(g0.y-yy))))
        row,value,frame=K.curvature_ray(g0,c,loc)
        linear=float(np.sum(row*perturb))
        plus=K.curvature_ray(g0,c+perturb,loc,frame)[1]
        minus=K.curvature_ray(g0,c-perturb,loc,frame)[1]
        finite=(plus-minus)/2
        error=abs(finite-linear)
        erow,eval0,eframe=K.elliptic_ray(g0,c,loc)
        elinear=float(np.sum(erow*perturb))
        eplus=K.elliptic_ray(g0,c+perturb,loc,eframe)[1]
        eminus=K.elliptic_ray(g0,c-perturb,loc,eframe)[1]
        eerror=abs((eplus-eminus)/2-elinear)
        if eerror>max(1e-9,abs(elinear)*2e-5):raise ArithmeticError('elliptic height derivative')
        checks.append(dict(elliptic_error=eerror,elliptic_linear=elinear,site=[float(g0.x[loc[1]]),float(g0.y[loc[2]]),float(g0.t[loc[0]])],
                           signed_curvature=value,linear=linear,finite=finite,error=error))
        if error>max(5e-10,abs(linear)*2e-5):
            raise ArithmeticError('new physical curvature Rayleigh derivative')
    E.W.emit('actual-curvature-Rayleigh-differential',checks=checks)
    ix0=int(np.argmin(abs(g0.x)));iy0=int(np.argmin(abs(g0.y-.00485)))
    it0=int(np.argmin(abs(g0.t)));it1=int(np.argmin(abs(g0.t-np.pi)))
    if abs(g0.x[ix0])>1e-13 or abs(g0.y[iy0]-.00485)>1e-13:
        raise ValueError('actual grip center absent')
    H0=g0.base[0][it0,ix0,iy0];H1=g0.base[0][it1,ix0,iy0]
    U0=g0.base[2][it0,ix0,iy0];U1=g0.base[2][it1,ix0,iy0]
    angle=float(np.arctan2(U0[2],U0[1])-np.arctan2(U1[2],U1[1]))
    if not 0<angle<.2:raise ValueError('unexpected true grip endpoint angles')
    def held_support(q):
        T=grip_translation(q,[0.,np.pi])
        yi,zi=H0[1]+T[0,1],H0[2]+T[0,2];zf=H1[2]+T[1,2]
        return float((.70960-yi)*np.sin(angle)-.228056473465*(1-np.cos(angle))
                     +zi*np.cos(angle)-zf-1e-8)
    if original is not None:
        parent,ot,oy,om=original
        old=object.__new__(root.Grid);old.__dict__.update(g0.__dict__)
        old.X,old.Y,old.T=augmented(ot,g0.x,0),augmented(oy,g0.y,1),root.time_basis(g0.t,om)
        err=[float(np.max(abs(g0.component(c,dx,dy)-old.component(parent,dx,dy))))
             for dx,dy in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
        E.W.emit('true-parent-spline-insertion',parent=sha(o.current),six_jet_changes=err,
                 old_modes=om,new_modes=b.m)
        if max(err[:3])>1e-10 or max(err[3:])>1e-5:
            raise ArithmeticError('material prolongation did not preserve the true parent')

    if o.observe_dir:
        candidates=[('unchanged-background',np.zeros(b.shape))]
        if o.current:candidates.append((sha(o.current),c.copy()))
        for path in sorted(o.observe_dir.glob('position-*.npz')):
            with np.load(path,allow_pickle=False) as z:
                if (str(z['seed'])!=SEED or list(map(str,z['background']))!=BACKGROUNDS
                    or str(z['base_source'])!=BASE_SHA or str(z['representation'])!=REPRESENTATION
                    or not np.array_equal(z['tx'],b.tx) or not np.array_equal(z['ty'],b.ty)):
                    raise ValueError('independent observer input')
                q=z['C'].copy()
            if q.shape!=b.shape or np.any(q[~b.allowed]):raise ValueError('independent held support')
            candidates.append((sha(path),q))
        for identity,q in candidates:
            peak=gs[0].residual(q)[3];site=np.unravel_index(peak.argmax(),peak.shape)
            E.W.emit('independent-full-span-position',field=identity,peak=float(peak.max()),
                site=[float(gs[0].x[site[1]]),float(gs[0].y[site[2]]),float(gs[0].t[site[0]])],
                geometry=gs[0].geometry(q),elliptic=K.elliptic_stats(gs[0],q),
                objective=max(float(peak.max()),branch_scale*K.elliptic_stats(gs[0],q)['worst']),
                additional_C0=field_bound(q),held_support=held_support(q),
                source=sha(__file__),whole_continuous_proof=False)
        return
    o.out.mkdir(parents=True, exist_ok=False)
    previous = sha(o.current) if o.current else None
    E.W.emit('actual-unequal-full-held-start', source=sha(__file__), seed=SEED,
             background=BACKGROUNDS, current=previous, pricing=sha(K.__file__),
             axes=[[len(g.x), len(g.y), len(g.t)] for g in gs],
             free=int(b.allowed.sum() * np.count_nonzero(b.mask)),base_source=BASE_SHA,
             grip_representation=REPRESENTATION)
    for step in range(1, o.steps + 1):
        before = [float(g.residual(c)[3].max()) for g in gs]
        branch_before=[K.elliptic_stats(g,c) for g in gs]
        objective_before=max(max(before),branch_scale*max(z['worst'] for z in branch_before))
        E.W.emit('begin-unrestricted-physical-step',step=step,before=before,
                 elliptic=branch_before,objective=objective_before)
        dirs, reports = K.proposals(root, b, gs, c, project, o.sites, o.rounds)
        best = None
        rejected=dict(field=0,held=0,metric=0,geometry=0)
        best_blocked=None
        ranking=sorted(range(len(dirs)),key=lambda j:reports[j][4]
                       if j<len(reports) and isinstance(reports[j],list) else float('inf'))
        priority=ranking[:4]
        if dirs and len(dirs)-1 not in priority:priority.append(len(dirs)-1)
        queue=priority+[j for j in ranking if j not in priority]
        for order,j in enumerate(queue):
            if order==len(priority) and best is not None:break
            d=dirs[j]
            for alpha in (1., .7, .5, .25, .125, .0625, .03125, .015625, .0078125, .00390625, .001953125):
                z = c + alpha * d
                if field_bound(z)>o.field_bound or np.any(z[~b.allowed]):
                    rejected['field']+=1
                    continue
                if held_support(z)<o.minimum_held:
                    rejected['held']+=1
                    continue
                peaks = [float(g.residual(z)[3].max()) for g in gs]
                branch_trial=[K.elliptic_stats(g,z) for g in gs]
                objective=max(max(peaks),branch_scale*max(v['worst'] for v in branch_trial))
                if objective >= objective_before - 1e-14 or best and objective >= best[0]:
                    rejected['metric']+=1
                    continue
                geo = [g.geometry(z) for g in gs]
                if any(v['K'] > 9.025 or v['min_projection'] < .998 for v in geo):
                    rejected['geometry']+=1
                    if best_blocked is None or max(peaks)<best_blocked['peak']:
                        best_blocked=dict(peak=max(peaks),geometry=geo,direction=j,alpha=alpha)
                    continue
                best = objective, z.copy(), peaks, geo, j, alpha, branch_trial
        E.W.emit('actual-line-rejection-summary',step=step,counts=rejected,
                 best_geometry_blocked=best_blocked)
        if best is None:
            E.W.emit('no-accepted-unequal-full-held-step', step=step, before=before, exchange=reports)
            break
        objective, c, peaks, geo, j, alpha, branch_after = best
        path = o.out / f'position-{step:02}.npz'
        with path.open('xb') as f:
            np.savez_compressed(f, C=c, tx=b.tx, ty=b.ty, modes=b.m,
                allowed=b.allowed, seed=SEED, background=BACKGROUNDS,
                previous=previous or '', source=sha(__file__),
                base_source=BASE_SHA,representation=REPRESENTATION,
                g_spec='native exact arithmetic mean at j*pi/48, j=0..47',
                elliptic_weight=o.elliptic_weight,branch_scale=branch_scale,
                branch_sense='own frozen physical t=0 covariant yy height',
                support='full signed x/y and unrestricted time; H fixed by its true common rigid registration')
        previous = sha(path)
        E.W.emit('accepted-unequal-full-held-step', step=step, field=previous,
                 path=str(path), before=before, after=peaks, geometry=geo,
                 C0=field_bound(c), direction=j, alpha=alpha,held_support=held_support(c),
                 raw_grip_translation=grip_translation(c,[0.,np.pi/2,np.pi]).tolist(),
                 exchange=reports,elliptic=branch_after,objective=objective,
                 gram_monotone=max(peaks)<max(before),whole_continuous_proof=False)
    E.W.emit('unequal-full-held-terminal', field=previous, source=sha(__file__))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--background', type=Path, nargs='*', default=[])
    p.add_argument('--current', type=Path)
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--observe-dir', type=Path)
    p.add_argument('--field-bound', type=float, default=5e-4)
    p.add_argument('--minimum-held',type=float,default=.05530)
    p.add_argument('--elliptic-weight',type=float,default=1.05)
    p.add_argument('--normal-smoothing',type=float,default=2e-5)
    p.add_argument('--newton-iterations',type=int,default=80)
    p.add_argument('--newton-damping',type=float,default=1e-4)
    p.add_argument('--order',type=int,default=12)
    p.add_argument('--chunk',type=int,default=8)
    p.add_argument('--joint-grids',action='store_true')
    p.add_argument('--fit-indices',type=int,nargs='+')
    p.add_argument('--observe-index',type=int,default=2)
    p.add_argument('--x', type=int, default=24)
    p.add_argument('--y', type=int, default=32)
    p.add_argument('--modes', type=int, default=6)
    p.add_argument('--steps', type=int, default=8)
    p.add_argument('--sites', type=int, default=18)
    p.add_argument('--rounds', type=int, default=10)
    run(p.parse_args())
