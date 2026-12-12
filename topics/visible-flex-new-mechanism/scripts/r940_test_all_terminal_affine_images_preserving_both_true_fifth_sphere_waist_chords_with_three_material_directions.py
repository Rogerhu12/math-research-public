"""Eliminate every spatial affine metric on the two mirror-related caps under both true terminal chord constraints."""
from fractions import Fraction as Q
from itertools import combinations, permutations

import numpy as np
from scipy.optimize import linprog
from scipy.linalg import qr, eigvalsh


def horizontal_generator(h):
    # A symmetric 2 by 2 variation vanishing on each h_i is a multiple of
    # J h_1 (J h_2)^T + J h_2 (J h_1)^T. No normalization is needed.
    v=h[:,::-1]*np.array([-1.,1.])
    return np.outer(v[0],v[1])+np.outer(v[1],v[0])


def exact_row(now,base,ij,h):
    def tangent(z):
        return [sum(Q.from_float(float(z[1+i,d]))*ij[i] for i in range(2)) for d in range(3)]
    a=tangent(now);b=tangent(base);den=sum(v*v for v in b)
    h=[list(map(lambda x:Q.from_float(float(x)),z)) for z in h]
    j0=-a[0]*h[0][1]+a[1]*h[0][0];j1=-a[0]*h[1][1]+a[1]*h[1][0]
    return (sum(x*x for x in a)/den-1,2*j0*j1/den,a[2]**2/den)


def robust_triangle(row,uncertainty):
    # Each row gives the signed three coefficients (constant, c, d).
    ds=[];de=[]
    for u,v in ((row[1],row[2]),(row[2],row[0]),(row[0],row[1])):
        ds.append(u[1]*v[2]-u[2]*v[1])
        de.append(uncertainty*(abs(u[1])+abs(u[2])+abs(v[1])+abs(v[2])+2*uncertainty))
    sign=1 if sum(ds)>0 else -1
    ds=[v*sign for v in ds];lo=[v-e for v,e in zip(ds,de)];hi=[v+e for v,e in zip(ds,de)]
    if min(lo)<=0:return None
    # The exact nonnegative barycentric weights for the perturbed rows use their
    # own perturbed cofactors. Account for signs of the three residual constants.
    m=sum(min(a*(r[0]-uncertainty),b*(r[0]-uncertainty)) for r,a,b in zip(row,lo,hi))
    if m<=0:return None
    return m/sum(hi)


