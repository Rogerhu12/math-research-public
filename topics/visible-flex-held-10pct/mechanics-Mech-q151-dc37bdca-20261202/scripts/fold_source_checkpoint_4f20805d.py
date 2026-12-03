"""Immutable fold state payloads, atomic progress pointers and coordinate-invariant continuation tests."""
import hashlib
import json
import os
from pathlib import Path
import tempfile

import numpy as np

from amplitude_radial_equilibrium_4f20805d import digest,sha
from q151_ritz import L,R


def check(ok,msg):
    if not ok:
        raise ValueError(msg)


def sync_dir(path):
    fd=os.open(path,os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def atomic_json(path,data):
    with tempfile.NamedTemporaryFile(mode='w',dir=path.parent,delete=False,suffix='.tmp') as f:
        temp=Path(f.name)
        json.dump(data,f,sort_keys=True,indent=2,allow_nan=False)
        f.write('\n')
        f.flush()
        os.fsync(f.fileno())
    os.replace(temp,path)
    sync_dir(path.parent)


def save_state(out,x,metadata,geometry):
    folder=out/'states'
    folder.mkdir(parents=True,exist_ok=True)
    pointer=out/'progress.json'
    prev=json.loads(pointer.read_bytes()) if pointer.is_file() else {}
    if prev:
        check(prev['run_identity']==metadata['run_identity'],'Output directory belongs to another request; use a fresh directory')
    info=dict(metadata,x_sha256=digest(x),previous_stored_checkpoint_sha256=prev.get('checkpoint_sha256'))
    with tempfile.NamedTemporaryFile(dir=folder,delete=False,suffix='.tmp') as f:
        temp=Path(f.name)
        np.savez_compressed(f,x=x,metadata=json.dumps(info,allow_nan=False,sort_keys=True),**geometry)
        f.flush()
        os.fsync(f.fileno())
    fingerprint=sha(temp)
    path=folder/(fingerprint+'.npz')
    if path.exists():
        check(sha(path)==fingerprint,'An immutable state name has mismatched bytes')
        temp.unlink()
    else:
        os.replace(temp,path)
        sync_dir(folder)
    atomic_json(pointer,dict(info,checkpoint_sha256=fingerprint,checkpoint_file='states/'+path.name))
    return path


def load_state(path,checksum,schema,plan_sha):
    check(sha(path)==checksum,'Unexpected continuation-file SHA')
    with np.load(path,allow_pickle=False) as f:
        x=f['x'].copy()
        m=json.loads(str(f['metadata']))
        geometry={k:f[k].copy() for k in f.files if k not in ('x','metadata')}
    check(m['schema']==schema and m['plan_sha256']==plan_sha and digest(x)==m['x_sha256'] and np.isfinite(x).all(),
          'State payload or model differs')
    return x,m,geometry


def grid_identity(model):
    keys=('q','w','u','d','dq','dqq','side','polar','polq','polqq','y0','yr','samples')
    result={}
    for name in keys:
        array=np.ascontiguousarray(getattr(model.grid,name))
        result[name]=dict(shape=list(array.shape),dtype=array.dtype.str,
                          sha256=hashlib.sha256(memoryview(array).cast('B')).hexdigest())
    return result


def reference_probes(n):
    cols=np.arange(1,n+1)
    Z=np.column_stack((np.sin(cols*.731),np.cos(cols*.371),np.sin(cols*.169)+np.cos(cols*1.761)))
    return Z/np.linalg.norm(Z,axis=0)


def sampled_jets(model,x):
    mats=[]
    for side in (1,-1):
        for chart,radius in (('shoulder',L),('cap',R)):
            q=radius*np.array([.0133,.217,.683,.981])
            u=np.array([.127,.934,2.99,4.16,5.65])
            mats.append(model.sample(chart,q,u,side).jets(x).reshape(6,-1))
    return np.concatenate(mats,axis=1)


def max_relative(a,b):
    return float(np.max(abs(a-b))/max(1.,np.max(abs(a)),np.max(abs(b))))


def indices_for_parent(model,K):
    base=np.arange(model.basis.size).reshape(model.basis.shape)
    return np.r_[base[:,:K,:].ravel(),np.arange(model.basis.size,model.size)]


def check_parent(model,x,off,rows,evidence,old_meta,raw_grid):
    ids=indices_for_parent(model,old_meta['K'])
    a,b=evidence['gauge'].T,model.gauge[:,ids].T
    qa=np.linalg.qr(a,mode='reduced')[0]
    qb=np.linalg.qr(b,mode='reduced')[0]
    space=float(np.linalg.norm(qa-qb@(qb.T@qa),ord=2))
    A=model.reference_stiffness()[np.ix_(ids,ids)]
    rel_ref=max_relative(A@reference_probes(len(ids)),evidence['reference_actions'])
    nodes=sampled_jets(model,x)
    jets=[max_relative(old,new) for old,new in zip(evidence['jets'],nodes)]
    marker=max_relative(rows[:,ids],evidence['control_rows'])
    offset=float(np.max(abs(off-evidence['offset'])))
    exact=(raw_grid==old_meta['native_grid'])
    # The full geometry is regenerated from verified source files in a new
    # directory. Raw grid identity is required, while arbitrary eigenvector
    # signs and rotations inside the reference whitener are permitted.
    check(exact,'Freshly regenerated native geometry differs from the signed parent; inspect its grid fingerprints')
    check(space<=1e-9 and marker<=1e-10 and offset<=1e-9 and rel_ref<=1e-9 and max(jets)<=1e-9,
          'Parent field, affine controls, reference metric or registered space differs')
    return dict(native_grid_raw_equal=exact,allowed_body_frame_projector_difference=space,
                control_relative=marker,control_offset_abs_mm=offset,
                reference_three_action_relative=rel_ref,six_jet_relative=jets)


def geometry_evidence(model,off,rows):
    return dict(gauge=model.gauge,control_rows=rows,offset=off,
                reference_actions=model.reference_stiffness()@reference_probes(model.size))
