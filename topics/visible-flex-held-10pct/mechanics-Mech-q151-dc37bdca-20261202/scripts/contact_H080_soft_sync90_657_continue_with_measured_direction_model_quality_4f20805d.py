"""Continue the measured 657-coordinate field with radius feedback on newly formed directions."""
import argparse
from contextlib import contextmanager
from copy import copy
from hashlib import sha256
import importlib
import json
import math
import os
from pathlib import Path
import traceback
from unittest.mock import patch
from zipfile import ZipFile

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
SCHEMA = 'q151-h080-657-measured-radius-continuation-v1'
ORIGIN = 'H080_657_measured_radius_physical_origin.json'
STOP = 'H080_657_measured_radius_physical_stop.json'
MODEL = 'q151-h080-657-unshifted-direction-model-v1'
MODE = 'shifted Newton with measured shell secants and assembled contact'
INNER = '8fe0906636faf79fc147bdbcf6f18b1193b85135939eb2e88e2d893eb0854a55'
INNER_PLAN = 'c08862f376e1c8d42b55368359ded47bb1c1b04bf182812e9b28e3993dbd2ca6'
POLICY = 'be5a44fa9dc1a4c91d97f971148afdc6f2789293cce3fddb684ac1d323163441'
POLICY_PLAN = 'c2a3ee0e1273e3c7cd4aab89dcc7baf5fede7d1c7e9de994f7327e9ccf460ebd'


def check(ok, message):
    if not ok:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def signed(ref):
    path = (BASE / ref[0]).resolve()
    path.relative_to(BASE)
    data = path.read_bytes()
    check(digest(data) == ref[1], 'Different signed input ' + ref[0])
    return data


def script(ref):
    signed(ref)
    module = importlib.import_module(Path(ref[0]).stem)
    check(Path(module.__file__).resolve() == (BASE / ref[0]).resolve(), 'Different loaded implementation')
    return module


def plan(ref):
    p = json.loads(signed(ref))
    check(p['schema'] == SCHEMA and p['entry'] == [HERE.relative_to(BASE).as_posix(), digest(HERE.read_bytes())] and
          [p[k][1] for k in ('inner_worker','inner_plan','radius_helper','radius_policy')] ==
          [INNER, INNER_PLAN, POLICY, POLICY_PLAN], 'Different measured-radius continuation')
    check(json.loads(signed(p['inner_plan']))['entry'] == p['inner_worker'], 'Different physical implementation')
    signed(p['radius_helper'])
    signed(p['radius_policy'])
    return p


def actual(path, signature):
    ref = [Path(path).resolve().relative_to(BASE).as_posix(), signature]
    signed(ref)
    return ref


def marker(p, ref, resume, run, attempt, source, case):
    return dict(schema=SCHEMA, entry=p['entry'], plan=ref, inner_worker=p['inner_worker'],
                inner_plan=p['inner_plan'], radius_helper=p['radius_helper'], radius_policy=p['radius_policy'],
                resume=resume, execution=dict(run_id=run,attempt=attempt,source_commit=source,case=case))


def cli_args(ref, resume):
    return ['--plan','{task}/'+ref[0],'--plan-sha256',ref[1],'--cache','{cache}','--grid-dir','{grid}',
            '--out','{out}','--tile-rings','4','--minutes','270','--kernel-cache-mib','0',
            '--resume','{task}/'+resume[0],'--resume-sha256',resume[1]]


def prior_origin(z, receipt, p, ref):
    proof = receipt.get('measured_radius_producer')
    if ORIGIN not in z.namelist():
        check(proof is None, 'Missing prior measured-radius producer')
        return
    data = z.read(ORIGIN)
    check(proof and proof['entry'] == p['entry'] and proof['plan'] == ref and
          proof['origin'] == [ORIGIN,len(data),digest(data)], 'Different previous outer producer evidence')
    arc = receipt['archive']
    job = json.loads(signed(proof['job']))
    old = json.loads(data)
    check(job['script'] == HERE.name and job['args'] == cli_args(ref,old['resume']) and
          arc['archive_name'] == 'q151-extension-'+str(arc['run_id'])+'-1-'+job['name'] and
          proof['execution'] == [arc[k] for k in ('run_id','job_id','source_commit')] and
          old == marker(p,ref,old['resume'],arc['run_id'],1,arc['source_commit'],job['name']),
          'Different registered previous outer execution')


def model_info(inner, p, ref, owner, h, step):
    # h is the unshifted assembled contact plus current shell model. The solver
    # forms its own shifted system without mutating h. Keep the measured scalar.
    bq = float(step @ (h @ step))
    return dict(schema=MODEL,worker=p['entry'],plan=ref,policy=p['radius_policy'],
                mode=MODE,delta=inner.raw(step),g=owner['g'],matrix_sha256=inner.raw(h),
                matrix_shape=list(h.shape),curvature_Nmm=bq if math.isfinite(bq) else None,
                norm=float(inner.np.linalg.norm(step)))


def feedback_value(helper, policy, model, direction, decision):
    d = decision
    prediction = helper.scalar_model(d['alpha'], d['slope_Nmm'], model['curvature_Nmm'],
                                     d['parent_Nmm'], d['trial_Nmm'])
    radius = reason = None
    if d['accepted']:
        radius,reason = helper.quality_radius(policy,MODE,d['alpha'],model['norm'],direction['radius'],prediction)
    return dict(model=prediction,accepted=d['accepted'],previous_radius=direction['radius'],
                norm=model['norm'],next_radius=radius,reason=reason)


