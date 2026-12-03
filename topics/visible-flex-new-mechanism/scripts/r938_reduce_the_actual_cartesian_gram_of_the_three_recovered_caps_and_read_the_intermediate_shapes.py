"""Read and vary the actual closed Cartesian maps on one recovered physical metric."""
import argparse
import json
from pathlib import Path
from types import SimpleNamespace
import time
import traceback

import numpy as np
from scipy.interpolate import BPoly

import r938_vary_a_closed_registered_position_directly_in_its_two_tangent_columns as direct
import r938_restore_the_released_clock_and_measure_the_three_clamped_positions_in_physical_length as recover

joint=direct.joint
design,free,old,polar=joint.design,joint.free,joint.old,joint.polar


def read_material(o,ac,settings):
    with np.load(o.inputs/'level-1-independent.npz',allow_pickle=False) as f:
        orig=f['controls'].copy();old_root=float(f['zeta']);tilts=f['tilt'].copy()
    module=design.load_module(o.axis_config.parent.parent/ac['inlet_source'])
    inlet=design.Inlet(module,ac['physical_phases'],ac['angular_arc_widths'])
    initial=design.Clock(inlet,ac['design'],ac['levels'][-1]['held_sites'])
    initial.last_real=orig.copy();initial.root_height=old_root;initial.root_rates=tilts
    C=old.Cardinal(initial,orig,ac['all_angles']['radial'],ac['all_angles']['quadrature'])
    with np.load(o.inputs/'one-new-material-clock-and-all-branch-controls.npz',allow_pickle=False) as z:
        if not np.array_equal(orig,z['original_controls']):raise ValueError('Frozen old shape changed')
        rad=joint.Radial(C,z['turns'],z['quads'],settings['clock_modes'],int(z['positive_clock_order']))
        clock=recover.restore_clock(rad,z['clock_vector'],float(z['implicit_root']),
                                    z['normalized_old_x'],z['new_p'],z['full_new_d'])
        err=max(float(np.max(abs(a-z[b]))) for a,b in zip(clock(z['normalized_old_x'])[2:],
                                              ('new_p','full_new_d','new_physical_s'),strict=True))
        if err>2e-11:raise ValueError('Frozen meridian failed the original-label replay')
    positions=[]
    for k,(w,sp) in enumerate(zip(inlet.waists,initial.caps,strict=True)):
        path=o.inputs/f'phase-{k}-closed-Cartesian-position.npz'
        cap=joint.restore_cap(path,sp)
        with np.load(path,allow_pickle=False) as z:
            raw=BPoly(z['world_bernstein'].copy(),z['normalized_meridian_breaks'].copy())
            cm=free.Closed(raw,w,cap,float(z['pole']),initial.stem,float(z['length']),float(z['width']))
            cm.s0=float(z['origin_physical_s'])
            if abs(cm.s0-clock(np.array([0.]))[4][0])>2e-13:raise ValueError('Different meridian origin')
            if len(positions) and abs(cm.L-positions[0].L)>1e-12:raise ValueError('Different material lengths')
            positions.append(cm)
    return positions,clock,initial,module,err


def grid_data(clock,cm,mesh):
    x=np.unique(np.r_[0.,1.,mesh.get('recorded_x',[]),(np.arange(mesh['stations'])+mesh['shift'])/mesh['stations']])
    u=np.unique(np.r_[(np.arange(mesh['angles'])+mesh['angle_shift'])*np.pi/(2*mesh['angles']),
           0.,np.pi/2,np.asarray(cm.wa.cuts)/joint.old.design_radius(cm.wa)])
    _,_,p,_,s=clock(x)
    # Raw knots are normalized at the exact same beginning and end of the physical interval.
    t=(s-cm.s0)/cm.L;t[0]=0.;t[-1]=1.
    return x,t,u,p


def physical_report(W,G,opt):
    gram,area,curv,N=free.read_geometry(W,G.p)
    point=lambda a:[float(G.x[h]) if j==0 else float(G.u[h]) for j,h in enumerate(np.unravel_index(np.argmax(a),a.shape))]
    vals,_,_=direct.measurements(W,G.p,opt['test_tube_radius'],opt['test_origin_ball'])
    X=W[0];sup=polar.dot(X,N)
    return dict(gram=float(gram.max()),gram_site=point(gram),
        max_principal_curvature=float(curv.max()),curvature_site=point(curv),
        min_area=float(area.min()),min_support=float(sup.min()),
        max_center_radius=float(np.linalg.norm(X,axis=-1).max()),
        antipodal_D_lower=float(2*np.linalg.norm(X,axis=-1).max()),
        full_working_constraints={k:float(v.max()) for k,v in vals.items()})


