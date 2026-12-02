"""Bind one actual refined annular unit return and reassemble all its original physical rows at its independently solved high native cut."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from affine_macro_model import metric_key,specification,install_background
from annulus_lobatto import Annulus,Q,R,W,fl,assemble

def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return json.loads(p.read_bytes())
def word(z):return hashlib.sha256(np.ascontiguousarray(z,dtype='<f8').tobytes()).hexdigest()
def peak(z):return float(np.max(np.abs(z)))
def put(p,v):p.write_text(json.dumps(v,indent=2,allow_nan=False)+'\n')

def replay(ring,prior,expected):
    rec=read(ring/'final.json');src=read(ring/'original-radial/source.json');unit=read(ring/'original-radial/unit-replay.json')
    hist=read(ring/'original-radial/history.json');m=rec['theta_modes'];k=2*m+1
    assert m in (40,48) and rec['levels_radial'] in ('level1','level2')
    assert [rec]==read(ring/'history.json') and rec['accepted'] and rec['original_node_mid_boundary_residual']<2e-9
    f=ring/rec['field'];g=ring/rec['geometry'];metric=rec['metric'];assert sha(f)==expected==rec['field_sha256']
    assert rec['geometry_file_sha256']==sha(g)==src['geometry'] and rec['refinement']['unit']==sha(ring/'original-radial/unit-replay.json')
    assert unit['source']==rec['refinement']['source_sha256']==sha(ring/'original-radial/source.json')
    phys=read(prior/'complete.json');bound=prior/'independent-cut/boundary.npz';rc=read(bound.with_name('return.json'))
    assert sha(bound)==phys['actual_cut']==src['fixed_cut']==rec['fixed_actual_native_cut']==rc['boundary_sha256']
    assert sha(prior/'complete.json')==src['fixed_native_complete']==rec['fixed_analytic_native'] and phys['rank']==m
    assert rc['verified_nonlinear_deep'] and sha(prior/'physical.npz')==phys['full_analytic_matrix'] and rc['metric']==metric
    assert rec['verified_original_native']==read(ring/'original-native-input.json')
    with np.load(f) as z:
        y=z['y'].T;v=z['dy'].T;t=z['x'];H=z['Hphysical'];coef=z['coefficients'];sl=z['slope'];ss=z['second']
        assert z['geometry'].item()==metric and float(z['R'])==R and float(z['W'])==W
    assert word(t)==src['grid_words']==rec['grid_words']==rec['refinement']['grid_words']
    assert len(t)==rec['radial_nodes']==src['new_total_knots']==unit['nodes'] and 2*len(t)*k==rec['unforced_original_physical_rows']
    assert word(y)==unit['original_field_state'] and word(v)==unit['original_field_derivative']
    Hhex=[float(q).hex() for q in H];assert Hhex==src['fixed_H_hex']==rec['target_height_hex']==unit['initial_fixed_H']
    geo=read(g);assert metric_key(geo)==metric and geo==specification(geo['log_bernstein'],coef)
    fl.RO=Q(1,100000);grid=fl.numerical([(Q(l),Q(h),list(map(Q,c))) for l,h,c in geo['log_bernstein']]);md=Annulus(grid,H.copy(),np.zeros(m),512);install_background(md,coef)
    with np.load(bound) as z:md.U0[:]=z['U'];md.P0[:]=z['P'];assert z['geometry'].item()==metric
    with np.load(prior/'physical.npz') as z:
        A=z['assembled'];md.J0[:]=np.asarray(np.longdouble(R)*np.vstack([A[2*m],A[:m]]),np.float64)
    assert word(md.J0)==src['original_normalized_slope_matrix']
    F,D=assemble(md,t,np.c_[y,v],1.);ff=F.reshape(len(t),2*k);dom=md.background(t[-1:])[2][0];d=peak(F)
    assert d<2e-9 and D>0 and abs(d-rec['original_node_mid_boundary_residual'])<2e-12
    assert word(sl)==word(W*y[-1,m:]) and word(ss)==word(W/R*(v[-1,m:]+dom*y[-1,m:]))
    with np.load(ring/'original-radial/latest.npz') as z:
        assert word(z['y'].T)==word(y) and word(z['dy'].T)==word(v) and word(z['x'])==word(t) and word(z['Hphysical'])==word(H)
        assert int(z['accepted_updates'])==len(hist)-1 and z['source'].item()==unit['source']
    out=dict(field=sha(f),geometry=sha(g),metric=metric,order=m,level=rec['levels_radial'],radial_nodes=len(t),original_rows=ff.size,
             root_file=sha(ring/'final.json'),original_binding=unit['source'],original_unit_replay=sha(ring/'original-radial/unit-replay.json'),
             prior_high_complete=sha(prior/'complete.json'),prior_high_cut=sha(bound),prior_native_quad=phys['new_root'],
             normalized_J=word(md.J0),new_normalized_U=word(y[0,:m]),new_U_hex=[float(z).hex() for z in y[0,:m]],
             new_U_distance=peak(y[0,:m]-md.U0),old_affine_P_error=peak(y[0,m:]-(md.P0+md.J0@(y[0,:m]-md.U0))),
             original_physical_residual=d,original_node=peak(ff[:,:k]),original_mid=peak(ff[:-1,k:]),original_boundary=peak(ff[-1,k:]),
             original_D=D,all_original_rows=word(F),archived_all_rows=unit['all_original_words'],bit_identical_rows=word(F)==unit['all_original_words'],
             actual_outer_H=word(H),actual_outer_slope=word(sl),actual_outer_second=word(ss),original_steps=len(hist)-1)
    assert out['new_U_distance']==rec['physical_near_normalized_U_distance'] and out['new_U_distance']>0.
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('ring','prior','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--expected',required=True);a=p.parse_args();put(a.out,replay(a.ring,a.prior,a.expected))