def feedback_file(folder, i, alpha):
    return folder/'direction_model_quality'/str(i)/('trial_'+float(alpha).hex()+'.json')


def check_model(rec, p, ref, direction, delta):
    check(rec['schema'] == MODEL and rec['worker'] == p['entry'] and rec['plan'] == ref and
          rec['policy'] == p['radius_policy'] and rec['mode'] == MODE and
          rec['delta'] == delta and rec['g'] == direction['g'] and rec['matrix_shape'] == [652,652] and
          len(rec['matrix_sha256']) == 64 and all(c in '0123456789abcdef' for c in rec['matrix_sha256']) and
          math.isfinite(rec['norm']) and rec['norm'] >= 0 and
          (rec['curvature_Nmm'] is None or math.isfinite(rec['curvature_Nmm'])),
          'Different stored unshifted direction model')


def participation(inner, helper, p, ref):
    policy = json.loads(signed(p['radius_policy']))
    def feedback(folder, i, alpha, step):
        root = folder/'surface_search'/str(i)
        dpath = root/'direction.npz'
        with inner.np.load(dpath,allow_pickle=False) as saved:
            direction = json.loads(saved['metadata'].item())
        model = direction.get('measured_radius_model')
        if model is None:
            return None
        check_model(model,p,ref,direction,inner.raw(step))
        decision_path = root/('decision_'+float(alpha).hex()+'.json')
        data = decision_path.read_bytes()
        decision = json.loads(data)
        row = feedback_value(helper,policy,model,direction,decision)
        row.update(i=i,alpha=alpha,dir_sha256=digest(dpath.read_bytes()),decision_sha256=digest(data))
        out = feedback_file(folder,i,alpha)
        if out.exists():
            check(json.loads(out.read_bytes()) == row,'Changed measured direction quality on resume')
        else:
            inner.save(out,row)
        return row['next_radius']
    return feedback


LEGACY_RADIUS = ("                if alpha<.5:radius=max(1e-8,radius*.5)\n"
                 "                elif alpha==1 and np.linalg.norm(delta)>=.65*radius:radius=min(100.,2*radius)")
CAPTURE_RADIUS = ("                if corrected_radius is None:\n" +
                  '\n'.join('    '+line for line in LEGACY_RADIUS.splitlines()) +
                  "\n                else:radius=corrected_radius")
DECISION = '                write_decision(it,alpha,x,d,nx,nd,v,other,delta,slope,ok)'
DIRECTION = 'journal.write_arrays(path,dict(owner,shift=float(shift)),x=x,d=d,g=v[1],delta=delta)'


@contextmanager
def measured_directions(inner, helper, p, ref):
    original_solver = inner.material_solver
    original_method = inner.native.native_method
    feedback = participation(inner,helper,p,ref)
    def build(*args):
        def method(path, name, edits, env):
            check(name == 'solve' and 'signed_after' in env,'Different original material search binding')
            env = dict(env)
            body = inner.change_once(env['signed_after'],DECISION,
                       DECISION+'\n                corrected_radius=measured_feedback(a.out,it,alpha,delta)')
            env['signed_after'] = inner.change_once(body,LEGACY_RADIUS,CAPTURE_RADIUS)
            env['new_model_info'] = lambda owner,h,delta: model_info(inner,p,ref,owner,h,delta)
            env['measured_feedback'] = feedback
            injected = (DIRECTION,
                'journal.write_arrays(path,dict(owner,shift=float(shift),'
                'measured_radius_model=new_model_info(owner,h,delta)),x=x,d=d,g=v[1],delta=delta)')
            return original_method(path,name,[*edits,injected,
                ('env=dict(original_after_globals,','env=dict(original_after_globals,measured_feedback=measured_feedback,')],env)
        with patch.object(inner.native,'native_method',method):
            return original_solver(*args)
    with patch.object(inner,'material_solver',build):
        yield


def run(a):
    ref = actual(a.plan,a.plan_sha256)
    p = plan(ref)
    resume = actual(a.resume,a.resume_sha256)
    r = json.loads(signed(resume))
    check(r['plan'] == p['inner_plan'] and r['entry'] == p['inner_worker'] and r['work_members']>0,
          'Different previous 657 field or workspace')
    check((a.tile_rings,a.minutes,a.kernel_cache_mib)==(4,270.,0.),'Different registered material schedule')
    inner = script(p['inner_worker'])
    helper = script(p['radius_helper'])
    a.out.mkdir(parents=True,exist_ok=True)
    mark=marker(p,ref,resume,int(os.environ['GITHUB_RUN_ID']),int(os.environ['GITHUB_RUN_ATTEMPT']),
                os.environ['GITHUB_SHA'],os.environ['CASE'])
    inner.save(a.out/ORIGIN,mark)
    child=copy(a)
    child.plan,child.plan_sha256=BASE/p['inner_plan'][0],p['inner_plan'][1]
    unchanged=inner.restore_work
    def recover(opts, physical, physical_ref):
        restored=unchanged(opts,physical,physical_ref)
        check(restored==resume,'Different restored workspace')
        with ZipFile(opts.grid_dir/'resume657.zip') as z:
            prior_origin(z,r,p,ref)
        return restored
    with patch.object(inner,'restore_work',recover), measured_directions(inner,helper,p,ref):
        return inner.run(child)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','cache','grid-dir','out','resume'):
        cli.add_argument('--'+name,type=Path,required=True)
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
        error=dict(type=type(exc).__name__,message=str(exc),trace=traceback.format_exc()[-5000:])
        (args.out/STOP).write_text(json.dumps(error,separators=(',',':'))+'\n',encoding='utf-8')
        raise
