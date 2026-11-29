"""The complete physical-area quartic on four actual grids and its common negative set.

The sign isolation treats the recorded binary coefficients as exact fractions.
It also records all unresolved small boundary cells. Parent quadrature and
floating evaluation discrepancies are separate observations of the real field.
"""
from fractions import Fraction
import numpy as np

import r811_finite_amplitudes_on_the_three_original_material_grids as warm
import r856_closed_rational_radial_primitive as return_field


def trapezoid_weights(labels):
    labels=np.asarray(labels,float)
    if labels.ndim!=1 or len(labels)<2 or not np.isfinite(labels).all() or np.any(np.diff(labels)<=0.):
        raise ValueError('Different material integration rule')
    half=np.diff(labels)/2
    return np.r_[half,0.]+np.r_[0.,half]


def row_coefficients(mat,ph,d,b,purpose,ref):
    qid=mat.array_id(b)
    key=[ph,d,mat.level,purpose,ref,qid]
    tag='r856_complete_true_source_area_radial_mixed_angular_quartic'
    if mat.p.filename(tag,key).is_file():
        return mat.p.get(tag,key,None)
    reading=mat.original.reading(ph,d,purpose,ref,b)
    g=mat.raw.field(ph,d,purpose,ref)[1]['source']
    e,s,h,a,br=(g[k] for k in ('ell','sigma','h','a','b'))
    area=np.outer(trapezoid_weights(e),trapezoid_weights(s))*h*br
    if np.any(area<=0.) or not np.isfinite(area).all():
        raise ArithmeticError('Nonpositive actual source-frame area')
    prim=mat.rings.profile(ph,d,b)
    cu=return_field.evaluate(prim['trace'],e)
    def compute():
        coefficients=np.zeros(5)
        linear=[]
        quadratic=[]
        for k,side in enumerate((1,-1)):
            st=reading['halves'][k]
            T,W,mask=(st[t] for t in ('T','W','fixed'))
            nr,ns=h.shape
            G=reading['raw'][k*reading['one_length']:k*reading['one_length']+3*nr*ns].reshape(nr,ns,3)
            dw=np.zeros_like(W)
            dw[...,1:]=side*cu[1,:,None]/br[...,None]
            dot=lambda a,b:np.sum(a*b,axis=-1)
            lin=np.stack((2*dot(W,dw),dot(T,dw),np.zeros_like(h)),axis=-1)
            quad=np.stack((dot(dw,dw),np.zeros_like(h),np.zeros_like(h)),axis=-1)
            if np.any(np.broadcast_to(cu[0,:,None],(nr,ns,2))[mask]):
                raise ArithmeticError('The physical return changed an original forced point')
            mult=area[...,None]*[1.,2.,1.]
            weights=(G*G,2*G*lin,lin*lin+2*G*quad,2*lin*quad,quad*quad)
            coefficients += np.array([np.sum(mult*w) for w in weights])
            zeros=np.zeros(3*np.count_nonzero(mask))
            linear.append(np.r_[lin.ravel(),zeros]);quadratic.append(np.r_[quad.ravel(),zeros])
        return dict(coefficients=coefficients,linear=np.concatenate(linear),quadratic=np.concatenate(quadratic),
                    parent_q=qid,purpose=purpose,ref=ref,radial=e,angular=s,
                    source_area=area,full_source_area=float(2*area.sum()),shape=h.shape,
                    common_primitive_ref=2,integral_roundoff=prim['integrated_endpoint'])
    return mat.p.get(tag,key,compute)


def split_bernstein(c):
    t=[list(c)];half=Fraction(1,2)
    while len(t[-1])>1:
        v=t[-1];t.append([(a+b)*half for a,b in zip(v,v[1:])])
    return tuple(a[0] for a in t),tuple(a[-1] for a in reversed(t))


