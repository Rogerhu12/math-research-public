"""Verify the compact common-grid backend at actual and perturbed saved F5 fields without solving an equilibrium."""
import argparse
import json
import resource
import tempfile
import time
from pathlib import Path
from scipy.spatial.transform import Rotation

import contact_compact_backend_4f20805d as back
from contact_dense_seed_residual_4f20805d import elastic,matrix,view_at
from contact_phase_analytic_source_4f20805d import AnalyticCapSpectrum
from contact_waist_4f20805d import Band,SIGNS,rotate_z,skin
import numpy as np
from q151_ritz import D

model=back.model
REFERENCE_RECEIPT_SHA256='8f83b0a51373d1d4066d5e507383709f3dd3351067a4647ad0202f847c41902e'
SOURCE_PLAN_SHA256='fab03392eb06c215f6f008ec77cdcf079ec139c5befd5571acdd9eca8e39ab95'


def relative(a,b):
    return float(np.linalg.norm(a-b)/max(1.e-30,np.linalg.norm(b)))


def field_tests(sp,en,shell):
    rng=np.random.default_rng(151)
    cases=[]
    for chart,extent,side in (('shoulder',model.L,-1),('cap',model.R,1)):
        q=extent*np.array([.177,.731])
        u=np.arange(256)*2*np.pi/256
        packed=back.FourierFields.rings(sp,en,chart,q,side,u)
        explicit=sp.columns(sp.spectra(chart,q,side),u)@en.modes[:,:en.r]
        x=rng.normal(size=en.r);load=rng.normal(size=(6,len(q),len(u),3))
        y=packed.apply(x)
        maxcol=0.
        for j in range(en.r):
            v=np.zeros(en.r);v[j]=1.
            maxcol=max(maxcol,relative(packed.apply(v).ravel(),explicit[:,j]))
        target=explicit.T@load.ravel()
        left=float(np.vdot(y,load));right=float(x@packed.adj(load))
        cases.append(dict(chart=chart,side=side,normalized_columns=en.r,max_individual=maxcol,
            random_field_relative=relative(y.ravel(),explicit@x),transpose_relative=relative(packed.adj(load),target),
            work_relative=abs(left-right)/max(1.,abs(left),abs(right))))
    x=rng.normal(size=shell.size)
    dy=shell.basis.apply(x)
    F=rng.normal(size=dy.shape)
    g=shell.jet_adjoint(F)
    l=np.vdot(dy,F);r=x@g
    return dict(independent_chart_checks=cases,native_all_jet_virtual_work_relative=float(abs(l-r)/max(1.,abs(l),abs(r))))


def objective(sh,contact,x,theta,d,penalty,pose=None,shift=None):
    t=time.perf_counter();ue,g=sh.energy_gradient(x);ts=time.perf_counter()-t
    t=time.perf_counter();e,c,gd,m,stats=contact.value(x,theta,d,penalty,pose,shift);tc=time.perf_counter()-t
    return dict(u=ue+e,g=g+c,shell_gradient=g,contact_gradient=c,m=m,ce=e,force=-gd,
                lab_force=np.asarray(stats['pose_force_N']),lab_moment=np.asarray(stats['pose_moment_Nmm']),
                active=[s['active_nodes'] for s in stats['fingers']],shell_s=ts,contact_s=tc)


