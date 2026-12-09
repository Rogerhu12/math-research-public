"""Choose and certify new point measures on the registered equal-area world.
The comparison minimizes over translations, one signed rotation, and one
unknown terminal similarity scale. All terminal scales in the reported
rays use the same fixed measure and the actual two world endpoints."""
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from flint import arb,ctx
from actual_coupled_area_physics import Whole,patches_at
from complete_registered_tensor import Controls,spatial,rational_values
from registered_period_return import chart,patches,lift_inverse
from certify_broad_rescaled_harmonic_motion import World,Broad,Wide
from directed_terminal_point import J,a,spline
from certify_full_marked_world_positions import inverse
from true_area_scale_endpoint_quadratics import changed,quadratic
from canonical_joint_normal import report

def cubics(y,shape,field):
    x=y.copy()
    for j in range(15):x=y-spatial(x,shape,False)@field
    error=x+spatial(x,shape,False)@field-y
    if abs(error).max()>6e-14:raise ArithmeticError(('cubic inverse',abs(error).max()))
    return x

def endpoint_charts(f,sol,t):
    j=0 if t==0 else -1
    cs=Controls(f.w.at['anchors'],tuple(sol['shape']),(1,1),len(sol['knots']))
    if not np.array_equal(cs.piv,sol['pivots']):raise ArithmeticError('elimination pivot')
    return [(cs,sol['material'][j],sol['common']),(f.cs,f.C[j],np.zeros_like(f.C[j]))]

def exact_field(ctrl,returned,common,t):
    Q=np.array([[Fraction(float(x)) for x in row] for row in returned],dtype=object)
    if t:
        for i,coeffs in zip(ctrl.piv,ctrl.Z):Q[i]=np.asarray(coeffs,dtype=object)@Q[ctrl.free]
    Q+=np.array([[Fraction(float(x)) for x in row] for row in common],dtype=object)
    sh=ctrl.shape;C=Q.reshape(*sh,2)
    # The Euclidean Lipschitz constant is bounded by the sum of each
    # directional column's l1 norm. Compare to 1 directly over rationals.
    L=sum(sh[k]*np.max(abs(C-np.roll(C,1,axis=k)).sum(axis=2)) for k in range(2))
    if L>=1:raise ArithmeticError(('cubic map inverse',str(L)))
    return Q,L

def frac(x):return arb(x.numerator)/x.denominator

def root_cubic(y,guess,Q,L,shape):
    x=np.array([Fraction(float(v)) for v in guess],dtype=object);n,m=shape
    b=x.copy()
    for i,u in rational_values(float(x[0]),n):
        for j,v in rational_values(float(x[1]),m):
            b+=u*v*Q[i*m+j]
    # (1-L)|guess-root| <= |image(guess)-target|. The rhs l1 bound
    # also encloses the Euclidean norm with no square-root rounding.
    e=sum((frac(v)-target).abs_upper() for v,target in zip(b,y))/(1-frac(L))
    return [frac(v)+(-e).union(e) for v in x]

def numeric(f,p,sol,ad):
    pair=[];all_guess=[];spec=list(zip(*(ad[k] for k in ('kind','center','direction','quadratic_axis','width','axis'))))
    for t,j in ((0,0),(1,-1)):
        w=f.w;raw=p.copy();guesses=[]
        for c,C,offset in endpoint_charts(f,sol,t):
            raw=cubics(raw,c.shape,C+offset);guesses.append(raw.copy())
        z=raw+w.f.offset[j]
        q=lift_inverse(z,w.f.R[j])[0];q+=np.rint(z-chart(q,w.f.R[j])[0]);guesses.append(q)
        X=patches_at(f.raw(t,q%1),ad['control'][j],spec)[:,0]
        pair.append(X);all_guess.append(guesses)
    return pair,all_guess

