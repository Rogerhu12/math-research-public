"""Solve the actual 47-span r=.295 signed height and connect it to its own physical prefix."""
import argparse
import os
from pathlib import Path
import shutil
import sys
import types

from spatial_bootstrap import digest, once, read, verified, write

HERE=Path(__file__).resolve().parent
COMPONENTS={
    'spatial_bootstrap.py':'5bb265fb22a78f0a45437f2d5daedd951dcf906c7defe107ab3ca4646b27eec7',
    'couple_recut.py':'a33acc51cbd4fc90f6b03119f694bcbb29a858bc4e302c28eedb2fae7880e440',
    'recut_prefix.py':'9f45de97fdec47499dd477b8f89bd5af584121616b2ac088855ab4d85eacdc4a'
}


def source(name):
    f=HERE/name
    if digest(f)!=COMPONENTS[name]:raise ValueError('Different original '+name)
    return f.read_text()


def bound_module(name, tag_count, radius_count, bind_prefix=False):
    code=source(name)
    if (code.count('0p24'),code.count('.24'))!=(tag_count,radius_count):
        raise ValueError('Unexpected numerical cut identifiers')
    code=code.replace('0p24','0p295').replace('.24','.295')
    if bind_prefix:
        code=once(code,'kind="cone_605683e0_v1",curvature=4.',
                  'kind="cone_605683e0_r295_v1",curvature=4.,target_radius=.295')
    mod=types.ModuleType('r295_'+name[:-3]);mod.__file__=str(HERE/name)
    exec(compile(code,mod.__file__,'exec'),mod.__dict__)
    return mod


def instrument(obj,out):
    from q20_53_storage import install
    import q20_53_storage
    from cone_next_mesh_domain import install as guard_next
    previous=q20_53_storage.trace_newton
    def traced(directory):
        tr=previous(directory)
        guard_next(tr,7000)
        return tr
    q20_53_storage.trace_newton=traced
    install(obj,out)


def runner(path, make_original):
    prefix=once(source('recut_prefix.py'),'.239999999999999 < self.at < .240000000000001',
                '.294999999999999 < self.at < .295000000000001')
    prefix=once(prefix,'cone_605683e0_v1','cone_605683e0_r295_v1')
    (path.parent/'r295_physical_prefix.py').write_text(prefix)
    make_original(path)
    code=once(path.read_text(),'import recut_prefix\n','import r295_physical_prefix as recut_prefix\n')
    code=once(code,"install();print(json.dumps(dict(event='start_coupled'",
              "install();from recut_295 import instrument;instrument(obj,a.out);print(json.dumps(dict(event='start_coupled'")
    path.write_text(code);compile(code,str(path),'exec')


