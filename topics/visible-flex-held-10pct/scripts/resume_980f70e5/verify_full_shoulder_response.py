"""Compare all six original Cartesian tangents with two true nonlinear returns."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path

import numpy as np


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path):
    return json.loads(path.read_bytes())


def residual(edge):
    value=np.asarray(edge['final']).transpose(1,0,2)-np.asarray(edge['target']).transpose(1,0,2)
    value[0,:,2]-=edge['dz']
    return value


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ['response','step','base_edge','half_step','half_edge','out']:
        p.add_argument('--'+name.replace('_','-'),dest=name,type=Path,required=True)
    a=p.parse_args()
    response=np.load(a.response/'cartesian-response.npz')
    manifest=load(a.response/'cartesian-response.json')
    linear=load(a.response/'response.json')
    full=load(a.step);half=load(a.half_step);old=load(a.base_edge);middle=load(a.half_edge)
    assert full['canonical_sha256']==manifest['identity']['binding']['raw']
    assert full['parent_canonical_sha256']==old['binding']['raw']==half['parent_canonical_sha256']
    assert half['canonical_sha256']==middle['binding']['raw']
    expected=[''.join(map(str,x)) for x in manifest['identity']['columns']]
    assert full['direction']['modes']==half['direction']['modes']==expected
    assert full['direction']['units']==half['direction']['units']==manifest['identity']['units']
    direction=-np.asarray(full['direction']['coordinates'])
    assert np.array_equal(-direction/2,np.asarray(half['direction']['coordinates']))
    delta=np.einsum('jrck,k->jrc',response['jacobian'],direction)
    checks=[]
    for tag,fraction,edge in [('return-original-0d6f',1.,old),('same-direction-half',.5,middle)]:
        actual=residual(edge);predicted=response['base']+fraction*delta
        difference=predicted-actual;error=np.linalg.norm(difference,axis=2)
        spectrum=np.fft.rfft(difference,axis=1)
        diagnostic=spectrum.copy();diagnostic[:,193:]=0
        retained=np.fft.irfft(diagnostic,n=difference.shape[1],axis=1)
        checks.append(dict(tag=tag,fraction=fraction,canonical_curve=edge['binding']['raw'],
                           error_peak=error.max(axis=1).tolist(),
                           error_rms=np.sqrt(np.mean(error**2,axis=1)).tolist(),
                           diagnostic_only_frequency_0_to_192_peak=np.linalg.norm(retained,axis=2).max(axis=1).tolist(),
                           diagnostic_only_discarded_frequency_norm=(np.linalg.norm(spectrum[:,193:],axis=(1,2))*2/difference.shape[1]).tolist(),
                           actual_peak=np.linalg.norm(actual,axis=2).max(axis=1).tolist()))
    jac=response['jacobian'];q=jac.shape[1]//4
    axes=[jac[0,0,0],jac[0,q,1],jac[0,0,2]-jac[0,q,2]]
    with gzip.open(a.response/'state.json.gz','rt') as f:state=json.load(f)
    with gzip.open(a.response/'port-directions.f64.gz','rb') as f:
        port=np.frombuffer(f.read(),dtype='<f8').reshape(len(direction),jac.shape[1],22)
    for ray,axis in [(0,0),(q,1)]:
        A=np.asarray(state['edge']['final'][ray][1]);T=np.asarray(state['edge']['target'][ray][1])
        dT=port[:,ray,7:10].T;dA=jac[1,ray]+dT
        value=(A[2]*dA[axis]-A[axis]*dA[2])/(A[axis]**2+A[2]**2)-(T[2]*dT[axis]-T[axis]*dT[2])/(T[axis]**2+T[2]**2)
        axes.append(value)
    comparison=np.asarray(axes)-np.asarray(linear['axis6']['scaled_jacobian'])
    receipt=dict(raw=manifest['identity']['binding']['raw'],source=sha(Path(__file__)),
                 response_sha256=sha(a.response/'cartesian-response.npz'),
                 full_step_sha256=sha(a.step),half_step_sha256=sha(a.half_step),
                 base_edge_sha256=sha(a.base_edge),half_edge_sha256=sha(a.half_edge),
                 checks=checks,
                 full_to_half_error_ratios=(np.asarray(checks[0]['error_peak'])/np.asarray(checks[1]['error_peak'])).tolist(),
                 independent_five_axis_maximum_difference=np.max(abs(comparison),axis=1).tolist(),
                 original_replay_maximum_by_jet=manifest['original_replay_maximum_by_jet'],
                 scope='actual original nonlinear returns and a finite analytic tangent; no continuous error certificate')
    a.out.write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt,indent=2))


if __name__=='__main__':main()
