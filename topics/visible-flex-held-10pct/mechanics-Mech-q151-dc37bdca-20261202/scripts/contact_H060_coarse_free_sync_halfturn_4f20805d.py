"""Compare the two completed H060 coarse-pad fields at corresponding material nodes."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
from zipfile import ZipFile

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'
import numpy as np


def raw(values):
    return sha256(np.ascontiguousarray(values).tobytes()).hexdigest()


def file_hash(path):
    with path.open('rb') as fp:
        h=sha256()
        while buf:=fp.read(2**20):
            h.update(buf)
    return h.hexdigest()


def verified_array(z, ref, prefix=''):
    blob=z.read(prefix+ref['path'])
    assert sha256(blob).hexdigest()==ref['npz_sha256']
    with np.load(BytesIO(blob),allow_pickle=False) as record:
        a=record['values'].copy()
    assert list(a.shape)==ref['shape'] and raw(a)==ref['raw_sha256']
    return a


def endpoint(z, base):
    labels=('progress.json','terminal.json','spectrum.json')
    p,t,s=[json.loads(z.read(base+name)) for name in labels]
    b=z.read(base+p['file'])
    assert sha256(b).hexdigest()==p['state_sha256']==t['endpoint_sha256']
    with np.load(BytesIO(b),allow_pickle=False) as packed:
        x,d=packed['x'].copy(),packed['d'].copy()
        meta=json.loads(packed['metadata'].item())
    assert t['stage']=='complete' and meta['origin']==p['origin'] and meta['model_contract']==p['model_contract']
    assert meta['observed']==p['observed']==t['final']
    assert s['owner']==[raw(x),raw(d),p['observed']['operator_identity']]
    assert (x.shape,d.shape)==((639,),(2,)) and (raw(x),raw(d))==(p['x_sha256'],p['d_sha256'])
    grad={name:verified_array(z,ref,base) for name,ref in t['gradient_arrays'].items()}
    return x,d,t,p,grad


def weighted_rms(y,weights):
    return np.sqrt(np.einsum('aruc,aruc,ru->a',y,y,weights)/weights.sum()).tolist()


def examine(q,a):
    paths=[a.free,a.sync,a.free_cycle,a.sync_cycle]
    names=['free','sync','free_cycle','sync_cycle']
    assert all(file_hash(p)==q[name]['zip_sha256'] and p.stat().st_size==q[name]['zip_bytes'] for name,p in zip(names,paths))
    with ZipFile(a.free) as af, ZipFile(a.sync) as az:
        afstate=json.loads(af.read('single_force_progress.json'))
        assert sha256(af.read(afstate['active_pointer'].removesuffix('progress.json')+'terminal.json')).hexdigest()==q['free']['terminal_sha256']
        assert sha256(az.read('field/terminal.json')).hexdigest()==q['sync']['terminal_sha256']
        xf,df,tf,pf,gf=endpoint(af,afstate['active_pointer'].removesuffix('progress.json'))
        xs,ds,ts,ps,gs=endpoint(az,'field/')
        assert tf['origin']['index']==54 and ts['origin']['index']==126 and tf['origin']['theta_deg']==270 and ts['origin']['theta_deg']==90
        assert tf['spectrum_head']['dimension']==635 and ts['spectrum_head']['dimension']==634
        frame=json.loads(af.read('frame.json'));capture=json.loads(af.read('captured_native/capture.json'))
        assert sha256(af.read('frame.json')).hexdigest()==q['common_frame_sha256']
        assert sha256(af.read('captured_native/capture.json')).hexdigest()==q['capture_sha256']
        def cap(key):
            return verified_array(af,capture['arrays'][key])
        A_f,W_f,A_s,W_s,H0=[verified_array(af,frame['arrays'][k]) for k in ('A_free','W_free','A_sync','W_sync','H0')]
        assert np.array_equal(A_f,A_s[:6]) and H0.shape==(639,639)
        assert raw(A_f)==pf['model_contract']['A'] and raw(W_f)==pf['model_contract']['W']
        assert raw(A_s)==ps['model_contract']['A'] and raw(W_s)==ps['model_contract']['W']
        assert raw(xf)==q['free']['x'] and raw(xs)==q['sync']['x'] and raw(df)==q['free']['d'] and raw(ds)==q['sync']['d']
        weights=cap('weights'); y0=cap('grid_y0');ord6=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
        B=[cap('basis_B_'+str(i)) for i in range(3)];H=[cap('basis_H_'+str(i)) for i in range(3)]
        def regular(x):
            mer=[np.einsum('rmk,mkc->rmc',b,x[:612].reshape(17,12,3)) for b in B]
            return y0+np.stack([np.einsum('rmc,um->ruc',mer[i],H[j],optimize=True) for i,j in ord6])
        yf=regular(xf);ys=regular(xs)
        for i in range(27):
            extra=cap('extra_'+str(i));yf+=xf[612+i]*extra;ys+=xs[612+i]*extra
        delta=yf-ys
        jets=dict(order=['position','q','u','qq','qu','uu'],native_grid=list(weights.shape),
            rms_euclidean_weighted=weighted_rms(delta,weights),
            max_node_euclidean=np.linalg.norm(delta,axis=-1).max(axis=(1,2)).tolist(),
            free_rms=weighted_rms(yf,weights),sync_rms=weighted_rms(ys,weights),
            same_coordinates=bool(np.array_equal(xf,xs)),x_difference_l2=float(np.linalg.norm(xf-xs)))
        assert np.allclose(np.r_[W_f.T@(gf['shell_gradient']+gf['contact_gradient']),gf['contact_travel_gradient']+df],
            gf['projected_total'],rtol=2e-8,atol=2e-9)
        assert np.allclose(np.r_[W_s.T@(gs['shell_gradient']+gs['contact_gradient']),gs['contact_travel_gradient']+ds],
            gs['projected_total'],rtol=2e-8,atol=2e-9)
        embedded=np.linalg.lstsq(W_f,W_s,rcond=None)[0]
        sigma=np.linalg.svd(embedded,compute_uv=False)
        # An archived measured contact gradient is reused algebraically with an exchanged finger index.
        # Finite center asymmetry must be evaluated separately, see centers below.
        f_to_s=np.r_[W_s.T@(gf['shell_gradient']+gf['contact_gradient']),(gf['contact_travel_gradient']+df)[::-1]]
        s_to_f=np.r_[W_f.T@(gs['shell_gradient']+gs['contact_gradient']),(gs['contact_travel_gradient']+ds)[::-1]]
        rows=lambda A,x:((A@x)/np.linalg.norm(A,axis=1)).tolist()
        projected=dict(six_from_free=rows(A_f,xf),seven_from_free=rows(A_s,xf),
            six_from_sync=rows(A_f,xs),seven_from_sync=rows(A_s,xs),
            archived_free_g_inf=float(np.max(abs(gf['projected_total']))),archived_sync_g_inf=float(np.max(abs(gs['projected_total']))),
            free_to_sync_g_inf_with_matched_contact=float(np.max(abs(f_to_s))),
            sync_to_free_g_inf_with_matched_contact=float(np.max(abs(s_to_f))),
            free_frame_to_sync_spectral_range=[float(sigma[-1]),float(sigma[0])],
            sync_in_free_relative_matrix_residual=float(np.linalg.norm(W_f@embedded-W_s)/np.linalg.norm(W_s)),
            subspace_dimensions=[633,632],free_H0_metric_identity_error=float(np.max(abs(W_f.T@H0@W_f-np.eye(633)))),
            sync_H0_metric_identity_error=float(np.max(abs(W_s.T@H0@W_s-np.eye(632)))))
        fingers=dict(old_free=df.tolist(),old_sync=ds.tolist(),swapped_free_minus_actual_sync=(df[::-1]-ds).tolist(),
             between_history_shell_gradient_difference_l2=float(np.linalg.norm(gf['shell_gradient']-gs['shell_gradient'])),
             between_history_contact_gradient_difference_l2=float(np.linalg.norm(gf['contact_gradient']-gs['contact_gradient'])),
             spring_swap_difference=(gf['spring_gradient'][::-1]-gs['spring_gradient']).tolist())
    cycles=[]
    for name,p in zip(names[2:],paths[2:]):
        with ZipFile(p) as z:
            v=json.loads(z.read('cycle.json'))
            assert v['parameters']['h']==.6 and v['parameters']['gap']=='compliant' and v['parameters']['end']==('free' if name=='free_cycle' else 'sync')
            cycles.append(v)
    cf,cs=[np.array(c['rest_centers_mm']) for c in cycles]
    active_center=lambda c,d:c+np.c_[np.zeros(2),np.array([1.,-1.])*d,np.zeros(2)]
    R=np.diag([-1.,-1.,1.])
    centerdiff=(active_center(cf,df)@R-active_center(cs,df[::-1])[::-1])
    centers=dict(free_rest_mm=cf.tolist(),sync_rest_mm=cs.tolist(),
        half_turn_and_exchange_rest_difference_mm=(cf@R-cs[::-1]).tolist(),
        actual_free_travels_mapped_center_difference_mm=centerdiff.tolist(),
        residual_max_mm=float(np.max(abs(centerdiff))))
    return dict(official_sources=q, compared_history_indices=[54,126],actual_history_x=[raw(xf),raw(xs)],
        material_jets=jets,pad_centers=centers,control_and_derivatives=projected,independent_finger_travels=fingers,
        free_spectrum=tf['spectrum_head'],sync_spectrum=ts['spectrum_head'],
        scope='Comparison of two actual coarse-pad states at common material coordinates. The half-turn exchanges the spherical pad labels and their travels. The projected-gradient calculation is an algebraic replay of saved derivatives; it does not recompute contact at changed centers. It neither identifies the two historical paths nor classifies any new fine-pad field.')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Use normal Python to verify the source archives')
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('registration','free','sync','free-cycle','sync-cycle','out'):
        p.add_argument('--'+n,type=Path,required=True)
    a=p.parse_args()
    result=examine(json.loads(a.registration.read_bytes()),a)
    a.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