def observations(cm,clock,y,opt):
    records=[]
    for mesh in opt['independent']:
        _,x,u,p=grid_data(clock,cm,mesh)
        G=direct.PhysicalRows(cm,x,u,p,opt['radial'],opt['angular'])
        records.append(physical_report(G.state(y),G,opt))
    return records


def disk_data(cap,H,opt):
    r=np.unique(np.r_[(np.arange(47)+.31)*cap.r/47,cap.r]);u=(np.arange(157)+.13)*2*np.pi/157
    result=recover.restored_disk_geometry(cap,r,u)
    X,Dr,Du=cap.six(r,u)[:3]
    X=X.copy();X[...,2]+=H
    N=np.cross(Dr,Du);N/=np.maximum(1e-100,np.linalg.norm(N,axis=-1))[...,None]
    result.update(antipodal_D_lower=2*max(float(np.linalg.norm(X,axis=-1).max()),H),
                  min_origin_support=min(float(polar.dot(X,N).min()),H))
    return result


def waist_data(wa,stem):
    u=np.unique(np.r_[np.linspace(0.,np.pi/2,321),np.asarray(wa.cuts)/old.design_radius(wa)])
    a,xy,k=wa.material(u)
    radial=np.stack((np.cos(a),np.sin(a)),axis=-1)
    return dict(antipodal_D_lower=2*float(np.sqrt(np.max(polar.dot(xy,xy))+stem**2)),
                maximum_curvature=float(np.max(abs(k))),min_origin_support=float(polar.dot(xy,radial).min()))


def exact_fit_state(cm,clock,idx,opt,out,doc,save):
    grids=[grid_data(clock,cm,mesh) for mesh in opt['work']]
    G=[direct.PhysicalRows(cm,t,u,p,opt['radial'],opt['angular']) for _,t,u,p in grids]
    candidates=[];seeds=[]
    for tau in (1.,.75,.5,.25,.1,.04,0.):
        y=np.zeros(G[0].n);y[0]=tau
        scores=[direct.envelope(g,y,opt)[0] for g in G]
        seeds.append(dict(raw_fraction=tau,work=scores))
        candidates.append((max(scores),y))
    y=min(candidates,key=lambda q:q[0])[1]
    report=dict(phase=cm.wa.phase,seeds=seeds,starting_source_mix=float(y[0]),accepted=[],final=None,
        frozen_disk=disk_data(cm.cap,cm.H,opt),retained_waist=waist_data(cm.wa,cm.stem))
    doc['active'].append(report);save()
    for it in range(opt['iterations']):
        source=G[it%len(G)]
        dx,lp=direct.direction(source,y,opt,cm.H)
        before=max(direct.envelope(g,y,opt)[0] for g in G)
        rec=dict(iteration=it,working_grid=it%len(G),previous_joint=before,model=lp,trials=[])
        report['accepted'].append(rec)
        if dx is None:save();break
        zbest=y;score_best=before
        for scale in (1.,.65,.35,.15,.06):
            trial=y+scale*dx;val=[direct.envelope(g,trial,opt)[0] for g in G]
            rec['trials'].append([scale,*val])
            if max(val)<score_best:score_best=max(val);zbest=trial
        if score_best>=before*(1-1e-9):
            rec['fraction']=0.;save();continue
        rec['fraction']=min(rec['trials'],key=lambda z:max(z[1:]))[0];y=zbest
        fp=out/f'phase-{idx}-physical-step-{it}.npz'
        np.savez_compressed(fp,y=y,length=cm.L,raw_fraction=y[0],registered_pole=cm.H+y[1],
                            phase=cm.wa.phase)
        rec['checkpoint']=design.identity(fp);save()
    fp=out/f'phase-{idx}-final-direct-physical-controls.npz'
    np.savez_compressed(fp,y=y,length=cm.L,registered_pole=cm.H+y[1],radial=opt['radial'],
                        angular=opt['angular'],phase=cm.wa.phase)
    report['final']=dict(controls=design.identity(fp),held=observations(cm,clock,y,opt),
                         registered_pole=cm.H+y[1],source_mix=float(y[0]),disk_at_final_height=disk_data(cm.cap,cm.H+y[1],opt));save()
    return y


