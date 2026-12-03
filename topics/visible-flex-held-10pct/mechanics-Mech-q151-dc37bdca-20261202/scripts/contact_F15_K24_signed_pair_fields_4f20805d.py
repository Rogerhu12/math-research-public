"""Compare two signed K24 hand configurations at 30 degrees and read the midpoint on their common G5 rule."""
import argparse
import json
import os
from pathlib import Path
import sys
import tempfile
import time
import traceback
from types import SimpleNamespace

for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):os.environ[name]='1'
import numpy as np
from scipy.linalg import lstsq
from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save
from contact_held_signed_terminal_4f20805d import terminal,stability
from contact_source_path_inputs_4f20805d import archive,member


def run(a):
    from contact_resume_4f20805d import freeze
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    check(digest(a.plan)==a.plan_sha256,'Wrong pair of measured K24 states')
    parents=json.loads(a.plan.read_bytes());folder=a.grid_dir/'signed-K24-pair'
    left,right=(terminal(parents[key],folder) for key in ('up','down'))
    check(left['control']==right['control'] and left['physics']==right['physics'] and
          left['final']['operator_identity']==right['final']['operator_identity'] and
          all(np.array_equal(left['frame'][k],right['frame'][k]) for k in ('A','W','H0')) and
          parents['up']['index']==6 and parents['down']['index']==138,'The fields do not share a complete physical chart')
    x,y=left['x'],right['x'];d,e=left['d'],right['d']
    observed=left['control'];frame=left['frame'];W,A,H0=(frame[k] for k in ('W','A','H0'))
    check(W.shape==(1239,1233) and (observed['K'],observed['M'],observed['radial'],observed['angular'],observed['penalty'])==
          (24,8,48,1536,128.) and np.array_equal(d,e) and not d.any(),'Wrong fixture, finger or displacement space')
    dx=y-x;dz,_,rank,_=lstsq(W,dx,lapack_driver='gelsy')
    reconstruction=float(np.linalg.norm(W@dz-dx))
    check(rank==1233 and reconstruction<=1.e-8*max(1.,np.linalg.norm(dx)),'Incomplete admissible-coordinate reconstruction')
    target=json.loads(DEFAULT.read_bytes());manifest_file=BASE/target['frozen_model_manifest']
    check(digest(manifest_file)==target['frozen_model_manifest_sha256'],'Different frozen q151 model')
    manifest=json.loads(manifest_file.read_bytes());phys=left['physics']
    check(phys['geometry']==manifest['source_fields_sha256'],'Different source geometry')
    for n,h in phys['geometry'].items():check(digest(a.cache/n)==h,'Wrong geometric field '+n)
    r=dict(schema='q151-K24-complete-signed-30-degree-pair-v1',plan_sha256=a.plan_sha256,parents=parents,
           stage='signed complete fields',producer_sha256=digest(__file__),operator=left['final']['operator_identity'],
           x_sha256=[raw(x),raw(y)],d_sha256=[raw(d),raw(e)],A_sha256=raw(A),W_sha256=raw(W),H0_sha256=raw(H0),
           same_raw_x=bool(np.array_equal(x,y)),coordinate_l2=float(np.linalg.norm(dx)),
           allowed_coordinate_l2=float(np.linalg.norm(dz)),coordinate_reconstruction_residual=reconstruction,
           natural_metric_difference_Nmm=float(.5*dx@(H0@dx)),new_equilibria=0,new_spectra=0)
    def flush():save(a.out/'K24_pair_fields.json',r)
    flush();deadline=time.monotonic()+60*a.minutes
    def guard():
        if time.monotonic()>deadline:raise TimeoutError('Pair field check reached its registered budget')
    with tempfile.TemporaryDirectory(prefix='q151-two-signed-states-') as td:
        seen=[Path(n).stem for n in phys['model'] if Path(n).stem in sys.modules]
        frozen,_=freeze(Path(td),manifest);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment
        from contact_waist_4f20805d import SIGNS,rotate_z
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_parent_stream_rule_4f20805d import StreamedShell
        from contact_loaded_tangent_4f20805d import visit
        from contact_held_peak_material_locations_4f20805d import read_locations
        mods=loaded_sources(frozen,phys['model'],(FreeShell,Contact,Experiment,Q151Geometry),seen)
        check(mods['actual_files_match_signed'],'A different mechanical implementation was imported')
        p=argparse.Namespace(**phys['parameters'])
        check((p.h,p.nr,p.nt,p.gap,p.end,p.gtol)==(.6,16,128,'fixed','free',2.e-5),'Different native physical fixture')
        geom=Q151Geometry.from_cache(a.cache);sh=FreeShell(a.cache,p.nr,p.nt,24,8,p.h,grid_dir=a.grid_dir);sh._geom=geom
        cp=Contact(sh,48,1536,p.radius);ex=Experiment(sh,cp,p)
        check(max(np.linalg.norm(ex.constraint_rows-A,axis=1)/np.linalg.norm(A,axis=1))<2.e-10 and
              np.linalg.norm(sh.reference_stiffness()-H0)<2.e-8*np.linalg.norm(H0),'Different actual patch or reference metric')
        theta=np.deg2rad(observed['theta_deg']);mid=.5*(x+y);dm=.5*(d+e)
        rotation=rotate_z(np.eye(3),theta).T
        def centers(travel):
            c=cp.rest_centers.copy();c[:,1]+=SIGNS*travel;return c@rotation
        r['labeled_hand_pose']=dict(theta_deg=observed['theta_deg'],world_from_body_rotation=rotation.tolist(),
                 up_centers_body_mm=centers(d).tolist(),down_centers_body_mm=centers(e).tolist(),
                 center_difference_mm=np.linalg.norm(centers(d)-centers(e),axis=1).tolist(),equal_drive_rotation=True)
        active=[];r['fields']={}
        for k,z,tr,endpoint in [('up',x,d,left),('down',y,e,right),('midpoint',mid,dm,None)]:
            ids,meta=visit(cp,z,theta,tr,p.penalty,0.,None,guard=guard)
            uc,gc,gd,m,stats=cp.value(z,theta,tr,p.penalty)
            row=dict(x=raw(z),d=raw(tr),pose=ex.pose_branch(z,False),
                     normalized_controls=float(max(abs(A@z/np.linalg.norm(A,axis=1)))),
                     actual_torque_Nm=m/1000,actual_fingers_N=(-gd).tolist(),contact_J=uc/1000,
                     active_count=len(ids),active_sha256=meta['active_set_sha256'])
            if endpoint:
                check(np.allclose(gc,endpoint['frame']['contact_gradient'],rtol=2.e-8,atol=2.e-8),'Different current contact gradient')
                spectrum=endpoint['original_spectrum'];label=stability(spectrum,endpoint['refinement'])
                check(label=='resolved_positive','Endpoint is not the registered positive finite minimum')
                actual=endpoint['frame']['projected_total']
                row.update(projected_inf=float(np.max(abs(actual))),projected_l2=float(np.linalg.norm(actual)),
                       lambda_min=spectrum['active_side_lowest'],tolerance=spectrum['tolerance'],
                       estimated_local_coordinate_radius=float(np.linalg.norm(actual)/(spectrum['active_side_lowest']-spectrum['tolerance'])))
                info,pack=archive(parents[k],folder)
                with pack as zf:detail=json.loads(member(zf,info,parents[k]['detailed_member']))
                row['peak_locations']=read_locations(sh,z,detail['current_peak_coordinates'],detail['current_hand']['fingers'],raw(z))
            else:mid_contact_gradient=gc;mid_contact_energy=uc
            active.append(ids);r['fields'][k]=row
        r['active_set_symmetric_differences']=dict(up_down=len(active[0]^active[1]),up_mid=len(active[0]^active[2]),mid_down=len(active[1]^active[2]))
        r['stage']='complete point coordinates and material contact identities';flush()
        rule=StreamedShell(sh,SimpleNamespace(geometry=geom),None,'source',512,None,32,5,a.grid_dir,0.,a.tile_rings,guard)
        try:
            jet=np.zeros(6);ref=np.zeros(6);field=np.zeros(6);gum=np.zeros_like(x);energy=0.;nodes=0
            for i in range(len(rule.schedule)):
                guard();block,ref_area=rule.block(i)
                du=block.basis.apply(dx);shape=block.basis.apply(mid);ym=block.grid.y0+shape
                jet=np.maximum(jet,np.max(np.linalg.norm(du,axis=-1),axis=(1,2)))
                ref=np.maximum(ref,np.max(np.linalg.norm(block.grid.y0,axis=-1),axis=(1,2)))
                field=np.maximum(field,np.max(np.linalg.norm(shape,axis=-1),axis=(1,2)))
                block.jets=lambda _,saved=ym:saved
                forms=block.forms_at(ym);check(np.min(forms[1]/ref_area)>0,'Degenerate midpoint')
                block.forms_at=lambda _,saved=forms:saved
                u,g=block.energy_gradient(mid);energy+=u;gum+=g;nodes+=ref_area.size
            gm=W.T@(gum+mid_contact_gradient);mr=r['fields']['midpoint']
            mr.update(projected_inf=float(max(abs(gm))),projected_l2=float(np.linalg.norm(gm)),
                      actual_total_potential_J=float((energy+mid_contact_energy)/1000))
            r['complete_source_sampled_six_jets']=dict(order=['X','Xq','Xu','Xqq','Xqu','Xuu'],rule=rule.rule,nodes=nodes,
                    max_vector_difference=jet.tolist(),max_reference_vector=ref.tolist(),
                    max_midpoint_displacement_jet=field.tolist(),relative_to_midpoint_displacement=(
                    [float(u/s) if s else None for u,s in zip(jet,field)]))
            radius=sum(r['fields'][k]['estimated_local_coordinate_radius'] for k in ('up','down'))
            r['same_finite_model_resolution']=dict(separation_l2=r['allowed_coordinate_l2'],sum_local_linear_radii=radius,
                    separation_within_local_linear_estimate=bool(r['allowed_coordinate_l2']<=radius),
                    midpoint_stationary_proper=bool(mr['projected_inf']<=p.gtol and mr['pose']['proper_pose'] and mr['normalized_controls']<1.e-7),
                    equal_discrete_active_sets=bool(active[0]==active[1]==active[2]),
                    interpretation='Local linear gradient-to-curvature estimates, complete coefficients, sampled source jets, both hands and a measured midpoint describe this discrete pair.')
            r['stage']='complete';flush()
        finally:rule.close()


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','plan'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--plan-sha256',required=True);p.add_argument('--minutes',type=float,default=15.)
    p.add_argument('--tile-rings',type=int,default=4);a=p.parse_args()
    try:run(a)
    except Exception as exc:
        a.out.mkdir(parents=True,exist_ok=True)
        save(a.out/'failure_small.json',dict(type=type(exc).__name__,message=str(exc)[:400],
             frames=[dict(file=Path(f.filename).name,line=f.lineno,function=f.name) for f in traceback.extract_tb(exc.__traceback__)[-6:]]))
        raise


if __name__=='__main__':main()
