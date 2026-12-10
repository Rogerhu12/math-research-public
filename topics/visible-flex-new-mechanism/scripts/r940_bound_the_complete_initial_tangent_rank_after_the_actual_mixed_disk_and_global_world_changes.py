"""Directed C1 bounds on the actual initial material disks relative to the certified physical torus."""
from pathlib import Path
import json
import numpy as np
from flint import arb, ctx

from forward_bounds import I, Spline, stack, isum, normlast
from true_compact_disks_and_initial_diameter import spatial_layers, tick_array, displacement
from actual_integrable_bent_cylinder_torus_step import SCALE, digest, report
from endpoint_conformal_proof import DEN
from whole_common_field_with_measured_rotations import actual_parent

def jet_splines(S):
    return [Spline(S.first[k], (4, 5) if k==0 else (5, 4)) for k in (0, 1)]


def wrapped(z, a):
    m = (z.l+z.h)*.5
    d = z-I(a)-np.rint(m-a)
    crossed = (d.l<-.5)|(d.h>.5)
    return I(np.where(crossed,-.5,d.l),np.where(crossed,.5,d.h))


def bump(z, a, r):
    x = wrapped(z, a); radius2=I(r).sq()
    q = I(1)-(x[:,0].sq()+x[:,1].sq())/radius2
    v = I(np.maximum(0,q.l),np.maximum(0,q.h))
    return v*v.sq(), -6*v.sq()[:,None]*x/radius2


def lower_stretch(c, hw, prepared, raw_derivative, sf, weight=bump):
    # c encloses the exact center; J is the material derivative on the complete original box.
    layers,anchors,radius,beta = prepared
    z = c
    n = len(c.l)
    J = [[I(np.full(n,float(a==d))) for a in (0,1)] for d in (0,1)]
    for axis,S,deriv,A in layers:
        box = stack([z[:,d].expand(isum(I(J[d][a].mag())*hw[:,a] for a in (0,1))) for d in (0,1)])
        val = S.at(z)[:,0]
        g = [D.at(box)[:,0] for D in deriv]
        if A is not None:
            for j,a in enumerate(anchors):
                val = val-weight(z,a,radius)[0]*A[j]
                gd = weight(box,a,radius)[1]
                for d in (0,1): g[d] = g[d]-gd[:,d]*A[j]
        J[axis] = [J[axis][a]+isum(g[d]*J[d][a] for d in (0,1)) for a in (0,1)]
        zz=[z[:,0],z[:,1]];zz[axis]=zz[axis]+val;z=stack(zz)
    box = stack([z[:,d].expand(isum(I(J[d][a].mag())*hw[:,a] for a in (0,1))) for d in (0,1)])+I(beta)
    T = [D.at(box) for D in raw_derivative]
    U = [isum(J[d][a][:,None]*T[d] for d in (0,1)) for a in (0,1)]
    cross=stack([U[0][:,(j+1)%3]*U[1][:,(j+2)%3]-U[0][:,(j+2)%3]*U[1][:,(j+1)%3] for j in range(3)])
    area=normlast(cross)
    frob=normlast(stack([u[:,j] for u in U for j in range(3)]))
    if np.any(~np.isfinite(frob.h)): raise ArithmeticError('large material derivative interval')
    # sf is a lower bound on the scalar area-normalization and special-conformal differential.
    return (I(sf)*I(np.maximum(0.,area.l))/I(np.maximum(frob.h,1e-90))).l


def uniform_shear_bound(prepared):
    layers, anchors, radius, _ = prepared
    separated = True
    for i, a in enumerate(anchors):
        for z in anchors[:i]:
            center = wrapped(I(np.array([a])), z)
            if not (center[:,0].sq()+center[:,1].sq()).l[0] > (I(2)*radius).sq().h:
                separated = False
    eta = arb(1)
    for axis,S,_,A in layers:
        penalty = arb(0)
        if A is not None:
            vals=[arb(float(h)) for h in A.mag().reshape(-1)]
            penalty=2*(max(vals) if separated else sum(vals))/arb(float(radius))
        p=(1+arb(float(S.first[axis].l.min()))-penalty).lower()
        b=(arb(float(S.first[1-axis].mag().max()))+penalty).upper()
        if not p>0:return 0.
        # The norm of the inverse is monotone in decreasing p and in |b|.
        eta*=2*p/(((p+1)**2+b**2).sqrt()+((p-1)**2+b**2).sqrt())
    return float(np.nextafter(float(eta.lower()),-np.inf))


def uniform_raw_bound(prepared, raw_derivative, sf):
    N=128
    eta=uniform_shear_bound(prepared)
    if eta<=0:return dict(shear_lower=eta,raw_times_shear_lower=0.,N=0)
    coord=(np.indices((N,N),dtype=np.int64).reshape(2,-1).T+.5)/N
    direct=([],np.zeros((0,2)),1.,np.zeros(2))
    sep=np.nextafter(float((arb(eta)*arb(sf)).lower()),-np.inf)
    lower=np.inf
    for q in np.array_split(coord,32):
        got=lower_stretch(I(q), I(np.full(q.shape,.5/N)),direct,raw_derivative,sep)
        lower=min(lower,float(np.min(got)))
    return dict(shear_lower=eta,raw_times_shear_lower=lower,N=N)

