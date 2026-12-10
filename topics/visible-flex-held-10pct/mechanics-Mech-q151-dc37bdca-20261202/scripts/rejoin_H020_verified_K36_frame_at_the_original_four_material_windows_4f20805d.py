"""Join the original H020 +72 stored block to byte-identical raw K36 operators.

The earlier 1859 equilibrium is *not* simulated or supplied as a synthetic
endpoint.  The continuation starts from the independent 1931-coordinate
archive; its own complete saved force and endpoint checks still run.
"""
import argparse
from contextlib import contextmanager
from hashlib import sha256
import inspect
import json
from pathlib import Path
import sys
import tempfile
import time
from types import SimpleNamespace
from unittest.mock import patch
import numpy as np

from contact_F15_30deg_fine_4f20805d import BASE,DEFAULT,check,digest,raw,save

REGISTRATIONS={
    "assembly": [
        "scripts/contact_H020_K36_membrane_extrema_72_4f20805d.py",
        "dec3be968fb652f4466e4a0fbe8f11f09c488b8619545acad011d6cccb708b13"
    ],
    "assembly_plan": [
        "parameters/contact_H020_out295_K36_membrane_peak_windows_4f20805d.json",
        "7b1519b3dd33aac7cc5b0a55a5ac0b7832bfe5dec64bea4ab4050c3c632c300b"
    ],
    "windows": [
        "scripts/contact_H020_soft_free295_same_signed_membrane_windows_and_4096_correction_4f20805d.py",
        "623d8a7171fb24d369b98fa16d693ccbe43c8e8aba779db26a973e9f8e0b3dcf"
    ],
    "windows_plan": [
        "parameters/contact_H020_soft_free295_same_signed_membrane_windows_and_4096_correction_4f20805d.json",
        "f05ed15e70c1c6bfe688a2d5ec0c4a4427e91f4b747e12410c2726f2fa514fde"
    ],
    "progress": [
        "results/runs/47498768423/extension-1-contact-H020-soft-free-out295-actual-K32-to-K36-phase-fine-1859/output/progress.json",
        "290e20b6f63db56d2d7888c8e65b94012b03356b19325e53f8ed92f8ed6090a8"
    ],
    "appended": [
        "results/runs/47509241740/extension-1-contact-H020-soft-free-out295-K36-actual-membrane-hotspots-1931/output/field/progress.json",
        "31b59e409c322b86d25d39248db2816ba1910e67add5f7604815f2138f7604d2"
    ],
    "angles": [
        "scripts/contact_H020_K36_membrane_window_measured_source2048_4f20805d.py",
        "5b10fd5047e2b0bc521b14a8a5b5b186b22506c05bcd9f03fe38a0701a7bfad5"
    ]
}


def signed(key):
    rel,expected=REGISTRATIONS[key]
    path=BASE/rel
    check(digest(path)==expected,'Different signed H020 '+key)
    return path


def doc(key):
    return json.loads(signed(key).read_bytes())


def earlier_control(plan,folder,member):
    # Use only the original signed progress record, not the unavailable NPZ.
    from contact_measured_finer_pad_field_4f20805d import archive as native
    q=plan['anchor']
    st=doc('progress')
    prior=st['model_contract']
    current=prior
    while 'parent_contract' in current:
        current=current['parent_contract']
    check(REGISTRATIONS['progress'][1]==q['progress_sha256'] and
          (st['state_sha256'],st['x_sha256'],st['d_sha256'])==
          (q['endpoint_sha256'],q['x_sha256'],q['d_sha256']) and
          (prior['K'],prior['M'],prior['gap'],prior['end'],prior['contact_radial'],prior['contact_angular'],prior['penalty'])==
          (36,8,'compliant','free',96,3072,128.) and
          all(prior[k]==plan['frame_identity'][k] for k in ('A_sha256','W_sha256')),
          'Changed earlier K36 registration')
    rec,z=native(current['source'],folder)
    with z:
        cycle=json.loads(member(z,rec,'cycle.json'))
    check(len(cycle['states'])==145 and abs(cycle['states'][59]['theta_deg']-295.)<1e-8 and
          rec['run_id']==current['source']['run'] and rec['source_sha']==current['source']['source_sha'],'Different physical native cycle')
    return st,current,cycle['parameters']


