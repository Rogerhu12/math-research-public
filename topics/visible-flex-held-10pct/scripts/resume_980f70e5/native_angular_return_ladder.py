"""Compare original high angular returns at the same a253 port on shared source directions."""
import argparse
from contextlib import ExitStack,contextmanager
import hashlib
import json
from pathlib import Path
import zipfile

import numpy as np


def read(p):return json.loads(p.read_bytes())
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def peak(a):return float(np.max(np.abs(a)))


@contextmanager
def tangents(path,m):
    with zipfile.ZipFile(path) as archive,archive.open('state_tangent.npy') as f:
        v=np.lib.format.read_magic(f);assert v in ((1,0),(2,0))
        header=np.lib.format.read_array_header_1_0 if v==(1,0) else np.lib.format.read_array_header_2_0
        shape,f_order,dtype=header(f);assert shape==(1153,2*m,m) and not f_order and dtype==np.dtype('<f8')
        def rows():
            for _ in range(1153):
                data=f.read(16*m*m);assert len(data)==16*m*m
                t=np.frombuffer(data,dtype='<f8').reshape(2*m,m);assert np.isfinite(t).all();yield t
            assert not f.read(1)
        it=rows();yield it;assert next(it,None) is None


def level(root,cut,m):
    r=read(root/'return.json');c=read(cut/'return.json')
    assert r['modes']==m and r['stages']==1152 and r['mantissa_precision_bits']==113
    assert c['verified_nonlinear_deep'] and c['saved_root']==r['root']==sha(root/'verified-state.npz')
    assert c['root_blocks']==r['original_blocks'] and max(c['root_blocks'].values())<1e-9 and min(c['min_A'],c['min_D'])>0
    assert c['boundary_sha256']==sha(cut/'boundary.npz') and r['all_node_tangents']==sha(root/'node-tangents.npz')
    with np.load(root/'verified-state.npz') as a:y=a['states'];assert y.shape==(1153,2*m)
    with np.load(cut/'boundary.npz') as a:u=a['U'];s=a['P'];d=a['physical_second']
    assert u.shape==(m,) and s.shape==d.shape==(m+1,)
    return dict(m=m,root=r['root'],FJ=r['final_original_output'],field=c['field'],metric=c['metric'],u=u,s=s,d=d,
                y=y,T=root/'node-tangents.npz',cut=c['boundary_sha256'])


def compare(a,b,s,R,alpha):
    m,h=a['m'],b['m'];assert np.array_equal(a['u'],b['u'][:m]) and not np.any(b['u'][m:])
    assert a['field']==b['field'] and a['metric']==b['metric']
    highq,highp=b['y'][:,:h],b['y'][:,h:]
    state=dict(shared_Q=peak((highq[:,:m]-a['y'][:,:m])/s[:,None]),shared_pi=peak((highp[:,:m]-a['y'][:,m:])/s[:,None]),
               new_Q=peak(highq[:,m:]/s[:,None]),new_pi=peak(highp[:,m:]/s[:,None]))
    tb={x:0. for x in ('shared_Q','shared_pi','new_Q_on_shared_inputs','new_pi_on_shared_inputs','all_Q_on_new_inputs','all_pi_on_new_inputs')}
    with ExitStack() as stack:
        A=stack.enter_context(tangents(a['T'],m));B=stack.enter_context(tangents(b['T'],h))
        for j,(u,v) in enumerate(zip(A,B,strict=True)):
            factor=np.longdouble(s[0])/np.longdouble(s[j]);q,p=v[:h],v[h:]
            blocks=(q[:m,:m]-u[:m],p[:m,:m]-u[m:],q[m:,:m],p[m:,:m],q[:,m:],p[:,m:])
            for key,mat in zip(tb,blocks,strict=True):tb[key]=max(tb[key],float(np.max(np.abs(mat.astype(np.longdouble))*factor)))
    mats={}
    for second,factor,name in ((False,R,'normalized_slope_wrt_U'),(True,alpha,'physical_second_wrt_U')):
        def stack(lev):
            n=lev['m'];f=lev['J']
            return factor*np.vstack((f[2*n+int(second)],f[n:2*n] if second else f[:n]))
        L,H=stack(a),stack(b)
        mats[name]=dict(shared=peak(H[:m+1,:m]-L),restricted_to_32_inputs_and_outputs=peak(H[:33,:32]-L[:33,:32]),
                        new_outputs_on_shared_inputs=peak(H[m+1:,:m]),all_outputs_on_new_inputs=peak(H[:,m:]))
    return dict(orders=[m,h],scaled_states=state,scaled_all_node_tangents=tb,
                normalized_slope=dict(shared=peak(b['s'][:m+1]-a['s']),new=peak(b['s'][m+1:])),
                physical_second=dict(shared=peak(b['d'][:m+1]-a['d']),new=peak(b['d'][m+1:])),analytic=mats)


def main(a):
    old=level(a.lower/'root-quad',a.lower/'cut-quad',32);n=a.lower/'native';binding=read(n/'binding.json')
    high=[];base=None
    for p,m in ((a.m40,40),(a.m48,48)):
        v=level(p/'chart',p/'independent-cut',m);rec=read(p/'complete.json');reg=read(p/'fixed-input.json')
        assert rec['verified'] and rec['rank']==reg['output_modes']==m and rec['new_root']==v['root'] and rec['new_original_FJ']==v['FJ']
        assert rec['native_input']==sha(p/'fixed-input.json') and rec['lower_native']==reg['lower_root']==old['root']
        assert rec['lower_original_cut']==old['cut'] and rec['actual_cut']==v['cut'] and reg['lower_registered']==sha(n/'binding.json')
        assert reg['fixed_reference_field']==old['field'] and reg['fixed_metric']==old['metric']
        assert rec['full_analytic_matrix']==sha(p/'physical.npz')
        with np.load(p/'physical.npz') as x:
            v['J']=x['assembled'];assert v['J'].shape==(3*m+2,m)
            if base is None:base=x['lower']
            else:assert np.array_equal(base,x['lower'])
        high.append(v)
    old['J']=base;assert base.shape==(98,32)
    q=np.array(binding['computational_H'])/read(n/'ready.json')['cut']['radius']**4
    gains=np.array(read(n/'graph.json')['gains'])[:,0];s=np.empty(1153);s[0]=max(1e-250,max(abs(q)))
    for j in range(1152):s[j+1]=s[j]/abs(gains[j])
    R=np.longdouble(.295);alpha=R*np.longdouble(binding['physical_w'])/np.longdouble(binding['h'])
    u,v=high;out=dict(field=old['field'],metric=old['metric'],roots=[x['root'] for x in (old,u,v)],original_FJ=[x['FJ'] for x in (old,u,v)],
             scale='The original s_i normalizes states, s_0/s_i normalizes T. New-input responses indicate magnitudes. All roots are depth 8 and original RK16.',
             comparison=[compare(old,u,s,R,alpha),compare(u,v,s,R,alpha),compare(old,v,s,R,alpha)])
    a.output.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('lower','m40','m48','output'):p.add_argument('--'+k,type=Path,required=True)
    main(p.parse_args())
