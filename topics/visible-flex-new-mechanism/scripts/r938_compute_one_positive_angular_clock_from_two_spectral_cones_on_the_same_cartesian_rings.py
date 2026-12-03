"""A single smooth material clock and its fixed-profile second-order cones on true Cartesian latitudes."""
from fractions import Fraction
from functools import lru_cache
from math import comb
from types import SimpleNamespace

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

import r938_solve_shared_velocity_frames_and_signed_curvatures_on_a_free_Cartesian_bridge as cart


@lru_cache(maxsize=None)
def bernstein_transform(degree, cells):
    """Exact Bernstein coefficients of T_k on every closed subinterval of [-1,1]."""
    polynomials = [[1], [0, 1]]
    for k in range(2, degree + 1):
        row = [0] + [2 * a for a in polynomials[k-1]]
        for j, a in enumerate(polynomials[k-2]):
            row[j] -= a
        polynomials.append(row)
    result = []
    for i in range(cells):
        lo = Fraction(2*i, cells) - 1
        width = Fraction(2, cells)
        coeff = []
        for poly in polynomials[1:degree+1]:
            power = [sum(poly[j] * comb(j, h) * lo**(j-h) * width**h
                         for j in range(h, len(poly))) for h in range(degree+1)]
            coeff.append([sum(power[h]*Fraction(comb(j,h),comb(degree,h)) for h in range(j+1))
                          for j in range(degree+1)])
        result.extend(zip(*coeff, strict=True))
    return tuple(result)


class AngularClock:
    def __init__(self, model, degree, cells):
        if int(degree) != degree or degree < 1 or int(cells) != cells or cells < 1:
            raise ValueError('Expected positive integral clock degree and subdivision count')
        self.model, self.degree, self.cells = model, int(degree), int(cells)
        self.freq = 2*np.arange(1, self.degree+1)
        self.n = model.nr*self.degree

    def basis(self, t, alpha, order):
        i,j = order
        rad = self.model.radial(np.asarray(t), i)
        ang = np.sin(np.asarray(alpha)[...,None]*self.freq + j*np.pi/2)*self.freq**(j-1.)
        if alpha.ndim == 1:
            return (rad[:,:,None]*ang[:,None,:]).reshape(len(t), self.n)
        if alpha.ndim != 2 or alpha.shape[0] != len(t):
            raise ValueError('Expected one angle per time or a rectangular layout')
        return rad,ang

    def jet(self, c, t, alpha):
        coefficients=np.asarray(c).reshape(self.model.nr,self.degree)
        ret=[]
        for i,j in cart.ORDERS:
            if alpha.ndim == 1:
                val=self.basis(t,alpha,(i,j))@coefficients.ravel()
            else:
                rad,ang=self.basis(t,alpha,(i,j))
                val=np.einsum('tk,tuk->tu',rad@coefficients,ang)
            ret.append(val)
        ret[0]=ret[0]+alpha
        ret[2]=ret[2]+1.
        return np.stack(ret)

    def certificate(self,c):
        B=bernstein_transform(self.degree,self.cells)
        low=Fraction(1)
        for row in np.asarray(c).reshape(self.model.nr,self.degree):
            d=[Fraction.from_float(float(x)) for x in row]
            low=min(low,*[1+sum(a*b for a,b in zip(d,col,strict=True)) for col in B])
        return dict(derivative_lower=str(low), lower_display=float(low), positive=bool(low>0),
                    subintervals=self.cells,degree=self.degree)


def changed_material(J, jet, alpha):
    theta,t,u,tt,tu,uu=jet
    if np.any(u<=0):raise ValueError('Nonpositive clock derivative')
    vt=-t/u;va=1/u
    vtt=-(tt+2*tu*vt+uu*vt**2)/u
    vta=-(tu+uu*vt)*va/u
    vaa=-uu*va**2/u
    inverse=np.stack((alpha,vt,va,vtt,vta,vaa))
    return cart.material_to_source(J,inverse)


