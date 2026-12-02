"""Full-surface Hodge material flow and coupled true-skin metric variation.

Build the accompanying C++ helper against CGAL 5.6 (Ubuntu 24.04 package
libcgal-dev=5.6-1build3). All geometric projections query the actual weighted
skin's independently located active quadrics; the material triangles keep
their identities through each tested finite step.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
import time

for name in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[name]=os.environ.get('TORUS_BLAS_THREADS','1')

import numpy as np
import torsion_helix_skin_mesh_hodge as mh
import torsion_helix_skin_membrane as mem
from torsion_helix_skin_actual_state import State,read
from torsion_helix_whitney_global_skin import MATERIAL
from torsion_helix_whitney_weighted_lifts import Powers
from torsion_helix_true_band_minimax import ScientificCheckpoint,json_safe


class Native:
    def __init__(self,helper,work):
        self.exe=str(Path(helper).resolve());self.work=Path(work)
        self.count=0

    def run(self,mode,c,q2,t,level=0,points=None):
        self.count+=1
        root=self.work/('native_'+str(self.count))
        inp=root.with_suffix('.sites');out=root.with_suffix('.out');queries=root.with_suffix('.points')
        with inp.open('w') as f:
            f.write(f'{len(c)} {t:.17g}\n')
            np.savetxt(f,np.column_stack((c,q2)),fmt='%.17g')
        if points is not None:
            with queries.open('w') as f:
                f.write(str(len(points))+'\n');np.savetxt(f,points,fmt='%.17g')
        ans=subprocess.run([self.exe,mode,str(inp),str(level),str(queries),str(out)],
                           stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
        if ans.returncode:
            raise RuntimeError('Native mixed-cell query failed: '+ans.stderr[-1300:])
        with out.open() as f:
            nv,nf=map(int,f.readline().split())
            data=np.loadtxt(f,max_rows=nv,ndmin=2)
            faces=np.loadtxt(f,dtype=int,ndmin=2) if nf else np.empty((0,3),int)
        if len(data)!=nv or len(faces)!=nf or data.shape[1]!=11 or not np.isfinite(data).all():
            raise ArithmeticError('Incomplete native skin geometry')
        inp.unlink(missing_ok=True);out.unlink(missing_ok=True);queries.unlink(missing_ok=True)
        self.last_gradient_norm=data[:,10].copy()
        return data[:,:3],data[:,3:6],data[:,6:10].astype(int),faces


class RoundCore:
    def __init__(self,R,a):
        self.R=R;self.a=a;self.d=R+a;self.length=2*np.pi*self.d
    def frame(self,t):
        n=np.stack((np.cos(t),np.sin(t),np.zeros_like(t)),axis=1)
        tan=np.stack((-np.sin(t),np.cos(t),np.zeros_like(t)),axis=1)
        return self.d*n,tan,n,np.broadcast_to([0.,0.,1.],n.shape),np.full(len(t),1./self.d)


def round_control():
    R,a=1.,.32
    ns,nv=40,28
    t,v=np.meshgrid(2*np.pi*(np.arange(ns)+.271)/ns,
                    2*np.pi*(np.arange(nv)+.351)/nv,indexing='ij')
    n=np.stack((np.cos(t)*np.cos(v),np.sin(t)*np.cos(v),np.sin(v)),axis=-1)
    p=np.stack(((R+a*np.cos(v))*np.cos(t),(R+a*np.cos(v))*np.sin(t),a*np.sin(v)),axis=-1)
    ids=np.arange(ns*nv).reshape(ns,nv);right=np.roll(ids,-1,axis=0);up=np.roll(ids,-1,axis=1)
    diag=np.roll(right,-1,axis=1)
    f=np.concatenate((np.stack((ids,right,diag),axis=-1).reshape(-1,3),
                      np.stack((ids,diag,up),axis=-1).reshape(-1,3)))
    mesh=mh.Triangles(p.reshape(-1,3),f,n.reshape(-1,3))
    core=RoundCore(R,a)
    b,l,val,edge,phi,stat=mh.harmonic(mesh,core,2*(R+a),80)
    stat.update(mh.full_leaf_spread(l,val))
    strain,gu,gv=mem.strain_matrix(mesh)
    rotation=np.cross(np.array([0.,0.,1.]),mesh.p)
    infinitesimal=np.max(abs(strain@rotation.ravel()))
    ang=.117
    rot=np.array([[np.cos(ang),-np.sin(ang),0.],[np.sin(ang),np.cos(ang),0.],[0.,0.,1.]])
    rigid=mem.finite_metric(mesh,mesh.p@rot.T,(gu,gv))
    if infinitesimal>2.e-9 or rigid['complete_material_Gram_Linf']>2.e-9:
        raise ArithmeticError('The analytic rigid-motion strain oracle failed')
    stat.update(rigid_rotation_strain=infinitesimal,rigid_rotation_finite_gram=rigid['complete_material_Gram_Linf'])
    trace=mh.material_trace(mesh,core,2*(R+a),b,l,val,edge,phi,16,80,.7)
    if stat['core_cycle'].get('period')!=0 or stat['harmonic_relative_residual']>1.e-7:
        raise ArithmeticError('Round torus core period or Hodge linear system failed')
    if trace.get('complete_levels')!=16 or not np.isfinite(trace.get('full_tested_advection_metric',np.nan)):
        raise ArithmeticError('Round analytic control failed to reconstruct all phase curves')
    return dict(geometry=mesh.stats(),hodge=stat,trace=trace)


def run_main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--input-checkpoint',required=True)
    ap.add_argument('--equal-repair',required=True)
    ap.add_argument('--weighted-repair',required=True)
    ap.add_argument('--radius-return',help='Optional actual corrected-radius summary; use its selected full row')
    ap.add_argument('--mesh-helper',required=True)
    ap.add_argument('--subdivisions',type=int,nargs='+',default=[0,1])
    ap.add_argument('--leaf-levels',type=int,default=24)
    ap.add_argument('--longitude-samples',type=int,default=96)
    ap.add_argument('--push-segments',type=int,default=192)
    ap.add_argument('--linear-iterations',type=int,default=350)
    ap.add_argument('--anchor-weight',type=float,default=7.)
    ap.add_argument('--physical-steps',type=float,nargs='+',default=[.0005,.0025,.01])
    ap.add_argument('--save-material-state',help='Optional directory holding full matched finite coordinates')
    ap.add_argument('--checkpoint-file',default='whole_skin_material_checkpoints.jsonl')
    o=ap.parse_args()
    if (not Path(o.mesh_helper).is_file() or min(o.subdivisions)<0 or min(o.physical_steps)<=0
        or min(o.leaf_levels,o.longitude_samples)<8 or o.push_segments<30 or o.linear_iterations<10):
        ap.error('Invalid helper, grids or continuation controls')
    cp=ScientificCheckpoint(o.checkpoint_file);start=time.perf_counter_ns()
    try:
        ctrl=round_control()
        cp.save('round_torus_intrinsic_period_and_physical_phase_control',ctrl)
        st=State(o.input_checkpoint,o.equal_repair,o.weighted_repair)
        r=st.r;t=st.t;scales=None;targetR=st.previous_reach
        if o.radius_return:
            record=read(o.radius_return)['best']
            if record is None:raise ValueError('No measured selected radius state')
            r=record['r'];scales=np.asarray(record['all_weight_scales'])
            targetR=record['whole_skin_reach']
        c,q2,meta=st.build(r,fraction_scale=scales)
        if o.radius_return and (np.max(abs(c[len(st.p):]-record['extra_sites']))>1.e-8 or
             np.max(abs(q2[len(st.p):]-record['extra_q2']))>1.e-8):
            raise ArithmeticError('Actual selected radius row did not reproduce')
        initial=Powers(c,q2,t).level()
        if abs(initial['reach']-targetR)>2.e-7 or list(initial['betti'][:3])!=[1,1,0]:
            raise ArithmeticError('Official whole-skin geometry or topology mismatch')
        D=meta['D'];h_target=MATERIAL[st.rank][1]
        sourcehash={str(k):hashlib.sha256(Path(k).read_bytes()).hexdigest()
                    for k in [o.input_checkpoint,o.equal_repair,o.weighted_repair]+([o.radius_return] if o.radius_return else [])}
        cp.save('actual_geometry_input_to_full_material_problem',dict(rank=st.rank,r=r,t=t,D=D,
              source_hashes=sourcehash,original_reach=initial['reach'],extra_sites=c[len(st.p):],
              extra_q2=q2[len(st.p):],core_requested_phase=h_target,original_band=st.row['halfwidth']))
        out=[]
        with tempfile.TemporaryDirectory(prefix='skinflow_') as work:
            native=Native(o.mesh_helper,work)
            for level in o.subdivisions:
                p,n,sup,f=native.run('mesh',c,q2,t,level=level)
                mesh=mh.Triangles(p,f,n)
                mesh.skin_gap=native.last_gradient_norm/(2*(1.-t))
                cp.save('actual_native_closed_skin_triangulation',dict(level=level,geometry=mesh.stats()))
                if mesh.euler!=0:raise ArithmeticError('Triangulated genus differs from independent weighted-alpha result')
                one=dict(subdivision=level,geometry=mesh.stats())
                try:
                    b,lam,val,edge,phi,hs=mh.harmonic(mesh,st.core,D,o.push_segments)
                    hs.update(mh.full_leaf_spread(lam,val))
                    cp.save('actual_hodge_form_whole_cocycle_and_every_level',dict(level=level,state=hs))
                    trace=mh.material_trace(mesh,st.core,D,b,lam,val,edge,phi,o.leaf_levels,
                                             o.longitude_samples,h_target)
                    cp.save('actual_physical_advected_material_and_Gram',dict(level=level,trace=trace))
                    one.update(hodge=hs,trace=trace)
                except (ArithmeticError,ValueError,RuntimeError) as exc:
                    one['hodge_failure']=str(exc)
                    cp.save('full_mesh_hodge_failure',dict(level=level,reason=str(exc)))
                rates,states,gradtuple,jac=mem.membrane(mesh,sup,st.core,c,q2,t,len(st.p),st.p,st.labels,
                                              D,o.anchor_weight,o.linear_iterations)
                cp.save('actual_coupled_and_tangential_full_membrane_rates',dict(level=level,rates=rates,
                        active_sensitivity_check=jac))
                one.update(membrane=rates,active_sensitivity_check=jac)
                # A fresh independent native lookup tests identity projection and
                # the indexing of the material triangles before any nonzero time.
                p0,_,_,_=native.run('project',c,q2,t,points=p)
                ident=mem.finite_metric(mesh,p0,gradtuple)
                cp.save('fixed_material_independent_projection_control',dict(level=level,
                        position_difference=np.max(np.linalg.norm(p0-p,axis=1)),metric=ident))
                one['identity']=ident;finite=[]
                for mode,(vel,aux) in states.items():
                    times=o.physical_steps if mode=='coupled' else [o.physical_steps[0]]
                    for h in times:
                        legal=mem.feasibility(c[:len(st.p)],st.n,c[len(st.p):],q2[len(st.p):],
                                             t,r,aux,h)
                        if not legal['legal']:
                            finite.append(dict(mode=mode,step=h,legality=legal))
                            cp.save('physical_step_geometry_constraint',dict(level=level,mode=mode,h=h,legal=legal))
                            continue
                        moved=c.copy();moved[len(st.p):]+=h*aux
                        normal_speed=np.sum(vel*n,axis=1)
                        fd=np.unique(np.r_[np.argsort(abs(normal_speed))[-32:],
                                           np.linspace(0,len(p)-1,20,dtype=int)])
                        query=np.vstack((p+h*vel,p[fd]))
                        projected,_,_,_=native.run('project',moved,q2,t,points=query)
                        y=projected[:len(p)]
                        measured=np.sum((projected[len(p):]-p[fd])*n[fd],axis=1)/h
                        test=mem.finite_metric(mesh,y,gradtuple)
                        test.update(normal_speed_fd_max_error=np.max(abs(measured-normal_speed[fd])),
                              normal_speed_fd_rms_error=np.sqrt(np.mean((measured-normal_speed[fd])**2)),
                              normal_speed_fd_max_predicted=np.max(abs(normal_speed[fd])))
                        level_data=initial if not np.any(aux) else Powers(moved,q2,t).level()
                        rec=dict(mode=mode,step=h,legality=legal,metric=test,
                             whole_skin_reach=level_data['reach'],range_D=D,whole_skin_reach_over_D=level_data['reach']/D,
                             weighted_body_betti=level_data['betti'],skin_new_centers=moved[len(st.p):],
                             maximum_normal_reprojection=np.max(np.linalg.norm(y-(p+h*vel),axis=1)))
                        cp.save('matched_true_skin_finite_time_metric',dict(level=level,state=rec))
                        if o.save_material_state and mode=='coupled' and h==times[-1]:
                            where=Path(o.save_material_state);where.mkdir(parents=True,exist_ok=True)
                            np.savez_compressed(where/f'matched_level_{level}.npz',initial_points=p,advected_points=y,
                                  triangles=mesh.f,actual_centers=moved,squared_radii=q2,h=h)
                        finite.append(rec)
                one['finite']=finite;out.append(one)
        result=dict(options=vars(o),control=ctrl,source_hashes=sourcehash,rank=st.rank,r=r,t=t,
              source_D=D,source_reach=initial['reach'],levels=out,science_ns=time.perf_counter_ns()-start,
              scope='All finite physical steps retain material indices on independently projected actual skins. A weak field fit, a Hodge scalar, and a closed skin geometry are separate from a verified fixed-metric path.')
        print(json.dumps(json_safe(result),sort_keys=True,allow_nan=False),flush=True)
    finally:
        cp.close();print('WHOLE_SKIN_MATERIAL_EXECUTION_NS',time.perf_counter_ns()-start,flush=True)


if __name__=='__main__':
    run_main()
