"""Fit the actual inverse-polar mirror, then read a complete registered physical sphere."""
import hashlib
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from r938_build_a_quarter_symmetric_radial_annulus_from_both_archived_negative_smyth_rims import Rim,Surface
from r938_measure_the_full_quarter_swapped_radial_smyth_annulus_and_its_true_polar_geodesics import rings,pairs,seam,public
from r938_trace_geodesic_polar_labels_and_jacobi_fields_on_one_inverse_smyth_world import trace
from r938_solve_one_complete_physical_mirror_and_its_quarter_reverse_with_a_shared_curvature_clock import Axes
from r938_lift_the_two_quarter_reversed_mirrors_into_one_registered_physical_star import Lift,Registered


def fileid(f):
    return dict(path=f.name,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest())


def axisread(ax,d,stride):
    D,Dc,ball,ch=ax.joint(d,stride,1)
    # Hard-hard pairs for the same radius were checked separately.
    p=d['P']; n=d['n'];l=d['ell'];k=d['K']
    a,b=d['curves'][:2];drv=b-a;dist=np.linalg.norm(drv,axis=1)
    c=np.sqrt((d['v']/p)**2+1/ax.rho**2);z=np.pi*p/2
    dots=[drv[:,1]/dist,-drv[:,0]/dist]
    angles=[np.arccos(np.clip(t,-1,1)) for t in dots]
    charge=lambda q:(q-np.sin(q)-np.maximum(q-c*z/2,0)+np.sin(np.maximum(q-c*z/2,0)))/c
    return dict(L=float(d['L']),max_curvature=float(np.max(np.maximum(abs(n),abs(l)))),
        max_meridian_curvature=float(max(abs(n))),min_P=float(min(p)),max_P=float(max(p)),
        K_range=[float(min(k)),float(max(k))],max_mirror_Gauss=float(max(abs(n*l-k))),
        raw_center_slope=float(d['raw_vmid']),normalizing_integral=float(d['den']),
        min_k=float(d['initial_min_k']),scale=float(d['scale']),
        positive_island_opposite_sign=float(np.max(np.maximum(0,np.minimum(k,-n*n[::-1])))),
        max_quarter_displacement_charge=float(np.max(dist+charge(angles[0])+charge(angles[1])-z)),
        max_moving_D=float(max(D)),max_moving_center_diameter_plus_2r=float(max(Dc)),
        max_moving_ball_penetration=float(max(ball)),max_corresponding_chord_gap=float(max(ch)),
        endpoint_RZ=d['G'][[0,-1]][:,[0,2]].tolist(),end_principal=np.r_[n[0],n[-1],l[0],l[-1]].tolist())