def full_reference(old,sp,en,cases,p,nt):
    # Independent quadrature, original fixed pad centers and an all-node Band.
    # No dynamic-backend scan, cached activity, weights or centers are used.
    results=[]
    for x,theta,d,pose,shift in cases:
        results.append(dict(shell_gradient=np.zeros(len(x)),contact_gradient=np.zeros(len(x)),
            shell_energy=np.zeros(2),contact_energy=0.,gd=np.zeros(2),lab_force=np.zeros(3),lab_moment=np.zeros(3),
            stats=dict(h_mm=old.h,fingers=[dict(active_area_mm2=0.,active_nodes=0,peak_overlap_mm=0.,
                pressure_normal_force_N=0.) for _ in range(2)])))
    eq=old.sample('shoulder',[0.],[np.pi/2,3*np.pi/2],1)
    centers=skin(eq.grid.y0,-1,old.h)[0][0].copy()
    centers[:,1]+=SIGNS*p.radius
    def add_band(field,sign,w):
        band=Band(field,sign,w)
        for r,(x,theta,d,pose,shift) in zip(results,cases):
            rotation=pose@rotate_z(np.eye(3),theta).T
            pads=centers.copy()
            pads[:,1]+=SIGNS*d
            e,g,c,m,f=band.contribution(x,rotation,shift,pads,p.radius,p.penalty,r['stats'])
            r['contact_energy']+=e;r['contact_gradient']+=g;r['gd']+=c
            r['lab_force']+=f;r['lab_moment']+=m
    g=old.grid
    u=np.arange(nt)*2*np.pi/nt
    qmax=min(model.L,np.ceil(.30*g.nr/model.L)*model.L/g.nr)
    for chart,side,idx in model.groups(old):
        for j in idx:
            field=view_at(old,sp,en,chart,g.q[[j]],u,side,j)
            y=field.grid.y0
            w=np.linalg.norm(np.cross(y[1],y[2]),axis=-1)*g.w[j]*(2*np.pi/nt)
            row=matrix(field)
            for r,(x,*_) in zip(results,cases):
                energy,grad=elastic(y,row,x,w,old.Cm,old.Cb)
                r['shell_energy']+=energy;r['shell_gradient']+=grad
            if chart!='shoulder' or g.q[j]>=qmax:
                add_band(field,-side if chart=='shoulder' else side,w)
    points,gauss=np.polynomial.legendre.leggauss(3)
    edges=np.linspace(0.,qmax,p.contact_radial+1)
    radial=((edges[:-1,None]+edges[1:,None])/2+np.diff(edges)[:,None]*points/2).ravel()
    weights=(np.diff(edges)[:,None]*gauss/2).ravel()
    angular=np.arange(p.contact_angular)*2*np.pi/p.contact_angular
    for side in (1,-1):
        for q,w in zip(radial,weights):
            field=view_at(old,sp,en,'shoulder',np.array([q]),angular,side)
            y=field.grid.y0
            measure=np.linalg.norm(np.cross(y[1],y[2]),axis=-1)*w*(2*np.pi/len(angular))
            add_band(field,-side,measure)
    return results


