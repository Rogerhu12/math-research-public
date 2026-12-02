"""Compare M40 to M48 on all forty genuine M40 directions, retaining the actual padded M40 first-cell root."""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
from native_angular_cut_projection import material,read,sha


def digest_shape(A):
    return hashlib.sha256(np.ascontiguousarray(A,dtype='<f8').tobytes()).hexdigest()


def run(a):
    a.out.parent.mkdir(parents=True,exist_ok=True);a.work.mkdir(parents=True,exist_ok=True)
    sys.path.insert(0,str(a.provider.resolve().parent));from q151_analytic_cut import analytic
    matrices={};evidence={};base=None
    for m,stage,model in ((40,a.m40,a.model40),(48,a.m48,a.model48)):
        c=read(stage/'complete.json');rr=read(stage/'chart/return.json');reg=read(stage/'fixed-input.json');b=read(model/'binding.json')
        assert rr['modes']==m and rr['mantissa_precision_bits']==113 and c['rank']==m and c['verified']
        assert c['native_input']==sha(stage/'fixed-input.json') and rr['native_binding']==reg['binding']==sha(model/'binding.json')
        assert c['new_original_FJ']==rr['final_original_output'] and c['new_original_root']==rr['source_root']
        assert c['new_root']==rr['root']==sha(stage/'chart/verified-state.npz') and rr['graph_decimal']==sha(stage/'chart/graph-decimal.txt')
        assert c['original_material']==sha(stage/'original-material.json') and c['full_analytic_matrix']==sha(stage/'physical.npz')
        assert b['annulus_geometry']==reg['fixed_metric'] and b['annulus_sha256']==reg['fixed_reference_field']
        assert sha(a.provider)==c['original_evaluator_sources']['reviewed_source'] and sha(model/'graph.json')==reg['graph']
        G=np.array((stage/'chart/graph-decimal.txt').read_text().splitlines(),np.longdouble).reshape(m,m)
        with np.load(stage/'chart/verified-state.npz') as root:
            y=root['states'][0];g=root['graph'];assert np.array_equal(G.astype(float),g)
        if m==40:base=dict(state=y.copy(),G=G.copy(),graph=g.copy(),binding=b,registration=reg)
        else:
            assert reg['fixed_reference_field']==base['registration']['fixed_reference_field']
            assert reg['fixed_metric']==base['registration']['fixed_metric']
            assert b['normalized_U'][:40]==base['binding']['normalized_U'] and not any(b['normalized_U'][40:])
            for field in ('h','physical_w','physical_ri','template','graph'):assert b[field]==base['binding'][field]
        pad_state=np.zeros(2*m);pad_state[:40]=base['state'][:40];pad_state[m:m+40]=base['state'][40:]
        pad_g=np.zeros((m,m));pad_g[:40,:40]=base['graph']
        pad_G=np.zeros((m,m),np.longdouble);pad_G[:40,:40]=base['G']
        first=a.work/f'm{m}-at-padded40.json'
        ev=material(model.resolve(),dict(cut_node=pad_state.tolist(),graph=pad_g.ravel().tolist()),first,a.provider)
        projected=read(first);actual=read(stage/'original-material.json')
        assert len(actual['state'])==2*m+2 and np.array_equal(actual['state'][:m],y[:m])
        assert np.array_equal(actual['state'][m:2*m],actual['rho']*y[m:]) and not any(actual['state'][2*m:])
        assert min(projected['jets']['minLeading'],projected['jets']['minD'])>0
        if m==40:
            assert projected.keys()==actual.keys()
            for key in actual:assert projected[key]==actual[key],key
        def evaluate(data,graph):
            A,checks=analytic(dict(data,graph=graph),np.longdouble)
            R=np.longdouble(.295);alpha=R*np.longdouble(b['physical_w'])/np.longdouble(b['h'])
            return A,dict(slope=R*np.vstack((A[2*m],A[:m]))[:,:40],
                          second=alpha*np.vstack((A[2*m+1],A[m:2*m]))[:,:40])
        A,op=evaluate(actual,G)
        with np.load(stage/'physical.npz') as data:assert np.array_equal(data['assembled'],A)
        _,origin=evaluate(projected,pad_G);_,mixed=evaluate(actual,pad_G)
        if m==40:
            assert all(np.array_equal(origin[k],mixed[k]) and np.array_equal(mixed[k],op[k]) for k in op)
        matrices[m]=[origin,mixed,op]
        evidence[m]=dict(root=rr['root'],original_FJ=rr['final_original_output'],source_graph_decimal=rr['graph_decimal'],
                         complete_cut_matrix=c['full_analytic_matrix'],paid_first_cell=c['original_material'],padded40_first_cell=sha(first),
                         input_sha=reg['binding'],first_cell_sources=ev,finite_positive_guards=[projected['jets']['minLeading'],projected['jets']['minD']])
    results={}
    for key in ('slope','second'):
        L=matrices[40][-1][key]
        O,S,A=(v[key] for v in matrices[48])
        total=A-np.pad(L,((0,8),(0,0)))
        regions={}
        for name,start,end,j0,j1 in (('all_shared',0,41,0,40),('new_out_on_all40',41,49,0,40),('new_out_on_first32',41,49,0,32),('old32_block',0,33,0,32)):
            sub=abs(total[start:end,j0:j1]);r,c=np.unravel_index(np.argmax(sub),sub.shape);i,j=r+start,c+j0
            Q=lambda x:Fraction(*x.as_integer_ratio())
            l=Q(L[i,j]) if i<41 else Fraction(0);o,s,a1=map(Q,(O[i,j],S[i,j],A[i,j]))
            pieces=(o-l,s-o,a1-s,a1-l);assert sum(pieces[:3])==pieces[3]
            regions[name]=dict(output=2*int(i),input=2*int(j+1),pure=float(pieces[0]),state=float(pieces[1]),
                                graph=float(pieces[2]),total=float(pieces[3]))
        results[key]=regions
    report=dict(orders=[40,48],fixed_actual_input_directions=40,field=reg['fixed_reference_field'],metric=reg['fixed_metric'],
                verified_source=sha(a.provider),source=sha(Path(__file__)),projector=sha(Path(__file__).with_name('native_angular_cut_projection.py')),
                source_levels=evidence,peak_decomposition=results,
                scope='Absolute entry maxima by output and input bands of the physical difference on the complete M40 input basis. Exact dyadic differences of the represented endpoints are reported at each peak.')
    a.out.write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('m40','m48','model40','model48','provider','work','out'):p.add_argument('--'+k,type=Path,required=True)
    run(p.parse_args())
