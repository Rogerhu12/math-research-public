"""Test the original scalar correction source on four distributed adjoint candidates."""
import argparse
import json
from pathlib import Path

import numpy as np

from r628_complete_original_source_tests import NODE, RHO, UP, arr, field_actions, one
from r633_distributed_adjoint_material_responses import NE, N, NAMES, ORIENTATION, PROPOSAL


def fields(base, nodes):
    summary = json.loads(one(base/'reference','summary.json').read_text())
    if summary['mesh'] != NODE or summary['names'] != NAMES or summary['kind'] != ORIENTATION:
        raise ValueError('the four reference fields do not have their original load identities')
    root = one(base/'reference','summary.json').parent
    result = json.loads((root/'distributed-adjoint-observations.json').read_text())
    if result['source'] != PROPOSAL:
        raise ValueError('different distributed observations')
    traces = arr(root/'values.npy', summary['files']['values.npy'])
    control = arr(root/'parameters.npy', summary['files']['parameters.npy'])
    grid = arr(root/'nodes.npy',NODE)
    if (not np.array_equal(nodes,grid) or traces.shape != (NE+1,N,4) or control.shape != (2,4)):
        raise ValueError('different meridian trial arrays or active coordinates')
    bubbles = []
    for side, lo, hi in (('south',0,2032),('north',2032,NE)):
        part, = (v for v in summary['parts'] if v['side']==side)
        if (part['first'],part['end'],part['names'],part['kind']) != (lo,hi,NAMES,ORIENTATION):
            raise ValueError('different native recovery range')
        b = arr(one(base/side,'interiors.npy'),part['files']['interiors.npy'])
        if b.shape != (hi-lo,5,N,4): raise ValueError('missing radial bubble order')
        bubbles.append(b)

    def cell(i):
        side = int(i>=2032)
        b = bubbles[side][i-(2032 if side else 0)]
        return np.concatenate((traces[i:i+2],b)).astype(np.longdouble)

    return traces,control,cell


def run(base, out):
    ids,nodes,s,arith,e,hi,l47,ports,center,ar,terms = field_actions(base,NAMES,fields)
    # B4 z=(e'_field-xi*r_p,field,0). Thus the dual active entries of Y do not
    # pair with a gauge right-hand side in this step.
    if len(ids)!=512 or terms[0]['reserve']!=RHO[0]: raise ValueError('different measured source support or reserve')
    width = np.minimum(*[np.asarray(t['halfWidth']) for t in terms])
    paid_pulse = np.nextafter(3.479143e-6*np.asarray(terms[0]['wholeWeighted'])*UP,np.inf)
    xi = 1.503783e-9
    corrected = np.nextafter((width+xi*paid_pulse)*UP,np.inf)
    whole = np.nextafter((abs(center)+corrected).max(axis=0)*UP,np.inf)
    out.mkdir(exist_ok=True,parents=True)
    np.savez_compressed(out/'four-distributed-original-source-actions.npz',cells=ids,nodes=nodes,
                        fields=NAMES,signed=s,arithmetic=arith,energy=e,high=hi,first47=l47,ports=ports,
                        signedSum=center,ordinaryHalfWidth=width,completeScalarHalfWidth=corrected)
    from r628_complete_original_source_tests import digest
    key=digest(out/'four-distributed-original-source-actions.npz')
    record=dict(source=PROPOSAL,fields=NAMES,fiveCenter=center.tolist(),directArithmetic=ar.tolist(),
                budgets=terms,ordinaryHalfWidth=width.tolist(),xiBound=xi,pulseTest=paid_pulse.tolist(),
                correctedHalfWidth=corrected.tolist(),absolute=whole.tolist(),data=key,
                scope='The source acts on each stated P6 reference adjoint with zero physical gauge source. The original two scalar gauge data and the residual of each adjoint under the complete true R607 meridian are handled independently in the inverse.')
    dest=out/'four-distributed-original-source-actions.json'
    dest.write_text(json.dumps(record,sort_keys=True,allow_nan=False)+'\n')
    print('DISTRIBUTED_ORIGINAL_SOURCE_ACTIONS',json.dumps({k:record[k] for k in
          ('fields','fiveCenter','ordinaryHalfWidth','pulseTest','absolute','data')},sort_keys=True),digest(dest),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('inputs',type=Path)
    ap.add_argument('out',type=Path)
    args=ap.parse_args()
    run(args.inputs,args.out)