def main():
    parse=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out'):
        parse.add_argument('--'+key,type=Path,required=True)
    parse.add_argument('--archive',type=Path)
    parse.add_argument('--reference-result',type=Path,default=model.BASE/'results/contact_dense_seed_residual_4f20805d.json')
    parse.add_argument('--fit-cache',type=Path)
    parse.add_argument('--reference-cache',type=Path)
    parse.add_argument('--legacy-reference-sha256',help='Expected SHA-256 of a complete legacy H150 h0.6 F5 H0 cache; triggers an independent physical replay')
    parse.add_argument('--operator-cache',type=Path)
    a=parse.parse_args();a.nt=256
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    model.check(model.sha(a.reference_result)==REFERENCE_RECEIPT_SHA256,'The frozen dense F5 reference receipt differs')
    ref=json.loads(a.reference_result.read_text())
    for script,expected in ref['scripts_sha256'].items():
        model.check(model.sha(model.HERE/script)==expected,'The physical dense reference source differs: '+script)
    planfile=model.BASE/'parameters/contact_phase_halfstep_plan_4f20805d.json'
    model.check(model.sha(planfile)==SOURCE_PLAN_SHA256,'The frozen F5 source plan differs')
    plan=json.loads(planfile.read_text())
    with tempfile.TemporaryDirectory() as temp:
        p,row,x,d,parent=model.unpack_parent(a,plan,Path(temp))
        model.check(parent==ref['source'] and row['index']==ref['source_index']==3 and
                    model.rawsha(x)==ref['source_x_sha256'] and model.rawsha(d)==ref['source_d_sha256'],
                    'The frozen parent case, 30-degree field or finger coordinates differ')
        out=dict(stage='source',source=parent,index=3,x_sha256=model.rawsha(x),d_sha256=model.rawsha(d),
            scripts_sha256={k:model.sha(model.HERE/k) for k in (Path(__file__).name,'contact_compact_backend_4f20805d.py','contact_compact_mapped_4f20805d.py','contact_dense_seed_residual_4f20805d.py','contact_dense_space_correction_4f20805d.py','contact_phase_analytic_source_4f20805d.py')},
            reference_result_sha256=model.sha(a.reference_result),physical_states_optimized=0)
        model.save(a.out,out)
        old=model.FreeShell(a.cache,8,64,6,4,.6,angles=model.phase_angles(5.),grid_dir=a.grid_dir)
        sp=AnalyticCapSpectrum(model.Q151Geometry.from_cache(a.cache),model.components)
        old._geom=sp.geometry
        out.update(stage='old_loaded',rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        model.save(a.out,out)
        identity=dict(geometry=plan['input_sha256'],source_sha256=model.sha(model.HERE/'contact_phase_source_subspace_stream_4f20805d.py'),
            polar_sha256=model.sha(model.HERE/'contact_phase_analytic_source_4f20805d.py'),
            polar_formula_sha256=model.sha(model.HERE/'contact_phase_cap_spectrum_4f20805d.py'),frozen_f5=parent['inputs_sha256'],plan_sha256=model.sha(planfile))
        if a.fit_cache and a.fit_cache.exists():
            with np.load(a.fit_cache,allow_pickle=False) as data:
                compact=data['compact'];saved=json.loads(str(data['meta']))
                model.check(saved['identity']==identity and saved['array_sha256']==model.rawsha(compact),'Wrong cached source QR')
        else:
            compact,_=model.fit_factor(old,sp)
            if a.fit_cache:
                temp=a.fit_cache.with_name(a.fit_cache.name+'.tmp')
                with temp.open('wb') as handle:
                    np.savez(handle,compact=compact,meta=json.dumps(dict(identity=identity,array_sha256=model.rawsha(compact)),sort_keys=True))
                temp.replace(a.fit_cache)
        n=len(old.basis.extra)
        en=model.Completion(compact[:,:n],compact[:,n:],sp,24,plan['relative_tolerance'])
        out.update(stage='source_fit',rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        model.save(a.out,out)
        t=time.perf_counter()
        base,rich,h,A=back.make_shells(a,old,sp,en)
        out['reference_blocks_and_shell_seconds']=time.perf_counter()-t
        out['reference_cache_identity']=base.compact_reference_identity
        W=rich.whitener(A);Wo=base.whitener(A[:,:old.size])
        out['actual_W_dims']=[list(Wo.shape),list(W.shape)]
        out['actual_W_ranks']=[int(np.linalg.matrix_rank(Wo)),int(np.linalg.matrix_rank(W))]
        mask=((base.grid.d<=.1*D)&(base.grid.side>0))[:,None]
        out['mean_pose_rows_relative']=max(base.compact_uncached_upper_relative,rich.compact_uncached_upper_relative)
        out['normalized_upper_row_errors']=[sh.compact_upper_row_errors.tolist() for sh in (base,rich)]
        out['cached_upper_rows_equal']=bool(np.array_equal(rich.frame(mask),A) and np.array_equal(base.frame(mask),A[:,:old.size]))
        out['old_reference_block_exact']=bool(np.array_equal(base.reference_stiffness(),h[:old.size,:old.size]))
        out['field']=field_tests(sp,en,rich)
        out['stage']='shell';model.save(a.out,out)
        t=time.perf_counter();ct=back.DynamicContact(old,base,sp,en,p)
        out['contact_setup_seconds']=time.perf_counter()-t
        theta=np.deg2rad(30.)
        xr=np.pad(x,(0,en.r))
        rng=np.random.default_rng(15130)
        z=rng.normal(size=W.shape[1]);z/=np.linalg.norm(z)
        probe=xr+W@(.01*z)
        # The second software trial exercises left-composed lab pose and distinct finger coordinates.
        # Its thickness, penalty, nodes and allowed shell coordinates remain those of the signed case.
        changed_rotation=Rotation.from_rotvec([.0015,-.001,.00075]).as_matrix()
        cases=[(xr,theta,d,np.eye(3),np.zeros(3)),
               (probe,theta+np.deg2rad(5.),d+np.array([.015,-.010]),changed_rotation,np.array([.03,-.02,.01]))]
        experiment=model.Experiment(rich,ct,p)
        out['normal_experiment_entry']=dict(allowed=int(experiment.W.shape[1]),
            upper_equations=relative(experiment.constraint_rows,A),
            positive_upper_pose=bool(experiment.pose_branch(xr,False)['proper_pose']))
        W=experiment.W
        del experiment
        initial_assembly=objective(base,ct,x,theta,d,p.penalty)
        actual=[];diags=[]
        for trial,ang,finger,pose,shift in cases:
            actual.append(objective(rich,ct,trial,ang,finger,p.penalty,pose,shift))
            diags.append(ct.diagnostics())
        stored=ref['common_analytic_candidate_at_saved_state']
        seed=actual[0];norm=lambda y:float(np.linalg.norm(y,np.inf))
        out['seed']=dict(potential_J=seed['u']/1000,torque_Nm=seed['m']/1000,
            force_N=seed['force'].tolist(),contact_J=seed['ce']/1000,
            old_g_inf=norm(Wo.T@initial_assembly['g']),rich_g_inf=norm(W.T@seed['g']),
            old_g_l2=float(np.linalg.norm(Wo.T@initial_assembly['g'])),rich_g_l2=float(np.linalg.norm(W.T@seed['g'])),
            reference_old_g_inf=stored['scaled_in_old_space']['g_scaled_inf'],
            reference_rich_g_inf=stored['scaled_in_actual_space']['g_scaled_inf'],
            old_upper_constraint=norm((A[:,:old.size]/np.linalg.norm(A[:,:old.size],axis=1)[:,None])@x),
            rich_upper_constraint=norm((A/np.linalg.norm(A,axis=1)[:,None])@xr),
            old_rich_common_energy_difference_J=float((initial_assembly['u']-seed['u'])/1000),
            old_rich_common_gradient_relative=relative(initial_assembly['g'],seed['g'][:old.size]))
        seedcheck=out['seed']
        seedcheck['matches_saved_physical_readback']=bool(
            np.isclose(seedcheck['potential_J'],stored['potential_J'],rtol=2.e-8,atol=2.e-10) and
            np.isclose(seedcheck['torque_Nm'],stored['drive_torque_Nm'],rtol=2.e-8,atol=2.e-10) and
            np.allclose(seedcheck['force_N'],stored['force_N'],rtol=2.e-8,atol=2.e-8) and
            np.isclose(seedcheck['old_g_l2'],stored['scaled_in_old_space']['g_scaled_l2'],rtol=1.e-6,atol=1.e-8) and
            np.isclose(seedcheck['rich_g_l2'],stored['scaled_in_actual_space']['g_scaled_l2'],rtol=1.e-6,atol=1.e-8) and
            max(seedcheck['old_upper_constraint'],seedcheck['rich_upper_constraint'])<1.e-7)
        out['dynamic_screen_at_seed_and_changed_angle']=diags
        out['stage']='seed';model.save(a.out,out)
        # Warm timings include the exact all-node position scan and its actual derivative rows.
        timings={}
        for sh,v in ((base,x),(rich,xr)):
            measured=[objective(sh,ct,v,theta,d,p.penalty) for _ in range(5)]
            timings[str(sh.size)]=dict(shell_seconds=[w['shell_s'] for w in measured],
                contact_seconds=[w['contact_s'] for w in measured],total_seconds=[w['shell_s']+w['contact_s'] for w in measured])
        out['warm_evaluation_timings']=timings
        out['peak_rss_through_warm_evaluations_kib_linux']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        out['stage']='timed';model.save(a.out,out)
        t=time.perf_counter()
        independent=full_reference(old,sp,en,cases,p,a.nt)
        out['full_all_band_reference_seconds']=time.perf_counter()-t
        checks=[]
        for (v,ang,finger,pose,shift),measure,r in zip(cases,actual,independent):
            full=r['shell_gradient']+r['contact_gradient']
            checks.append(dict(theta_deg=float(np.rad2deg(ang)),coordinate_l2=float(np.linalg.norm(v)),new_coordinate_l2=float(np.linalg.norm(v[old.size:])),
                potential_difference_J=float((measure['u']-sum(r['shell_energy'])-r['contact_energy'])/1000),
                center_travel_mm=finger.tolist(),translation_mm=shift.tolist(),rotation_matrix=pose.tolist(),
                contact_difference_J=float((measure['ce']-r['contact_energy'])/1000),
                torque_difference_Nm=float((measure['m']-r['lab_moment'][2])/1000),
                lab_resultant_abs_inf_N=norm(measure['lab_force']-r['lab_force']),
                lab_moment_abs_inf_Nm=norm(measure['lab_moment']-r['lab_moment'])/1000,
                force_abs_difference_N=np.abs(measure['force']+r['gd']).tolist(),
                shell_gradient_relative=relative(measure['shell_gradient'],r['shell_gradient']),
                contact_gradient_relative=relative(measure['contact_gradient'],r['contact_gradient']),
                projected_gradient_relative=relative(W.T@measure['g'],W.T@full),
                projected_gradient_abs_inf=norm(W.T@(measure['g']-full)),active_nodes=measure['active'],
                full_active_nodes=[v['active_nodes'] for v in r['stats']['fingers']]))
        out['full_reference_checks']=checks
        out['peak_rss_kib_linux']=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        fieldpass=all(max(s[k] for k in ('max_individual','random_field_relative','transpose_relative','work_relative'))<1.e-7 for s in out['field']['independent_chart_checks'])
        out['passes_equivalence_checks']=bool(fieldpass and out['cached_upper_rows_equal'] and
            np.max(out['normalized_upper_row_errors'])<1.e-7 and out['actual_W_ranks']==[195,284] and
            out['old_reference_block_exact'] and out['seed']['old_rich_common_gradient_relative']<1.e-7 and
            out['normal_experiment_entry']['allowed']==284 and out['normal_experiment_entry']['positive_upper_pose'] and
            out['normal_experiment_entry']['upper_equations']<1.e-7 and out['seed']['matches_saved_physical_readback'] and out['field']['native_all_jet_virtual_work_relative']<1.e-7 and
            out['mean_pose_rows_relative']<1.e-7 and all(max(z[k] for k in ('shell_gradient_relative','contact_gradient_relative','projected_gradient_relative'))<1.e-7 and z['active_nodes']==z['full_active_nodes']
            and abs(z['potential_difference_J'])<1.e-9 and abs(z['torque_difference_Nm'])<1.e-8
            and z['lab_resultant_abs_inf_N']<1.e-7 and z['lab_moment_abs_inf_Nm']<1.e-8
            and max(z['force_abs_difference_N'])<1.e-7 for z in checks))
        out['within_600_MiB_through_equivalence']=bool(out['peak_rss_kib_linux']<=600*1024)
        out['stage']='complete';model.save(a.out,out)
        if not out['passes_equivalence_checks']:
            raise SystemExit('The compact operator differs from its independent full-grid reference. See the saved receipt.')


if __name__=='__main__':
    main()

