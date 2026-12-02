"""Prepare a local 45-degree G4 baseline from the two recomputed H150 polish outputs."""
import argparse
import json
from pathlib import Path
import shutil

import numpy as np
from continue_h150_45 import assess, geometry_level, read, sha, tag, verified_control, write_json
from held_peak import check
from local_replay import Inputs
from q151_geometry import Q151Geometry


def prepare(cache,out,src,k,check_only):
    level=geometry_level(k);_,m,nr,nt=level
    name=tag(level)+'-forward-45.npz'
    state=Inputs().state(src/name,k,m,45)
    with np.load(state,allow_pickle=False) as st:
        if 'scale' in st and float(st['scale'])!=1.:raise ValueError('Expected a local H150 state')
    controls=src/(tag(level)+'.json')
    native=read(controls)
    control,=[row for row in native['records'] if row['branch']=='forward' and row['deg']==45]
    if ((native['K'],native['M'],native['nr'],native['nt'])!=level
            or not control['residualTargetReached'] or not 0<=control['projectedGradientInf']<=2.e-5
            or abs(control['phaseDeg']-45)>1.e-8 or not np.isfinite(control['controlRadialSinMm'])
            or not np.isfinite(control['controlRadialCosMm']) or control['controlRadialCosMm']<=0):
        raise ValueError('Invalid local H150/45 stationary control row or physical size')
    hashes={state.name:sha(state),controls.name:sha(controls)}
    if (src/'run.json').is_file():
        receipt=read(src/'run.json')['hashes']
        if any(receipt[n]!=h for n,h in hashes.items()):raise ValueError('Local writer receipt differs')
    if check_only:return hashes,None
    if (out/name).exists() and sha(out/name)!=hashes[name]:raise ValueError('Conflicting local state in output')
    if k==96:shutil.copyfile(state,out/name)
    peak=check(Q151Geometry.from_cache(cache),state,.05,256,96,256,knots=True,order=4)
    peak.update(deg=45,scale=1.,physicalThicknessMm=.6)
    pkfile=out/f'H150-K{k}-G4.json'
    write_json(pkfile,[peak])
    solve=dict(size='H150',K=k,M=m,nr=nr,nt=nt,phaseDeg=45,stationary=True,final=control)
    native_out=out/f'H150-K{k}-solve.json'
    write_json(native_out,solve)
    result=dict(size='H150',K=k,M=m,phaseDeg=45,physicalThicknessMm=.6,
                identity='locally recomputed H150/45 state',inputHashes=hashes,
                stateName=name,stateSHA256=hashes[name],physicalG4SHA256=sha(pkfile),
                solveSHA256=sha(native_out),projectedGradientInf=control['projectedGradientInf'],
                nativeUNmm=control['U'],torqueNmmPerRad=control['torqueNmmPerRad'],
                amplitudeReactionN=control['amplitudeReactionN'])
    verified_control(result,peak,solve,control)
    write_json(out/f'H150-K{k}-source.json',result)
    return result,peak


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache',type=Path,required=True)
    parser.add_argument('--coarse-polish',type=Path,required=True)
    parser.add_argument('--fine-polish',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--check-only',action='store_true')
    a=parser.parse_args()
    if a.out.resolve() in (a.coarse_polish.resolve(),a.fine_polish.resolve()):
        parser.error('Preserve both original polish directories by using a separate output')
    if not a.check_only:a.out.mkdir(parents=True,exist_ok=True)
    lo,lopk=prepare(a.cache,a.out,a.coarse_polish,80,a.check_only)
    hi,hipk=prepare(a.cache,a.out,a.fine_polish,96,a.check_only)
    if a.check_only:
        print(json.dumps(dict(identity='local inputs',K80=lo,K96=hi),indent=2))
    else:
        comparison=assess(lo,lopk,hi,hipk)
        comparison.update(fineStateSHA256=hi['stateSHA256'],fineG4SHA256=hi['physicalG4SHA256'])
        write_json(a.out/'comparison.json',comparison)
