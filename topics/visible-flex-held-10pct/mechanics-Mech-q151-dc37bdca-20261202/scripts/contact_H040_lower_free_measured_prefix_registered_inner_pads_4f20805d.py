"""Recover the original quadrature of an H040 lower-free chronological prefix on its own material field."""
import argparse
from contextlib import ExitStack
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import sys
import traceback

from contact_639_remaining_first_return_readback_cache_4f20805d import BASE, check, digest, save
import contact_639_remaining_first_return_readback_cache_4f20805d as continuation


def run(a):
    check(digest(a.weight_plan)==a.weight_plan_sha256 and digest(a.resume)==a.resume_sha256 and
          digest(a.registration)==a.registration_sha256,'Different path registration')
    plan=json.loads(a.weight_plan.read_bytes())
    reg=json.loads(a.resume.read_bytes())
    check(a.resume_sha256==plan['resume_sha256'] and a.registration_sha256==reg['source_registration_sha256'] and
          reg['owner_module']==plan['owner'] and digest(continuation.__file__)==plan['continuation_sha256'],
          'Different path, geometry cache or original numerical owner')
    # This owner selects the original numerical runtime before importing the material modules.
    import importlib
    owner=importlib.import_module(reg['owner_module'])
    check(digest(owner.__file__)==reg['original_script_sha256'] and reg['control_rows_sha256']==plan['A'] and
          reg['allowed_frame_sha256']==plan['W'] and reg['springs']==plan['springs'] and reg['allowed_shell']==633,
          'Different six controlled rows or physical frame')
    from contact_source_path_inputs_4f20805d import member
    from contact_thin_compliant_history_K12_signed_4f20805d import branch_archive
    import contact_resume_4f20805d as frozen

    rr,pack=branch_archive(reg,a.grid_dir/'restart')
    with pack:
        report_bytes=member(pack,rr,'source_geometry_and_contact.json')
        pointer_bytes=member(pack,rr,'source_path_progress.json')
        check(sha256(report_bytes).hexdigest()==plan['own_quadrature_sha256'] and
              sha256(pointer_bytes).hexdigest()==reg['pointer_sha256'],'Different actual parent source evidence')
        report=json.loads(report_bytes)
        model=json.loads(pointer_bytes)['physical_model']
    expected=report['reference_weights']
    coords=report['fine_band_material_nodes']
    check(len(expected)==len(coords)==25 and expected==model['reference_weights'] and
          report['centers']==model['centers']==plan['centers'] and model['geometry']==plan['geometry'] and
          model['A']==plan['A'] and model['W']==plan['W'] and model['H0']==plan['H0'] and
          model['pad']==plan['pad'] and model['spring_coordinates']==plan['springs'],
          'Different physical contact rule, two fingers or material geometry')
    did_run=False
    with ExitStack() as stack:
        original_freeze=frozen.freeze
        def freeze(root, manifest):
            nonlocal did_run
            pair=original_freeze(root,manifest)
            if sys._getframe(2).f_code is not owner.run.__code__:
                return pair
            check(not did_run,'The same material path initialized its source twice')
            did_run=True
            sys.path.insert(0,str(pair[0]))
            try:
                import numpy as np
                from contact_cycle_4f20805d import Contact
                from contact_F15_30deg_fine_4f20805d import raw
            finally:
                del sys.path[0]
            initialize=Contact.__init__
            def construct(cp, shell, radial, angular, radius=10.):
                initialize(cp,shell,radial,angular,radius)
                masses=[raw(b.weights) for b in cp.bands]
                local_coords=[dict(q=raw(b.q),u=raw(b.u),side=raw(b.side)) for b in cp.bands]
                changed=[i for i,(got,want) in enumerate(zip(masses,expected,strict=True)) if got!=want]
                evidence=dict(radial=radial,angular=angular,receiver_centers=raw(cp.rest_centers),
                              target_centers=report['centers'],constructed_weights=masses,expected_weights=expected,
                              changed=changed,source_coordinate_agreement=local_coords==coords,complete=False)
                save(a.out/'actual_prefix_quadrature_replay.json',evidence)
                check((radial,angular)==(96,3072) and raw(cp.rest_centers)==report['centers'] and local_coords==coords and
                      0 not in changed,'Different receiving centers, material nodes or native exterior measure')
                if changed:
                    bank_run, archive = branch_archive(plan['bank'],a.grid_dir/'registered_original_weights')
                    with archive:
                        index_blob=member(archive,bank_run,'captured_pad_weights/index.json')
                        check(sha256(index_blob).hexdigest()==plan['bank']['index_sha256'],'Changed quadrature source index')
                        index=json.loads(index_blob)
                        rows={r['index']:r for r in index['rows'] if r['radial']==radial}
                        check(index['complete'] and len(rows)==25 and index['source_geometry']==model['geometry'],
                              'Different geometry or coverage')
                        for i in changed:
                            row=rows[i]
                            b=cp.bands[i]
                            check(row['angular']==angular and row['path']==f'captured_pad_weights/r{radial}_b{i:02d}.npz' and
                                  row['weight_sha256']==expected[i] and row['shape']==list(b.weights.shape) and
                                  all(row[k+'_sha256']==coords[i][k] for k in ('q','u','side')),'Different band registration')
                            data=member(archive,bank_run,row['path'])
                            check(sha256(data).hexdigest()==row['npz_sha256'],'Changed original weight archive member')
                            with np.load(BytesIO(data),allow_pickle=False) as arrays:
                                values=arrays['weights'].copy()
                                check(all(np.array_equal(arrays[k],getattr(b,k)) for k in ('q','u','side')),
                                      'Different material points in stored area data')
                            check(raw(values)==expected[i] and values.shape==b.weights.shape and values.dtype==b.weights.dtype and
                                  np.array_equal(values>0,b.weights>0) and
                                  np.linalg.norm(values-b.weights)<2e-12*max(np.linalg.norm(values),np.finfo(float).tiny),
                                  'Different support or surface measure')
                            b.weights=values
                check([raw(b.weights) for b in cp.bands]==expected,'Incomplete original receiver quadrature')
                evidence['complete']=True
                save(a.out/'actual_prefix_quadrature_replay.json',evidence)
            stack.callback(setattr,Contact,'__init__',initialize)
            Contact.__init__=construct
            return pair
        stack.callback(setattr,frozen,'freeze',original_freeze)
        frozen.freeze=freeze
        result=continuation.run(a)
        check(did_run,'The actual numerical owner did not load its frozen material')
        return result


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('registration','cache','grid-dir','out','resume','weight-plan'):
        parser.add_argument('--'+key,type=Path,required=True)
    for key in ('registration-sha256','resume-sha256','weight-plan-sha256'):
        parser.add_argument('--'+key,required=True)
    parser.add_argument('--through-index',type=int,choices=range(145),default=144)
    parser.add_argument('--kernel-cache-mib',type=float,default=-1.)
    parser.add_argument('--tile-rings',type=int,default=4)
    parser.add_argument('--minutes',type=float,default=270.)
    args=parser.parse_args()
    args.stage='select'
    try:
        sys.exit(run(args))
    except Exception as exc:
        save(args.out/'failure_registered_prefix.json',dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:]))
        raise