def checked_windows(a,plan,bulk,cls,st,registration):
    q=plan['anchor']
    owners=[]
    for sub,what in (('reference','reference_identity'),('screen','screen_identity')):
        path=a.out/sub/'identity.json'
        check(digest(path)==registration[what],'Different original 1931 signed '+sub+' index')
        owners.append(json.loads(path.read_bytes())['owner'])
    owner=owners[0]
    frame=doc('appended')['model_contract']
    check(owner==owners[1] and owner['source']=='g5t512' and owner['plan']==frame['plan']==a.plan_sha256 and
          frame['origin']==owner['origin']==st['state_sha256'] and owner['x']==st['x_sha256'] and
          owner['d']==st['d_sha256'] and owner['patches']==frame['patches'] and
          frame['original_operator']==st['observed']['operator_identity'],
          'Different K36 field or stored 72 coefficients')
    stored=frame['patches']
    centers=[]
    check(len(stored)==4 and len(plan['signed_membrane_peaks'])==2,'Expected four distinct window registrations')
    for i,old in enumerate(stored):
        label=['compressive','tensile'][i//2]+('_opposite' if i%2 else '')
        x=plan['signed_membrane_peaks'][i//2]
        center=dict(chart=x['chart'],side=x['side'],q=x['q'],u=(x['u_rad']+(i%2)*np.pi)%(2*np.pi))
        check(center==old['source_peak'] and old['label']==label and old['radius_to_equivalent_active_disk']==5.,
              'Different signed membrane extrema or opposite centers')
        areas=st['observed']['finger_area_mm2']
        check(len(areas)==2 and areas[0]==areas[1]>0 and old['radius_mm']==float(5.*np.sqrt(areas[0]/np.pi)),
              'Different signed contact area or measured equivalent radius')
        centers.append(dict(label=label,pressure_peak_material=center,area_mm2=areas[0]))
    observed=cls.from_pressure(bulk,centers,[5.])
    errors=[]
    for x,y in zip(stored,observed.patches,strict=True):
        check((x['label'],x['source_peak'])==(y['label'],y['source_peak']),'Different original footprint center')
        def G(r):
            return np.array([[r['g_sigma_sigma'],r['g_sigma_u']],[r['g_sigma_u'],r['g_u_u']]])
        delta=np.linalg.norm(G(y)-G(x),ord=np.inf)/max(1.,np.linalg.norm(G(x),ord=np.inf))
        errors.append(dict(label=x['label'],relative_metric=float(delta),radius_delta_mm=y['radius_mm']-x['radius_mm']))
        eps=128*np.finfo(float).eps
        check(delta<=eps and all(abs(y[k]-x[k])<=eps*max(1.,abs(x[k])) for k in ('sigma_bound','radius_mm'))
              and x['u0']==y['u0'] and x['sigma0']==y['sigma0'],'Different upper bounds or material metric')
    return cls(stored),owner,frame,errors


def restored(a,plan,archive,member,registration,source,open_reference,binding,receipt_dir):
    from contact_resume_4f20805d import freeze
    from contact_measured_finer_pad_field_4f20805d import reconstruct_shell
    import contact_H020_K36_membrane_extrema_72_4f20805d as assembly
    q=plan['anchor']
    check(plan==doc('assembly_plan') and a.plan_sha256==registration['assembly_plan_sha256']==REGISTRATIONS['assembly_plan'][1]
          and registration==doc('windows_plan')['signed_windows'] and (q['h_mm'],q['theta_deg'],q['index'],q['direction'])==
          (.2,295.,59,'increasing') and a.resume is None,'Different signed H020 material-window registration')
    st,original,phys=earlier_control(plan,a.grid_dir/'registered-fields',member)
    end=time.monotonic()+a.minutes*60
    def guard():
        if time.monotonic()>=end:raise TimeoutError('Retain signed original material work')
    delivered=open_reference(a,binding,guard)
    A0,W0,H0=[delivered[k] for k in ('A','W','H0')]
    clocked=dict(input=binding,field=REGISTRATIONS['progress'],source=source,original_zip_available=False,
                 raw_1859={k:raw(delivered[k]) for k in ('A','W','H0')},
                 prior_endpoint_used_for_controls_only=q['endpoint_sha256'],earlier_equilibrium_repeated=False)
    proof=receipt_dir/'H020_original_1859_and_1931_operator_transfer.json'
    save(proof,clocked)
    check(all(clocked['raw_1859'][k]==plan['frame_identity'][k+'_sha256'] for k in ('A','W','H0')),
          'The original registered K36 operators are required')
    env=json.loads(DEFAULT.read_bytes());mp=BASE/env['frozen_model_manifest']
    check(digest(mp)==env['frozen_model_manifest_sha256'],'Different material model manifest')
    manifest=json.loads(mp.read_bytes());check(manifest['source_fields_sha256']==original['geometry'],'Different registered material')
    gp=BASE/plan['geometry_plan'];check(digest(gp)==plan['geometry_plan_sha256'],'Different retained material chart')
    geometry_plan=json.loads(gp.read_bytes())
    for key,h in original['geometry'].items():
        check(digest(a.cache/key)==h,'Different material source '+key)
    with tempfile.TemporaryDirectory(prefix='q151-k36-membrane-') as td:
        imported=[Path(k).stem for k in original['model'] if Path(k).stem in sys.modules]
        frozen,_=freeze(Path(td),manifest);sys.path.insert(0,str(frozen.resolve()))
        from contact_cycle_4f20805d import FreeShell,Contact,Experiment
        from q151_geometry import Q151Geometry
        from contact_F15_native_frame_replay_4f20805d import loaded_sources
        from contact_H020_phase_radial_chart_4f20805d import enrich_radial_chart as k20
        from contact_H020_phase_K24_radial_chart_4f20805d import enrich_radial_chart as k24
        from contact_H020_phase_K28_radial_chart_4f20805d import enrich_radial_chart as k28
        from contact_H020_phase_K32_radial_chart_4f20805d import enrich_radial_chart as k32
        from contact_H020_phase_K36_radial_chart_4f20805d import enrich_radial_chart as k36
        from contact_material_footprint_ritz_4f20805d import Footprints
        from contact_footprint_shell_embedding_4f20805d import augmented_shell,augmented_contact
        from amplitude_radial_equilibrium_4f20805d import RadialRule
        from contact_footprint_source_work_4f20805d import shell_terms,contact_terms
        from contact_material_phase_on_pressure_footprints_4f20805d import PhasePressureStream
        from contact_source_predict_correct_4f20805d import LoadedControl,ShellRule
        from contact_H020_K36_membrane_stationary_4f20805d import stationary_field
        from contact_held_private_tile_transport_4f20805d import attach
        from contact_held_grid_from_terminal_4f20805d import difference
        from contact_held_peak_material_locations_4f20805d import read_locations
        from contact_F15_ritz_source_correct_4f20805d import compare_values
        check(loaded_sources(frozen,original['model'],(FreeShell,Contact,Experiment,Q151Geometry),imported)['actual_files_match_signed'],'Different original model')
        spec=geometry_plan['anchor']
        rr,pack=archive(spec,a.grid_dir/'registered-fields')
        with pack as z:
            source=json.loads(member(z,rr,'ritz_summary.json'))
            check(rr['outputs']['ritz_summary.json']['sha256']==spec['summary_sha256'] and source['target_allowed']==839,'Different K16 phase source')
        bulk,geom=reconstruct_shell(geometry_plan,source,original,phys,{'H0':None},a.cache,a.grid_dir,guard)
        p=argparse.Namespace(**phys);theta=float(np.deg2rad(q['theta_deg']))
        check((p.h,p.gap,p.end,p.finger_stiffness,p.radius,p.gtol,p.penalty)==(.2,'compliant','free',1.,10.,2e-5,128.),'Different springs or tolerances')
        p.contact_radial,p.contact_angular=96,3072
        for order,build in ((20,k20),(24,k24),(28,k28),(32,k32),(36,k36)):
            b=FreeShell(a.cache,16,128,order,8,.2,grid_dir=a.grid_dir);b._geom=bulk._geom
            bulk,_,_=build(bulk,b)
        bulk._reference=H0
        check((bulk.size,bulk.K,bulk.M)==(1863,36,8) and W0.shape==(1863,1857) and A0.shape==(6,1863) and len(bulk.basis.extra)==27,
              'Incorrect restored radial space')
        fcp=Contact(bulk,96,3072,10.)
        foot,owner,frame,errors=checked_windows(a,plan,bulk,Footprints,st,registration)
        check(foot.size==72,'Different additional material coordinates')
        shell=augmented_shell(bulk,foot)
        cp=augmented_contact(fcp,shell,foot)
        def unavailable():
            raise ValueError('Refuse to recompute a previously accepted reference border')
        mats,_=assembly.saved(a.out/'reference',owner,unavailable)
        check(set(mats)=={'cross','small','local','top'},'Unexpected K36 stored arrays')
        n=bulk.size
        W=np.block([[W0,mats['top']],[np.zeros((foot.size,W0.shape[1])),mats['local']]])
        H=np.block([[H0,mats['cross']],[mats['cross'].T,mats['small']]]);shell._reference=H
        A=np.column_stack((A0,np.zeros((6,foot.size))))
        check(W.shape==(1935,1929) and np.array_equal(W[:n,:1857],W0) and not W[n:,:1857].any()
              and np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@W))<1e-7,'Lost original admissible columns or upper constraints')
        def reuse(rows):
            check(rows.shape==A.shape and max(np.linalg.norm(rows-A,axis=1)/np.linalg.norm(A,axis=1))<2e-10,'Different upper frame')
            return W
        shell.whitener=reuse
        try:ex=Experiment(shell,None,p)
        finally:del shell.whitener
        ex.W=ex.Wrel=W;ex.constraint_rows=A
        contract=dict(origin=q['endpoint_sha256'],original_operator=st['observed']['operator_identity'],A=raw(A),W=raw(W),H0=raw(H),patches=foot.patches,
                      physical=1935,allowed_shell=1929,spring_coordinates=2,source='g5t512',common_face=[48,512],plan=a.plan_sha256)
        clocked.update(raw_1931={k:contract[k] for k in ('A','W','H0')},window_errors=errors,
                       expected_1931={k:frame[k] for k in ('A','W','H0')},contract_matches=(contract==frame))
        save(proof,clocked)
        check(contract==frame,'Different earlier 1931 coordinate operators')
        ctrl=LoadedControl(shell,ex,cp,W,p,theta,sha256(json.dumps(contract,sort_keys=True).encode()).hexdigest())
        def record(v):
            with (a.out/'material_tangent.jsonl').open('a',encoding='utf-8') as out:out.write(json.dumps(v)+'\n')
        budget=a.kernel_cache_mib
        def rule(order,nt,cap,share):
            st=PhasePressureStream(bulk,foot,record,SimpleNamespace(geometry=geom),None,'source',nt,None,cap,order,a.grid_dir,0,a.tile_rings,guard)
            if share:attach(st,a.grid_dir,budget*share,dict(plan=a.plan_sha256,frame=raw(W),order=order,angular=nt),guard)
            return ShellRule(st,'g%dt%d'%(order,nt))
        high=rule(5,512,32,1.)
        try:
            check(stationary_field.__qualname__=='run.<locals>.dispatch' and
                  Path(stationary_field.__code__.co_filename)==Path(str(signed('angles'))+'::actual_parent'),
                  'The complete registered downstream replay is required')
            # The measured 1024 field and following 2048/4096 checks are
            # performed by the original dispatch. It neither reads nor solves
            # the obsolete low-rule seed or old face inside this continuation.
            stationary_field(a.out/'field',ctrl,high,None,None,q,contract,guard,rule,None,[(3,512,16),(5,256,32)])
            raise ValueError('No measured parent transfer')
        finally:
            high.stream.close()