def registered_maps(clock,c,groups,fields):
    layouts=[];reindexed=[];mismatch=np.zeros(6)
    for g,J in zip(groups,fields,strict=True):
        q=clock.jet(c,g.t,g.th)
        new=changed_material(J,q,g.th)
        total=cart.material_to_source(q[...,None],g.clock)[...,0]
        geometry=cart.material_to_source(new,total)
        original=cart.material_to_source(J,g.clock)
        mismatch=np.maximum(mismatch,np.linalg.norm(geometry-original,axis=-1).max(axis=(1,2)))
        layouts.append(SimpleNamespace(t=g.t,u=g.u,th=q[0],clock=total,free=g.free))
        reindexed.append(new)
    return layouts,reindexed,mismatch.tolist()


def components(J):
    T,U=J[1:3]
    h=np.linalg.norm(U,axis=-1)
    if np.any(h<=0):raise ValueError('Collapsed angular tangent')
    e=U/h[...,None]
    q=np.einsum('...i,...i->...',e,T)
    S=np.linalg.norm(T-q[...,None]*e,axis=-1)
    if np.any(S<=0):raise ValueError('Collapsed transverse tangent')
    return h,q,S


def ring_profiles(groups,fields):
    """All repeated physical times share one circumference and normal-speed envelope."""
    ans={}
    for g,J in zip(groups,fields,strict=True):
        h,q,S=components(J)
        # The observation domain spans one complete old source circle. Its
        # derivative g.clock[2] converts arc-length speed to that same source.
        step=np.diff(np.r_[g.u,g.u[0]+2*np.pi])
        if not np.all(step>0) or step.max()>2.1*step.mean():
            raise ValueError('The initial physical source grid does not span a regular full turn')
        weight=(step+np.roll(step,1))/(4*np.pi)
        for it,t in enumerate(g.t):
            P=float((h[it]*g.clock[2,it])@weight)
            row=ans.setdefault(float(t),[np.inf,0.,0.,0])
            row[0]=min(row[0],float(S[it].min()));row[1]=max(row[1],float(S[it].max()))
            row[2]+=P;row[3]+=1
    return {t:(lo,hi,s/n) for t,(lo,hi,s,n) in ans.items()}


def conic_rows(clock,J,t,u,profiles,epsilon,slack):
    """Two disk constraints at the actual physical samples; lambda and p are fixed."""
    h,q,S=components(J)
    lowS,highS,p=np.asarray([profiles[float(ti)] for ti in t]).T
    unavoidable=(highS**2-lowS**2)/(highS**2+lowS**2)
    eps=np.maximum(epsilon,unavoidable+slack)
    if np.any(eps>=1) or not np.all(S>=lowS-1e-11) or not np.all(S<=highS+1e-11):
        raise ValueError('No regular strict target on the selected full-site profile')
    a=1/np.sqrt(1+eps);b=1/np.sqrt(1-eps)
    lam=(a*highS+b*lowS)/2
    L=lam/S
    if not np.all((a<L)&(L<b)):raise ValueError('Radial ratio on or outside the open cones')
    du=clock.basis(t,u,(0,1));dt=clock.basis(t,u,(1,0))
    c0=p/h;sig0=-p*q/(h*S)
    dc=c0[:,None]*du
    dsig=(p/S)[:,None]*(dt-(q/h)[:,None]*du)
    up=np.sqrt(b*b-L*L);down=np.sqrt(L*L-a*a)
    return dict(c=c0,sigma=sig0,dc=dc,ds=dsig,a=a,b=b,up=up,down=down,
                t=t,p=p,lam=lam,local_epsilon=eps,minimum_epsilon=unavoidable)


def cone_residuals(site,d,z):
    c=site['c']+site['dc']@d;s=site['sigma']+site['ds']@d
    x=s/site['up'];y=c/site['b'];n=np.hypot(x,y)
    v=s/site['down'];m=np.hypot(z,v)
    return (n-z,m-c/site['a']),((x/np.maximum(n,1e-100),y/np.maximum(n,1e-100)),(z/m,v/m))


