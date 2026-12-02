"""Apply true high-order native cut operator differences to the actual normalized inner annular responses of 45 controls."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import zipfile

import numpy as np


def read(p):return json.loads(p.read_bytes())
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def rational(x):return F(*x.as_integer_ratio())
def exact_values(A):return np.vectorize(rational,otypes=[object])(A)
def words(a):return np.ascontiguousarray(a,dtype='<f8').tobytes()


def cert(q):
    # Keep the displayed signed binary64 and an exact checkable positive rational magnitude.
    return dict(signed=float(q),absolute_numerator=str(abs(q.numerator)),denominator=str(q.denominator))


def run(a):
    r=read(a.columns/'receipt.json');mc=a.columns/'macro-columns.npz';mu=a.columns/'all-node-tangents.npz'
    assert sha(mc)==r['guard_and_column_packet'] and sha(mu)==r['nodal_tangent_file'] and r['cases']==45
    lower=read(a.lower/'root-quad/return.json');cut=read(a.lower/'cut-quad/return.json');binding=read(a.lower/'native/binding.json')
    assert r['native_root']==lower['root']==sha(a.lower/'root-quad/verified-state.npz')==cut['saved_root']
    assert r['true_cut']==cut['boundary_sha256']==sha(a.lower/'cut-quad/boundary.npz') and (cut['field'],cut['metric'])==(r['field'],r['metric'])
    with np.load(mc) as p:
        DU=p['inner_normalized_tangents'];controls=np.r_[p['coefficient_origin'],p['physical_H']]
        assert DU.shape==(32,45) and controls.shape==(45,) and p['native_root'].item()==r['native_root']
        assert p['inner_boundary'].item()==r['true_cut'] and p['field'].item()==r['field'] and p['metric'].item()==r['metric']
        assert hashlib.sha256(words(p['physical_H'])).hexdigest()==r['physical_H_sha256']
    with zipfile.ZipFile(mu) as zp,zp.open('y_tangent.npy') as src:
        assert np.lib.format.read_magic(src)==(1,0)
        shape,fo,dtype=np.lib.format.read_array_header_1_0(src)
        assert shape==(977,65,45) and not fo and dtype==np.dtype('<f8')
        assert src.read(32*45*8)==words(DU)
    C=exact_values(DU);origin=exact_values(controls)
    trust=read(a.trust);assert trust.get('source_columns',trust.get('packet'))==sha(mc)
    scale=np.array([F(float.fromhex(v)) for v in trust['control_scales_hex']],dtype=object)
    assert len(scale)==45 and min(scale)>0
    targets={}
    for f in a.targets:
        t=read(f);assert t['current_field']==r['field'] and t['current_metric']==r['metric'] and t['source_macro_columns']==sha(mc)
        end=np.array([F(float.fromhex(v)) for v in t['coefficients_hex']+t['target_height_hex']],dtype=object)
        assert end.shape==(45,);targets[f.stem]=(sha(f),end-origin)
    R=F(.295);alpha=R*F(binding['physical_w'])/F(binding['h']);M={};provenance={}
    for p,m in ((a.m40,40),(a.m48,48)):
        c=read(p/'complete.json');reg=read(p/'fixed-input.json');cc=read(p/'chart/return.json')
        assert c['verified'] and c['rank']==m and c['native_input']==sha(p/'fixed-input.json') and c['lower_native']==r['native_root']
        assert c['new_original_FJ']==cc['final_original_output'] and c['new_root']==cc['root']==sha(p/'chart/verified-state.npz')
        assert (reg['fixed_reference_field'],reg['fixed_metric'])==(r['field'],r['metric'])
        assert c['lower_original_cut']==r['true_cut'] and c['full_analytic_matrix']==sha(p/'physical.npz')
        assert c['actual_cut']==sha(p/'independent-cut/boundary.npz')
        with np.load(p/'physical.npz') as z:
            A=z['assembled'];L=z['lower'];assert A.shape==(3*m+2,m) and L.shape==(98,32)
            def physical(x,n):
                return dict(slope=R*exact_values(np.vstack((x[2*n],x[:n]))[:,:32]),
                            second=alpha*exact_values(np.vstack((x[2*n+1],x[n:2*n]))[:,:32]))
            M[m]=physical(A,m);base=physical(L,32)
            if 32 in M:assert all(np.array_equal(M[32][k],base[k]) for k in base)
            M[32]=base
        provenance[m]=dict(physical=c['full_analytic_matrix'],chart=c['new_root'],FJ=c['new_original_FJ'],cut=c['actual_cut'])
    results=[]
    for l,h in ((32,40),(40,48),(32,48)):
        bands={}
        for field in ('slope','second'):
            delta=M[h][field]-np.pad(M[l][field],((0,h-l),(0,0)))
            applied=delta@C;target_values={name:applied@vec for name,(_,vec) in targets.items()}
            regional={}
            for label,start,end in (('old32',0,33),('represented_common',0,l+1),('represented_new',l+1,h+1),('all',0,h+1)):
                mat=applied[start:end];scaled=mat*scale[None,:];i,j=np.unravel_index(np.argmax(abs(scaled)),scaled.shape)
                row_bound=np.sum(abs(scaled),axis=1);imax=np.argmax(row_bound)
                regional[label]=dict(peak_per_one_trust_unit=dict(output=2*int(start+i),control=int(j),value=cert(scaled[i,j])),
                                     box_maximum=dict(output=2*int(start+imax),value=cert(row_bound[imax])),targets={})
                for name,y in target_values.items():
                    y=y[start:end];i=np.argmax(abs(y));regional[label]['targets'][name]=dict(output=2*int(start+i),value=cert(y[i]))
            bands[field]=regional
        results.append(dict(orders=[l,h],fields=bands))
    out=dict(field=r['field'],metric=r['metric'],native_root=r['native_root'],lower_actual_cut=r['true_cut'],source=sha(Path(__file__)),
             node_tangents=sha(mu),packet=sha(mc),inner_u_tangents=hashlib.sha256(words(DU)).hexdigest(),
             original_45_columns_receipt=sha(a.columns/'receipt.json'),trust=sha(a.trust),targets={k:v[0] for k,v in targets.items()},
             high=provenance,comparison=results,scope='Frozen original M32 annulus tangent dU for 13 macro coefficients and 32 physical heights, composed with actual RK16 depth-eight cut changes. Signed products and box maxima use exact arithmetic on stored source numbers. New high annulus responses and nonlinear residuals require separate solves.')
    a.out.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('columns','lower','trust','m40','m48','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--targets',nargs='+',type=Path,required=True);run(p.parse_args())
