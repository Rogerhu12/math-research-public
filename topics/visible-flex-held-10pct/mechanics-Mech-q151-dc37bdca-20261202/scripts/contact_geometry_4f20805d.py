"""Net and local waist indentation on stored equilibria; no equilibrium re-solve."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import numpy as np
from contact_readback_4f20805d import model_class
from phase_enrichment_4f20805d import phase_angles, sampler_audit
from contact_waist_4f20805d import rotate_z,skin
from koiter import forms,surface_fields
from q151_ritz import L


def clipped_patch(points, gap):
    """Integrate positive linear gap on reference triangles, using both diagonals."""
    if gap.shape != points.shape[:2] or points.shape[-1] != 3:
        raise ValueError('gap and natural positions must share a tensor grid')
    vertices = (points[:-1,:-1], points[1:,:-1], points[:-1,1:], points[1:,1:])
    heights = (gap[:-1,:-1], gap[1:,:-1], gap[:-1,1:], gap[1:,1:])
    splits = (((0,1,3),(0,3,2)), ((0,1,2),(1,3,2)))
    areas, integrals = [], []
    for triangles in splits:
        area = integral = 0.
        for indices in triangles:
            p,q,r = (vertices[i] for i in indices)
            weight = .5*np.linalg.norm(np.cross(q-p,r-p),axis=-1)
            lo,mid,hi = np.sort(np.stack([heights[i] for i in indices]),axis=0)
            fraction = np.zeros_like(weight)
            positive_mean = np.zeros_like(weight)
            full = (lo>=0) & (hi>0)
            fraction[full] = 1.
            positive_mean[full] = (lo[full]+mid[full]+hi[full])/3
            one = (mid<=0) & (hi>0) & ~full
            fraction[one] = hi[one]**2/((hi[one]-lo[one])*(hi[one]-mid[one]))
            positive_mean[one] = fraction[one]*hi[one]/3
            two = (lo<0) & (mid>0)
            negative = lo[two]**2/((mid[two]-lo[two])*(hi[two]-lo[two]))
            fraction[two] = 1-negative
            positive_mean[two] = (lo[two]+mid[two]+hi[two]-negative*lo[two])/3
            area += float(np.sum(weight*fraction))
            integral += float(np.sum(weight*positive_mean))
        areas.append(area)
        integrals.append(integral)
    return dict(clipped_reference_area_mm2=float(np.mean(areas)),
                area_diagonal_spread_mm2=abs(areas[0]-areas[1]),
                positive_gap_integral_mm3=float(np.mean(integrals)),
                integral_diagonal_spread_mm3=abs(integrals[0]-integrals[1]),
                positive_gap_on_window_boundary=bool(np.max(np.r_[gap[0],gap[-1],gap[:,0],gap[:,-1]])>0))


def local_gap_peak(sh,x,theta,center,radius,v,u,gap):
    """Refine the best sampled waist site on the continuous exterior field."""
    from scipy.optimize import minimize
    i,j = np.unravel_index(np.argmax(gap),gap.shape)
    origin = np.array([v[i],u[j]])
    step = np.array([v[1]-v[0],u[1]-u[0]])
    lower = np.maximum((np.array([v[0],u[0]])-origin)/step,-2.)
    upper = np.minimum((np.array([v[-1],u[-1]])-origin)/step,2.)
    def distance(s):
        vv,uu = origin+step*s
        side = 1 if vv>=0 else -1
        y = sh.sample('shoulder',[abs(vv)],[uu],side).jets(x)[:,0,0,:]
        X,p,q,pp,pq,qq = y
        cross = np.cross(p,q)
        jac = np.linalg.norm(cross)
        n = cross/jac
        dn = np.stack((np.cross(pp,q)+np.cross(p,pq),np.cross(pq,q)+np.cross(p,qq)))
        dn = (dn-(dn@n)[:,None]*n)/jac
        offset = -side*sh.h/2
        surface = rotate_z(X+offset*n,theta)
        tangents = np.stack((side*(p+offset*dn[0]),q+offset*dn[1]))
        delta = surface-center
        dist = np.linalg.norm(delta)
        grad = (rotate_z(tangents,theta)@delta)*step/max(dist,1e-16)
        return float(dist),grad
    opt = minimize(distance,np.zeros(2),jac=True,method='L-BFGS-B',
                   bounds=list(zip(lower,upper)),
                   options={'ftol':2e-15,'gtol':1e-10,'maxiter':25,'maxls':30})
    point=opt.x.copy()
    fallback=None
    if not opt.success and np.min(np.r_[point-lower,upper-point])>.03:
        def curvature(z,h):
            eye=np.eye(2)
            H=np.column_stack([(distance(z+h*e)[1]-distance(z-h*e)[1])/(2*h) for e in eye])
            return (H+H.T)/2
        for _ in range(4):
            val,g=distance(point)
            H=curvature(point,.02)
            if np.linalg.eigvalsh(H)[0]<=0:
                break
            delta=np.linalg.solve(H,g)
            proposal=point-delta
            if np.max(abs(delta))>.5 or np.min(np.r_[proposal-lower,upper-proposal])<=.03:
                break
            newval,newg=distance(proposal)
            if newval>val+1e-11 or np.linalg.norm(newg)>np.linalg.norm(g)+1e-12:
                break
            point=proposal
            if np.max(abs(delta))<=1e-6:
                break
        H,Hhalf=curvature(point,.02),curvature(point,.01)
        eig=np.linalg.eigvalsh(Hhalf); spread=float(np.linalg.norm(Hhalf-H,2))
        val,g=distance(point)
        correction=(float(np.max(abs(np.linalg.solve(Hhalf,g)))) if eig[0]>0 else None)
        verified=bool(eig[0]>0 and spread<=.05*eig[0] and correction is not None and correction<=1e-5 and val<=opt.fun+1e-11)
        fallback=dict(verified=verified,gradient_inf=float(np.max(abs(g))),curvature_eigenvalues=eig.tolist(),
                      curvature_halfstep_spread=spread,newton_correction_in_cells=correction)
        if not verified:
            point=opt.x.copy()
    trial=float(radius-distance(point)[0]); value=max(float(gap[i,j]),trial)
    vv,uu=(origin+step*point) if trial>=gap[i,j] else origin
    success=bool(opt.success or fallback and fallback['verified'])
    return dict(sampled_peak_gap_mm=float(gap[i,j]),refined_peak_gap_mm=value,
                refined_peak_overlap_mm=max(0.,value),
                refined_peak_material=dict(side=1 if vv>=0 else -1,q=float(abs(vv)),u=float(uu%(2*np.pi))),
                peak_optimizer_success=success,peak_primary_optimizer_success=bool(opt.success),
                peak_optimizer_message=str(opt.message),gradient_newton_fallback=fallback,
                peak_hits_search_edge=bool(np.any(np.isclose(point,lower,atol=1e-5)) or
                                           np.any(np.isclose(point,upper,atol=1e-5))))


def nearest_waist(sh,x,theta,center,radius):
    """Find a material search seed when the solver reported no positive node."""
    u = np.arange(max(96,sh.grid.nt))*2*np.pi/max(96,sh.grid.nt)
    q = np.linspace(0.,min(.4,L),9)
    best = None
    for side in (1,-1):
        f = sh.sample('shoulder',q,u,side)
        lab = rotate_z(skin(f.jets(x),-side,sh.h)[0],theta)
        gap = radius-np.linalg.norm(lab-center,axis=-1)
        i,j = np.unravel_index(np.argmax(gap),gap.shape)
        if best is None or gap[i,j]>best[0]:
            best = (float(gap[i,j]),dict(chart='shoulder',side=side,q=float(q[i]),u=float(u[j])))
    return best


def profile(sh,x,row,centers,radius,finger,n,lines,penalty=None,pad_index=None):
    theta=np.deg2rad(row['theta_deg'])
    mat=finger.get('peak_material')
    had_active_nodes=mat is not None
    if mat is None:
        if pad_index is None:
            return dict(status='no_active_solver_node_without_pad_index')
        seed_gap,mat=nearest_waist(sh,x,theta,centers[pad_index],radius)
        # A finite window can detect a missed sub-cell patch at contact onset.
        scale=max(1.,np.sqrt(2*radius*max(0.,seed_gap)))
    else:
        scale=np.sqrt(finger['active_area_mm2']/np.pi)
    if mat['chart']!='shoulder':
        return dict(status='peak_outside_shoulder',material=mat)
    a=scale
    q0,u0,v0=mat['q'],mat['u'],mat['side']*mat['q']
    alpha=np.deg2rad(row['fitted_alpha_mod180_deg'])
    probe=sh.sample('shoulder',[q0],[u0],mat['side'])
    geom=sh._geom
    sf=sh.scale*150/geom.height
    ref0=np.asarray(geom.jets('shoulder',[q0],[u0],alpha=alpha,side=mat['side']))*sf
    p,b=mat['side']*ref0[1,0,0],ref0[2,0,0]
    length=np.linalg.norm(p)
    e1=p/length
    shear=b@e1
    trans=np.linalg.norm(b-shear*e1)
    du=6*a/trans
    dv=(6*a+abs(shear)*du)/length
    signed_q=v0+np.linspace(-dv,dv,2*n+1)
    u=u0+np.linspace(-du,du,2*n+1)
    if abs(signed_q).max()>L:
        return dict(status='probe_crosses_shoulder_cap_seam',material=mat)
    actual=probe.jets(x)
    base,n0,_,_=skin(ref0,-mat['side'],sh.h)
    now=skin(actual,-mat['side'],sh.h)[0]
    center=float((base[0,0]-now[0,0])@(-mat['side']*n0[0,0]))
    ref_center=base[0,0]
    normal_center=-mat['side']*n0[0,0]
    if pad_index is None:
        pad_index=int(np.argmin(np.linalg.norm(centers-rotate_z(now[0,0],theta),axis=-1)))
    natural_points=np.empty((len(signed_q),len(u),3))
    pad_gap=np.empty(natural_points.shape[:2])
    fields=[]
    for side,mask in ((1,signed_q>=0),(-1,signed_q<0)):
        if not mask.any():
            continue
        v=signed_q[mask]
        q=abs(v)
        f=sh.sample('shoulder',q,u,side)
        jets=f.jets(x)
        ref=np.asarray(geom.jets('shoulder',q,u,alpha=alpha,side=side))*sf
        base,nf,_,_=skin(ref,-side,sh.h)
        now=skin(jets,-side,sh.h)[0]
        signed=np.sum((base-now)*(-side*nf),axis=-1)
        lab=rotate_z(now,theta)
        natural_points[mask]=f.grid.y0[0]
        pad_gap[mask]=radius-np.linalg.norm(lab-centers[pad_index],axis=-1)
        clear=np.ones(signed.shape,dtype=bool)
        for c in centers:
            clear &= np.linalg.norm(lab-c,axis=-1)>=radius
        reflab=rotate_z(base,theta)
        for j,k,kind,arc in ([(j,n,'q',length*(v[j]-v0)) for j in range(len(q))]+
                            [(j,k,'u',np.linalg.norm(b)*(u[k]-u0))
                             for j in np.flatnonzero(abs(v-v0)<1e-12) for k in range(len(u))]):
            lines.append((kind,float(arc),int(side),float(q[j]),float(u[k]),
                          *lab[j,k],*reflab[j,k],float((now[j,k]-ref_center)@normal_center),
                          float((base[j,k]-ref_center)@normal_center),float(signed[j,k]),not clear[j,k]))
        X=(length*(v-v0)[:,None]+shear*(u-u0)[None,:])/a
        Y=np.broadcast_to(trans*(u-u0)[None,:]/a,X.shape)
        rr=np.hypot(X,Y)
        A0,B0,_,_=forms(f.grid.y0,orientation=-side)
        A,B,_,_=forms(jets,orientation=-side)
        ep,_=surface_fields(A,B,A0,B0,h=sh.h)
        fields.append(np.column_stack((X.ravel(),Y.ravel(),rr.ravel(),signed.ravel(),
                                       clear.ravel(),ep.reshape(-1,4))))
    v=np.vstack(fields)
    X,Y,r,y,clear=v[:,:5].T
    near=r<=2
    strain=v[near,5:].reshape(-1,2,2)
    out=dict(status='ok',material=mat,equivalent_contact_radius_mm=float(np.sqrt(finger['active_area_mm2']/np.pi)),
             readback_length_scale_mm=float(a),seed_from_solver_contact=had_active_nodes,
             signed_inward_vs_fitted_family_mm=center,patch_and_collar_surface_abs=float(abs(strain).max()),
             patch_and_collar_exterior_abs=float(abs(strain[:,0]).max()),
             patch_and_collar_interior_abs=float(abs(strain[:,1]).max()),annuli=[])
    boundary=clipped_patch(natural_points,pad_gap)
    boundary.update(local_gap_peak(sh,x,theta,centers[pad_index],radius,signed_q,u,pad_gap))
    boundary['solver_node_area_mm2']=finger['active_area_mm2']
    boundary['solver_node_peak_overlap_mm']=finger['peak_overlap_mm']
    if penalty is not None:
        boundary['implied_pressure_normal_force_N']=penalty*boundary['positive_gap_integral_mm3']
        boundary['solver_pressure_normal_force_N']=finger['pressure_normal_force_N']
        boundary['normal_force_difference_N']=boundary['implied_pressure_normal_force_N']-finger['pressure_normal_force_N']
    out['local_contact_geometry']=boundary
    for low,high in ((2.,4.),(3.,6.)):
        keep=(low<=r)&(r<=high)&(clear>0)
        xx,yy=X[keep],Y[keep]
        D=np.column_stack((np.ones_like(xx),xx,yy,xx**2,xx*yy,yy**2))
        c,_,rank,_=np.linalg.lstsq(D,y[keep],rcond=None)
        if rank<6:
            out['annuli'].append(dict(inner=low,outer=high,status='insufficient_uncontacted_annulus'))
            continue
        out['annuli'].append(dict(inner=low,outer=high,status='ok',uncontacted_nodes=int(keep.sum()),
                                 predicted_center_inward_mm=float(c[0]),excess_local_inward_mm=float(center-c[0]),
                                 fit_rms_mm=float(np.sqrt(np.mean((D@c-y[keep])**2)))))
    return out


def section_files(directory,sh,x,row,centers,radius,lines):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.patches import Circle
    theta=np.deg2rad(row['theta_deg'])
    alpha=np.deg2rad(row['fitted_alpha_mod180_deg'])
    u=np.linspace(0.,2*np.pi,257)
    ring=sh.sample('shoulder',[0.],u,1)
    geom=sh._geom
    ref=np.asarray(geom.jets('shoulder',[0.],u,alpha=alpha,side=1))*sh.scale*150/geom.height
    curxy=rotate_z(skin(ring.jets(x),-1,sh.h)[0][0],theta)
    fitxy=rotate_z(skin(ref,-1,sh.h)[0][0],theta)
    prefix=directory/f"state-{row['index']:03d}"
    header=('finger','section','signed_distance_mm','side','q','u_rad','actual_x_mm','actual_y_mm',
            'actual_z_mm','fit_x_mm','fit_y_mm','fit_z_mm','actual_normal_height_mm',
            'fit_normal_height_mm','signed_inward_mm','active')
    with prefix.with_suffix('.csv').open('w',newline='') as f:
        writer=csv.writer(f);writer.writerow(header)
        for k,ang in enumerate(u):
            writer.writerow(['','equator','',1,0,f'{ang:.8g}',*[f'{t:.8g}' for t in (*curxy[k],*fitxy[k])],'','','',''])
        for i,series in enumerate(lines):
            for record in series:
                writer.writerow([i+1,*[(f'{z:.8g}' if isinstance(z,(float,np.floating)) else int(z) if isinstance(z,np.bool_) else z) for z in record]])
    fig,axs=plt.subplots(1,3,figsize=(12,3.8),layout='constrained')
    a=axs[0]
    a.plot(*curxy[:,:2].T,color='#155c83',label='Equilibrium')
    a.plot(*fitxy[:,:2].T,'--',color='#a34b22',label='Fitted family')
    for c in centers:a.add_patch(Circle(c[:2],radius,fill=False,color='.45',lw=.9))
    a.set(xlabel='Laboratory x (mm)',ylabel='Laboratory y (mm)',aspect='equal',title='Exterior equator')
    a.autoscale_view();a.legend(fontsize=8)
    for j,(kind,title) in enumerate((('q','Meridian through pressure peak'),('u','Latitude through pressure peak'))):
        ax=axs[j+1]
        for i,series in enumerate(lines):
            selected=sorted([p for p in series if p[0]==kind],key=lambda p:p[1])
            if not selected:continue
            dist=[p[1] for p in selected]
            style='-' if i==0 else ':'
            ax.plot(dist,[p[11] for p in selected],style,color='#155c83',label=f'Equilibrium, pad {i+1}')
            ax.plot(dist,[p[12] for p in selected],style,color='#a34b22',label=f'Family, pad {i+1}')
            if i==0:
                ax.scatter([p[1] for p in selected if p[14]],[p[11] for p in selected if p[14]],s=7,color='#155c83')
        ax.set(title=title,xlabel='Tangent-plane distance (mm)',ylabel='Normal height (mm)')
        ax.legend(fontsize=7);ax.grid(alpha=.2)
    fig.suptitle(f"Drive {row['theta_deg']:g} deg, {row['direction']} sweep")
    fig.savefig(prefix.with_suffix('.png'),dpi=145)
    plt.close(fig)


def main():
    script_sha=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',required=True);p.add_argument('--cycle',type=Path,required=True)
    p.add_argument('--states',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    p.add_argument('--frozen-free-shell',type=Path,help='exact producer FreeShell source for archived coefficients')
    p.add_argument('--grid-dir');p.add_argument('--sections',type=Path)
    p.add_argument('--n',type=int,default=24)
    selection=p.add_mutually_exclusive_group()
    selection.add_argument('--indices')
    selection.add_argument('--all-states',action='store_true')
    args=p.parse_args()
    if args.n<3:
        p.error('--n must be at least 3')
    data=json.loads(args.cycle.read_text());c=data['parameters']
    scriptdir=Path(__file__).resolve().parent
    FreeShell,replay_model=model_class(data,scriptdir,args.frozen_free_shell)
    family_step=float(c.get('family_step_deg',15.))
    sh=FreeShell(args.cache,c['nr'],c['nt'],c['K'],c['M'],c['h'],
                 angles=phase_angles(family_step),grid_dir=args.grid_dir)
    if sh.size!=data['n_shell_dofs']:
        raise ValueError('Producer and evaluator coefficient counts differ')
    phase_map=sampler_audit(sh)
    if 'raw_angles_deg' in data and list(sh.angles)!=data['raw_angles_deg']:
        raise ValueError('Saved family enrichment list differs')
    rows=data['states']
    if args.all_states:ids=range(len(rows))
    elif args.indices:ids=list(map(int,args.indices.split(',')))
    else:
        ids={int(np.argmax([r['total_potential_J'] for r in rows])),
             int(np.argmax([abs(r['drive_torque_Nm']) for r in rows])),
             int(np.argmax([r['surface_abs'] for r in rows])),
             int(np.argmin([r['projected_amplitude_ratio'] for r in rows]))}
        for degrees in (45.,90.):
            ids.update(np.flatnonzero(np.isclose([r['theta_deg'] for r in rows],degrees)).tolist())
        ids=sorted(ids)
    out=[]
    if args.sections:args.sections.mkdir(exist_ok=True,parents=True)
    with np.load(args.states,allow_pickle=False) as states:
        if states['x'].shape!=(len(rows),sh.size):
            raise ValueError('Saved coefficient count differs')
        if 'metadata' in states:
            meta=json.loads(states['metadata'].item())
            if meta['parameters']!=data['parameters'] or meta['model_source_sha256']!=data['model_source_sha256']:
                raise ValueError('Coefficient archive and JSON identity differ')
        for i in ids:
            row=rows[i]
            if not np.isclose(states['theta_deg'][i],row['theta_deg']):raise ValueError('coefficient and JSON phases differ')
            centers=np.array(data['rest_centers_mm'])
            centers[:,1]+=np.array([1.,-1.])*states['d'][i]
            lines=[[],[]]
            out.append(dict(index=i,theta_deg=row['theta_deg'],direction=row['direction'],
                            fingers=[profile(sh,states['x'][i],row,centers,c['radius'],f,args.n,lines[j],c['penalty'],j)
                                     for j,f in enumerate(row['fingers'])]))
            if args.sections:section_files(args.sections,sh,states['x'][i],row,centers,c['radius'],lines)
    provenance={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in (args.cycle,args.states)}
    provenance[str(Path(__file__))]=script_sha
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(dict(parameters=c,recorded_model_source_sha256=data['model_source_sha256'],replay_model_source_sha256=replay_model,independent_phase_basis=phase_map,raw_angles_deg=list(sh.angles),input_and_script_sha256=provenance,
                                       samples_per_axis=2*args.n+1,
                                       contact_readback='local exterior gap clipped on both natural-surface triangle diagonals; direct two-coordinate continuous peak refinement',
                                       states=out),indent=2,allow_nan=False)+'\n')


if __name__=='__main__':main()
