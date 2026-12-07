"""Freeze one explicit 34355-site material reference, evaluate its world jets, and register both free marks."""
import hashlib
import io
import json
import subprocess
import sys
import time
import zipfile
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from entropy import EntropyWells,reference_six
import address as ad

ARCHIVES=[
 ('frozen.zip','04ebdc1f6aa7192fcf756aeb26b082ec2cedff96b88c7e3a4b9b282bad52f5c4','true-new-physical-source-integers.npz'),
 ('post.zip','0bc58c165f2cbd019d5a4f9b90df8c18b8955ee94fa70ae9f5ee01be55e7a179','complete-post-insertion-actual-cap.npz'),
 ('audit.zip','5ffc19900a17a1068d38b9c2ce7be8faf11863f05f3c53b1fe8c0c529c8516c8','complete-new-thick-cap-material-distance-audit.npz'),
 ('tracks.zip','25b8a5e175d0e2fc81d7667568aa62f430e52705a33fb99a28ab69adad888b99','two-free-mark-work.json')]
def restore(entry):
    n,sha,member=entry;raw=Path(n).read_bytes();assert hashlib.sha256(raw).hexdigest()==sha
    arc=zipfile.ZipFile(io.BytesIO(raw));name=next(k for k in arc.namelist() if k.endswith(member));b=arc.read(name)
    if member.endswith('.json'):
        value=json.loads(b);keys=list(value)
    else:
        value=np.load(io.BytesIO(b),allow_pickle=False);keys={}
        with zipfile.ZipFile(io.BytesIO(b)) as inner:
            for k in value.files:
                with inner.open(k+'.npy') as f:
                    version=np.lib.format.read_magic(f)
                    reader=np.lib.format.read_array_header_1_0 if version==(1,0) else np.lib.format.read_array_header_2_0
                    keys[k]=list(reader(f)[0])
    return value,dict(file=member,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),source_keys=keys)
def sharp(A,X,out):
    src=out/'work';src.mkdir(exist_ok=True)
    with (src/'sites').open('w') as f:
        f.write(f'{len(A)} .5 .5\n');np.savetxt(f,A,fmt='%.16g')
    with (src/'x').open('w') as f:
        f.write(str(len(X))+'\n');np.savetxt(f,X,fmt='%.17g')
    subprocess.run(['./staged/oracle','eval',str(src/'sites'),str(src/'x'),str(src/'answer')],check=True)
    return np.fromfile(src/'answer',dtype=float).reshape(-1,16)