@contextmanager
def original_coordinates(binding,open_reference,receipt_dir):
    """Transfer at the actual pre-solve field request in the signed caller.

    Keep the archive readers which that caller has already imported, including
    the original signed K16 summary context.  No substitute K36 archive,
    endpoint, solver return value, or historical derivative is provided.
    """
    import contact_H020_K36_membrane_extrema_72_4f20805d as assembly
    import contact_H020_soft_free295_same_signed_membrane_windows_and_4096_correction_4f20805d as windows
    check(Path(assembly.__file__).resolve()==signed('assembly') and Path(windows.__file__).resolve()==signed('windows')
          and windows.assembly is assembly and assembly.load_field.__name__=='load_field',
          'Different original 72-column constructor')
    source=dict(helper=[str(Path(__file__).resolve().relative_to(BASE)),digest(Path(__file__))],
                originals=REGISTRATIONS,transfer='original K36 load_field call to the signed 1931 operator')
    def transfer(plan,folder):
        caller=sys._getframe(1)
        try:
            check(caller.f_code.co_name=='run' and caller.f_code.co_filename==str(signed('assembly'))+'::signed_material_windows'
                  and caller.f_globals.get('restore_windows') is windows.signed_windows,
                  'Only the existing signed-material-windows caller can request this transfer')
            local=caller.f_locals
            a,archive,member=local['a'],local['archive'],local['member']
            check(local['plan'] is plan and folder==a.grid_dir/'registered-fields',
                  'Unregistered material-window request')
            registration=caller.f_globals['registration']
        finally:
            del caller
        restored(a,plan,archive,member,registration,source,open_reference,binding,receipt_dir)
        raise ValueError('A K36 operator transfer never supplies an earlier field')
    with patch.object(assembly,'load_field',transfer):
        yield
