"""Read only archived H080 neighbour fields and apply the original 3023 control directions."""
from argparse import ArgumentParser
from hashlib import sha256
import json
import os
from pathlib import Path
import traceback
from zipfile import ZipFile

for key in ('OPENBLAS_NUM_THREADS','BLIS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np
import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE=Path(__file__).resolve()
OUT='actual_H080_free_original_3023_directions_on_both_held_neighbours.json'
need=io.require


def basis(spec,grid,storage,raw):
    doc=io.doc(spec['report'])
    request=io.doc(doc['plan'])
    target=request['stages'][-1]
    need(doc['complete'] and target['label']=='M20' and
         doc['source']==spec['archive']['source_commit'] and str(doc['run'])==str(spec['archive']['run_id'])
         and doc['W']==target['expected']['W']=='d693d40303e98e240ec40e4de35fb43f974145f3c72c828c09ed0d15be38a646',
         'Different signed original M20 directions')
    W=np.empty((2967,2961))
    with ZipFile(storage.archive_to(spec,grid/'basis')) as bank:
        need(len(set(bank.namelist()))==len(bank.namelist()),'Repeated basis member')
        i=0
        for row in doc['basis']:
            v=io.array(bank,row)
            need(i==row[3] and v.shape==(row[4],2961) and raw(v)==row[5],'Changed basis block')
            W[i:i+len(v)]=v
            i+=len(v)
    need(i==2967 and raw(W)==doc['W'] and np.isfinite(W).all(),'Different full W0')
    return W

def join(W0,B,C,known,raw,grid):
    W=np.zeros((3027,3021))
    W[:2967,:2961]=W0
    W[2979:3015,2961:2997]=B
    W[:,2997:]=known
    logs=[]
    for mode in ('native','Zen','Haswell'):
        if mode=='native':
            X=-W0@C
        else:
            import subprocess
            import sys
            root=grid/'product'
            root.mkdir(exist_ok=True)
            np.save(root/'W.npy',W0,allow_pickle=False)
            np.save(root/'C.npy',C,allow_pickle=False)
            child="import numpy as n; w=n.load('W.npy',allow_pickle=False); c=n.load('C.npy',allow_pickle=False); n.save('X.npy',-w@c,allow_pickle=False)"
            subprocess.run([sys.executable,'-c',child],env=dict(os.environ,OPENBLAS_CORETYPE=mode),
                           cwd=root,check=True)
            X=np.load(root/'X.npy',allow_pickle=False)
        W[:2967,2961:2997]=X
        first=raw(W[:3015,:3009])
        final=raw(W)
        logs.append(dict(mode=mode,cross=raw(X),through_phase=first,final=final))
        if (first=='cfd3be78180fd3fb3145320d96fb3d60a93e317fa35b3a94e6b5818fcca72490' and
            final=='6f159dcdc63344b96957c275efbcdd5e0f170f677e5a1ffc53e619a455d1fc8b'):
            return W,logs
    return None,logs


def project(a,spec,reader,storage,W0,out):
    report=io.doc(spec['report'])
    raw=reader.raw
    need(report['archive_read_complete'] and report['original_archive']==spec['archive'],
         'Different neighbour readback')
    archive=storage.archive_to(spec,a.grid_dir/'neighbours')
    with ZipFile(archive) as bank:
        b=reader.Archive(bank)
        frame,Q=reader.coordinates(b)
        parts=frame['coordinate_parts']
        B,C,known=(b.checked('coordinates/',parts[key])
                   for key in ('pressure_B','pressure_C','original_known24'))
        need(raw(Q)==report['coordinates']['Q'] and frame['degree']==spec['degree']
             and raw(B)=='2cbd431c907b69ab10f5efa4a25afb631e82eb3af6d3927380e827612b7d0c96'
             and raw(C)=='33ba5e224e04b2a41a8fdb41b7051e189c16ca8dd96d8b02f0597628e366b45e'
             and raw(known)=='33670651fe06e2ce3a086b29c7d57a649f1af4533fb5673d4c31d8a5545aebbd',
             'Different named coordinate blocks')
        W,logs=join(W0,B,C,known,raw,a.grid_dir)
        out.update(degree=spec['degree'],original_directions=logs,basis_matched=W is not None)
        if W is None:return
        ptr=b.doc('search/current.json')
        state=ptr['sha256']
        j=ptr['index']
        need(j==report['current']['accepted_new_steps'],'Different accepted step count')
        out['states']=[]
        while j>=0:
            path='search/states/'+state+'.npz'
            r=b.npz(path)
            m=json.loads(r['metadata'].item())
            x,d,gs,gc,gd,t,v=[r[k] for k in ('x','d','gs','gc','gd','physical','travel')]
            obs=m['observed']
            if j==ptr['index']:
                need(report['current']['source']==b.read[path] and obs==report['current']['actual'],
                     'Changed latest observation')
            need(raw(x)==obs['x_sha256'] and raw(d)==obs['d_sha256'] and raw(gs)==obs['shell_gradient']
                 and raw(gc)==obs['contact_gradient'] and raw(gs+gc)==raw(t)==obs['physical_total']
                 and raw(gd+d)==raw(v)==obs['travel_total'] and m['index']==j and b.read[path][2]==state
                 and frame['operator']==obs['operator_identity'],'Changed accepted physical gradient')
            ctrl=np.r_[W.T@t,v]
            alt=np.r_[Q.T@t,v]
            a0=W0.T@t[:2967]
            a1=B.T@t[2979:3015]-C.T@a0
            check=np.r_[a0,a1,known.T@t,v]
            def peak(x):return float(np.max(abs(x)))
            need(np.isfinite(ctrl).all() and np.isfinite(check).all() and
                 abs(peak(alt)-obs['optimizer_projected_inf'])<=1e-9*max(1,peak(alt)),
                 'Different measured optimizer residual')
            ix=[0,2961,2997,3009,3015,3021,3023]
            labels=['base','pressure','phase','membrane','curvature','fingers']
            measured={key:peak(ctrl[l:h]) for key,l,h in zip(labels,ix,ix[1:])}
            out['states'].append(dict(step=j,state=b.read[path],physical=raw(t),travel=raw(v),
                original=raw(ctrl),maximum=peak(ctrl),signed=float(ctrl[np.argmax(abs(ctrl))]),
                zero_based_index=int(np.argmax(abs(ctrl))),groups=measured,
                two_stage_projection_peak=peak(check),two_stage_max_abs_difference=peak(check-ctrl),
                proposal_peak=peak(alt),bound=obs['original_scale']['original_scale_bound'],
                source_rule=obs.get('source_rule'),proper_pose=obs['proper_pose'],
                constraint_residual=obs['constraint_residual'],passes_this_source=bool(
                obs['proper_pose'] and obs['constraint_residual']<1e-7 and peak(ctrl)<=2e-5)))
            state=m['parent']
            j-=1
        need(state is None,'Unexpected precursor to the initial field')
        out['complete']=True


def run(a):
    ref=[a.plan.resolve().relative_to(io.BASE).as_posix(),a.plan_sha256]
    p=io.doc(ref)
    need(p['entry']==[HERE.relative_to(io.BASE).as_posix(),io.digest(HERE)] and
         p['case']==os.environ['CASE'] and p['threshold']==2e-5 and
         [q['degree'] for q in p['neighbours']]==[265,275],'Changed reference projection')
    reader=io.module(p['reader'])
    storage=io.module(p['storage'])
    a.out.mkdir(exist_ok=True,parents=True)
    result=dict(plan=ref,source=os.environ['GITHUB_SHA'],run=os.environ['GITHUB_RUN_ID'],
                complete=False,new_integrals=0,new_acceptances=0,neighbours=[])
    try:
        W0=basis(p['basis'],a.grid_dir,storage,reader.raw)
        result['W0']=reader.raw(W0)
        for spec in p['neighbours']:
            v=dict(complete=False)
            result['neighbours'].append(v)
            project(a,spec,reader,storage,W0,v)
            io.save(a.out/OUT,result)
        result['complete']=all(v['complete'] for v in result['neighbours'])
    except Exception as exc:
        result.update(error=str(exc)[:350],trace=traceback.format_exc()[-2100:])
        raise
    finally:
        io.save(a.out/OUT,result)


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    for name in ('plan','grid-dir','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
