"""Separate physical cut changes on the original 32 directions using the actual high root and its complete cut material."""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys

import numpy as np


def read(p):return json.loads(p.read_bytes())
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def peak(a,offset=0):
    i,j=np.unravel_index(np.argmax(np.abs(a)),a.shape)
    return dict(output=2*int(i+offset),input=2*int(j+1),signed=float(a[i,j]))


def physical_blocks(A,m,R,alpha):
    return {'slope':R*np.vstack((A[2*m],A[:m]))[:,:32],
            'second':alpha*np.vstack((A[2*m+1],A[m:2*m]))[:,:32]}


def run(a):
    sys.path.insert(0,str(a.provider.resolve().parent));from q151_analytic_cut import analytic
    base=a.lower;proj=read(a.projection/'return.json');rr=read(base/'root-quad/return.json');b=read(base/'native/binding.json')
    assert rr['root']==sha(base/'root-quad/verified-state.npz')==proj['source_state']
    assert rr['graph_decimal']==sha(base/'root-quad/graph-decimal.txt')==proj['source_graph']
    assert rr['final_original_output']==proj['source_original_FJ'] and b['annulus_geometry']==proj['metric'] and b['annulus_sha256']==proj['field']
    assert proj['emitted']==sha(a.projection/'common-directions.npz')
    lower=np.asarray((base/'root-quad/graph-decimal.txt').read_text().splitlines(),np.longdouble).reshape(32,32)
    R=np.longdouble(.295);alpha=R*np.longdouble(b['physical_w'])/np.longdouble(b['h'])
    by_level={};identities={};check={}
    with np.load(a.projection/'common-directions.npz') as pure:
        for m,p in ((40,a.m40),(48,a.m48)):
            c=read(p/'complete.json');chart=read(p/'chart/return.json');cut=read(p/'independent-cut/return.json');binding=read(p/'fixed-input.json')
            assert c['rank']==m and c['verified'] and c['native_input']==sha(p/'fixed-input.json') and c['lower_native']==rr['root']
            assert c['new_root']==cut['saved_root']==chart['root']==sha(p/'chart/verified-state.npz') and sha(p/'chart/graph-decimal.txt')==chart['graph_decimal']
            assert c['actual_cut']==cut['boundary_sha256']==sha(p/'independent-cut/boundary.npz') and cut['verified_nonlinear_deep']
            assert c['new_original_FJ']==chart['final_original_output'] and chart['mantissa_precision_bits']==113
            bind=read(p/'recovery-binding.json')
            assert bind['original_FJ']==c['new_original_FJ'] and sha(p/'recovery-binding.json')==c['node0_projection']
            assert bind['original_root']==c['paid_unprojected_original_root'] and c['new_original_root']==bind['canonical_root']==chart['source_root']
            assert binding['fixed_reference_field']==proj['field'] and binding['fixed_metric']==proj['metric']
            assert c['original_material']==sha(p/'original-material.json') and sha(p/'physical.npz')==c['full_analytic_matrix']
            mat=read(p/'original-material.json');Gp=np.zeros((m,m),dtype=np.longdouble);Gp[:32,:32]=lower
            pure_m={name:pure[f'm{m}_{k}'] for name,k in (('slope','dP'),('second','dQ'))}
            pure32={name:pure[f'm32_{k}'] for name,k in (('slope','dP'),('second','dQ'))}
            G=np.asarray((p/'chart/graph-decimal.txt').read_text().splitlines(),np.longdouble).reshape(m,m)
            actual_from_material,ck=analytic(dict(mat,graph=G),np.longdouble)
            with np.load(p/'physical.npz') as data:
                assert np.array_equal(actual_from_material,data['assembled'])
                actual=physical_blocks(data['assembled'],m,R,alpha);base_values=physical_blocks(data['lower'],32,R,alpha)
            assert all(np.array_equal(pure32[k],base_values[k]) for k in base_values)
            with np.load(p/'chart/verified-state.npz') as state:
                assert np.array_equal(state['graph'],G.astype(float)) and np.array_equal(state['states'][0,:m],np.asarray(mat['state'][:m]))
                rho=mat['rho'];assert np.array_equal(rho*state['states'][0,m:],np.asarray(mat['state'][m:2*m]))
                assert np.array_equal(np.asarray(mat['state'][2*m:]),np.zeros(2))
            mixed,ckm=analytic(dict(mat,graph=Gp),np.longdouble);mixed=physical_blocks(mixed,m,R,alpha)
            by_level[m]={k:(pure_m[k],mixed[k],actual[k]) for k in base_values}
            by_level[32]={k:(v,v,v) for k,v in base_values.items()}
            identities[m]=dict(high_chart=chart['root'],source_FJ=c['new_original_FJ'],real_first_cell=c['original_material'],actual_tangent=c['full_analytic_matrix'])
            check[m]=dict(fresh_actual_reproduces_all_rows=True,mixed_uses_all_actual_state_rows=True)
        pairs=[]
        for l,h in ((32,40),(40,48),(32,48)):
            tracks={}
            for k in by_level[l]:
                L=by_level[l][k];H=by_level[h][k]
                def pad(A):return np.pad(A,((0,h-l),(0,0)))
                lower_fields=[pad(A) for A in L]
                terms=[np.empty(H[0].shape,np.longdouble) for _ in range(4)]
                # Convert the six saved floating endpoints to exact dyadics before taking successive
                # differences. Shared-order entries can contain substantial cancellation.
                for index in np.ndindex(H[0].shape):
                    h0,h1,h2=[Fraction(*A[index].as_integer_ratio()) for A in H]
                    l0,l1,l2=[Fraction(*A[index].as_integer_ratio()) for A in lower_fields]
                    values=(h0-l0,(h1-h0)-(l1-l0),(h2-h1)-(l2-l1),h2-l2)
                    assert sum(values[:3])==values[3]
                    for T,v in zip(terms,values,strict=True):T[index]=np.longdouble(v.numerator)/np.longdouble(v.denominator)
                angular,state,graph,total=terms
                err=total-(angular+state+graph)
                regions={}
                for name,start,end in (('old32',0,33),('all_shared',0,l+1),('new_output',l+1,h+1)):
                    i,j=np.unravel_index(np.argmax(np.abs(total[start:end])),total[start:end].shape);i+=start
                    regions[name]=dict(components_at_total_peak=dict(output=2*int(i),input=2*int(j+1),
                            pure=float(angular[i,j]),state=float(state[i,j]),graph=float(graph[i,j]),total=float(total[i,j])),
                            maxima={q:peak(A[start:end],start) for q,A in [('pure',angular),('state',state),('graph',graph),('total',total)]})
                tracks[k]=dict(regions=regions,stored_dyadic_sum_exact=True,max_rounded_addition_residual=float(np.max(abs(err))))
            pairs.append(dict(orders=[l,h],operators=tracks))
    report=dict(field=proj['field'],metric=proj['metric'],lower_chart=rr['root'],lower_original_FJ=rr['final_original_output'],
        padded_reference_projection_sha256=sha(a.projection/'return.json'),source=sha(Path(__file__)),analytic_source=sha(a.provider),
        fixed_columns=32,source_levels=identities,checks=check,pairs=pairs,
        scope='Finite original RK16, depth eight. Start from the reference 32-mode physical first cell and chart. Change angular projection, then the full nonlinear cut state, then its full graph. Compare the resulting three cumulative increments on the same 32 input columns.')
    a.out.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('lower','projection','m40','m48','provider','out'):p.add_argument('--'+k,type=Path,required=True)
    run(p.parse_args())
