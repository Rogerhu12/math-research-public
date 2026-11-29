#!/usr/bin/env python3
"""Apply a recovered full QR to the unchanged Hermite collocation and BC equations."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

from resume_f9f458c8_stream_qr import DiskQR, PagedCSR, np, save_record, sha
from scipy.integrate import _bvp


def make_model(options):
    opt = lambda key: options[options.index('--'+key)+1]
    original = Path(opt('core-module')).resolve().parents[1]
    sys.path.insert(0, str(original/'resume_m3'))
    sys.path.insert(0, str(original/'resume_20261128/analytic'))
    from portable_prefix_continue import module
    from material_core_integral_row_batches import install as install_integrals
    from material_support_dead_array_release import install as release_dead
    inputs = Path(opt('source-topic'))
    scripts = inputs/'scripts'
    cfg = json.loads(Path(opt('profile')).read_text())
    chart = json.loads(Path(opt('chart')).read_text())
    port = json.loads(Path(opt('port')).read_text())
    port['cut']['_prefix_bridge'] = cfg['prefix_bridge']
    port['_sha256'] = sha(Path(opt('port')))
    c = module('portable_m3_coupler',scripts/'db6f-prefix-coupled.py')
    module('portable_m3_flat',scripts/'db6f-prefix-flat-profile.py').install(c.adaptive)
    c.adaptive.old.install_source(inputs/'repro/source-root')
    module('portable_m3_short',Path(opt('short-bridge'))).install()
    module('portable_m3_fourier_jac',scripts/'78718-prefix-fourier-jacobian.py').install(c.adaptive)
    core = module('portable_m3_custom_core',Path(opt('core-module')))
    material = sys.modules[core.MaterialFlattenedSupportCore.__module__]
    install_integrals(material)
    release_dead(material)
    settings = json.loads(Path(opt('core-config')).read_text())
    factory = core.make_factory(settings)
    __import__('fixed_metric_mode3_core').PlanarSupportCore = factory
    __import__('fixed_metric_mode3_bvp').PlanarSupportCore = factory
    flow, base = c.adaptive.build_classes(chart)
    sys.path.insert(0,str(original/'resume_m3/round_raw_lib'))
    from exact_core_lift import install_core_lift
    base = install_core_lift(flow,base)
    import analytic_adaptive_core_jac as analytic
    analytic.parameter_jets = lambda core,theta: core.jet_parameter_derivatives(theta)
    analytic.install(base)
    model = base(cfg,port,float(opt('amplitude')),int(opt('modes')),int(opt('angular')),
                 False,float(opt('warp-reference')))
    model.bcweights = np.full(model.M,float(opt('physical-bc-tol'))/float(opt('bc-tol')))
    return model


def fingerprint(*values):
    digest = hashlib.sha256()
    for value in values:
        digest.update(np.ascontiguousarray(value).view(np.uint8))
    return digest.hexdigest()


def whole_rhs(model,t,y,p,out,label):
    path = out/(label+'.npz')
    identity = fingerprint(t,y,p)
    if path.exists():
        with np.load(path,allow_pickle=False) as record:
            if record['identity'].item() != identity:
                raise ValueError('Stored RHS inputs differ')
            return record['rhs']
    result = np.empty_like(y)
    for i in range(0,len(t),8):
        block = slice(i,i+8)
        result[:,block] = model.fun(t[block],y[:,block],p)
    save_record(path,rhs=result,identity=identity)
    return result


def residual(model,x,y,p,out,nodal_reference=None):
    h = np.diff(x)
    f = whole_rhs(model,x,y,p,out,'node')
    if nodal_reference is not None:
        with np.load(nodal_reference,allow_pickle=False) as record:
            if not np.array_equal(record['rhs'],f):
                raise ValueError(f'Full recovered nodal RHS differs by {np.max(abs(f-record["rhs"]))}')
    mid = x[:-1]+.5*h
    ym = .5*(y[:,1:]+y[:,:-1])-.125*h*(f[:,1:]-f[:,:-1])
    fm = whole_rhs(model,mid,ym,p,out,'mid')
    coll = y[:,1:]-y[:,:-1]-h/6*(f[:,:-1]+f[:,1:]+4*fm)
    bc = model.bc(y[:,0],y[:,-1],p)
    spline = _bvp.create_spline(y,f,x,h)
    off = .5*h*(3/7)**.5
    for name,points in [('plus',mid+off),('minus',mid-off)]:
        whole_rhs(model,points,spline(points),p,out,name)
    return np.r_[coll.ravel(order='F'),bc]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('candidate','qr','original_rhs','outdir'):
        parser.add_argument(name,type=Path)
    parser.add_argument('--direction-only',action='store_true')
    args = parser.parse_args()
    c = json.loads(args.candidate.read_text())
    raw = Path(c['actual_pre_J_checkpoint']['path'])
    if sha(raw) != c['actual_pre_J_checkpoint']['sha256']:
        raise ValueError('Full pre-J state differs')
    with np.load(raw,allow_pickle=False) as saved:
        x,y,p,scale=(saved[k] for k in ('x','y','p','pscale'))
    out = args.outdir
    out.mkdir(exist_ok=True)
    cmd = c['actual_command']
    model = make_model(cmd[cmd.index('--')+1:])
    if not np.array_equal(model.pscale,scale):
        raise ValueError('Physical scales differ')
    model.initial(p)
    base = out/'base'
    base.mkdir(exist_ok=True)
    initial = residual(model,x,y,p,base,nodal_reference=args.original_rhs)
    factor = DiskQR(PagedCSR(c),args.qr)
    stepfile = base/'step.npz'
    reportfile=base/'direction.json'
    if stepfile.exists() and reportfile.exists():
        with np.load(stepfile,allow_pickle=False) as z:
            if z['rhs_sha256'].item() != fingerprint(initial):
                raise ValueError('Residual differs from saved direction')
            step = z['step']
    else:
        step = factor.solve(initial)
        save_record(stepfile,step=step,rhs_sha256=fingerprint(initial))
    cost = float(step@step)
    base_info = dict(dimension=len(step),residual_inf=float(np.max(abs(initial))),
                     direction_inf=float(np.max(abs(step))),cost=cost,
                     residual_sha256=fingerprint(initial),direction_sha256=fingerprint(step),
                     complete_nodal_RHS_matches_original=True,
                     pre_jacobian_sha256=c['actual_pre_J_checkpoint']['sha256'],
                     matrix_hashes=factor.matrix.hashes, **factor.stats)
    if reportfile.exists():
        previous=json.loads(reportfile.read_text())
        if previous['direction_sha256']!=base_info['direction_sha256'] or previous['residual_sha256']!=base_info['residual_sha256']:
            raise ValueError('Saved direction or residual differs from its receipt')
        base_info=previous
    else:
        reportfile.write_text(json.dumps(base_info,indent=2)+'\n')
    if args.direction_only:
        print(json.dumps(base_info),flush=True)
        return
    n,m=y.shape
    dy,dp=step[:n*m].reshape((n,m),order='F'),step[n*m:]
    for back in range(21):
        alpha=2.**(-back)
        trial_y,trial_p=y-alpha*dy,p-alpha*dp
        trial=out/f'trial-{back:02d}'
        trial.mkdir(exist_ok=True)
        verdict=trial/'decision.json'
        if verdict.exists():
            stored=json.loads(verdict.read_text())
            if stored['direction_sha256']!=base_info['direction_sha256']:
                raise ValueError('Backtrack receipt belongs to another direction')
            if stored['accepted']:
                return
            continue
        info=dict(backtrack=back,alpha=alpha,direction_sha256=base_info['direction_sha256'],accepted=False)
        try:
            value=residual(model,x,trial_y,trial_p,trial)
            newstep=factor.solve(value)
            newcost=float(newstep@newstep)
            info.update(cost=newcost,residual_inf=float(np.max(abs(value))),
                        accepted=bool(np.isfinite(newcost) and newcost<(1-.4*alpha)*cost))
            if info['accepted']:
                save_record(trial/'iterate.npz',x=x,y=trial_y,p=trial_p,pscale=scale)
        except FloatingPointError as error:
            info['domain_error']=str(error)
        verdict.write_text(json.dumps(info,indent=2)+'\n')
        print(json.dumps(info),flush=True)
        if info['accepted']:
            return
    print('No acceptable step in the original 21 trial lengths',flush=True)


if __name__=='__main__':
    main()