def main(out):
    out.mkdir(parents=True,exist_ok=True);tic=time.perf_counter()
    reads=[restore(t) for t in ARCHIVES];data=[x[0] for x in reads];meta=[x[1] for x in reads]
    frozen,post,previous,tracks=data
    # The exact rational finite bank is explicitly selected here. The earlier continuous-hard source
    # and its existing global reach theorem use an additional continuum and are recorded separately.
    bank=np.asarray(frozen['A'],float)
    scale=float(np.asarray(frozen['Q']).flat[0]) if 'Q' in frozen else 6553600.
    if abs(bank).max()>50:bank/=scale
    assert bank.shape==(34355,3) and abs(bank).max()<5,(bank.shape,scale,abs(bank).max())
    source=np.asarray(post['surface'],float)
    mark=tracks['summary']['best_normal'][0]['track']
    ts=np.array([n['t'] for n in mark]);pos=np.array([n['positions'] for n in mark]);assert pos.shape==(7,2,3)
    target_normals=np.array([n['normals'] for n in mark[1:]])
    (out/'restore-and-mark-registration.json').write_text(json.dumps(dict(members=meta,times=ts.tolist(),marks=mark))+'\n')
    print('RESTORED_REAL_SHORT_PHASE_MEMBERS',json.dumps(meta),flush=True)
    # Include the full source sphere in both layouts via separate stratified spatial cells and all designated marks.
    def cover(dx):
        _,idx=np.unique(np.floor(source/dx).astype(int),axis=0,return_index=True)
        return np.sort(idx)
    ids0=cover(.148);ids1=cover(.096)
    ids=np.unique(np.r_[ids0,ids1]);Y=np.vstack([source[ids],pos[0]])
    root=sharp(bank,Y,out)
    WARM=Y-.5*root[:,1:4]
    E=EntropyWells(bank,.5,.5,.000006,mean_tolerance=2e-9,max_iterations=110)
    pts,f,warm,history=ad.project_relative(Y,E,WARM)
    W,N=reference_six(pts,f.g,f.H)
    shape=np.einsum('ni,nki->nk',N,W[:,3:])
    H=shape[:,[0,1,1,2]].reshape(-1,2,2);km=np.linalg.eigvalsh(H)
    pts_h=[];N_h=[];source_h=[]
    for j in range(1,16):
        rr=ad.Q*j/15;u=(np.arange(91)+.27*(j%2))*2*np.pi/91
        s=np.stack([rr*np.cos(u),rr*np.sin(u)],-1)
        v,n=ad.tangent_gauge(ad.hard_native(s[:,0],s[:,1]));source_h.append(s);pts_h.append(v);N_h.append(n)
    s=np.concatenate([np.zeros((1,2)),*source_h]);w0,n0=ad.tangent_gauge(ad.hard_native(np.zeros(1),np.zeros(1)))
    wh=np.concatenate([w0,*pts_h]);nh=np.concatenate([n0,*N_h])
    k,whard,*velocity=ad.address(wh[:,0]);nshape=whard.g/np.linalg.norm(whard.g,axis=-1)[:,None]
    err=float(np.max(np.linalg.norm(nshape-nh,axis=-1)))
    assert whard.v.max()<1e-11 and k.v.min()>.9999999999 and err<2e-11,(k.v.min(),whard.v.max(),err)
    id0=np.searchsorted(ids,ids0);id1=np.searchsorted(ids,ids1)
    track_normal=np.concatenate([N[-2:][None],target_normals],axis=0)
    # Register the measured initial marks on the explicitly chosen smooth analytic level.
    targets=pos.copy();targets[0]=pts[-2:]
    mark_err=np.linalg.norm(pts[-2:]-pos[0],axis=-1)
    path=np.asarray(previous['original_ids'])
    marks=[28688,17920];mark_rows=[int(np.flatnonzero(path==m)[0]) for m in marks]
    reg=np.linalg.norm(np.asarray(previous['physical'])[mark_rows]-pos[0],axis=-1)
    np.savez_compressed(out/'fixed-relative-34355-whole-world-and-short-phase-material.npz',centers=bank,epsilon=E.epsilon,R=E.R,U=E.U,
      input_material_positions=Y,material_source_indices=ids,all_reference_six=W,all_reference_normal=N,reference_gradient=f.g,reference_hessian=f.H,
      original_exact_hard_cartesian=s,original_exact_hard_six=wh,original_exact_hard_normal=nh,coarse_ids=id0,independent_ids=id1,
      times=ts,position_targets=targets,normal_targets=track_normal,original_track=pos,raw_source_count=len(source),row_ids=mark_rows,
      original_material_ids=marks,hard_chart_cutoff=np.array([.068,.105]),hard_clock='world Rz(-t) after evaluating the material disk at angle u+t')
    xy=pts;S=np.linalg.norm(xy[-1]-xy[-2]);T=np.linalg.norm(targets[-1,1]-targets[-1,0])
    summary=dict(seconds=time.perf_counter()-tic,sites=len(bank),reference_sites=len(Y),coarse=len(id0),held=len(id1),analytic_hard_sites=len(s),
      projection=history,minimum_gradient=float(np.linalg.norm(f.g,axis=1).min()),max_focal=float(abs(km).max()),minimum_focal=float(km.min()),
      source_change_max=float(np.linalg.norm(pts-Y,axis=-1).max()),material_ids=marks,rows=mark_rows,original_registration_discrepancy=reg.tolist(),
      smooth_mark_relocation=mark_err.tolist(),new_initial_chord=float(S),terminal_chord=float(T),rigid_lower_if_realized=float(abs(S-T)/2),
      hard_value=float(abs(whard.v).max()),hard_normal_discrepancy=err,initial_envelope='explicit finite integer centers plus a fixed smooth analytic hard defining function',
      previous_continuous_source_reach_transferred=False,global_new_zero_level_topology_certified=False)
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print('EXPLICIT_34355_SHORT_PHASE_REFERENCE_RETURN',json.dumps(summary))
if __name__=='__main__':main(Path(sys.argv[1]))
