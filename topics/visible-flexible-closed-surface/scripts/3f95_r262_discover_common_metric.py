"""Compare the moving first form to its own free initial first form in fixed units."""
import hashlib
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor,cho_solve


def install(C,sliced):
    digest=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()

    class DiscoverySpace(C.R.Space):
        def identity(self):
            return {**super().identity(),'residual_objective':'induced phase minus free induced initial phase',
                    'discovery_source':digest}

    class DiscoveryGrid(sliced.Grid):
        def initial(self):
            if not len(self.h) or self.h[0]!=0. or np.any(self.h[1:]==0.):
                raise ValueError('one actual zero phase at the first index is required')
            return 0

        def evaluate(self,c,details=False):
            self.initial()
            out,z,v,u,_=super().evaluate(c,True)
            residual=z-z[:1]
            e,f,d=np.moveaxis(residual,-1,0)
            peak=abs(e+d)+np.hypot(e-d,np.sqrt(2.)*f)
            out={**out,'fixed_reference_peak_for_scale':out['peak'],'peak':float(peak.max()),
                 'at':self.site(peak),'free_initial_induced_metric':True}
            return (out,residual,v,u,peak) if details else out

        def tangent(self,c,v,u):
            self.initial()
            j=super().tangent(c,v,u)
            return j-j[:1]

        def tangent_adjoint(self,y,v,u):
            self.initial()
            weighted=np.array(y,copy=True)
            # The h=0 residual and its differential vanish identically.
            weighted[0]=-np.sum(y[1:],axis=0)
            return super().tangent_adjoint(weighted,v,u)

    C.R.Space=DiscoverySpace
    sliced.Grid=DiscoveryGrid


def blocks(g,phi,dphi,av,au,sw,jv,ju):
    """All four time-pair contributions at one radial observation, with its actual weights."""
    g.initial()
    nh,nt=g.T.shape
    nc=av.shape[-1]
    na=phi.shape[-1]
    dim=nc*na
    # Both phase-zero first forms are multiplied by each CURRENT row's weight.
    # This construction also permits the h=0 objective row to carry zero weight.
    j0v=(phi[:1,:,None,:,None]*av[:1,:,:,None,:]*sw).reshape(nh,-1,dim)
    j0u=(dphi[:1,:,None,:,None]*au[:1,:,:,None,:]*sw).reshape(nh,-1,dim)
    th=g.T[1:]
    tz=np.broadcast_to(g.T[0],th.shape)
    def lift(ta,tb,left,right):
        k=left[1:].swapaxes(1,2)@right[1:]
        t=np.einsum('hl,hk->lkh',ta,tb).reshape(nt*nt,nh-1)
        return (t@k.reshape(nh-1,-1)).reshape(nt,nt,dim,dim)
    def pair(a,b,a0,b0):
        c=(lift(th,th,a,b)-lift(th,tz,a,b0)
           -lift(tz,th,a0,b)+lift(tz,tz,a0,b0))
        return c.transpose(0,2,1,3).reshape(nt*dim,nt*dim)
    return pair(jv,jv,j0v,j0v),pair(jv,ju,j0v,j0u),pair(ju,ju,j0u,j0u)


def literal_dense(g,z,w,scale,reg):
    """Independently build each paired physical Jacobian row BEFORE any product."""
    nt,nr,na,nc=g.s.shape
    n=g.s.size
    index=np.arange(n).reshape(g.s.shape)
    out=np.eye(n)*reg**2
    angles=[g.factors_at(h) for h in g.h]
    q=np.stack([p[1] for p in angles])
    angular=[np.stack([p[0][k] for p in angles]) for k in range(2)]
    for x,(r,dr) in enumerate(zip(g.R[0],g.R[1],strict=True)):
        ids=np.flatnonzero((r!=0)|(dr!=0))
        # Derive the directional rows for each whitened component explicitly.
        v,u=z[2][:,x]@q,z[3][:,x]@q
        factors=[]
        for dv,du in ((v,np.zeros_like(u)),(u/np.sqrt(2),v/np.sqrt(2)),(np.zeros_like(v),u)):
            av=g.l[x][None,:,None]*dv+g.b[x][None,:,None]*du
            au=g.m[x][None,:,None]*du
            def temporal(ctype,az):
                raw=az[:,:,None,:,None]*ctype[:,:,None,None,:]
                t=g.T[:,None,:,None,None]*raw
                return t-t[:1]
            sv=temporal(av,angular[0])
            su=temporal(au,angular[1])
            row=(sv[:,:,:,None,:,:]*dr[ids][None,None,None,:,None,None]
                 +su[:,:,:,None,:,:]*r[ids][None,None,None,:,None,None])
            row*=np.sqrt(w[:,x])[:,:,None,None,None,None]
            factors.append(row.reshape(-1,len(ids)*nt*na*nc))
        a=np.concatenate(factors)
        cols=index[:,ids,:,:].ravel()
        out[np.ix_(cols,cols)]+=a.T@a
    diag=np.broadcast_to(scale[...,None],g.s.shape).ravel()
    return (out*diag[:,None])*diag[None,:]


