"""Check the direct fixed-endpoint dependence on all original core controls in the physical rim functional."""
import argparse
import json
from pathlib import Path
import numpy as np
from physical_port import audit,install
from shoulder_dirichlet import digest,write
from shoulder_dn_jac import local_jets

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('source','shoulder','out'):p.add_argument('--'+key,type=Path,required=True)
    a=p.parse_args();meta=json.loads((a.shoulder/'summary.json').read_text());m=meta['modes']
    if m>24:install(a.shoulder.parent/'regular-port-48.json')
    _,o,f,_=audit.read_field(a.source.resolve(),a.shoulder)
    with np.load(a.shoulder/'state.npz') as z:C=z['p'];yb=z['y'][:,-1]
    baseline=local_jets(o,f,yb,C); value=f.fun(np.array([f.end]),yb[:,None],C)
    _,P=f.fun_jac(np.array([f.end]),yb[:,None],C);_,native_P=o.fun_jac(np.array([1.]),yb[:,None],C)
    e=[]
    for j in range(m):
        par=C.copy();par[j]+=.125
        if not(f is o.flow(par[0]) and np.array_equal(value,f.fun(np.array([f.end]),yb[:,None],par))):
            raise ArithmeticError('The frozen physical vector field changed when only a core control moved')
        e.append(float(max(abs(local_jets(o,f,yb,par)-baseline))))
    if max(e) or np.any(P) or np.any(native_P):raise ArithmeticError('Missing direct physical parameter dependency')
    report=dict(shoulder=meta['raw_sha256'],physical=meta['quintic_sha256'],controls=m,held_endpoint=True,each_control_change=.125,
                maximum_physical_jet_change=max(e),physical_fun_jac_parameter_max=float(abs(P).max()),
                original_rim_fun_jac_parameter_max=float(abs(native_P).max()),
                adaptive_vector_field_source=digest(a.source/'scripts/950f-prefix-adaptive-chart-bvp-v2.py'),
                physical_jacobian_source=digest(a.source/'scripts/78718-prefix-fourier-jacobian.py'))
    write(a.out,report);print(json.dumps(report))
