"""Continue from the signed 657 membrane geometry and its retained material search."""
import argparse
from contextlib import contextmanager
import inspect
import json
from pathlib import Path
import traceback
from unittest.mock import patch

import contact_H080_soft_sync90_657_continue_with_measured_direction_model_quality_4f20805d as quality

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
ORIGIN = quality.ORIGIN
STOP = quality.STOP
COMPARISON = 'H080_657_signed_geometry_and_live_parent_comparison.json'
BASE_QUALITY = '79cf4ace009b1ad16c4b431852feae39824ec6374fea3bbadddf7af45abba098'
SEED_RECEIPT = '9dc30f135806bbbbb0d20806816dbb88cfe86cd597203861177a09614600b81b'
MEMBER = ['middle_membrane_657/geometry.json',1051,
          'c8f1c4e51c4f12bed1882c73645f7ed5c38f5291849bed6862d248f22ebbaf4d']
check, signed, script = quality.check, quality.signed, quality.script
digest, actual, cli_args = quality.digest, quality.actual, quality.cli_args
check_model, feedback_value = quality.check_model, quality.feedback_value
original_plan, original_marker = quality.plan, quality.marker


def plan(ref):
    with patch.object(quality,'HERE',HERE):
        p=original_plan(ref)
    check(p['radius_implementation']==[Path(quality.__file__).resolve().relative_to(BASE).as_posix(),
          BASE_QUALITY] and digest(signed(p['radius_implementation']))==BASE_QUALITY and
          p['geometry_readback'][1]==SEED_RECEIPT and p['geometry_member']==MEMBER,
          'Different registered geometry or measured-radius implementation')
    return p


def registration(p):
    doc=json.loads(signed(p['geometry_readback']))
    reg=doc['registered_geometry_and_frame']
    cov=doc['previous_work_coverage']
    check(doc['read_complete'] and doc['physical_plan']==p['inner_plan'] and
          reg['geometry_source']==MEMBER and doc['continuation'] and cov['previous_names_all_present'] and
          cov['previous_inventory_sha256']==cov['current_inventory_sha256'] and
          cov['unchanged_bytes']==cov['previous_members']==cov['current_members'] and
          doc['physical_stop']['message']=='Different frozen principal middle-strain direction',
          'Different original 657 geometry and verified prior workspace')
    return doc,reg


def marker(p,ref,resume,run,attempt,source,case):
    return dict(original_marker(p,ref,resume,run,attempt,source,case),
                radius_implementation=p['radius_implementation'],
                geometry_readback=p['geometry_readback'],geometry_member=p['geometry_member'])


@contextmanager
def producer_scope():
    with patch.object(quality,'HERE',HERE), patch.object(quality,'plan',plan), patch.object(quality,'marker',marker):
        yield


def prior_origin(z,receipt,p,ref):
    with producer_scope():
        return quality.prior_origin(z,receipt,p,ref)


FROZEN = """    if frozen is not None:
        fv = np.asarray(frozen['principal_tangent'])
        old_axis = np.asarray(frozen['linear_coefficients'])
        check(frozen['peak'] == hit and frozen['site'] == patch and
              np.allclose(tensor@fv,vals[0]*fv,atol=2e-11,rtol=2e-8) and
              np.allclose(fv,v,atol=2e-11,rtol=2e-8) and np.allclose(old_axis,axis,atol=2e-11,rtol=2e-8),
              'Different frozen principal middle-strain direction')
        axis = old_axis"""
REPLAY = """    patch,axis=registered_geometry(frozen,hit,patch,tensor,vals,v,axis,sites)"""
DERIVATIVE = """    check(foot.size == 3 and abs(jets[0]) < 1e-12 and np.isclose(response,1,rtol=2e-8,atol=2e-11),"""