def contact(x,y,w,sigma,floor):
    a=w@x;b=w@y;X=x-a;Y=y-b;M=Y.T@(w[:,None]*X)
    U,S,V=np.linalg.svd(M);sg=np.sign(np.linalg.det(U@V))*sigma
    O=(U*np.array([1.,1.,sg]))@V;B=w@(Y*Y).sum(axis=1)
    scale=max(floor,float((S[0]+S[1]+sg*S[2])/max(1e-12,B)))
    cost=((X-scale*Y@O)**2).sum(axis=1)
    return cost,float(cost@w),scale

def fit(x,y,sigma,floor):
    # Only the subsequent Arb reevaluation certifies the witness. The LP
    # upper bound locates useful signed measures without committing to one
    # similarity transform or one physical end scale.
    n=len(x);w=np.full(n,1/n);cuts=[];low=-1.;best=w.copy();peak=0.
    for it in range(120):
        cost,val,scale=contact(x,y,w,sigma,floor)
        if val>low:low=val;best=w.copy()
        cuts.append(cost)
        mat=np.column_stack((-np.stack(cuts),np.ones(len(cuts))))
        lp=linprog(np.r_[np.zeros(n),-1.],A_ub=mat,b_ub=np.zeros(len(cuts)),A_eq=np.r_[np.ones(n),0][None],b_eq=[1.],
                   bounds=[(0,1)]*n+[(0,None)],method='highs')
        if not lp.success:break
        peak=lp.x[-1]
        if peak-low<1e-5 or (low>.640 and floor==0):break
        # Use sparse vertex iterates, then retain their best concave blend
        # when the minmax LP directs weight onto just one or two points.
        target=lp.x[:-1];d=target-best
        from scipy.optimize import minimize_scalar
        z=minimize_scalar(lambda h:-contact(x,y,best+h*d,sigma,floor)[1],bounds=(0,1),method='bounded',options={'xatol':2e-6})
        blend=best+d*z.x
        w=blend if contact(x,y,blend,sigma,floor)[1]>low+3e-7 and it%3 else target
    # A measure is determined here by just 18 scalar moments. A simplex
    # vertex preserving all 18 has at most 18 nonzero weights.
    A=np.column_stack((np.ones(n),x,y,(x*x).sum(1),(y*y).sum(1),(x[:,:,None]*y[:,None,:]).reshape(n,9))).T
    ix=np.flatnonzero(best>1e-14);rp=linprog(np.sin(np.arange(len(ix))*1.173),A_eq=A[:,ix],b_eq=A@best,bounds=(0,None),method='highs')
    if rp.success:
        w=np.zeros(n);w[ix]=rp.x
    else:w=best
    ix=np.flatnonzero(w>1e-10)
    if len(ix)>30:
        ix=ix[np.argsort(-w[ix])[:30]]
    w=w[ix];w/=w.sum()
    return dict(labels=ix.tolist(),weights=w.tolist(),sign=sigma,floor=floor,iterations=it+1,measured_rms=contact(x[ix],y[ix],w,sigma,floor)[1]**.5,uncompressed=low,upper_relaxation=peak)

