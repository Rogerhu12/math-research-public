"""Compare a real original R925 tensor-grid observation with the new normalization, without reconstructing its solver."""
import io,json
import numpy as np
from time import monotonic_ns
from r885_complete_named_scientific_operands import aid,raw,sha,unpack
from r925_nonrigid_mixed_harmonic_waist_and_asymmetric_cap import IDENT,radial_cells
from r925_two_routes_through_the_whole_nonrigid_bridge import anglegaps,cells_by_patch
from r930_registered_cartesian_surface_and_full_orbit import START,WIDTH,END,SCALE


def retained(book,kind,key):
    n=sha(raw([book.pins['identity'],kind,key]));m=book.prefix+'units/'+n+'.npz'
    if m not in book.members:return None
    before=monotonic_ns()
    try:
        with np.load(io.BytesIO(book.archive.read(m)),allow_pickle=False) as f:
            h=json.loads(f['meta'].tobytes())
            if h['id']!=n or h['kind']!=kind or raw(h['key'])!=raw(key):
                raise ValueError('wrong named original')
            if h.get('failure'):return None
            a=unpack(h['value'],f)
        book.borrowed+=1
        return a
    finally:
        elapsed=monotonic_ns()-before
        book.io+=elapsed
        if book.stack:book.stack[-1]+=elapsed


def compare(book,W,state):
    original=state.get('current_score',[])
    records=[]
    for score in original:
        source=score['observation']
        if source[0]!=IDENT or source[2]!=aid(np.asarray(state['q'],float)):continue
        _,labs,_,order,count,ind=source
        if list(map(list,W.labels))!=labs:raise ValueError('original shape order differs')
        phi=anglegaps(count,ind)
        cells=radial_cells(IDENT,order,ind)
        for patch,ids in cells_by_patch(cells):
            if patch=='plate':continue
            edges=np.asarray([[cells[i][1],cells[i][2]] for i in ids])
            T=np.r_[edges[0,0],edges[:,1]][:,None];P=phi[None,:]
            key=[IDENT,patch,aid(T),aid(P)]
            def work():
                base=retained(book,'R925_full_physical_source_six_at_exact_quadrature_labels',key)
                if base is None:return dict(covered=False,reason='original whole-grid not reached')
                val=base.copy();used=[]
                for j in np.flatnonzero(W.q):
                    col=retained(book,'R925_clamped_cartesian_six_variation_without_material_substitution',[key,labs[j]])
                    if col is None:return dict(covered=False,reason='original column missing',label=labs[j])
                    val+=W.q[j]*col;used.append(labs[j])
                valid=(T[:,0]>=START)&(T[:,0]<=END)
                if not np.any(valid):return dict(covered=False,reason='empty common radial domain')
                x=(T[valid]-START)/WIDTH
                first=W.raw(x,P);diff=first-val[valid]*SCALE
                return dict(covered=True,complete_difference=diff,
                            max_by_trace=np.max(abs(diff),axis=(0,1,3)),
                            represented_nonzero_old_labels=used,original_tensor_key=key)
            out=book.unit('R930_shared_true_source_compared_to_original_paid_R925_complete_six',
                          [source,key],work)
            records.append(dict(source=source,patch=patch,covered=out['covered'],
                                max_by_trace=out['max_by_trace'].tolist() if out['covered'] else None))
    return records
