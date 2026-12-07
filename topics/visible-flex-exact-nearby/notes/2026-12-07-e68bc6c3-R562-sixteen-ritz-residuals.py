"""Validate the new dyadic sixteen-mode trial frames on the full radial interval."""
import importlib.util
import itertools
import hashlib
import json
from pathlib import Path
import sys
import numpy as np

def module(name):
    path=Path(__file__).with_name('2026-12-06-e68bc6c3-R487-low-schur-'+name+'.py')
    spec=importlib.util.spec_from_file_location(name.replace('-','_'),path)
    local=importlib.util.module_from_spec(spec);spec.loader.exec_module(local)
    return local

ritz=module('ritz-residuals')
caps=ritz.caps
dest=Path(sys.argv[1])
head=json.loads((dest/'directional-head.json').read_text())
if head['state']!='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203':
    raise ValueError('changed physical base')
clock=np.asarray(json.loads((dest/'ritz-clock.json').read_text()))
m=15;e=m+1;grid=np.asarray(head['grid'])
stream=np.memmap(dest/'ritz-coefficients.bin',dtype='<f8',mode='r').reshape(len(clock),8,2*m+1,4)
with np.load(dest/'selected-physical-m15.npz') as source:
    all_frames={side:source[side] for side in ('left','right')}
    sig=source['sig']
count=len(sig)
if count%2 or count<2:raise ValueError('paired physical residuals require an even number of frames')
gram={}
for side,frame in all_frames.items():
    deviations=np.zeros((count,count))
    fields=frame[:-2].reshape(len(grid),e,count);parameters=frame[-2:]
    for a,b in itertools.combinations_with_replacement(range(count),2):
        value=caps.add(caps.material_gram(fields[:,:,a],fields[:,:,b],grid),
                       caps.total(caps.mul(caps.point(parameters[:,a]),caps.point(parameters[:,b]))))
        err=max(abs(value[0]-float(a==b)),abs(value[1]-float(a==b)))
        deviations[a,b]=deviations[b,a]=np.nextafter(err,np.inf)
    gram[side]=float(np.max(deviations.sum(axis=1))*(1+1e-13)+1e-18)
def digest(a):return hashlib.sha256(np.ascontiguousarray(a,dtype='<f8').tobytes()).hexdigest()
print('SIXTEEN_RITZ_GRAM '+json.dumps({'count':count,'directionDesign':head['coefficientHash'],
    'rightSha':digest(all_frames['right']),'leftSha':digest(all_frames['left']),
    'singular':sig.tolist(),'fullGramDeviation':gram}),flush=True)
for i in range(0,count,2):
    pair={k:v[:,i:i+2] for k,v in all_frames.items()}
    np.savez(dest/'selected-m15.npz',**pair)
    raw=ritz.material_verify(dest,m,sig[i:i+2],stream,clock,head)
    # Only these input-independent observations apply at the new m. The older
    # validator's final low-order bubble constants are discarded in full.
    keys=('physicalBulkUpper','twoPrincipalEndpointResidualUpper','additionalTruePolarUpper',
          'zeroNodalDerivativeDualUpper','completeZeroNodalParameterSourceUpper','gramDeviation',
          'maximumStrongValueError','maximumCumulativePrimitiveError')
    residual={k:raw[k] for k in keys}
    line=np.abs(raw['nominalScalarRows'])+np.asarray(raw['scalarRowsError'])+5e-13
    residual['scalarRowsUpper']=(np.linalg.norm(line,axis=0)*(1+1e-13)+1e-18).tolist()
    print('SIXTEEN_RITZ_PAIR '+json.dumps({'firstIndex':i,**residual},separators=(',',':')),flush=True)