def angular_step(clock,site,start,opt,checkpoint=None):
    """Exchange cuts for one integrable clock and one positive reciprocal circumferential scale."""
    bern=np.asarray(bernstein_transform(clock.degree,clock.cells),float)
    orientations=-sparse.kron(sparse.eye(clock.model.nr),sparse.csr_matrix(bern),format='csr')
    # z=p0/p=1+B(t)g has one value at every physical time on every layout,
    # and equals one on both nominally protected collars. Here B includes the window.
    radial=clock.model.radial(site['t'],0);nr=radial.shape[1]
    cuts=[];rhs=[];d=np.array(start,copy=True);g=np.zeros(nr)
    trace=[];best=d.copy();best_g=g.copy();best_loss=np.inf
    for iteration in range(opt['angle_exchanges']+1):
        z=1+radial@g
        if np.any(z<=0):raise ValueError('Nonpositive released circumferential scale')
        values,directions=cone_residuals(site,d,z)
        score=float(max(arr.max() for arr in values))
        if score<best_loss:best=d.copy();best_g=g.copy();best_loss=score
        trace.append(dict(iteration=iteration,peak=score,peaks=[float(v.max()) for v in values],
                          scale_range=[float(z.min()),float(z.max())]))
        if checkpoint is not None:checkpoint(iteration,d,g,best,best_g,trace)
        if iteration==opt['angle_exchanges']:break
        for k,(arr,(x,y)) in enumerate(zip(values,directions,strict=True)):
            count=min(opt['cone_cuts_each'],len(arr))
            ids=np.argpartition(arr,-count)[-count:]
            xx=x[ids];yy=y[ids];c=site['c'][ids];s=site['sigma'][ids]
            ds=site['ds'][ids];dc=site['dc'][ids]
            if k==0:
                xs=xx/site['up'][ids];yc=yy/site['b'][ids]
                mat=xs[:,None]*ds+yc[:,None]*dc;scale_mat=-radial[ids];intercept=xs*s+yc*c-1
            else:
                ys=yy/site['down'][ids];ca=1/site['a'][ids]
                mat=ys[:,None]*ds-ca[:,None]*dc;scale_mat=xx[:,None]*radial[ids];intercept=xx+ys*s-ca*c
            cuts.append(sparse.csr_matrix(np.column_stack((mat,scale_mat))));rhs.append(-intercept)
        M=sparse.vstack(cuts,format='csr')
        A=sparse.vstack([sparse.hstack([M,-np.ones((M.shape[0],1))]),
                         sparse.hstack([orientations,sparse.csr_matrix((orientations.shape[0],nr+1))])],format='csr')
        ub=np.r_[np.concatenate(rhs),np.full(orientations.shape[0],1.-opt['theta_derivative_floor'])]
        radius=opt['angle_coefficient_limit'];scale_limit=opt['reciprocal_scale_limit']
        if not 0<scale_limit<1:raise ValueError('Missing global positive reciprocal-scale guard')
        result=linprog(np.r_[np.zeros(clock.n+nr),1.],A_ub=A,b_ub=ub,
                    bounds=[(v-radius,v+radius) for v in start]+[(-scale_limit,scale_limit)]*nr+[(-.35,None)],method='highs',
                    options={'time_limit':float(opt.get('angle_lp_seconds',45.))})
        trace[-1]['lp']=result.message
        if not result.success:break
        d=result.x[:clock.n];g=result.x[clock.n:-1]
    trace.append(dict(selected_peak=best_loss,selected_scale_coefficients=best_g.tolist(),
        selected_physical_p_range=[float((site['p']/(1+radial@best_g)).min()),
                                   float((site['p']/(1+radial@best_g)).max())]))
    return best,trace
