"""Reconstruct a signed pressure coordinate map and quantify dense multiplication differences."""
import numpy as np
from hashlib import sha256

def checked_blocks(rows, hessian_rows, B, C, A, source, check, stored_cross=None):
    # Every factor is independently authenticated by the archive reader.
    k=4113;n=4119
    check(B.shape==(72,72) and C.shape==(k,72) and A.shape==(6,n+72) and np.linalg.matrix_rank(B)==72,
          'Different dimensions or rank in the signed pressure map')
    unit=np.finfo(float).eps/2;ue=np.finfo(np.longdouble).eps/2
    gamma=2*k*unit/(1-2*k*unit);ge=2*k*ue/(1-2*k*ue)
    precise_C=C.astype(np.longdouble);abs_C=np.abs(C)
    D=np.empty((n,72))
    block_hash=sha256();bulk_hash=sha256();assembled=sha256()
    errors=[];bounds=[];rowerr=0.;directions=[np.cos(c*(1+np.arange(k+72))) for c in (.307,.913,1.665)]
    directions=[v/np.linalg.norm(v) for v in directions]
    diff_norm=np.zeros(3);ref_norm=np.zeros(3)
    outputs=[np.zeros(k+72) for _ in source];factor_out=[np.zeros(k+72) for _ in source]
    six=A/np.linalg.norm(A,axis=1)[:,None];pose=np.zeros((6,k+72))
    actual_cross=np.empty((n,72));last=0
    for start,old in rows():
        stop=start+len(old);check(start==last and old.shape[1]==k,'Noncontiguous bulk frame')
        right=stored_cross[start:stop] if stored_cross is not None else np.column_stack((-old@np.ascontiguousarray(C[:,:36]),-old@C[:,36:]))
        actual_cross[start:stop]=right
        joint=np.column_stack((old,right))
        bulk_hash.update(old.tobytes());assembled.update(joint.tobytes());block_hash.update(right.tobytes())
        for j in range(0,len(old),16):
            f=slice(j,min(j+16,len(old)))
            exact=(-old[f].astype(np.longdouble))@precise_C
            delta=np.asarray(right[f].astype(np.longdouble)-exact,dtype=float)
            bound=(gamma+ge)/(1-gamma)*(np.abs(old[f])@abs_C)
            check(np.isfinite(delta).all() and np.all(abs(delta)<=bound+np.finfo(float).tiny),'Pressure materialization differs from signed map')
            D[start+j:start+f.stop]=delta;errors.append(float(np.max(abs(delta))));bounds.append(float(np.max(bound)))
        pose+=six[:,start:stop]@joint
        for j,v in enumerate(directions):
            real=old@(v[:k]-C@v[k:]);mat=joint@v
            diff_norm[j]+=(mat-real)@(mat-real);ref_norm[j]+=real@real
        for j,work in enumerate(source):
            o=work[start:stop];outputs[j]+=joint.T@o;factor_out[j][:k]+=old.T@o
        last=stop
    check(last==n,'Missing bulk rows')
    bottom=np.column_stack((np.zeros((72,k)),B));assembled.update(bottom.tobytes());pose+=six[:,n:]@bottom
    for j,v in enumerate(directions):ref_norm[j]+=np.linalg.norm(B@v[k:])**2
    for j,work in enumerate(source):
        outputs[j]+=bottom.T@work[n:];factor_out[j][k:]=B.T@work[n:]-C.T@factor_out[j][:k]
    henergy=np.zeros(72);last=0
    for start,hm in hessian_rows():
        stop=start+len(hm);check(start==last and hm.shape[1]==n,'Noncontiguous natural material matrix')
        henergy+=np.sum(D[start:stop]*(hm@D),axis=0);last=stop
    check(last==n and max(abs(henergy))<1e-12 and np.max(abs(pose))<1e-7 and
          np.all(np.sqrt(diff_norm/ref_norm)<2e-8) and
          all(np.allclose(x,y,atol=2e-8,rtol=2e-7) for x,y in zip(outputs,factor_out)),
          'Different material direction, work, natural energy or pose')
    report=dict(signed_W0=bulk_hash.hexdigest(),assembled_W=assembled.hexdigest(),cross_sha256=block_hash.hexdigest(),
                extended_mantissa=int(np.finfo(np.longdouble).nmant),max_cross_absolute_error=max(errors),
                max_dot_roundoff_bound=max(bounds),max_column_natural_squared_error=float(np.max(abs(henergy))),
                constraint_inf=float(np.max(abs(pose))),directional_relative=(np.sqrt(diff_norm/ref_norm)).tolist(),
                dense_vs_factor_projection_max=[float(np.max(abs(x-y))) for x,y in zip(outputs,factor_out)])
    return actual_cross,outputs,report


