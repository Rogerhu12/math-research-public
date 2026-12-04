"""Compare two actual K16 equilibria at the identical 310-degree synchronous actuator setting."""
import argparse
from copy import copy
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import traceback

for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[name] = '1'
import numpy as np
from scipy.linalg import lstsq

from contact_F15_30deg_fine_4f20805d import BASE, DEFAULT, check, digest, raw, save
from contact_fixed_sync_signed_K16_terminal_4f20805d import measured_parent


def run(a):
    from contact_resume_4f20805d import freeze
    check(digest(a.plan)==a.plan_sha256, 'Different two-history plan')
    plan=json.loads(a.plan.read_bytes())
    check(digest(measured_parent.__code__.co_filename)==plan['parent_reader_sha256'], 'Different K16 reader')
    entries=plan['branches']
    check([(q['index'],q['direction'],q['h_mm'],q['theta_deg']) for q in entries]==
          [(62,'increasing',.8,310.),(82,'decreasing',.8,310.)], 'Different material histories')
    a.grid_dir.mkdir(exist_ok=True,parents=True);a.out.mkdir(exist_ok=True,parents=True)
    ends=[measured_parent(q,a.grid_dir/'signed-parents') for q in entries]
    L,R=ends
    check(L['parameters']==R['parameters'], 'Different physical fixture or native operator')
    x,y=L['x'],R['x'];d0,d1=L['d'],R['d']
    check(x.shape==y.shape==(831,) and np.array_equal(d0,d1) and np.array_equal(d0,np.zeros(2)),
          'Different fixed fingers or shell basis size')
    left,right=L['frame'],R['frame']
    frames={key:[raw(left[key]),raw(right[key])] for key in ('A','W','H0')}
    delta=y-x
    row_norm=lambda a: a/np.linalg.norm(a,axis=1)[:,None]
    row_error=np.linalg.norm(row_norm(left['A'])-row_norm(right['A']),axis=1)
    metric_delta=left['H0']-right['H0']
    out=dict(schema='q151-actual-synchronous-K16-310-two-loaded-histories-v1',
             plan_sha256=a.plan_sha256,driver_sha256=digest(__file__),registered_states=entries,
             x_sha256=[raw(x),raw(y)],finger_travel_mm=[d0.tolist(),d1.tolist()],frame_sha256=frames,
             equal_x=bool(np.array_equal(x,y)),equal_d=bool(np.array_equal(d0,d1)),coefficient_distance_l2=float(np.linalg.norm(delta)),
             measured_row_relative_changes=row_error.tolist(),natural_matrix_relative=float(np.linalg.norm(metric_delta)/np.linalg.norm(left['H0'])),
             local_distances=[],fields={},new_equilibria=0,new_spectra=0)
    def flush():save(a.out/'sync_pair_small.json',out)
    for endpoint in ends:
        frame=endpoint['frame'];W=frame['W'];H=frame['H0']
        v,_,rank,_=lstsq(W,delta,lapack_driver='gelsy')
        check(rank==824, 'Incomplete actual coordinate frame')
        out['local_distances'].append(dict(W_sha256=raw(W),rank=int(rank),
            difference_in_this_coordinate_frame_l2=float(np.linalg.norm(v)),
            physical_reconstruction_l2=float(np.linalg.norm(W@v-delta)),natural_quadratic_difference_Nmm=float(.5*delta@(H@delta)),
            independently_measured_lowest=endpoint['spectrum']['active_side_lowest'],
            endpoint_full_gradient_l2=float(np.linalg.norm(frame['projected_total']))))
    flush()
    cfg=json.loads(DEFAULT.read_bytes());manifest=BASE/cfg['frozen_model_manifest']
    check(digest(manifest)==cfg['frozen_model_manifest_sha256'], 'Different signed natural input')
    reg=json.loads(manifest.read_bytes())
    source=L['root_contract']
    check(source['geometry']==R['root_contract']['geometry']==reg['source_fields_sha256'] and
          source['model']==R['root_contract']['model'], 'Different original shell implementation')
    for name,h in source['geometry'].items():check(digest(a.cache/name)==h, 'Different original material '+name)
    cutoff=time.monotonic()+a.minutes*60.
    def guard():
        if time.monotonic()>cutoff:raise TimeoutError('Signed synchronous comparison reached its allotted time')
    with tempfile.TemporaryDirectory(prefix='q151-synchronous-pair-') as tmp:
        previous=[Path(n).stem for n in source['model'] if Path(n).stem in sys.modules]
        frozen,_=freeze(Path(tmp),reg);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import Contact,Experiment,FreeShell
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule
        from contact_loaded_tangent_4f20805d import visit
        from contact_held_material_equator_4f20805d import ring_measure
        from q151_geometry import Q151Geometry
        from types import SimpleNamespace
        mods=loaded_sources(frozen,source['model'],(FreeShell,Contact,Experiment,Q151Geometry),previous)
        check(mods['actual_files_match_signed'], 'Different active code')
        p=argparse.Namespace(**L['parameters'])
        check((p.h,p.nr,p.nt,p.K,p.M,p.gap,p.end,p.penalty,p.contact_radial,p.contact_angular)==
              (.8,16,128,12,8,'fixed','sync',128.,48,1536), 'Different synchronous physical model')
        geom=Q151Geometry.from_cache(a.cache);sh=FreeShell(a.cache,p.nr,p.nt,16,8,p.h,grid_dir=a.grid_dir)
        sh._geom=geom;sh._reference=left['H0']
        cp=Contact(sh,p.contact_radial,p.contact_angular,p.radius)
        base=Experiment(sh,cp,p);theta=np.deg2rad(310.)
        for fr in (left,right):
            check(max(np.linalg.norm(row_norm(base.constraint_rows)-row_norm(fr['A']),axis=1))<2e-10,
                  'Current seven physical control rows differ from a registered chart')
        states={'outgoing':x,'returning':y,'midpoint':(x+y)*.5}
        obs=[L['final'],R['final']]
        out['rest_centers_mm']=cp.rest_centers.tolist()
        stream=StreamedShell(sh,SimpleNamespace(geometry=geom),None,'source',512,None,32,5,
                             a.grid_dir,0.,a.tile_rings,guard)
        try:
            maxjet=np.zeros(6);sumsq=0.;area=0.;nodes=0
            sources={k:[0.,0.,np.zeros(831)] for k in states}
            for i in range(len(stream.schedule)):
                guard();block,_=stream.block(i)
                du=block.basis.apply(delta)
                maxjet=np.maximum(maxjet,np.max(np.linalg.norm(du,axis=-1),axis=(1,2)))
                w=block.s.weights
                sumsq+=float(np.sum(w*np.sum(du[0]*du[0],axis=-1)));area+=float(np.sum(w));nodes+=w.size
                for name,z in states.items():
                    el=copy(block);jets=block.jets(z);forms=block.forms_at(jets)
                    check(np.min(forms[1])>0.,'Degenerate source-chart field')
                    el.jets=lambda _,saved=jets:saved
                    el.forms_at=lambda _,saved=forms:saved
                    total,g=el.energy_gradient(z)
                    bending=float(el.s.invariant(forms[3],el.Cb)[0].sum())
                    value=sources[name];value[0]+=total-bending;value[1]+=bending;value[2]+=g
            out['full_source_geometry']=dict(rule=stream.rule,nodes=nodes,
                six_jet_order=['X','Xq','Xu','Xqq','Xqu','Xuu'],maximum_vector_difference=maxjet.tolist(),
                mid_surface_rms_world_mm=float(np.sqrt(sumsq/area)),reference_area_mm2=area,
                scope='The same held three-dimensional yaw applies to both Cartesian fields; there is no best-fit rigid alignment.')
            source_rule=ShellRule(stream,'g5t512')
            active=[]
            for j,(name,z) in enumerate(states.items()):
                um,ub,gs=sources[name];model=ends[min(j,1)]
                fr=model['frame'];ex=copy(base);ex.constraint_rows=fr['A'];ex.W=fr['W']
                ctl=LoadedControl(sh,ex,cp,fr['W'],p,theta,'paired-signed-readback')
                source_rule.bind_signed(z,um+ub,gs,dict(membrane_J=um/1000.,bending_J=ub/1000.,shell_J=(um+ub)/1000.))
                _,g,measured=ctl.read(source_rule,z,d0)
                ids,meta=visit(cp,z,theta,d0,p.penalty,0.,None,guard=guard);active.append(ids)
                ec,gc,gd,_,_=cp.value(z,theta,d0,p.penalty)
                if j<2:
                    errors={k:float(abs(measured[k]-obs[j][k])) for k in
                        ('membrane_J','bending_J','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')}
                    out['fields'][name]=dict(scalar_replay_absolute=errors,
                        archived_vs_measured_shell_gradient_inf=float(max(abs(gs-fr['shell_gradient']))),
                        archived_vs_measured_contact_gradient_inf=float(max(abs(gc-fr['contact_gradient']))))
                    flush()
                    check(all(v<=2e-9+2e-7*abs(obs[j][k]) for k,v in errors.items()) and
                          np.allclose(gs,fr['shell_gradient'],rtol=2e-7,atol=2e-8) and
                          np.allclose(gc,fr['contact_gradient'],rtol=2e-7,atol=2e-8) and
                          np.allclose(g,fr['projected_total'],rtol=2e-7,atol=2e-8) and
                          np.allclose(-gd,obs[j]['finger_N'],rtol=2e-7,atol=2e-8),
                          'A measured history cannot be replayed in the current Cartesian field convention')
                else:out['fields'][name]={}
                out['fields'][name].update(active_set_sha256=meta['active_set_sha256'],active_count=len(ids),
                    measurements=measured,pose=ex.pose_branch(z,True),control_rows_normalized=(row_norm(fr['A'])@z).tolist())
            for j,(name,z) in enumerate(list(states.items())[:2]):
                out['fields'][name]['equator_512_1024']=ring_measure(sh,z,theta)
            out['different_active_material_nodes']=dict(outgoing_returning=len(active[0]^active[1]),
                outgoing_midpoint=len(active[0]^active[2]),midpoint_returning=len(active[2]^active[1]))
            out['actual_full_state_equal']=out['equal_x'] and out['equal_d']
            out['interpretation']='This compares two computed K16 fields at one actuator angle and the straight-coefficient midpoint. It does not merge either chronological history or transfer its K20 spectrum.'
            out['stage']='complete';flush()
        finally:stream.close()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cache','grid-dir','out','plan'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--plan-sha256',required=True);p.add_argument('--minutes',type=float,default=12.)
    p.add_argument('--tile-rings',type=int,default=4);a=p.parse_args()
    try:run(a)
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_small.json',dict(error=type(exc).__name__,message=str(exc)[:450],
             stack=[dict(file=Path(v.filename).name,line=v.lineno,function=v.name) for v in traceback.extract_tb(exc.__traceback__)[-6:]]))
        raise


if __name__=='__main__':main()
