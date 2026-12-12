"""Read one fully priced, retained Cartesian world, selected by the actual material-knot graph."""
import json
from fractions import Fraction
import numpy as np
from selected_graph_physical_parent import RUN,HASH,CHART,SOURCE,CHOICE
REPORT='physical_knot_path_with_a_registered_tensor_on_the_second_torus.json'
NET='retained_registered_physical_torus_from_the_knot_graph.npz'


def restore(p):
    parent=json.loads((p/'bound_complete_physical_parent.json').read_text())
    D=json.loads((p/REPORT).read_text())
    if (parent['run'],parent['sha256'])!=(RUN,HASH) or not D['completed'] or (D['physical'],D['material'],D['choice'])!=(SOURCE,CHART,CHOICE):
        raise ValueError('wrong attained physical and material pair')
    i=D['choice'];proposal=D['proposals'][i-1];path=proposal['path'];last=path[-1]
    epi=D['endpoint_states'][last]
    audit=next(a for a in D['carried'] if a['index']==i)
    if i not in D['full_price_indices'] or max(D['measured_geometry'][i]+audit['geometry'])>=1 or audit['exact_overloads'] or not epi['valid']:
        raise ValueError('incomplete geometric and endpoint pricing for this selected physical world')
    with np.load(p/NET,allow_pickle=False) as z:
        if (int(z['source']),int(z['material']),int(z['choice']))!=(SOURCE,CHART,i):raise ValueError('different physical control array')
        K=z['controls'].copy();tk=z['times'].copy();den=int(z['denominator']);ref=str(z['reference'])
    if len(K)!=len(tk) or len(tk)!=len(path) or path[0]!=0 or den<=0 or den&(den-1) or np.max(np.abs(K))>=2**53:
        raise ArithmeticError('invalid physical path')
    word=np.asarray(D['states'])[path]
    cap=Fraction(*epi['D_rational'])
    print('actual attained physical knot path',i,len(tk),int(np.count_nonzero(np.any(word!=0,axis=1))),
          int(np.count_nonzero(np.any(np.diff(word,axis=0)!=0,axis=1))),
          'initial diameter',epi['D'],'signed',epi['signed'],'image',epi['image'],
          'spectra',D['measured_spectral'][i],'geometry',D['measured_geometry'][i],flush=True)
    return K,tk,den,epi,[],None,dict(reference=ref,original=D)