def read_finite_return(work,archive):
    import math
    import numpy as np
    from scipy.interpolate import PPoly

    actual=work/'actual'
    s=read(actual/'summary.json')
    prefix=read(actual/'prefix.json.gz')
    report=read(work/'return.json')
    if s.get('error') or not s.get('solver_success') or not s.get('actual_outer_checks'):
        raise ValueError('The actual coupled prefix did not return a successful outer iterate')
    seam=s['tail_seam']
    packet=read(actual/seam['tail_record'])
    r=packet['response']
    cp=r['checkpoint']
    coeff=np.asarray(prefix['pp_coefficients'])
    mesh=np.asarray(prefix['mesh'])
    if (mesh.ndim!=1 or len(mesh)<2 or not np.isfinite(mesh).all() or not np.all(np.diff(mesh)>0)
        or coeff.shape!=(6,len(mesh)-1,73) or not np.isfinite(coeff).all()):
        raise ValueError('Incomplete exported physical quintic')
    end=prefix['meridian_length']
    if mesh[0]!=0 or mesh[-1]!=end:
        raise ValueError('Different exported material meridian')
    poly=PPoly.construct_fast(coeff,mesh,extrapolate=False,axis=1)
    q=prefix['gauge_amplitude']
    h=(-q*poly(end)[-24:]).tolist()
    first=float(np.max(np.abs(q*poly(end,1)[-24:]-np.asarray(r['jets']['slope'])/math.sqrt(r['jets']['E']))))
    arguments=verified(archive)[0]['arguments']
    J=np.asarray(r['heightJetJacobian'])
    states=np.asarray(cp['states'])
    if not (prefix['frozen_profile']==s['frozen_profile']==read(work/'profile.json')
            and prefix['chart']==read(work/'chart.json') and prefix['tail_seam']==seam and seam['tail_converged']
            and 0<=prefix['max_rms_collocation_residual']<=arguments['tol']
            and 0<=s['actual_outer_checks'][-1]['actual_boundary_residual']<=arguments['bc_tol']
            and 0<=first==seam['nonmean_first_mismatch']<=arguments['physical_bc_tol']
            and h==packet['request']['height']==cp['cutHeight']
            and packet['request']['jacobian'] is True and packet['request']['audit'] is True
            and packet['config']==s['tail_config']==prefix['tail_config']==read(actual/'effective-tail-config.json')
            and r['converged'] and 0<=r['residual']<1e-9 and r['audit']
            and r['physicalSpans']==47 and r['originalSpans']==1152 and r['originalFarReached'] is False
            and J.shape==(74*24,) and np.isfinite(J).all()
            and states.shape==(48,48) and np.isfinite(states).all()
            and cp['rawNode']==[0] and cp['rawStates']==[states[0].tolist()]):
        raise ValueError('The physical 47-span response or its exported prefix endpoint failed readback')
    write(work/'finite-return.json',dict(report,scope='Finite prefix and first 47 shooting spans with temporary Robin condition.',
          exported_physical_first_mismatch=first,rms=prefix['max_rms_collocation_residual'],prefix_audit=prefix['summary'],
          tail_audit=r['audit'],true_boundary=s['actual_outer_checks'][-1],full_spans=1152,temporary_inner_graph=True))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('stage',choices=['prepare','spatial','dn','couple'])
    for name in ('repo','archive','tensor','recovered','work'):
        p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args()
    repo,archive,tensor,recovered,work=[getattr(a,k).resolve() for k in ('repo','archive','tensor','recovered','work')]
    spatial=work/'spatial';coupled=work/'coupled';transport=work/'transport'
    if work.is_relative_to(repo) or work.is_relative_to(archive):
        raise ValueError('Independent work directory required')
    bootstrap=bound_module('spatial_bootstrap.py',5,2)
    if a.stage=='prepare':
        bootstrap.prepare(repo,archive,tensor,spatial,recovered)
        return
    if a.stage=='spatial':
        bootstrap.solve(archive,spatial,47,None)
        n=read(spatial/'depth-47/result.json')['accepted_depth']
        if n!=47:raise ValueError('The original 47-span physical domain did not converge')
        import json
        rows=[json.loads(s) for s in (spatial/'depth-47/returns.jsonl').read_text().splitlines()]
        row=next(r for r in reversed(rows) if r['event']=='accepted_truncated_full_H' and r['depth']==n)
        transport.mkdir()
        shutil.copyfile(spatial/'depth-47'/row['file'],transport/'seed.json.gz')
        for old,new in [('config-0p295.json','config.json'),('port/H-0p295.json','H.json'),('source.json','source.json')]:
            shutil.copyfile(spatial/old,transport/new)
        write(transport/'return.json',row)
        return
    cc=bound_module('couple_recut.py',2,1,bind_prefix=True)
    make_original=cc.make_runner
    cc.make_runner=lambda path:runner(path,make_original)
    g=HERE.parent/'resume_605683e0/g_branch'
    os.environ['PYTHONPATH']=os.pathsep.join([str(g),os.environ.get('PYTHONPATH','')])
    sys.argv=[str(HERE/'recut_295.py'),'--stage',a.stage,'--repo',str(repo),'--archive',str(archive),
              '--transport',str(transport),'--tensor',str(tensor),'--cauchy',str(spatial/'port/cauchy.json'),
              '--work',str(coupled),'--recovered',str(recovered)]
    cc.main()
    if a.stage=='couple':
        read_finite_return(coupled,archive)


if __name__=='__main__':
    main()