def main():
    start=time.perf_counter_ns();cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2])
    src=Path('restored-hard-rim.npz');seed=Path('restored-star.npz')
    assert hashlib.sha256(src.read_bytes()).hexdigest()==cfg['donor_sha256']
    r=Rim(np.load(src),cfg['spectrum']);S=Surface(r,*cfg['basis'])
    ax=Axes(S,np.load(seed)['params'],cfg['axis_controls'])
    z=np.zeros(ax.n);z[-3]=-.5
    bounds=(np.r_[np.full(ax.nb,-1.5),-3.,-2.,-2.],np.r_[np.full(ax.nb,1.8),3.,2.,2.])
    history=[]
    for count,stride,step,maxeval in cfg['axis_work']:
        def res(znew):return ax.residual(znew,count,stride,step)
        base=res(z)
        sol=least_squares(res,z,bounds=bounds,x_scale='jac',loss='soft_l1',max_nfev=maxeval,
                ftol=2e-7,xtol=2e-7,diff_step=1e-5)
        z=sol.x
        d=ax.read(z,count);history.append(dict(nfev=sol.nfev,njev=sol.njev,
               initial=float(np.linalg.norm(base)),final=float(np.linalg.norm(sol.fun)),
               work_shared_radius=[float(d['raw_vmid']),float(d['den'])]))
        print('INVERSE_MIRROR_FIT',json.dumps(history[-1]),flush=True)
    dims=cfg['axis_held'];axis=[]
    for q in dims:
        d=ax.read(z,q);axis.append(axisread(ax,d,max(1,q//170)))
    np.savez_compressed(out/'complete-quarter-reversed-mirror.npz',z=z,**d)
    print('INVERSE_MIRROR_ACTUAL',json.dumps(axis),flush=True)
    if min(d['P'])<=.2 or d['initial_min_k']<=.21:
        raise ValueError('cannot develop a clipped physical mirror or use a nonpositive target')
    R=Registered(ax,d);cases=[]
    for power,amount in cfg['extensions']:
        world=Lift(ax,z,d,angular_power=power);world.assign=amount
        x=np.linspace(0,1,193);u=2*np.pi*np.arange(544)/544
        k=world.spec(world.coeff(x,None,0),len(u),0)
        m=np.sin(np.pi*x[:,None])**4*np.sin(2*u[None,:])**4
        use=k<.24
        if np.any(use):
            world.guard=float(1.04*np.max((.24-k[use])/np.maximum(m[use],1e-12)))
        held=[]
        for j,(nx,nu,nray,ntime,shift) in enumerate(cfg['held']):
            x=np.linspace(0,1,nx);g=world.geometry(x,nu,None)
            if g['min_k']<=.16:
                held.append(dict(invalid_min_k=g['min_k']));continue
            mr=x.copy();mr[1:-1]+=shift/(nx-1)
            h=R.measure(g,mr,2*nray,shift)
            h0=R.measure(g,mr,4,0.)
            rays,_,data=trace(r,g,nray,ntime,cfg['arc_limit'],shift,True)
            held.append(dict(world=public(g),full_metric=h,four_mirrors=h0,rays=rays))
            if j+1==len(cfg['held']):
                np.savez_compressed(out/('actual-rays-'+str(len(cases))+'.npz'),**data)
                X,N=rings(r,g,cfg['balls']);bb=pairs(X,N,.29)
                np.savez_compressed(out/('actual-world-cloud-'+str(len(cases))+'.npz'),X=X,N=N)
        right=world.geometry(np.array([0.,1.]),4096,None);ss=seam(r,right)
        info=dict(power=power,transverse_join_fraction=amount,positive_guard=world.guard,field_peak=world.gmax,
           min_axis_normal_radial=world.min_parametric_Nw,held=held,hard_jet_comparison=ss,
           balls=bb if 'invalid_min_k' not in held[-1] else None)
        f=out/('complete-world-'+str(len(cases))+'.npz')
        np.savez_compressed(f,angular_acceleration_spline=world.g.c,spline_knots=world.g.x,
             original_star=ax.old,axis_coeff=z,registered_time_knots=d['t'],times=np.stack([g.c for g in R.time]),
             ratios=np.stack([g.c for g in R.ratio]),angle_degree=R.K,chart_width=R.c.d,
             powers=power,guard=world.guard,assign=amount,join=world.join)
        cases.append(info);print('INVERSE_MIRROR_LIFT',json.dumps(info,allow_nan=False),flush=True)
    data=dict(scope='Finite world-coordinate physical trial, constraints and exact target refer to the displayed numerical definitions. No analytic transfer or all-point tube enclosure.',
        hard_input=fileid(src),parent_angular_seed=fileid(seed),shape_optimizations=len(history),
        repeated_donor_developments=0,repeated_star_fits=0,costs=history,axis=axis,
        chart_degree=R.K,chart_width=R.c.d,cases=cases,
        files=[fileid(f) for f in sorted(out.glob('*.npz'))],elapsed_ns=time.perf_counter_ns()-start)
    (out/'summary.json').write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
    print('INVERSE_MIRROR_WHOLE',json.dumps(data,allow_nan=False),flush=True)


if __name__=='__main__':main()