def true_positions(p,params,all_guess,selected,f,sol):
    returned=np.load(p/'initial_diameter_preserving_period_return_with_focal_recovery_and_new_feet.npz')
    local=np.load(p/'localized_quadratic_world_patches_after_the_full_period_and_area_return.npz')
    broad=np.load(p/'broad_moving_world_fields_and_the_registered_common_positive_density_after_contact_recovery.npz')
    sim=np.load(p/'explicit_whole_torus_similarity_and_common_scale_after_all_measured_raw_metric_and_tube_constraints.npz')
    mat=np.load(p/'actual_period_corrected_torus_harmonic_material_charts_and_one_positive_density.npz')
    four=np.load(p/'bounded_ambient_world_and_the_complete_common_tensor_after_registered_material_elimination.npz')
    ad=np.load(p/'real_area_normalized_bounded_torus_with_fixed_curvature_compatible_intrinsic_tensor.npz')
    spec=lambda d:tuple(d[k] for k in ('kind','center','direction','quadratic_axis','width','axis'))
    wide=Wide(p);positions=[]
    for t,j in ((0,0),(1,-1)):
        ws=Broad(World(p,t,wide,returned,local),broad,t);sc=a(sim['scale'][j]);den=int(mat['control_denominator'])
        if den!=2**32:raise ArithmeticError('quintic control denominator')
        C=mat['integer_periodic_quintic_controls'][j].astype(float)/den
        charts=[(exact_field(c,u,b,t),c.shape) for c,u,b in endpoint_charts(f,sol,t)]
        rows=[]
        for i in selected:
            y=[a(v) for v in params[i]]
            for l,((Q,L),shape) in enumerate(charts):
                y=root_cubic(y,all_guess[t][l][i],Q,L,shape)
            y=[v+a(q) for v,q in zip(y,mat['translations'][j])]
            def lift(pt):return [v+w for v,w in zip(pt,spline(pt,C))]
            root=inverse(lift,y,all_guess[t][-1][i],'full registered foot '+str((i,t)))
            point=[J(v.x-int(np.floor(float(v.x.mid())))) for v in root]
            X=[v.x*sc for v in ws.actual(point)]
            rows.append(changed(changed(X,four['world'][j],spec(four)),ad['control'][j],spec(ad)))
        positions.append(rows)
    return positions

def main():
    ctx.prec=224;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);f=Whole(p)
    sol=np.load(p/'all_time_anchored_material_and_curvature_controlled_common_density_on_the_exact_area_torus.npz')
    ad=np.load(p/'real_area_normalized_bounded_torus_with_fixed_curvature_compatible_intrinsic_tensor.npz')
    # Material labels p are fixed binary64 values in the common registered
    # coordinate. At t=0 this entails its own nontrivial cubic inverse.
    xx,yy=np.meshgrid((np.arange(39)+.419)/39,(np.arange(47)+.223)/47,indexing='ij')
    params=np.column_stack((xx.ravel(),yy.ravel()));(x,y),seeds=numeric(f,params,sol,ad)
    fits=[]
    for sign in (1,-1):
        for floor in (0.,.93,.96,1.):
            r=fit(x,y,sign,floor);fits.append(r)
            if r['measured_rms']>.3*2.632816509409+.0001:break
    select=sorted(set(i for fit0 in fits for i in fit0['labels']));ids={i:j for j,i in enumerate(select)}
    X,Y=true_positions(p,params,seeds,select,f,sol);certs=[]
    D=arb(2632816509409)/10**12;T=(arb(3)*D/10)**2
    for fit0 in fits:
        info=dict(fit0);info['labels']=[ids[i] for i in fit0['labels']]
        A,B,C=quadratic(X,Y,info);dis=C*C-B*(A-T)
        if not B>0:raise ArithmeticError('positive terminal variance')
        floor=arb(0) if dis<0 else max(arb(0),(C+dis.abs_upper().sqrt())/B).upper()
        certs.append(dict(sign=info['sign'],all_positive_scale_lower=str(((A-max(arb(0),C)**2/B).lower())),
            true_unit_scale_signed_ratio=str(((A+B-2*C).sqrt()/D).lower()),ray=str(floor),
            true_quadratic=[str(q) for q in (A,B,C)],weights=fit0['weights'],material_labels=params[fit0['labels']].tolist(),
            numerical_relaxation=fit0['upper_relaxation'],numerical_rms=fit0['measured_rms']))
    np.savez_compressed(out/'new_material_measures_and_their_two_certified_endpoint_boxes.npz',labels=params[select],initial=np.array(X,str),terminal=np.array(Y,str))
    rr=dict(cases=certs,unique_new_material_points=len(select),scale_convention='sqrt(true initial area / true raw terminal area)',
            material_chart='full new cubic after original cubic after quintic harmonic lift, including the initial cubic')
    report(out,'motion-of-new-registered-material-measures-under-variable-terminal-similarities.json',rr)
    print('scale-robust actual material measures',[(c['sign'],c['all_positive_scale_lower'],c['true_unit_scale_signed_ratio'],c['ray']) for c in certs],len(select),flush=True)
if __name__=='__main__':main()
