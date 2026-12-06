"""Continue a retained 270-degree source using the exact material blocks and search records in its archive."""
import argparse
import os
import sys
from hashlib import sha256
import json
from pathlib import Path
from zipfile import ZipFile


ROOT=Path(__file__).resolve().parents[1]
def require(ok,message):
    if not ok:raise ValueError(message)

def signed(path,expected):
    b=path.read_bytes()
    require(sha256(b).hexdigest()==expected,'Different signed source '+str(path))
    return json.loads(b)

def restore_scientific_members(a,request):
    import importlib
    import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport
    source=signed(ROOT/request['published_recovery'][0],request['published_recovery'][1])
    plan=signed(ROOT/request['reader_plan'][0],request['reader_plan'][1])
    reader=importlib.import_module(Path(request['reader'][0]).stem)
    require(sha256(Path(reader.__file__).read_bytes()).hexdigest()==request['reader'][1] and
            source['original_archive']==plan['archive']==request['archive'] and plan['worker']==request['producer']
            and plan['physical_plan']==request['physical_plan'], 'Different numerical source or inspected archive')
    a.grid_dir.mkdir(exist_ok=True,parents=True);a.out.mkdir(exist_ok=True,parents=True)
    target=a.grid_dir/'last_physical_fields.zip'
    transport.archive_download(request['archive'],target)
    with ZipFile(target) as z:
        replay=reader.read(z,plan)
        require(replay==source,'The original array and cursor readback changed')
        for name,record in source['source_members'].items():
            p=Path(name)
            require(not p.is_absolute() and '..' not in p.parts,'Invalid retained path')
            if p.parts[0] not in ('peak_field','new_material_work','new_natural_frame') or p.suffix not in ('.json','.npz'):
                continue
            b=z.read(name)
            require(len(b)==record['bytes'] and sha256(b).hexdigest()==record['sha256'],'Different retained member '+name)
            out=a.out/p;out.parent.mkdir(exist_ok=True,parents=True);out.write_bytes(b)
    return source

def continue_material(a,p,source):
    import importlib
    import inspect
    import numpy as np
    from unittest.mock import patch
    from types import FunctionType
    module=importlib.import_module(Path(p['producer'][0]).stem)
    require(sha256(Path(module.__file__).read_bytes()).hexdigest()==p['producer'][1], 'Different material source code')
    a.plan=ROOT/p['physical_plan'][0];a.plan_sha256=p['physical_plan'][1]
    signed(a.plan,a.plan_sha256)
    def exact_sites(computed,stored):
        require(len(computed.patches)==len(stored),'Different number of retained 270-degree windows')
        for c,q in zip(computed.patches,stored,strict=True):
            require(c.keys()==q.keys() and all(c[k]==q[k] for k in ('label','source_peak','sigma0','u0')),'Different signed material sites')
            for key in c.keys()-{'label','source_peak','sigma0','u0'}:
                lhs,rhs=c[key],q[key]
                if key in ('g_sigma_sigma','g_sigma_u','g_u_u'):
                    scale=max(1.,abs(q['g_sigma_sigma']),abs(q['g_u_u']))
                    require(abs(lhs-rhs)<=128*np.finfo(float).eps*scale,'Different reference metric')
                elif isinstance(lhs,str) or isinstance(lhs,dict):
                    require(lhs==rhs,'Different original material window: '+key)
                else:
                    require(np.allclose(lhs,rhs,rtol=2e-12,atol=2e-14),'Different original local metric or curvature: '+key)
        return type(computed)(stored)
    if p['thickness_mm']==.8:
        now=source['current']
        require(now['x']==p['expected_x'] and now['state_sha256']==p['expected_endpoint']
                and now['saved_shell_gradient']['raw']==p['expected_material_gradient'], 'Different H080 field or derivative')
        contract=now['material_frame']['parent']
        before=module.material_curvature
        def held(shell,x,old,face):
            value,proof=before(shell,x,old,face)
            require(old.patches==contract['existing'],'Different inherited material directions')
            retained=exact_sites(value,contract['new_windows'])
            proof['new_curvature_windows']=retained.patches
            return retained,proof
        a.resume=None;a.resume_sha256=None
        with patch.object(module,'material_curvature',held):
            return module.run(a)
    require(p['thickness_mm']==.4,'Unknown physical producer')
    now=source['current'];ptr=now['pointer'];accepted=ptr['model_contract']['parent']
    require(ptr['x_sha256']==p['expected_x'] and ptr['state_sha256']==p['expected_endpoint'] and
            now['source_gradient']['raw']==p['expected_material_gradient'], 'Different H040 field or derivative')
    def restore(args,plan):
        require(args.out==a.out,'Different local restart directory')
    def sites(added):
        return exact_sites(added,accepted['new_windows'])
    body=inspect.getsource(module.original.run)
    body=module.once(body,'terminal,face=correct_and_read(original_solver,','terminal,face=measured(original_solver,correct_and_read,')
    marker="        added,hits=windows(old.old,old.foot,t['face'])"
    body=module.once(body,marker,marker+"\n        added=sites(added)")
    a.resume=None;a.resume_sha256=None
    env=dict(module.original.run.__globals__,measured=module.measured,restore=restore,sites=sites)
    exec(compile(body,str(Path(module.__file__).resolve())+'::retained_2447','exec'),env)
    return env['run'](a)

def run(a):
    request=signed(a.plan,a.plan_sha256)
    if request['thickness_mm']==.8:
        dispatch={'OPENBLAS_CORETYPE':'Zen','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1',
                  'BLIS_NUM_THREADS':'1','NPY_DISABLE_CPU_FEATURES':'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'}
        if any(os.environ.get(k)!=v for k,v in dispatch.items()):
            env=os.environ.copy();env.update(dispatch)
            os.execve(sys.executable,[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:]],env)
    source=restore_scientific_members(a,request)
    stopped=list(source['observed_stops'].values())
    require(any(r['type']=='TimeoutError' for r in stopped),'Different original termination')
    state=source['current']
    require(state is not None and source.get('terminal') is None, 'A measured active field is required')
    if request['thickness_mm']==.8:
        group=source['current_group']
        require((group['count'],group['done'],group['total'])==(5,3744,4436)
                and group['member']==request['active_candidates'] and group['actual_tiles']==request['active_tiles'],
                'Different remaining five-field material sum')
    else:
        cursor=next(c for c in source['scalar_cursors'] if c['member']==request['active_tiles'])
        require((cursor['done'],cursor['total'])==(531,2218) and source['search']['member']==request['active_direction']
                and source['search']['slope_Nmm']<0 and any(c['done']==c['total']==2218 and
                    c['x']==request['expected_x'] for c in source['scalar_cursors']),
                'Different remaining scalar material trial or accepted gradient')
    return continue_material(a,request,source)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','plan'):parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--minutes',type=float,default=270.)
    parser.add_argument('--tile-rings',type=int,default=2)
    parser.add_argument('--kernel-cache-mib',type=float,default=0.)
    args=parser.parse_args()
    try:raise SystemExit(run(args))
    except Exception as exc:
        import traceback
        args.out.mkdir(exist_ok=True,parents=True)
        (args.out/'retained_270_source_stop.json').write_text(json.dumps(dict(type=type(exc).__name__,error=str(exc),
            trace=traceback.format_exc()[-5000:]),allow_nan=False)+'\n')
        raise
