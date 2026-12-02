"""Reassemble the complete accepted annulus at its actual fresh deep U and independently transported vertical two-jet."""
import argparse,json,subprocess,sys
from pathlib import Path
import numpy as np
from annulus_lobatto import Annulus,Q,R,fl,assemble
from affine_macro_model import metric_key,specification,install_background
from radial_paid_return import read,sha,peak,word,put


def run(a):
    d=a.ring;g=read(d/'final.json');r=read(a.native/'complete.json');old=read(a.native/'annulus-replay.json')
    assert r['verified'] and r['actual_native_at_annular_U'] and r['field']==old['field']==sha(d/g['field'])==g['field_sha256']
    assert r['metric']==g['metric']==old['metric'] and r['order']==g['theta_modes'] and r['level']==g['levels_radial']
    assert old['root_file']==sha(d/'final.json') and old['original_physical_residual']==g['original_node_mid_boundary_residual'] and g in read(d/'history.json')
    assert g['accepted'] and old['original_physical_residual']<2e-9
    cut=a.native/'independent-cut/boundary.npz';rc=read(cut.with_name('return.json'));chart=read(a.native/'chart/return.json')
    assert sha(cut)==r['actual_cut']==rc['boundary_sha256'] and r['new_root']==rc['saved_root']==chart['root']==sha(a.native/'chart/verified-state.npz')
    assert chart['all_node_tangents']==r['all_node_tangents']==sha(a.native/'chart/node-tangents.npz') and chart['mantissa_precision_bits']==113
    assert rc['field']==r['field'] and rc['verified_nonlinear_deep'] and rc['root_blocks']==chart['original_blocks'] and max(rc['root_blocks'].values())<1e-9
    assert rc['bound_native_J']==sha(a.native/'jets/jets.json') and rc['source_input']==sha(a.native/'jets/state.json')
    src=read(a.original/'native/binding.json');rr=read(a.original/'original-root/return.json')
    assert rr['root']==chart['source_root']==r['original_root'] and rr['fresh_binding']==sha(a.original/'native/binding.json')
    assert rr['final_original_output']==r['new_original_FJ']==chart['final_original_output']
    assert src['annulus_sha256']==r['field'] and sha(a.original/'fresh-native-input.json')==r['fresh_native_input']
    geom=d/g['geometry'];gm=read(geom);m=r['order'];k=2*m+1
    with np.load(d/g['field']) as z:
        H=z['Hphysical'];t=z['x'];y=z['y'].T;v=z['dy'].T;coef=z['coefficients']
    assert metric_key(gm)==r['metric'] and gm==specification(gm['log_bernstein'],coef) and sha(geom)==old['geometry']
    assert word(H)==r['imposed_H']==old['actual_outer_H'] and word(y[0,:m])==r['fresh_U']==word(src['normalized_U'])
    fl.RO=Q(1,100000);mesh=fl.numerical([(Q(l),Q(h),list(map(Q,c))) for l,h,c in gm['log_bernstein']]);md=Annulus(mesh,H.copy(),np.zeros(m),512);install_background(md,coef)
    with np.load(cut) as z:
        md.U0[:]=z['U'];md.P0[:]=z['P']
        assert word(md.U0)==word(y[0,:m]) and z['source_field'].item()==r['field']
    with np.load(a.native/'physical.npz') as z:
        ph=z['assembled'];assert ph.shape==(3*m+2,m) and sha(a.native/'physical.npz')==r['full_analytic_matrix']
        md.J0[:]=np.asarray(np.longdouble(R)*np.vstack((ph[2*m],ph[:m])),np.float64)
    F,D=assemble(md,t,np.c_[y,v],1.);F=F.reshape(len(t),2*k)
    assert abs(peak(y[0,m:]-md.P0)-r['actual_new_nonlinear_p_gap'])<1e-15
    assert peak(F[:-1,k:])==old['original_mid'] and peak(F[:,:k])==old['original_node']
    root_ok=bool(max(rc['root_blocks'].values())<1e-9 and min(rc['min_A'],rc['min_D'],D)>0 and peak(F)<2e-9)
    a.out.mkdir(parents=True,exist_ok=False)
    transport=a.out/'cut-transport.json'
    subprocess.run([sys.executable,str(Path(__file__).with_name('cut_transport.py')),'--field',str(d/g['field']),'--geometry',str(geom),
                    '--binding',str(a.original/'native/binding.json'),'--jets',str(a.native/'jets/jets.json'),'--out',str(transport)],check=True)
    result=dict(original_annulus_and_nonlinear_native_accepted=root_ok,metric=r['metric'],order=m,level=r['level'],field=r['field'],
            independent_new_U=word(md.U0),native_complete=sha(a.native/'complete.json'),native_root=r['new_root'],native_analytic_cut=r['actual_cut'],
            original_annulus_node_mid_boundary_rows=F.size,original_annular_residual=peak(F),node=peak(F[:,:k]),midpoint=peak(F[:-1,k:]),
            actual_boundary=peak(F[-1,k:]),actual_annular_D=D,all_original_rows=word(F),fresh_normalized_p_mismatch=peak(y[0,m:]-md.P0),
            original_native_rows=r['original_native_rows'],actual_native_residual=max(rc['root_blocks'].values()),actual_native_A=rc['min_A'],actual_native_D=rc['min_D'],
            physical_two_jet_transport=sha(transport),same_height_outer_shoulder_checked=False)
    put(a.out/'joint-native-annulus.json',result)
    if not root_ok:raise ArithmeticError('The actual fixed-input native boundary does not meet the original annular tolerance')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('ring','native','original','out'):p.add_argument('--'+k,type=Path,required=True)
    run(p.parse_args())