def bind_geometry(inner,a,p):
    doc,reg=registration(p)
    physics=json.loads(signed(p['inner_plan']))
    parent=json.loads(signed(physics['parent_receipt']))
    check(doc['parent_receipt']==physics['parent_receipt'] and reg['parent_slices']==parent['frame'],
          'Different original 654-frame owner')
    np=inner.np
    state=dict(schema='q151-h080-657-registered-geometry-comparison-v1',source=p['geometry_readback'],
               geometry_member=MEMBER,old_operator=parent['operator'],expected_657_operator=reg['operator'],
               parent_point=parent['current_point'],parent_frame=parent['frame'],expected_657_frame=reg['frame'],
               signed_geometry=reg['geometry'],checks={},observed={},complete=False)
    out=a.out/COMPARISON

    def report():
        # Keep diagnostic scalars readable even when the original numerical check detects a nonfinite value.
        data=json.loads(json.dumps(state,allow_nan=True),parse_constant=lambda token:token)
        inner.save(out,data)

    def require(flags,reason):
        state['checks'].update({k:bool(value) for k,value in flags.items()})
        report()
        check(all(flags.values()),reason+': '+', '.join(k for k,v in flags.items() if not v))

    def registered_geometry(frozen,hit,candidate,tensor,values,v,axis,sites):
        site=frozen['site']; fv=np.asarray(frozen['principal_tangent']); old_axis=np.asarray(frozen['linear_coefficients'])
        fixed=('label','source_peak','sigma0','u0','radius_mm')
        metric_keys=('g_sigma_sigma','g_sigma_u','g_u_u','sigma_bound')
        observed=state['observed']
        observed.update(peak=hit,fresh_site=candidate,site_exact={k:bool(site[k]==candidate[k]) for k in candidate},
                        tensor=tensor.tolist(),eigenvalues=values.tolist(),principal_tangent=v.tolist(),
                        linear_coefficients=axis.tolist(),eigen_residual=(tensor@fv-values[0]*fv).tolist())
        # The four floating coefficients below are inputs of the retained physical basis.
        # Check them in the native geometry tolerance, then feed the registered coefficients to Footprints.
        close=lambda left,right: np.allclose(left,right,rtol=2e-8,atol=2e-11)
        flags=dict(peak=frozen['peak']==hit, site_fields=set(site)==set(candidate),
                   site_owner=all(site[k]==candidate[k] for k in fixed),
                   source_radius=site['radius_mm']==sites[0]['radius_mm'] and sites[0]['label']=='plus_pad',
                   tensor=close(tensor,frozen['middle_strain_tensor']),
                   frozen_principal_equation=close(tensor@fv,values[0]*fv),
                   principal_direction=close(fv,v),linear_direction=close(old_axis,axis))
        flags.update({k:close(candidate[k],site[k]) for k in metric_keys})
        require(flags,'Different actual 654 geometry or principal direction')
        return dict(site), old_axis.copy()

    def record_derivative(size,jets,response):
        f=reg['geometry']
        state['observed'].update(basis_size=int(size),jets=jets.tolist(),dimensionless_derivative=float(response))
        require(dict(three_columns=size==3,zero_at_peak=abs(jets[0])<1e-12,
                     jets_match_registered=np.allclose(jets,f['material_jets_at_site'],rtol=2e-8,atol=2e-11),
                     derivative_matches_registered=np.isclose(response,f['dimensionless_derivative'],
                                                               rtol=2e-8,atol=2e-11),
                     original_unit_derivative=np.isclose(response,1.,rtol=2e-8,atol=2e-11)),
                'Different measured three-column local basis or directional derivative')

    def live_tensor(tensor,vals,hit):
        state['observed'].update(peak=hit,tensor=tensor.tolist(),eigenvalues=vals.tolist())
        require(dict(original_peak_eigenstrain=np.isclose(vals[0],hit['strain'],rtol=2e-8,atol=2e-11)),
                'Different current principal middle strain at the registered peak')

    original=inner.linear_membrane
    body=inner.change_once(inspect.getsource(original),FROZEN,REPLAY)
    anchor="    check(np.isclose(vals[0],hit['strain'],rtol=2e-8,atol=2e-11),"
    body=inner.change_once(body,anchor,"    live_tensor(tensor,vals,hit)\n"+anchor)
    body=inner.change_once(body,DERIVATIVE,
                           "    record_derivative(foot.size,jets,response)\n"+DERIVATIVE)
    scope=dict(original.__globals__,registered_geometry=registered_geometry,record_derivative=record_derivative,live_tensor=live_tensor)
    exec(compile(body,original.__code__.co_filename+'::registered_657_geometry','exec'),scope)
    evaluated=scope[original.__name__]

    def use(shell,x,sites,faces,frozen=None):
        try:
            state['observed'].update(x=inner.raw(x),H0=inner.raw(shell._reference))
            require(dict(parent_x=inner.raw(x)==parent['current_point'][0],
                         parent_H0=inner.raw(shell._reference)==parent['frame']['H0'],
                         live_parent_face=faces==parent['face_grids']['48x512'],
                         frozen_member=frozen==reg['geometry']),
                    'Different registered parent field or frozen geometry')
            refs=[MEMBER,reg['embedded_field']]
            for block in reg['registration'].values():
                refs.append(block['source'])
                refs.extend(v[:3] for v in block['arrays'].values())
            actual_members=[]
            for name,size,sha in refs:
                path=a.out/name
                got=[name,path.stat().st_size,inner.digest(path)] if path.is_file() else [name,None,None]
                actual_members.append(got)
            state['observed']['retained_members']=actual_members
            require(dict(retained_members=actual_members==refs),'Different geometry, natural frame or saved material arrays')
            foot,proof=evaluated(shell,x,sites,faces,frozen)
            require(dict(returned_registered_geometry=proof==reg['geometry']),
                    'Different returned three-column registration')
            state['complete']=True
            report()
            return foot, proof
        except Exception as exc:
            state['error']=dict(type=type(exc).__name__,message=str(exc))
            report()
            raise

    return patch.object(inner,'linear_membrane',use)


def run(a):
    ref=actual(a.plan,a.plan_sha256)
    p=plan(ref)
    inner=script(p['inner_worker'])
    with producer_scope(), bind_geometry(inner,a,p):
        return quality.run(a)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out','resume'):
        cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--resume-sha256',required=True)
    cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--minutes',type=float,default=270.)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    args=cli.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as exc:
        args.out.mkdir(parents=True,exist_ok=True)
        data=dict(type=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-5000:])
        (args.out/STOP).write_text(json.dumps(data,separators=(',',':'))+'\n',encoding='utf-8')
        raise
