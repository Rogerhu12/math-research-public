"""A positive common torus target with prescribed marked harmonic periods and total area."""
from fractions import Fraction
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from scipy.optimize import linprog
from scipy.sparse import vstack,hstack,eye,csr_matrix
import geometry as E
import exact_periods as hp


def table(z,shape,order):
    return E.Basis(z,*shape,order).b


def fit_values(z,f,shape):
    B=table(z,shape,0)[0]
    normal=(B.T@B).toarray()+2e-6*np.eye(B.shape[1])
    return cho_solve(cho_factor(normal),B.T@f).reshape(shape)


def factor_floor(c,axis):
    n=c.shape[axis]
    g=[Fraction(float(a)) for a in c.ravel()]
    test=np.array(g,dtype=object).reshape(c.shape)
    return 1+n*min((np.roll(test,-1,axis=axis)-test).ravel())


def coords(z,controls):
    y=z.copy();J=np.broadcast_to(np.eye(2),(len(z),2,2)).copy()
    for axis,c in controls:
        b=table(y,c.shape,1);c=c.ravel()
        u,ux,uy=(np.asarray(v@c).ravel() for v in b)
        T=np.broadcast_to(np.eye(2),(len(z),2,2)).copy()
        T[:,axis,:]+=np.column_stack([ux,uy])
        J=T@J;y[:,axis]=(y[:,axis]+u)%1
    return y,J


def choose_chart(z,lift,shape,fraction):
    controls=[]
    for axis in (0,1):
        y,J=coords(z,controls)
        c=fraction*fit_values(y,lift[:,axis],shape)
        f=factor_floor(c,axis)
        if f<Fraction(1,12):
            c*=float(Fraction(9,10)/(1-f))
        if factor_floor(c,axis)<=0:raise ArithmeticError('one-sided scalar chart positivity')
        controls.append((axis,c))
    return controls


def fixed_base(G,z,controls,Hinv):
    points,J=coords(z,controls)
    S=J.swapaxes(1,2)@Hinv@J
    white=np.linalg.inv(np.linalg.cholesky(S))
    s=np.linalg.eigvalsh(white@G@white.swapaxes(1,2))
    return points,s[...,0].min(axis=0),s[...,1].max(axis=0)


def pooled_radius(lo,hi,weight,area):
    w=np.array(weight,float);w/=w.sum()
    terms=np.array([np.max((hi-lo)/(hi+lo)),w@hi/area-1,1-w@lo/area])
    eps=float(terms.max());low=hi/(1+eps)
    if eps<1:
        high=lo/(1-eps);gap=w@(high-low)
        t=float(np.clip((area-w@low)/gap,0,1)) if gap>1e-14*area else 0.
        density=(1-t)*low+t*high
    else:density=low+(area-w@low)
    return dict(weighted_discrete_minimax=eps,three_bounds=terms.tolist(),
                attained_relative_peak=float(max((hi/density-1).max(),(1-lo/density).max())),
                attained_weighted_area=float(w@density))


def fixed_area_lp(b,lo,hi,area,reference):
    n=b.shape[1];bounds=[(area*1e-6,None)]*n
    base=reference.copy();value=b@base;upper=max(abs(hi/value-1).max(),abs(lo/value-1).max())
    lower=max(0.,float(np.max((hi-lo)/(hi+lo))))
    for _ in range(23):
        eps=(lower+upper)/2;blocks=[-b];rhs=[-hi/(1+eps)]
        if eps<1:blocks.append(b);rhs.append(lo/(1-eps))
        solve=linprog(np.zeros(n),A_ub=vstack(blocks,format='csr'),b_ub=np.concatenate(rhs),
                      A_eq=np.ones((1,n))/n,b_eq=[area],bounds=bounds,method='highs')
        if not solve.success:lower=eps;continue
        c=np.maximum(solve.x,area*1e-6);c*=area/c.mean()
        val=b@c;err=max((hi/val-1).max(),(1-lo/val).max())
        if err<=upper:upper=float(err);base=c
        if upper-lower<1e-7:break
    # Among near-optimal radii keep a target close to the reference density
    # of the physical initial metric in this same chart.
    eps=upper+2e-5
    cone=[hstack([-b,csr_matrix((len(lo),1))])];limit=[-hi/(1+eps)]
    if eps<1:cone.append(hstack([b,csr_matrix((len(lo),1))]));limit.append(lo/(1-eps))
    for sign in (1,-1):
        cone.append(hstack([sign*eye(n),-np.ones((n,1))]));limit.append(sign*reference)
    fit=linprog(np.r_[np.zeros(n),1.],A_ub=vstack(cone,format='csr'),b_ub=np.concatenate(limit),
                A_eq=np.r_[np.ones(n)/n,0.][None],b_eq=[area],bounds=bounds+[(0.,None)],method='highs')
    if fit.success:
        base=np.maximum(fit.x[:n],area*1e-6);base*=area/base.mean()
        val=b@base;upper=max((hi/val-1).max(),(1-lo/val).max())
    return base,float(lower),float(upper)


