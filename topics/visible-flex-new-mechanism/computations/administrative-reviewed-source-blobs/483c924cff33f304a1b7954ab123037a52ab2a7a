"""Continue the actual H90 nine- and four-update positions with a positive inner-side stretch."""
import argparse
import json
import time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.linalg import solve
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_restore_one_frozen_projective_material_and_its_actual_cartesian_polynomials import ProjectiveWorld
from r935_the_two_parities_of_the_forced_projective_meridian import constants
from r935_finite_curvature_and_contacts_of_a_positive_stretch_centerline import read,State
from r935_the_whole_loaded_diameter_of_the_positive_stretch_bend import GuardedEndpoint
from r935_explicit_historical_material_charts_for_all_three_real_centerlines import recover,historical
from r935_the_nonrotational_elliptic_body_and_its_exact_material_half_turn import endpoint
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration


def run(cfg,prior,middle,out):
    clock=time.monotonic_ns();io=0;cost={}
    out.mkdir(parents=True,exist_ok=True)
    doc=dict(identity=cfg['identity'],status='restoring both physical parents',inputs=cfg['inputs'],
             grids=cfg['grids'],branches=[],seed_reads=[],qualification=False)
    def pay(k,fn):
        st=time.monotonic_ns()
        try:return fn()
        finally:
            v=cost.setdefault(k,[0,0]);v[0]+=1;v[1]+=time.monotonic_ns()-st
    def save():
        nonlocal io
        elapsed=time.monotonic_ns()-clock-io
        doc.update(exclusive_science_ns=elapsed,costs={**cost,'other numerical decisions':[1,elapsed-sum(r[1] for r in cost.values())]})
        st=time.monotonic_ns()
        try:
            f=out/'summary.tmp';f.write_text(json.dumps(doc,default=native,separators=(',',':'),allow_nan=False)+'\n')
            f.replace(out/'summary.json')
        finally:io+=time.monotonic_ns()-st
    def loss(oo):return max(v['score'] for v in oo)+.15*np.mean([v['score'] for v in oo])
    def amplitude(oo):return min(v['metrics'][3] for v in oo)
    save()
    try:
        st=time.monotonic_ns()
        prev=json.loads(prior.read_text());parent=json.loads(middle.read_text());io+=time.monotonic_ns()-st
        record=cfg['inputs']
        if (prev['exclusive_science_ns']!=record['prior']['fee'] or parent['exclusive_science_ns']!=record['middle']['fee']
            or prev['fixed_metric_sha256']!=parent['fixed_metric_sha256'] or prev['source_fee']!=parent['exclusive_science_ns']
            or [b['accepted'] for b in prev['branches']]!=record['prior']['updates']):
            raise ValueError('incorrect H90 or H88 source archive')
        w=pay('restore the original frozen metric, full basis, and all high-order Cartesian fields',lambda:ProjectiveWorld(parent))
        if w.digest!=record['middle']['metric']:raise ValueError('wrong fixed projective material')
        alpha=float(constants(w.model['projective_half_parameter'])[0])
        model=(w.axis,float(w.model['b']),alpha)
        grids=[pay('native and rotated held materials '+str(i),lambda g=g:w.chart(g)) for i,g in enumerate(cfg['grids'])]
        carried,old_times,requests=pay('restore all named curvature, metric and ordered ball labels from all three real H90 branches',
                                      lambda:recover(w,prev))
        grids_and_times=[(g,cfg['loads']) for g in grids[:2]]+[(carried,old_times)]
        doc.update(historical_native_material=carried[0].labels,historical_loads=old_times,historical_requests=requests,
                   fixed_metric_sha256=w.digest,descriptor=w.descriptor,source_fee_ns=prev['exclusive_science_ns'],
                   middle_reference_fee_ns=parent['exclusive_science_ns'],mode_labels=w.modes,
                   physical_time=dict(knots=[0,.5,1],load='reverse S5 followed by S5',center_amplitudes='S5(load) times pose'));save()
        def measure(p,pose):
            return [pay('actual complete center, shape, two-signed contact, and both material handednesses',
                    lambda g=g,ts=ts:read(g,model,p,pose,ts,cfg)) for g,ts in grids_and_times]
        for ix in cfg['selected_parents']:
            src=prev['branches'][ix];oldp=np.asarray(src['power'],float);oldpose=np.asarray(src['pose'],float).reshape(-1)
            if oldp.shape!=(8,w.dimension) or np.any(oldp[0]) or oldpose.shape!=(12,):raise ValueError('invalid saved state')
            seeds=[]
            for raw in cfg['seed_fractions']:
                q=np.r_[oldpose,raw]
                try:
                    data=measure(oldp,q);seeds.append((loss(data),oldp.copy(),q,data,raw))
                    doc['seed_reads'].append(dict(parent=ix,fraction=raw,metrics=[s['metrics'] for s in data]))
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                    doc['seed_reads'].append(dict(parent=ix,fraction=raw,error=repr(exc)))
                save()
            starts=[]
            if seeds:starts.append(('least physical loss with all powers and clearance free',min(seeds,key=lambda x:x[0])))
            positive=[v for v in seeds if v[-1]==1]
            if positive:starts.append(('full inner-side clearance and inherited marked motion',positive[0]))
            if ix==cfg['selected_parents'][-1]:
                q=np.r_[oldpose,1.];pure=np.zeros_like(oldp)
                # The new center-only endpoint at t=1 is preserved by the opposite quadratic Jacobi term.
                pure[1,0]=cfg['jacobi_witness_load'];pure[2,0]=-pure[1,0]
                try:
                    seen=measure(pure,q)
                    starts.append(('full clearance of the measured large-motion frame with its first Jacobi witness',
                                   (loss(seen),pure,q,seen,1.)))
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:
                    doc['seed_reads'].append(dict(parent=ix,pure_positive_seed=True,error=repr(exc)));save()
            if not starts:
                doc['seed_reads'].append(dict(parent=ix,status='all tested seed positions failed their finite physical read'));save();continue
            for title,(_,p,pose,obs,origin) in starts:
                p=p.copy();pose=pose.copy();hold=title.startswith('full')
                state=dict(parent_index=ix,prior_updates=src['accepted'],prior_directed_material_ratio=src['directed']['lower_ratio'],
                    kind=title,origin_fraction=origin,power=p.tolist(),parameters=pose.tolist(),accepted=0,steps=[])
                doc['branches'].append(state);save()
                floor=min(.3,amplitude(obs))*.985 if hold else 0.
                for order in cfg['powers']:
                    if title.endswith('first Jacobi witness') and order==1:continue
                    H=None;rhs=None
                    for g,ts in grids_and_times:
                        _,hh,bb=pay('13 real center derivatives and common Cartesian shape coefficients',
                            lambda g=g,ts=ts:read(g,model,p,pose,ts,cfg,order))
                        H=hh if H is None else H+hh;rhs=bb if rhs is None else rhs+bb
                    # The full-clearance branch keeps its bound for the uncorrected center at every load.
                    if hold:H[-1,:]=0.;H[:,-1]=0.;H[-1,-1]=1.;rhs[-1]=0.
                    sc=np.maximum(np.sqrt(np.maximum(np.diag(H),0.)),.015)
                    dx=solve(H/sc[:,None]/sc[None,:]+cfg['ridge']**2*np.eye(len(sc)),rhs/sc,assume_a='pos')/sc
                    dx*=min(1.,cfg['trust']/max(1.e-15,np.max(abs(dx))))
                    best=None;step=dict(order=order,trials=[])
                    for t in cfg['scales']:
                        y=p.copy();y[order]+=t*dx[:w.dimension];z=pose+t*dx[w.dimension:]
                        A=z[:12].reshape(4,3)
                        if (max(abs(A[:,0]))>1.25 or max(abs(A[:,1]))>1.5 or max(abs(A[:,2]))>.9 or not 0<=z[-1]<=1):
                            step['trials'].append(dict(scale=t,outside_parameterization=True));continue
                        try:
                            ob=measure(y,z);value=loss(ob);amp=amplitude(ob)
                            entry=dict(scale=t,objective=value,material_sample=amp,metrics=[o['metrics'] for o in ob])
                            if amp>=floor and value<loss(obs)-1.e-9 and (best is None or value<best[0]):best=value,y,z,ob,entry
                        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as exc:entry=dict(scale=t,error=repr(exc))
                        step['trials'].append(entry)
                    if best is not None:
                        _,p,pose,obs,step['chosen']=best
                        state.update(accepted=state['accepted']+1,power=p.tolist(),parameters=pose.tolist())
                    state['steps'].append(step);save()
                C,B,R=grids[-1]
                held=pay('two independently sampled complete physical legs and original material metric',lambda:read(grids[-1],model,p,pose,cfg['held_loads'],cfg))
                ys=[State(c,model,p,pose,1.).X[:,0] for c in (C,B)]
                reg=pay('terminal both-handed rigid registration',lambda:registration(*ys,rounds=cfg['rounds']))
                cert=pay('rational Bernstein enclosures of the full first bent image and two true marked endpoints',
                    lambda:endpoint(GuardedEndpoint(w,p,pose),C,reg,cfg))
                full=pay('principal curvature and two ordered contact tests at whole-D/10',
                    lambda:read(grids[-1],model,p,pose,cfg['held_loads'],cfg,whole_D=Q(cert['diameter_upper'])))
                image=bool(not np.any(p[1,1:]) and p[1,0]!=0 and parent['middle']['first_moment_positive'])
                history=pay('both new spectra and both source orders at every old physical witness and its actual load',
                    lambda:historical(carried,requests,model,p,pose,Q(cert['diameter_upper'])))
                state.update(historical_material_rows=history,held=held,directed=cert,whole_radius=full,inherited_middle_image_witness=image,status='returned');save()
                print('ACTUAL_POSITIVE_STRETCH_CENTER',ix,title,state['accepted'],held['metrics'],cert['diameter_upper'],
                      cert['lower_ratio'],full['metrics'],image,doc['exclusive_science_ns'],flush=True)
        doc['status']='completed';save()
    except Exception as exc:doc.update(status='interrupted',error=repr(exc));save();raise
    finally:
        save();print('POSITIVE_STRETCH_CENTER_FINAL_FEE',doc['exclusive_science_ns'],flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for name in ('config','parent','middle','output'):p.add_argument('--'+name,required=True,type=Path)
    q=p.parse_args();run(json.loads(q.config.read_text()),q.parent,q.middle,q.output)
