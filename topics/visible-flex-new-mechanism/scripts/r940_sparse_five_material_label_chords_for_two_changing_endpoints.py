"""Chebyshev fits and sparse signed material chords for two moving Cartesian endpoints."""
from fractions import Fraction
from itertools import product
from math import gcd, lcm
import numpy as np
from scipy.optimize import linprog


def material_weights(x, approx):
    """Return integer weights with exact zero sum. Test exact affine annihilation of the input floats."""
    F=Fraction
    rows=[[F(1)]*len(x),*[[F.from_float(float(a)) for a in col] for col in x.T]]
    piv=[];r=0
    for j in range(len(x)):
        h=next((h for h in range(r,4) if rows[h][j]),None)
        if h is None:continue
        rows[r],rows[h]=rows[h],rows[r]
        t=rows[r][j];rows[r]=[v/t for v in rows[r]]
        for k in range(4):
            if k!=r and rows[k][j]:
                t=rows[k][j];rows[k]=[u-t*v for u,v in zip(rows[k],rows[r],strict=True)]
        piv.append(j);r+=1
        if r==4:break
    out=[]
    for free in set(range(len(x)))-set(piv):
        v=[F(0)]*len(x);v[free]=F(1)
        for h,col in enumerate(piv):v[col]=-rows[h][free]
        den=lcm(*(a.denominator for a in v));out.append(([int(a*den) for a in v],True))
    # Degeneracy or a tolerance-compressed active set can leave no affine annihilator.
    iv=[int(round(float(a)*2**38)) for a in approx]
    iv[int(np.argmax(np.abs(approx)))]-=sum(iv)
    if any(iv):out.append((iv,False))
    result=[]
    for v,exact in out:
        f=gcd(*v)
        if f:
            v=[i//f for i in v]
            result.append((v,exact))
    return result


def five_material_chord(x,y):
    """Fit three scalar axes and return the best usable vector lower bound with at most five labels."""
    x=np.asarray(x);y=np.asarray(y)
    if x.shape!=y.shape or x.ndim!=2 or x.shape[1]!=3:raise ValueError('unmatched material points')
    if not np.isfinite(x).all() or not np.isfinite(y).all():raise ValueError('nonfinite material points')
    C=np.column_stack((np.ones(len(x)),x-x[0]))
    constraints=np.column_stack((np.vstack((-C,C)),-np.ones(2*len(x))))
    best=None;fits=[]
    for j in range(3):
        yy=y[:,j]-y[0,j]
        fit=linprog([0.,0.,0.,0.,1.],A_ub=constraints,b_ub=np.r_[-yy,yy],
                    bounds=[(None,None)]*4+[(0.,None)],method='highs-ds')
        if not fit.success:
            fits.append(dict(axis=j,valid=False,solver_status=fit.status));continue
        minus=np.asarray(fit.ineqlin.marginals)
        w=minus[len(x):]-minus[:len(x)]
        active=np.flatnonzero(w!=0.)
        fits.append(dict(axis=j,valid=True,primal=float(fit.fun),nonzero_dual=len(active)))
        if len(active)<2:continue
        use=active[np.argsort(-abs(w[active]),kind='stable')[:5]]
        for iv,exact in material_weights(x[use],w[use]):
            den=sum(map(abs,iv));ww=np.array([float(Fraction(a,den)) for a in iv])
            # Relative coordinates suppress cancellation by the two independent translations.
            dy=ww@(y[use]-y[use[0]]);dx=ww@(x[use]-x[use[0]])
            lower=np.linalg.norm(dy)-np.linalg.norm(dx)
            if np.linalg.norm(dy)==0:continue
            if best is None or lower>best['finite_lower']:
                best=dict(indices=use,weights=ww,integer_weights=[str(a) for a in iv],denominator=str(den),
                          axis=j,scalar_fit=float(fit.fun),binary_affine_annihilator=exact,
                          finite_lower=float(lower),Y_moment=dy,X_moment=dx,direction=dy/np.linalg.norm(dy))
    return best,fits


SIGNS=np.array(list(product((-1.,1.),repeat=3)))


def anchor_rows(d,obs):
    """Eight sufficient finite model rows keep both changing endpoints of one selected material chord."""
    j,source,target,_=obs['alignment'];parts=d.parts(np.zeros(d.count))
    x=d.value(parts,source,0,False)[:,0];y=d.value(parts,target,j,False)[:,0]
    hit,fits=five_material_chord(x,y)
    if hit is None:return None,dict(j=j,fits=fits,usable=False)
    i=hit['indices'];a=source[i];b=target[i];w=hit['weights'];u=hit['direction']
    Z=d.columns(a,0)[:,0];W=d.columns(b,j)[:,0]
    dX=np.einsum('n,nik->ik',w,Z-Z[:1]);dY=np.einsum('n,nik->ik',w,W-W[:1])
    D=obs['D'];fixed_diameter_target=.3*D
    # The cube majorizes ||sum(w X')|| for every finite step, even at a vanishing initial moment.
    matrix=(SIGNS@dX-u@dY)/D
    rhs=(u@hit['Y_moment']-SIGNS@hit['X_moment']-fixed_diameter_target)/D
    meta=dict(j=j,fits=fits,usable=True,source_indices=a,target_indices=b,
              source_material=[(str(d.names[k]),*map(float,d.material[k])) for k in a],**hit)
    return (matrix,rhs),meta


def actual_chord(d,q,meta):
    if not meta['usable']:return None
    a=meta['source_indices'];b=meta['target_indices'];w=meta['weights'];j=meta['j'];parts=d.parts(q)
    x=d.value(parts,a,0,False)[:,0];y=d.value(parts,b,j,False)[:,0]
    xx=w@(x-x[0]);yy=w@(y-y[0])
    return dict(material_phase=j,physical_source_moment=xx,physical_target_moment=yy,
                numerical_two_component_lower=float(max(0.,np.linalg.norm(yy)-np.linalg.norm(xx))))