def measure_curvature(z,shape,c,H,area,r):
    b=table(z,shape,2)
    f,fx,fy,fxx,fxy,fyy=(v@c for v in b)
    g=np.c_[fx,fy]
    K=(np.einsum('pi,ij,pj->p',g,H,g)-f*(H[0,0]*fxx+2*H[0,1]*fxy+H[1,1]*fyy))/(2*f**3)
    return dict(minimum=float(K.min()),maximum=float(K.max()),r2_abs=float(r*r*np.max(abs(K))),
                positive_integral=float(np.mean(np.maximum(K,0.)*f)),gauss_bonnet_quadrature=float(np.mean(K*f)),
                input_target_area=area)


def compare(z,G,grid_shape,hold,F,curves,shape,r):
    # The physical time-zero tensor fixes the proposed marked conformal class.
    proxy=np.zeros((*grid_shape,2,3));proxy[:,:,:,:2]=np.linalg.cholesky(G[0]).reshape(*grid_shape,2,2)
    o=hp.Periods(proxy);a=float(o.H[0,0]);b=float(o.H[0,1]);area=float(o.density.mean())
    if a<=0 or area<=0:raise ArithmeticError('invalid initial reference Hodge or area')
    # Stored a,b define a determinant-one real matrix even before rounding.
    H=np.array([[a,b],[b,(1+b*b)/a]]);Hinv=np.array([[H[1,1],-b],[-b,a]])
    values=o.U.reshape(-1,2)-z
    values-=values.mean(axis=0)
    rows=[];states=[]
    for h in (0.,.5,1.):
        controls=choose_chart(z,values,shape,h)
        u,lo,hi=fixed_base(G,z,controls,Hinv)
        _,J=coords(z,controls)
        reference=fit_values(u,np.sqrt(np.linalg.det(G[0]))/np.linalg.det(J),shape).ravel()
        reference=np.maximum(.02*area,reference);reference*=area/reference.mean()
        phi,L,U=fixed_area_lp(table(u,shape,0)[0],lo,hi,area,reference)
        rel,rlo,rhi=fixed_base(F,hold,controls,Hinv)
        rh=table(rel,shape,0)[0]@phi
        actual=max(float(np.max(rhi/rh-1)),float(np.max(1-rlo/rh)))
        lower=Fraction(float(area))*len(phi)*min(map(lambda x:Fraction(float(x)),phi))/sum(map(lambda x:Fraction(float(x)),phi))
        positive=[factor_floor(c,axis) for axis,c in controls]
        _,Jhold=coords(hold,controls)
        pooled=pooled_radius(rlo,rhi,np.linalg.det(Jhold),area)
        rows.append(dict(harmonic_chart_fraction=h,physical_train_upper=U,lp_bracket_lower=L,
                         all_held_times_one_area_pooled_discrete_target=pooled,
                         true_held_spectrum=[float(np.min(rlo/rh)),float(np.max(rhi/rh))],held_error=actual,
                         area_exact_dyadic_definition=str(Fraction(area)),H_parameters=[a,b],
                         exact_positive_density_control_lower=str(lower),
                         exact_scalar_chart_derivative_lowers=list(map(str,positive)),
                         intrinsic_curvature_grid=measure_curvature(curves,shape,phi,H,area,r)))
        states.append((controls,phi))
    best=min(range(len(rows)),key=lambda i:rows[i]['held_error'])
    return rows,states[best],best