def run(z,ref,q,waist):
    h=np.array([waist[0,0,:2]-waist[2,0,:2],waist[1,0,:2]-waist[3,0,:2]])
    if abs(np.linalg.det(h))<.05:raise ValueError('the two waist chord directions must be independent')
    directions=np.array([(1,0),(0,1),(1,1),(1,-1),(1,2),(1,-2),(2,1),(2,-1),(1,3),(1,-3),(3,1),(3,-1)])
    x=np.einsum('pi,qid->qpd',directions,z[:,1:3]);y=np.einsum('pi,qid->qpd',directions,ref[:,1:3])
    den=np.sum(y*y,axis=2);S=horizontal_generator(h);A=np.einsum('qpi,ij,qpj->qp',x[:,:,:2],S,x[:,:,:2])/den
    B=x[:,:,2]**2/den;E=np.sum(x*x,axis=2)/den-1.
    vals=np.column_stack([v.ravel() for v in (E,A,B)]);signed=np.vstack((vals,-vals));n=len(vals)
    lp=linprog([0.,0.,1.],A_ub=np.c_[signed[:,1:],-np.ones(len(signed))],b_ub=-signed[:,0],
               bounds=[(None,None),(None,None),(0.,None)],method='highs')
    if not lp.success:raise ArithmeticError(lp.message)
    cut=np.flatnonzero(-lp.ineqlin.marginals>1.e-9)
    actual=lp.x[2]-(signed[:,0]+signed[:,1:]@lp.x[:2])
    ids=list(dict.fromkeys([*cut,*np.argsort(abs(actual))[:14]]));eps=Q(1,10**8);best=None
    def raw(j):
        i,k=divmod(j%n,len(directions));sg=1 if j<n else -1
        row=exact_row(z[i],ref[i],tuple(map(int,directions[k])),h)
        return tuple(sg*v for v in row)
    exact={j:raw(j) for j in ids}
    for take in combinations(ids,3):
        rows=[exact[j] for j in take];lb=robust_triangle(rows,eps)
        if lb is not None and (best is None or lb>best[0]):best=(lb,take,rows)
    out=dict(relaxed_all_affine_lp=lp.x.tolist(),chords=h.tolist(),directions=len(signed),coefficient_radius=str(eps),certified=False)
    if best:
        lb,take,rows=best;floor=Q(int(lb*10**8),10**8)
        out.update(certified=True,uniform_error_floor=str(floor),three_signed_directions=[
            dict(material=q[(j%n)//len(directions)].tolist(),direction=directions[(j%n)%len(directions)].tolist(),
                 sign=1 if j<n else -1,normalized_coefficients=[str(u) for u in row]) for j,row in zip(take,rows)])
    out['all_affines_without_macro_constraints']=free_affine(z,ref,q,directions,x,y)
    out['independently_free_initial_and_terminal_affines']=two_ends(x,y,q,directions)
    import r940_eliminate_both_endpoint_affine_metrics_and_arbitrary_conformal_factors_on_the_actual_fifth_sphere as conformal_affine
    out['free_affines_and_pointwise_conformal_factors']=conformal_affine.run(x,y,q,directions)
    print('BOTH FIFTH ENDPOINT AFFINES AND EVERY POINTWISE CONFORMAL FACTOR',out['free_affines_and_pointwise_conformal_factors'].get('common_metric_error_floor'),flush=True)
    return out


def exact_det4(a):
    v=Q(0)
    for p in permutations(range(4)):
        term=Q(1)
        for i in range(4):term*=a[i][p[i]]
        inv=sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
        v+=(-1)**inv*term
    return v


def det4_error(a,h):
    v=Q(0)
    for p in permutations(range(4)):
        old=Q(1);new=Q(1)
        for i in range(4):old*=abs(a[i][p[i]]);new*=abs(a[i][p[i]])+h
        v+=new-old
    return v


def free_affine(z,ref,q,directions,x,y):
    den=np.sum(y*y,axis=2);u,v,w=x.transpose(2,0,1)
    B=np.stack((u*u,2*u*v,v*v,w*w),axis=2)/den[:,:,None];E=np.sum(x*x,axis=2)/den-1
    base=np.column_stack((E.ravel(),B.reshape(-1,4)));s=np.vstack((base,-base));n=len(base);nr=len(directions)
    lp=linprog([0.,0.,0.,0.,1.],A_ub=np.c_[s[:,1:],-np.ones(len(s))],b_ub=-s[:,0],
               bounds=[(None,None)]*4+[(0.,None)],method='highs')
    if not lp.success:raise ArithmeticError(lp.message)
    ids=np.flatnonzero(-lp.ineqlin.marginals>1e-9)
    gap=lp.x[-1]-s[:,0]-s[:,1:]@lp.x[:4]
    pool=list(dict.fromkeys([*ids,*np.argsort(abs(gap))[:12]]))
    candidates=[];eta=Q(1,10**8)
    for take in combinations(pool,5):
        A=s[list(take),1:]
        co=np.array([(-1)**j*np.linalg.det(np.delete(A,j,axis=0)) for j in range(5)])
        if np.max(abs(co))==0:continue
        co*=np.sign(co.sum())
        if co.min()<=1e-10*co.max():continue
        cost=(co@s[list(take),0])/co.sum()
        candidates.append((cost,take))
    out=dict(unconstrained_relaxed_metric=lp.x.tolist(),certified=False)
    for _,take in sorted(candidates,reverse=True)[:6]:
        rows=[];details=[]
        for j in take:
            i,k=divmod(j%n,nr);sg=1 if j<n else -1;ij=tuple(map(int,directions[k]))
            def T(a):
                return tuple(sum(Q.from_float(float(a[i,h+1,d]))*ij[h] for h in range(2)) for d in range(3))
            x0=T(z);y0=T(ref);d=sum(v*v for v in y0);u,v,w=x0
            rows.append(tuple(sg*c/d for c in (sum(v*v for v in x0)-d,u*u,2*u*v,v*v,w*w)))
            details.append(dict(material=q[i].tolist(),direction=list(ij),sign=sg))
        ds=[];err=[]
        for i in range(5):
            a=[r[1:] for j,r in enumerate(rows) if j!=i]
            ds.append((-1)**i*exact_det4(a));err.append(det4_error(a,eta))
        sig=1 if sum(ds)>0 else -1
        lo=[sig*d-e for d,e in zip(ds,err)];hi=[sig*d+e for d,e in zip(ds,err)]
        if min(lo)<=0:continue
        bound=sum(min(a*(s[0]-eta),b*(s[0]-eta)) for s,a,b in zip(rows,lo,hi))/sum(hi)
        if bound<=0:continue
        for it,ex in zip(details,rows):it['normalized_coefficients']=[str(v) for v in ex]
        out.update(certified=True,uniform_error_floor=str(Q(int(bound*10**8),10**8)),
                   coefficient_radius=str(eta),five_signed_directions=details)
        break
    return out


def two_ends(x,y,q,directions):
    def columns(z):
        u,v,w=z.transpose(2,0,1)
        return np.stack((u*u,2*u*v,v*v,w*w),axis=2).reshape(-1,4)
    a,b=columns(x),columns(y)
    exp=np.ceil(np.log2(np.maximum(abs(a).max(1),abs(b).max(1)))).astype(int)
    d=np.exp2(exp);minus=np.column_stack((a/d[:,None],-b/d[:,None]))
    plus=minus*np.r_[np.ones(4),-np.ones(4)]
    _,_,ip=qr(minus.T,mode='economic',pivoting=True)
    ids=list(map(int,ip[:8]))
    for k in range(48):
        M=minus[ids].T@minus[ids];v=np.linalg.eigh(M)[1][:,0];response=abs(minus@v)
        response[ids]=-1.;i=int(np.argmax(response));ids.append(i)
    M=minus[ids].T@minus[ids];N=plus[ids].T@plus[ids]
    try:e=float(eigvalsh(M,N)[0])
    except np.linalg.LinAlgError:return dict(certified=False,reason='rank-deficient pair of deformation spaces')
    out=dict(material_directions=len(ids),canonical_error_floor=float(np.sqrt(max(0.,e))),certified=False)
    if e<=1e-13:return out
    den=2**35;err=Q(1,10**8)
    rows=np.rint(minus[ids]*den).astype(np.int64).tolist()
    # At one ppm the unweighted smallest singular value gives a direct lower
    # bound on how far the uncorrected direction columns must leave this world.
    gram=[[Q(sum(z[i]*z[j] for z in rows),len(rows)*den*den) for j in range(8)] for i in range(8)]
    radius=Q(int(.95e9*np.sqrt(max(0.,np.linalg.eigvalsh(np.asarray(gram,float))[0]))),10**9)
    check=[r.copy() for r in gram]
    for j in range(8):check[j][j]-=radius**2
    proof=[]
    for k in range(8):
        val=check[k][k]
        if val<=0:break
        proof.append(str(val))
        for i in range(k+1,8):
            for j in range(k+1,8):check[i][j]-=check[i][k]*check[k][j]/val
    if len(proof)==8:
        eps=Q(1,10**6)
        # sup row coordinate rounding error is <=2^-36 and sqrt(8)<3.
        distance=(radius-3*eps)/(3*(1+eps))-Q(1,2*den)
        if distance>0:
            out['one_ppm_nonlinear_repair']=dict(normalized_minimum_singular_value=str(radius),
                     minimum_direction_column_change=str(distance),minimum_direction_velocity_change=str(min(distance/5,Q(1,10))),
                     ldl_pivots=proof)
    for gain in (.94,.8,.45,.18):
        threshold=Q(int(np.floor(gain*np.sqrt(e)*1e8)),10**8)
        if threshold<=0:continue
        sign=[1]*4+[-1]*4
        H=[[sum(Q(z[i]*z[j],den*den)*(1-threshold**2*sign[i]*sign[j]) for z in rows)/len(rows)
            for j in range(8)] for i in range(8)]
        cap=Q(max(abs(v) for z in rows for v in z),den)
        damage=8*(1+threshold**2)*(2*cap*err+err**2)
        for i in range(8):H[i][i]-=damage
        piv=[]
        for k in range(8):
            d0=H[k][k]
            if d0<=0:break
            piv.append(str(d0))
            for i in range(k+1,8):
                for j in range(k+1,8):H[i][j]-=H[i][k]*H[k][j]/d0
        if len(piv)==8:
            out.update(certified=True,common_metric_error_floor=str(threshold),
                       coefficient_box_radius=str(err),normalization_denominator=den,ldl_pivots=piv,
                       directions=[dict(material=q[i//len(directions)].tolist(),material_vector=directions[i%len(directions)].tolist(),
                                    binary_rescaling_exponent=int(exp[i]),eight_integer_coefficients=z) for i,z in zip(ids,rows)])
            break
    return out