def common_descent(rows,depth=40):
    coeff=np.asarray([r['coefficients'] for r in rows],float)
    if coeff.shape!=(4,5) or not np.isfinite(coeff).all():
        raise ValueError('Four finite full-Gram area polynomials required')
    good=[];open_cells=[];excluded=0
    for sign in (-1,1):
        curves=[]
        for row in coeff:
            c=[Fraction.from_float(float(y)) for y in row]
            a,b,k,d=sign*c[1],c[2],sign*c[3],c[4]
            curves.append((a,a+b/3,a+2*b/3+k/3,a+b+k+d))
        stack=[(0,0,curves)]
        while stack:
            i,level,cs=stack.pop()
            if any(min(c)>=0 for c in cs):
                excluded+=1
                continue
            if all(max(c)<=0 and min(c)<0 for c in cs):
                good.append((sign,i,level))
                continue
            if level>=depth:
                open_cells.append((sign,i,level))
                continue
            halves=[split_bernstein(c) for c in cs]
            stack.append((2*i+1,level+1,[a[1] for a in halves]))
            stack.append((2*i,level+1,[a[0] for a in halves]))
    def midpoint(cell):
        sign,i,k=cell
        return sign*(2*i+1)*2.**(-k-1)
    candidates=np.asarray([midpoint(c) for c in good])
    # The smallest worst *change* among actual strict common cell midpoints.
    # No positivity of the measured D variance or any strict step is presumed.
    def merit(t):
        return max(float(t*np.polynomial.polynomial.polyval(t,c[1:])) for c in coeff)
    selected=float(min(candidates,key=merit)) if len(candidates) else None
    return dict(coefficients=coeff,strict_open_dyadic_cells=good,unresolved_dyadic_cells=open_cells,
                excluded_cells=excluded,maximum_depth=depth,trial=selected,
                scope='Open intervals sign*(i,i+1)/2^level for the stored four quadratures on [-1,1]')


def finite_trial(mat,ph,d,b):
    key=[ph,d,mat.level,mat.array_id(b)]
    rows=[row_coefficients(mat,ph,d,b,p,r) for p,r in warm.GRIDS]
    z=mat.p.get('r856_exact_rational_common_signs_of_four_finite_quartics',key,lambda:common_descent(rows))
    if z['trial'] is None:
        return dict(accepted=False,parent_q=b,reason='no_resolved_common_open_descent',analysis=z)
    t=z['trial'];q=np.r_[b,t];checks=[]
    for (purpose,ref),row in zip(warm.GRIDS,rows,strict=True):
        sk=key+[purpose,ref,float(t).hex()]
        tag='r856_actual_new_field_vs_all_full_quartic_rows'
        if mat.p.filename(tag,sk).is_file():
            checks.append(mat.p.get(tag,sk,None));continue
        before=mat.original.reading(ph,d,purpose,ref,b)
        after=mat.reading(ph,d,purpose,ref,q)
        def check():
            n=int(np.prod(row['shape']))*3
            total=0.
            for k in range(2):
                start=k*after['one_length']
                G=after['raw'][start:start+n].reshape(*row['shape'],3)
                total+=float(np.sum(row['source_area'][...,None]*[1.,2.,1.]*G*G))
            residual=after['raw']-(before['raw']+t*(row['linear']+t*row['quadratic']))
            return dict(purpose=purpose,ref=ref,observed_area_energy=total,starting_area_energy=row['coefficients'][0],
                        forecast=float(np.polynomial.polynomial.polyval(t,row['coefficients'])),
                        measured_all_row_difference=float(np.max(abs(residual))),
                        physical_rms_after=after['rms'],physical_Gram_after=after['maximum'],
                        physical_rms_before=before['rms'],physical_Gram_before=before['maximum'])
        checks.append(mat.p.get(tag,sk,check))
    return dict(accepted=all(c['observed_area_energy']<c['starting_area_energy'] for c in checks),
                q=q,checks=checks,analysis=z,universal_physical_gate=False)
