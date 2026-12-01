"""Polish one saved H150 controlled level and independently recheck its 90-degree field."""
import argparse
from pathlib import Path
import numpy as np
from q151_geometry import Q151Geometry
from q151_ritz import Ritz
from ritz_reduced import ReducedGrid
from held_path import HeldPath
from held_polish import polish
from held_peak import check
from run_held_d150 import load_sources, read_state, source_path
from run_held_ultrafine import tag, write_json

SOURCE='46720253136:15538386624:39860511516c97eb2b417e5a8b0a82e2e177ae46968d3e0e6fbd7972b2a60d07'
LEVELS={80:(80,18,80,192),96:(96,20,96,224)}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--K',type=int,choices=LEVELS,required=True)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    level=LEVELS[a.K];k,m,nr,nt=level
    load_sources(a.cache,a.out,[SOURCE],[level])
    (a.out/'D150-input-states.json').replace(a.out/'H150-input-states.json')
    shell=Ritz(ReducedGrid.from_cache(a.cache,nr,nt,.05,2),k,m,'both','q151',a.cache)
    control=HeldPath(shell,phase_symmetry=True,fix_amplitude=True)
    rec=dict(K=k,M=m,nr=nr,nt=nt,widthD=.05,source=SOURCE,originalResidualTarget=2.e-5,records=[])
    for deg in (45,90):
        x,_=read_state(source_path(a.cache,level,deg))
        initial=float(shell.value(x)[0])
        details=[]
        for mode in ('Newton','quasi-Newton','Newton'):
            if mode=='Newton':x,obs=polish(control,x,np.deg2rad(deg))
            else:x,obs=control.step(x,np.deg2rad(deg),1000,False)
            reached=obs['projectedGradientInf']<=2.e-5
            details.append(dict(mode=mode,U=obs['U'],residual=obs['projectedGradientInf'],
                                iterations=obs['iterations'],detail=obs.get('newton')))
            row=dict(branch='forward',deg=deg,**obs,initialSourceEnergy=initial,
                     optimizationPasses=list(details),residualTargetReached=reached)
            rec['records']=[v for v in rec['records'] if v['deg']!=deg]+[row]
            write_json(a.out/(tag(level)+'.json'),rec)
            np.savez_compressed(source_path(a.out,level,deg),x=x,coeff=x[2:].reshape(shell.basis.shape))
            print('H150 POLISH',k,deg,obs['U'],obs['projectedGradientInf'],flush=True)
            if reached:break
    geom=Q151Geometry.from_cache(a.cache)
    z=check(geom,source_path(a.out,level,90),.05,256,96,256,knots=True,order=4)
    write_json(a.out/f'held_K{k}_G4.json',[z])
    print('H150 G4',k,z['UNmm'],z['faceMin'],z['faceMax'],z['faceVmMax'],flush=True)


if __name__=='__main__':
    main()