def check_archives(bulk_path,pressure_path):
    from io import BytesIO
    from zipfile import ZipFile
    import json
    def check(condition,message):
        if not condition:raise ValueError(message)
    def file_hash(path):
        with path.open('rb') as source:
            h=sha256()
            for buf in iter(lambda:source.read(2**20),b''):h.update(buf)
            return h.hexdigest()
    def values(z,ref):
        data=z.read(ref['path']);check(sha256(data).hexdigest()==ref['npz_sha256'],'Different array file '+ref['path'])
        with np.load(BytesIO(data),allow_pickle=False) as arrays:v=arrays['values'].copy()
        check(sha256(v.tobytes()).hexdigest()==ref['raw_sha256'] and list(v.shape)==ref['shape'],'Different array values '+ref['path'])
        return v
    registered=['f076ca7fef406d695929384cfdc9d381041bc844fd859188468bad127a650c6a',
                '3635a1707c347836b6ed053a5697cc196bd644d6ce5d0a7c01f3ec4758db06a0']
    check([file_hash(bulk_path),file_hash(pressure_path)]==registered,'Different physical ZIP')
    with ZipFile(bulk_path) as bulk,ZipFile(pressure_path) as pressure:
        bulk_files=json.loads(bulk.read('ritz_summary.json'))['terminal_arrays']['files']
        c=json.loads(pressure.read('progress.json'))['model_contract']
        refs=json.loads(pressure.read('nested_reference.json'))['arrays']
        state=json.loads(pressure.read('pressure_radii_summary.json'))
        B=values(pressure,refs['B']);C=values(pressure,refs['C'])
        A=np.column_stack((values(bulk,bulk_files['A']),np.zeros((6,72))))
        check(sha256(A.tobytes()).hexdigest()==c['A_sha256'] and sha256(B.tobytes()).hexdigest()==c['local_B']
              and sha256(C.tobytes()).hexdigest()==c['local_C'],'Different signed map or six constraints')
        field=state['terminal_arrays'];axis=state['independent']['angular']
        check(state['source']=='g5t4096' and axis['rule']=='g5t2048','Different independent source')
        low=axis['derivatives'];gc=values(pressure,field['contact_gradient'])
        forces=[values(pressure,field['shell_gradient'])+gc,values(pressure,low['angular_shell_gradient'])+gc]
        expected=[values(pressure,field['projected_total']),values(pressure,low['angular_allowed_gradient'])]
        def rows(role):
            return lambda: ((i,values(bulk,bulk_files[role+'_rows_'+str(i)])) for i in range(0,4119,128))
        _,obtained,report=checked_blocks(rows('W'),rows('H0'),B,C,A,forces,check)
        differences=[float(np.max(abs(m-n))) for m,n in zip(obtained,expected)]
        check(all(np.allclose(m,n,atol=2e-8,rtol=2e-7) for m,n in zip(obtained,expected)),'Changed signed allowed virtual work')
        report.update(historical_W=c['W_sha256'],max_errors_against_actual_4096_and_2048=differences,source_zip=registered)
        return report


if __name__=='__main__':
    import argparse
    import json
    from pathlib import Path
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('bulk-zip','pressure-zip','out'):p.add_argument('--'+name,type=Path,required=True)
    args=p.parse_args()
    args.out.write_text(json.dumps(check_archives(args.bulk_zip,args.pressure_zip),indent=2,allow_nan=False)+'\n')