def verify_box(center, halfwidth, required, prepared, raw_derivative, sf, circle):
    # Every cell for which the interval test fails is retained, including cells at the periodic seam.
    x=np.array([[0,0]],dtype=np.int64); visits=leaves=0; worst=None; levels=[]
    for level in range(14):
        N=2**level
        if circle:
            edge=np.maximum(0,abs(2*x+1-N)-1)
            x=x[(edge*edge).sum(1)<=N*N]
        future=[]
        for y in np.array_split(x,max(1,(len(x)+511)//512)):
            if not len(y): continue
            c=I(center)+I(halfwidth)*(I(2*y+1)/N-1)
            hw=I(np.full(c.l.shape,halfwidth))/N
            visits+=len(y)
            try: lower=lower_stretch(c,hw,prepared,raw_derivative,sf)
            except ArithmeticError:lower=np.zeros(len(y))
            good=lower>required
            if good.any():
                v=float(np.min(lower[good]));worst=v if worst is None else min(worst,v)
            leaves+=int(good.sum());future.append(y[~good])
        x=np.vstack(future) if future else np.empty((0,2),dtype=np.int64)
        levels.append([level,len(x)]);print('material derivative remainder',center.tolist(),levels[-1],flush=True)
        if not len(x) or level==13 or len(x)>45000: break
        x=np.vstack([2*x+[a,b] for a in (0,1) for b in (0,1)])
    return dict(visits=visits,leaves=leaves,open=len(x),levels=levels,accepted_lower=worst,required_upper=required)


def derivative_budget(row):
    c=[arb(int(x))/SCALE for x in row]
    horizontal=(c[0]**2+c[1]**2).sqrt()+arb(21)/100*(c[2]**2+c[3]**2).sqrt()
    S=max(abs(c[6]),abs(c[8]))+abs(c[7])/2
    axial=(c[4]**2+c[5]**2).sqrt()+arb(573)/1000*S
    return (horizontal**2+axial**2).sqrt().upper()


def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    B,mixed,saved=actual_parent(p)
    broad=json.loads((p/'common_material_world_field_with_time_rotations_selected_from_the_complete_torus_stresses.json').read_text())
    stream=np.load(p/'true_global_common_field_coefficients_and_whole_stress_rotation_paths.npz')
    base=json.loads((p/'focused_true_initial_area_curvature_and_diameter_payments_of_the_full_torus_step.json').read_text())
    if not B.diameter_equal or int(saved['denominator'])!=SCALE or broad['raw_parent']!=digest(B.K) or not np.array_equal(stream['parent_disks'],saved['selected']):
        raise ArithmeticError('actual mixed world binding')
    c=saved['selected']; idx=broad['physically_selected']; fourier=stream['ticks'][idx]
    den=int(stream['denominator'])
    if den!=2**32 or not np.all(np.isfinite(fourier)):raise ArithmeticError('Fourier denominator')
    D=sum(sum((arb(int(y))/den)**2 for y in row).sqrt() for row in fourier)
    # Each Fourier mode has amplitude <=1 and gradient norm <=1 by its analytic 1/(1+.075|k|^2) normalization.
    add=D.upper();maximum=(max(displacement(v) for v in c)+add).upper()
    if not maximum<arb(1)/8:raise ArithmeticError('initial displacement exceeds the short-chord range')
    prep,anchors,radius,beta=spatial_layers(B)
    layers=[(a,S,jet_splines(S),A) for a,S,A in prep];prepared=(layers,anchors,radius,beta)
    K=B.K[0];world=Spline(I(K)/DEN);deriv=jet_splines(world)
    maps=B.g['maps'];mc=tick_array(maps['centers'][0]);md=int(maps['denominator'])
    bn=sum((arb(int(v))/md)**2 for v in mc).sqrt()
    R=arb(3).sqrt()*arb(int(abs(K).max()))/DEN
    s0=arb(B.proof['physical_s0'][0]).lower()
    if not bn*R<1 or not arb(base['true_initial_raw_diameter_lower'])*s0>arb(5)/2:raise ArithmeticError('pole or certified-base radius')
    sf=np.nextafter(float((s0/(1+bn*R)**2).lower()),-np.inf)
    pays={};uniform=uniform_raw_bound(prepared,deriv,sf);floor=uniform['raw_times_shear_lower']
    def prove(region,center,hw,required,circle):
        if floor>required:
            pays[region]=dict(visits=0,leaves=0,open=0,uniform_lower=floor,required_upper=required)
        else:pays[region]=verify_box(center,hw,required,prepared,deriv,sf,circle)
    def bound(x):return float(np.nextafter(float((4*x/3).upper()),np.inf))
    if fourier.any():prove('entire_initial_torus',np.array([.5,.5]),.5,bound(add),False)
    for i,patch in enumerate(B.patches):
        prove(str(i),patch.center,patch.ell,bound(derivative_budget(c[i])+add),True)
    open_cells=sum(row['open'] for row in pays.values())
    rec=dict(raw_parent=digest(B.K),mixed=mixed['selected_states'],broad=idx,physical_scale_lower=sf,
             displacement_upper=str(maximum),added_Fourier_derivative_upper=str(add),disk_bounds=[str(derivative_budget(v)) for v in c],
             registered_chart_steps=len(layers),source_initial_reach_lower='1/4',relative_differential_upper='3/4',
             per_support=pays,uniform_conorm=uniform,unresolved=open_cells,globally_immersed_and_embedded_initial_surface=(open_cells==0))
    report(o,'directed_regularity_of_the_true_single_initial_metric_after_all_selected_mixed_and_global_world_changes.json',rec)
    print('directed true first metric comparison',rec,flush=True)

if __name__=='__main__':main()
