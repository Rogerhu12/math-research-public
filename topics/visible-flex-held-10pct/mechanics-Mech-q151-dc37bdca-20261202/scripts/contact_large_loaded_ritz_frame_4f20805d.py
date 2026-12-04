"""Retain large loaded Ritz reference matrices in reproducible 128-row pieces before nonlinear correction."""
from hashlib import sha256
from io import BytesIO
import json
import subprocess
import sys
from zipfile import ZipFile
import numpy as np
from contact_F15_30deg_fine_4f20805d import BASE,check,digest,raw


def target_frame(a,parent,fine,kept,Wold,A,W,inclusion,preserve,worker_hash):
    """Retain the actual target W before the first nonlinear step, including its old physical columns."""
    H=fine.reference_stiffness()
    refs={}
    partial=None
    replay=None
    if a.resume_artifact_id:
        folder=a.grid_dir/'actual-ritz-partial';folder.mkdir(exist_ok=True)
        partial=folder/(str(a.resume_artifact_id)+'.zip')
        if not partial.exists():
            subprocess.run([sys.executable,str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                            '--out',str(folder),str(a.resume_artifact_id)],check=True)
        check(digest(partial)==a.resume_zip_sha256,'Different partial Ritz archive')
        with ZipFile(partial) as z:
            saved=json.loads(z.read('ritz_summary.json'))
            check(saved['parent']==parent and saved['producer_sha256']==worker_hash
                  and saved['inclusion']['old_W_sha256']==raw(Wold) and
                  saved['inclusion']['fine_allowed']==W.shape[1],'Different saved Ritz parent, numerical chart or code')
            if 'target_frame' in saved:
                former=saved['target_frame']
            else:
                terminal=saved['terminal_arrays']
                former=dict(saved['target_frame_identity'],files={k:v for k,v in terminal['files'].items()
                      if k=='A' or k.startswith(('W_rows_','H0_rows_'))})
            refs=former['files']
            def get(name,shape):
                spec=refs[name]
                check(spec['path']=='reference_arrays/'+name+'.npz','Unexpected target matrix member')
                data=z.read(spec['path'])
                check(sha256(data).hexdigest()==spec['npz_sha256'],'Different target matrix block '+name)
                with np.load(BytesIO(data),allow_pickle=False) as f:value=f['values'].copy()
                check(value.shape==shape and list(shape)==spec['shape'] and raw(value)==spec['raw_sha256'],
                      'Wrong target array shape, raw payload or identity')
                dest=a.out/spec['path'];dest.parent.mkdir(exist_ok=True);dest.write_bytes(data)
                return value
            n=fine.size
            original_A=get('A',A.shape)
            def restore(key,width):
                starts=range(0,n,128)
                names=[key+'_rows_'+str(j) for j in starts]
                check(set(names)=={k for k in refs if k.startswith(key+'_rows_')},'Incomplete target frame '+key)
                return np.concatenate([get(name,(min(128,n-j),width)) for j,name in zip(starts,names)])
            original_W=restore('W',W.shape[1]);original_H=restore('H0',n)
        check(raw(original_W)==former['W_sha256']==saved['inclusion']['fine_W_sha256'] and
              raw(original_H)==former['H0_sha256'] and raw(original_A)==former['A_sha256'] and
              np.array_equal(original_W[kept,:Wold.shape[1]],Wold) and
              np.count_nonzero(original_W[np.setdiff1d(np.arange(n),kept),:Wold.shape[1]])==0,
              'The saved target basis lost original directions')
        da=max(np.linalg.norm(A-original_A,axis=1)/np.linalg.norm(original_A,axis=1))
        dh=H-original_H
        relative=float(np.linalg.norm(dh)/max(np.finfo(float).tiny,np.linalg.norm(original_H)))
        projected=float(np.linalg.norm(original_W.T@dh@original_W,2)/max(1.,np.linalg.norm(original_W.T@original_H@original_W,2)))
        projected_control=float(np.max(abs((A/np.linalg.norm(A,axis=1)[:,None])@original_W)))
        check(da<2.e-10 and relative<2.e-8 and projected<2.e-4 and projected_control<1.e-7,
              'Current physical controls or natural stiffness disagree with the signed target chart')
        replay=dict(artifact_id=a.resume_artifact_id,zip_sha256=a.resume_zip_sha256,requested_state=a.resume_sha256,
                    rebuilt_W_sha256=raw(W),signed_W_sha256=raw(original_W),A_row_discrepancy=float(da),
                    H0_relative_Frobenius=relative,projected_metric_relative=projected,
                    rebuilt_A_on_signed_W=projected_control)
        A,W=original_A,original_W
        inclusion.update(saved['inclusion'])
        return A,W,former,partial,replay
    arrays={'A':A}
    for key,matrix in [('W',W),('H0',H)]:
        for j in range(0,len(matrix),128):arrays[key+'_rows_'+str(j)]=matrix[j:j+128]
    refs=preserve(a.out,arrays)
    frame=dict(files=refs,A_sha256=raw(A),W_sha256=raw(W),H0_sha256=raw(H))
    return A,W,frame,partial,replay