def phase_weights(q):
    a=0 if q<.5 else 1
    t=2*q-a
    h=t**3*(10-15*t+6*t*t)
    w=np.zeros(3);w[a],w[a+1]=1-h,h
    return w


class InterpolatedDisk:
    """One disk map at all phases: analytic spindle plus transported physical corrections."""
    def __init__(self,sp,parents,w):
        self.sp,self.parents,self.w=sp,parents,w;self.r,self.S=sp.r,sp.S

    @staticmethod
    def exact(sp,r,u):
        a=sp.evaluate(r[:,None],u[None,:])
        return np.stack([a[k] for k in ('X','Xr','Xu','Xrr','Xru','Xuu')])

    def six(self,r,u):
        exact=self.exact(self.sp,r,u)
        for wi,cm in zip(self.w,self.parents,strict=True):
            if wi:exact+=wi*(cm.cap.six(r,u)-self.exact(cm.cap.op,r,u))
        return exact

    def jets(self,u,H):
        b=old.rim_angular(self.sp,u)
        for wi,cm in zip(self.w,self.parents,strict=True):
            if wi:b+=wi*(cm.cap.jets(u,0.)-old.rim_angular(cm.cap.op,u))
        b[0,0,:,2]+=H
        return b


def intermediate(q,parents,controls,clock,initial,module,ac,opt):
    w=phase_weights(q);S=initial.cap_radius;P=initial.rim
    h=ac['design']['spindle_intercept']+q*ac['design']['spindle_slope']
    cap=InterpolatedDisk(design.Spindle(S,P,h),parents,w)
    H=float(sum(wi*(cm.H+y[1]) for wi,cm,y in zip(w,parents,controls,strict=True)))
    center=SimpleNamespace(wa=module.Waist(q),cap=cap,H=H,stem=initial.stem,
                           L=parents[0].L,s0=parents[0].s0)
    reads=[]
    for mesh in opt['independent']:
        _,t,u,p=grid_data(clock,center,mesh)
        W=direct.hermite_donor(center,t,u)
        for wi,cm,y in zip(w,parents,controls,strict=True):
            if not wi:continue
            G=direct.PhysicalRows(cm,t,u,p,opt['radial'],opt['angular'])
            W+=wi*(G.state(y)-G.donor-y[1]*G.height)
        g=SimpleNamespace(x=t,u=u,p=p)
        reads.append(physical_report(W,g,opt))
    return dict(phase=q,weights=w.tolist(),physical_pole=H,bridge=reads,disk=disk_data(cap,H,opt),waist=waist_data(center.wa,center.stem))


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','axis-config','inputs','out'):ap.add_argument('--'+k,type=Path,required=True)
    o=ap.parse_args();cfg=json.loads(o.config.read_bytes());ac=json.loads(o.axis_config.read_bytes())
    tic=time.perf_counter_ns();out=o.out;out.mkdir(exist_ok=True,parents=True);opt=cfg['direct']
    doc=dict(status='entered',clock_fits=0,normal_transport_fits=0,Dirichlet_solves=0,active=[],new_phases=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-tic
        f=out/'summary.part';f.write_text(json.dumps(doc,allow_nan=False)+'\n');f.replace(out/'summary.json')
    save()
    try:
        for name,expected in cfg['inputs'].items():
            if design.identity(o.inputs/name)['sha256']!=expected:raise ValueError('Different input '+name)
        cm,clock,initial,module,err=read_material(o,ac,cfg['design'])
        doc['clock_replay']=err
        xs=np.unique(np.r_[np.linspace(0,1,701),np.array([.002,.998])])
        v,vx,p,d,s=clock(xs);K=vx/(p*p*d);B=5/cm[0].H
        doc['formal_intrinsic_curvature_screen']=dict(B=B,minimum=float(K.min()),maximum=float(K.max()),
            assumed_material='Ideal p_s=-v and s_x=pd; read separately from finite clock errors')
        # Release of H is shared with the attached disk, so the default pole-only
        # budget is diagnostic; each subsequent complete shape has its own D.
        save()
        ys=[exact_fit_state(c,clock,i,opt,out,doc,save) for i,c in enumerate(cm)]
        for q in opt['new_phases']:
            doc['new_phases'].append(intermediate(q,cm,ys,clock,initial,module,ac,opt));save()
        doc['status']='complete';save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise

if __name__=='__main__':
    main()
