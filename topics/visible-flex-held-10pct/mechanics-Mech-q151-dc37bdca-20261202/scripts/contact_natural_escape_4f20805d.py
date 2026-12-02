"""Natural q151 outer-skin clearance of two waist spheres along rigid x escape.

min_P min_t |P+t e_x-c| is the minimum distance to the cylinder axis. Positive
and negative half-lines retain the initial x separation when t=0 is optimal.
Finite sampling and local refinement supply witnesses, not interval certificates.
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.ndimage import minimum_filter
from scipy.optimize import minimize
from q151_geometry import Q151Geometry, INNER, OUTER


KINDS=('sphere','line','plus_x','minus_x')
SIGNS=(1,-1)


def sha(path):
    with Path(path).open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def fields(g,scale,chart,q,u,side,derivatives=False):
    q=np.atleast_1d(q).astype(float)
    u=np.atleast_1d(u).astype(float)
    X,p,v,r,s,t=np.asarray(g.jets(chart,q,u,side=side))*scale
    cross=np.cross(p,v)
    jac=np.linalg.norm(cross,axis=-1)
    n=cross/np.maximum(jac[...,None],1.e-20)
    sign=side*(-1 if chart=='shoulder' else 1)
    n*=sign
    at_pole=(q==0.) if chart=='cap' else np.zeros(len(q),dtype=bool)
    if np.any(at_pole):
        n[at_pole]=[0.,0.,side]
    if not derivatives:
        return X,n
    def dnormal(c):
        out=(sign*c-n*np.sum(n*(sign*c),axis=-1)[...,None])/np.maximum(jac[...,None],1.e-20)
        # The source cap is flat at the polar origin, including its markers.
        out[at_pole]=0.
        return out
    return X,n,p,v,dnormal(np.cross(r,v)+np.cross(p,s)),dnormal(np.cross(s,v)+np.cross(p,t))


def point(g,scale,chart,q,u,side,h):
    X,n,p,v,nq,nu=fields(g,scale,chart,[q],[u],side,True)
    return tuple(a[0,0] for a in (X+h*n/2,p+h*nq/2,v+h*nu/2,n))


def metric(P,center,kind):
    delta=np.asarray(P-center).copy()
    if kind=='line':
        delta[...,0]=0.
    elif kind=='plus_x':
        delta[...,0]=np.maximum(delta[...,0],0.)
    elif kind=='minus_x':
        delta[...,0]=np.minimum(delta[...,0],0.)
    return delta


def true_gap(v,radius):
    dist=np.linalg.norm(v,axis=-1)
    return (np.einsum('...i,...i->...',v,v)-radius**2)/(dist+radius)


def meridian(g,chart,n,factor):
    end=g.L if chart=='shoulder' else g.R
    coarse=np.linspace(0,end,n*factor+1)
    if chart=='shoulder':
        knots=np.asarray(g.data['knots'])
        knots=knots[(knots>=0.)&(knots<=end)]
        knots=np.unique(np.r_[0.,knots,end])
        source=np.concatenate([knots[:-1]+(knots[1:]-knots[:-1])*i/factor for i in range(factor)])
    else:
        source=np.array([INNER,OUTER])
    return np.unique(np.clip(np.r_[coarse,source,end],0.,end))


def batch_skin(g,scale,chart,side,q,u):
    X=np.empty((len(q),len(u),3))
    n=np.empty_like(X)
    for start in range(0,len(q),24):
        ix=slice(start,start+24)
        X[ix],n[ix]=fields(g,scale,chart,q[ix],u,side)
    return X,n


def search(g,scale,hs,centers,R,nr,nt,factor,window,budget):
    u=np.arange(nt*factor)*2*np.pi/(nt*factor)
    groups={(h,p,k):dict(sample=np.inf,seeds=[],chart_mins={},candidates=0)
            for h in hs for p in range(2) for k in KINDS}
    grids={}
    max_radius={h:0. for h in hs}
    for chart in ('shoulder','cap'):
        q=meridian(g,chart,nr,factor)
        grids[chart]=[len(q),len(u)]
        for side in SIGNS:
            X,n=batch_skin(g,scale,chart,side,q,u)
            for h in hs:
                P=X+h*n/2
                max_radius[h]=max(max_radius[h],float(np.max(np.hypot(P[...,0],P[...,1]))))
                for pi,c in enumerate(centers[h]):
                    for kind in KINDS:
                        rec=groups[h,pi,kind]
                        dist=true_gap(metric(P,c,kind),R)
                        value=float(dist.min())
                        rec['sample']=min(value,rec['sample'])
                        rec['chart_mins'][f'{chart}_{side}']=value
                        # A known equator tangent gives a zero-gap sample.
                        # Track all local candidates within the chosen mm window.
                        neighborhood=minimum_filter(dist,size=3,mode=('nearest','wrap'))
                        candidates=(dist<=neighborhood+2.e-13)&(dist<=window)
                        if chart=='cap' and q[0]==0.:
                            candidates[0,1:]=False
                        ii,jj=np.nonzero(candidates)
                        rec['candidates']+=len(ii)
                        for i,j in zip(ii,jj):
                            rec['seeds'].append((float(dist[i,j]),chart,side,float(q[i]),float(u[j])))
    result={}
    for (h,pi,kind),rec in groups.items():
        c=centers[h][pi]
        # Include the known tangent on both equatorial charts even if roundoff
        # changes its discrete minimum classification.
        angle=(.5 if pi==0 else 1.5)*np.pi
        seeds=sorted(set(rec['seeds']))
        forced=[(0.,'shoulder',side,0.,angle) for side in SIGNS]
        best=None
        abnormal=0
        unverified=0
        for _,chart,side,q,u0 in [*seeds[:budget],*forced]:
            end=g.L if chart=='shoulder' else g.R
            def evaluate(z):
                P,p,v,_=point(g,scale,chart,z[0],z[1],side,h)
                d=metric(P,c,kind)
                return ((d@d-R*R)/(2*R),np.array([d@p,d@v])/R)
            opt=minimize(evaluate,[q,u0],jac=True,method='L-BFGS-B',bounds=[(0.,end),(None,None)],
                         options=dict(gtol=1.e-9,ftol=2.e-15,maxiter=100,maxls=35))
            if not opt.success:
                abnormal+=1
            for z,refined in ((np.array([q,u0]),False),(opt.x,True)):
                P,p,v,_=point(g,scale,chart,z[0],z[1],side,h)
                d=metric(P,c,kind)
                gap=float(true_gap(d,R))
                grad=np.array([d@p,d@v])/R
                if z[0]<=1.e-12:
                    grad[0]=min(grad[0],0.)
                if z[0]>=end-1.e-12:
                    grad[0]=max(grad[0],0.)
                error=float(np.max(abs(grad)))
                if refined and (not np.isfinite(error) or error>1.e-6):
                    unverified+=1
                shift=float(d[0]-(P[0]-c[0]))
                key=(gap,error)
                if best is None or key<best[0]:
                    best=(key,dict(clearance_mm=gap,chart=chart,side=side,q=float(z[0]),
                          u_rad=float(z[1]%(2*np.pi)),surface_point_mm=P.tolist(),optimal_x_shift_mm=shift,
                          projected_objective_gradient_inf=error,refined_endpoint=refined,
                          optimizer_success=bool(opt.success),optimizer_message=str(opt.message)))
        result[h,pi,kind]=dict(sampled_clearance_mm=rec['sample'],chart_sample_minima_mm=rec['chart_mins'],
                                local_grid_candidates=rec['candidates'],unrefined_candidate_count=max(0,len(seeds)-budget),
                                abnormal_optimizations=abnormal,unverified_endpoint_gradients=unverified,
                                endpoint_projected_gradient_tolerance=1.e-6,best=best[1])
    return grids,result,max_radius


def contact_curvature(g,scale,h,c,R,pi):
    u0=(.5 if pi==0 else 1.5)*np.pi
    P,p,v,n=point(g,scale,'shoulder',0.,u0,1,h)
    qsc=np.linalg.norm(p)
    usc=np.linalg.norm(v)
    def grad(z,kind):
        s,arc,dx=z
        side=1 if s>=0. else -1
        y,pq,pu,_=point(g,scale,'shoulder',abs(s)/qsc,u0+arc/usc,side,h)
        y=y+np.array([dx,0.,0.])
        vec=metric(y,c,kind)
        e=vec/np.linalg.norm(vec)
        return np.array([side*(e@pq)/qsc,(e@pu)/usc,e[0]])
    levels=[]
    for ds in (.08,.04,.02):
        matrices={}
        for kind in ('sphere','line'):
            A=np.column_stack([(grad(ds*a,kind)-grad(-ds*a,kind))/(2*ds) for a in np.eye(3)])
            matrices[kind]=(A+A.T)/2
        H=matrices['sphere']
        ev=np.linalg.eigvalsh(H[:2,:2])
        local=float(H[2,2]-H[2,:2]@np.linalg.solve(H[:2,:2],H[:2,2])) if ev[0]>1.e-9 else None
        vp=point(g,scale,'shoulder',0.,u0+ds/usc,1,h)[2]
        vm=point(g,scale,'shoulder',0.,u0-ds/usc,1,h)[2]
        curvature=float(-n@(vp-vm)/(2*ds*usc))
        rho=1/curvature if curvature>0 else None
        levels.append(dict(step_mm=ds,sphere_gap_H_per_mm=H.tolist(),
                           projected_cylinder_gap_material_H_per_mm=matrices['line'][:2,:2].tolist(),
                           material_sphere_gap_curvature_eigen_per_mm=ev.tolist(),
                           local_closest_sphere_distance_x_curvature_per_mm=local,
                           waist_section_outward_convex_curvature_per_mm=curvature,
                           waist_section_convex_radius_mm=rho,
                           osculating_circle_prediction_per_mm=None if rho is None else float(1/(rho+np.linalg.norm(P-c)))))
    values=[q['local_closest_sphere_distance_x_curvature_per_mm'] for q in levels[-2:]]
    delta=None if any(a is None for a in values) else abs(values[1]-values[0])
    rel=None if delta is None or max(abs(a) for a in values)<=1.e-8 else delta/max(abs(a) for a in values)
    return dict(adjacent_closest_curvature_abs_change_per_mm=delta,adjacent_closest_curvature_relative_change=rel,
                contact_point_mm=P.tolist(),outward_normal=n.tolist(),direct_gap_gradient=grad(np.zeros(3),'sphere').tolist(),axis_x_tangent_alignment=float(abs(v[0])/usc),
                initial_sphere_clearance_mm=float(true_gap(P-c,R)),curvature_levels=levels)


def json_scalar(value):
    if isinstance(value,np.ndarray):
        return value.tolist()
    if isinstance(value,np.generic):
        return value.item()
    raise TypeError(f'unexpected result type {type(value).__name__}')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--thicknesses',default='.2,.4,.6,.8')
    p.add_argument('--height-mm',type=float,default=150.)
    p.add_argument('--radius-mm',type=float,default=10.)
    p.add_argument('--nr',type=int,default=32,help='base uniform panels plus every source shoulder spline span')
    p.add_argument('--nt',type=int,default=128)
    p.add_argument('--factors',default='1,2',help='increasing integer spatial refinement multipliers')
    p.add_argument('--candidate-window-mm',type=float,default=.5)
    p.add_argument('--candidate-budget',type=int,default=48)
    p.add_argument('--zero-floor-mm',type=float,default=1.e-7)
    a=p.parse_args()
    hs=[float(s) for s in a.thicknesses.split(',')]
    factors=[int(s) for s in a.factors.split(',')]
    if (min(hs+[a.height_mm,a.radius_mm,a.zero_floor_mm,a.candidate_window_mm])<=0 or
        min(a.nr,a.nt,a.candidate_budget)<1 or a.nt%4 or len(factors)<2 or
        factors!=sorted(set(factors)) or factors[0]<1 or
        any(f2!=2*f1 for f1,f2 in zip(factors,factors[1:]))):
        p.error('positive parameters, quadrantal angular grid, and at least one adjacent resolution doubling required')
    g=Q151Geometry.from_cache(a.cache)
    scale=a.height_mm/g.height
    centers={}
    for h in hs:
        centers[h]=np.array([point(g,scale,'shoulder',0.,u,1,h)[0]
                             for u in (.5*np.pi,1.5*np.pi)])
        centers[h][:,1]+=np.array(SIGNS)*a.radius_mm
    here=Path(__file__).resolve().parent
    cached=('15391484434/tensor.npz','15391678210/cap-field.npz','joined/cartesian-cap-basis.npz')
    out=dict(scope='finite global material sampling and local minimization on the actual natural q151 outer skin',
             height_mm=a.height_mm,sphere_radius_mm=a.radius_mm,scale_mm_per_model_unit=scale,
             source_sha256={str(f):sha(f) for f in [Path(__file__),here/'q151_geometry.py']},
             input_sha256={name:sha(a.cache/name) for name in cached},zero_floor_mm=a.zero_floor_mm,
             candidate_window_mm=a.candidate_window_mm,candidate_budget=a.candidate_budget,
             refinement_factors=factors,base_uniform_radial_panels=a.nr,base_angular_nodes=a.nt,thicknesses=[])
    answers=[]
    grids=[]
    radii=[]
    for factor in factors:
        grid,res,rmax=search(g,scale,hs,centers,a.radius_mm,a.nr,a.nt,factor,
                             a.candidate_window_mm,a.candidate_budget)
        answers.append(res)
        grids.append(grid)
        radii.append(rmax)
    out['tensor_grid_sizes_by_level']=grids
    for h in hs:
        entry=dict(thickness_mm=h,centers_mm=centers[h].tolist(),pads=[],
                   sampled_max_xy_radius_mm=[r[h] for r in radii])
        far=float(10*np.ceil((radii[-1][h]+
                               max(abs(centers[h][:,0]))+a.radius_mm+20)/10))
        entry['test_far_translation_mm']=far
        entry['sampled_far_rotation_clearance_lower_bound_mm']=float(
            far-radii[-1][h]-max(abs(centers[h][:,0]))-a.radius_mm)
        eligibility=[]
        for pi,center in enumerate(centers[h]):
            result={}
            for kind in KINDS:
                levels=[r[h,pi,kind] for r in answers]
                gaps=[r['best']['clearance_mm'] for r in levels]
                adjacent=abs(gaps[-1]-gaps[-2])
                near=max(abs(gaps[-1]),abs(gaps[-2]))<=a.zero_floor_mm
                rel=None if near else adjacent/max(abs(gaps[-1]),abs(gaps[-2]))
                witness=gaps[-1]<-a.zero_floor_mm
                budget_ok=all(v['unrefined_candidate_count']==0 for v in levels[-2:])
                kkt_ok=all(v['unverified_endpoint_gradients']==0 for v in levels[-2:])
                status=('interior_overlap_witness' if witness else
                        'no_overlap_resolved_at_tangency' if near and budget_ok and kkt_ok else 'inconclusive')
                result[kind]=dict(levels=levels,adjacent_abs_change_mm=adjacent,
                         adjacent_relative_change=rel,zero_comparison_uses_absolute_floor=bool(near),
                         adjacent_magnitude_pass=bool(adjacent<=a.zero_floor_mm if near else rel<=.02),
                         all_eligible_candidates_refined=budget_ok,all_endpoint_KKT_checks_pass=kkt_ok,status=status)
                if kind=='line':
                    eligibility.append(status=='no_overlap_resolved_at_tangency' and adjacent<=a.zero_floor_mm)
            entry['pads'].append(dict(sign=SIGNS[pi],distances=result,local_equator=
                contact_curvature(g,scale,h,center,a.radius_mm,pi)))
        entry['horizontal_line_escape_numerically_clear']=all(eligibility)
        out['thicknesses'].append(entry)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(out,indent=2,allow_nan=False,default=json_scalar)+'\n')
    for row in out['thicknesses']:
        print(row['thickness_mm'],[[p['distances'][k]['levels'][-1]['best']['clearance_mm']
                                   for k in KINDS] for p in row['pads']],flush=True)


if __name__=='__main__':
    main()