def ray(C,g,c,at,direction,sign):
    initial=(0,*at[1:])
    y=C.actual_six(g,c,at)
    y0=C.actual_six(g,c,initial)
    plus,a=C.metric_covectors(y,g,at,direction,sign)
    minus,b=C.metric_covectors(y0,g,initial,direction,sign)
    return a-b,C.coefficient_row(g,at,plus)-C.coefficient_row(g,initial,minus)


def fixture(C,N,g,c):
    rng=np.random.default_rng(202612010624)
    d=rng.normal(size=c.shape)*2e-5
    z=g.evaluate(c,True)
    eps=2e-5
    j=g.tangent(d,z[2],z[3])
    gp=g.evaluate(c+eps*d,True)
    gm=g.evaluate(c-eps*d,True)
    fd=float(np.max(abs((gp[1]-gm[1])/(2*eps)-j)))
    wtest=rng.normal(size=j.shape)
    adj=float(abs(np.sum(j*wtest)-np.sum(d*g.tangent_adjoint(wtest,z[2],z[3]))))
    zero=float(max(np.max(abs(z[1][0])),np.max(abs(j[0]))))
    pure_initial=np.zeros_like(c)
    # A time polynomial with nonzero zero-phase response is left free.
    pure_initial[1]=rng.normal(size=c.shape[1:])*1e-5
    with g.slice(0,need_base=False):
        initial_motion=float(np.max(abs(g.apply(pure_initial,0))))
    if initial_motion<=1e-8:
        raise ArithmeticError('initial material surface inadvertently fixed')
    max_ray=0.
    for ih in range(len(g.h)):
        at=(ih,(23*ih+7)%len(g.labels),(9*ih+3)%len(g.u))
        direction=rng.normal(size=2);direction/=np.linalg.norm(direction)
        for sign in (1,-1):
            val,row=ray(C,g,c,at,direction,sign)
            fm=ray(C,g,c-eps*d,at,direction,sign)[0]
            fp=ray(C,g,c+eps*d,at,direction,sign)[0]
            max_ray=max(max_ray,abs((row@d.ravel()).item()-(fp-fm)/(2*eps)))
    reg=.003
    weights,scale=N.P.weights_and_scale([g],[z],reg,15.)
    normal=N.P.normal_operator([g],[z],weights,scale,reg)
    direct=N.CompleteNormal([g],[z],weights,scale,reg)
    independent=literal_dense(g,z,weights[0],scale,reg)
    if np.linalg.eigvalsh(independent)[0]<=0:
        raise ArithmeticError('regularized physical discovery matrix is not positive')
    test=rng.normal(size=(c.size,3))
    diff=max(float(np.max(abs(direct.matvec(x)-independent@x))/max(1.,np.max(abs(independent@x)))) for x in test.T)
    hchecks=direct.verify(normal)
    direct.factor()
    fac=cho_factor(independent,lower=True,check_finite=True)
    ref=lambda rhs:cho_solve(fac,rhs,check_finite=False)
    inv=float(np.linalg.norm(direct(test)-ref(test))/np.linalg.norm(ref(test)))
    b=test[:,0]
    delta,grad=g.s.optimization_material(c,True)
    ell=(grad*scale[...,None]).ravel()
    target=max(float(ell@direct(b)),float(ell@ref(b)))+.0001
    a,k=N.constrained_solve(direct,normal,b,ell,target)
    aa,kk=N.constrained_solve(ref,normal,b,ell,target)
    kkt=float(np.linalg.norm(a-aa)/np.linalg.norm(aa))
    if (fd>3e-7 or adj>3e-8 or zero!=0 or max_ray>3e-7 or diff>3e-11 or inv>5e-8
            or kkt>5e-8 or not(k['constrained'] and kk['constrained'])):
        raise ArithmeticError(('discovery full physical fixture',fd,adj,zero,max_ray,diff,inv,kkt))
    return dict(field=hashlib.sha256(np.ascontiguousarray(c).tobytes()).hexdigest(),
        parent=g.s.parent.physical,axes=list(g.point_shape),shape=list(g.s.shape),
        objective=g.s.identity()['residual_objective'],reference_for_units=g.s.parent.original.metric_id,
        zero_phase_residual_and_jacobian=zero,zero_phase_material_motion=initial_motion,
        phase_difference_true_FD=fd,tangent_adjoint=adj,paired_signed_Rayleigh_FD=max_ray,
        full_difference_H_vs_direct_physical_rows=diff,full_H_vs_JT_W_J=hchecks,
        multiple_RHS_difference=inv,material_lower=delta,material_KKT=k,
        dense_paired_rows_material_KKT=kk,KKT_direction_difference=kkt,
        geometry=g.evaluate(c),frozen_new_metric=False)
