"""Test the length of the marked circumferential homotopy class on a complete waist."""
import argparse
import importlib
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import numpy as np
from scipy.optimize import minimize_scalar

E=importlib.import_module('3f95_r262_conformal_period_energies')


def scan(f,h,nrad,nang,refinements=1):
    t=np.arange(nrad+1)/nrad
    u=2*np.pi*(np.arange(nang)+.3125)/nang
    lower=[];upper=[];refined_ranges=[]
    for j in range(6):
        tangent=[];angular=[]
        for block in np.array_split(t,max(1,len(t)//12)):
            six=f.six(j,block,u,h)
            v,w=six[1:3]
            tangent.extend(np.linalg.norm(np.cross(v,w),axis=-1)/np.linalg.norm(v,axis=-1))
            angular.extend(np.linalg.norm(w,axis=-1))
        tangent=np.array(tangent);angular=np.array(angular)
        loc=np.argmin(tangent,axis=0)
        cells=np.unique(np.clip(np.r_[loc-1,loc],0,nrad-1))
        best=np.min(tangent,axis=0)
        if refinements>1:
            xx=((cells[:,None]+np.arange(1,refinements)[None,:]/refinements)/nrad).ravel()
            for start in range(0,len(xx),12):
                six=f.six(j,xx[start:start+12],u,h)
                v,w=six[1:3]
                cur=np.linalg.norm(np.cross(v,w),axis=-1)/np.linalg.norm(v,axis=-1)
                best=np.minimum(best,cur.min(axis=0))
        lower.append(best)
        refined_ranges.append([int(cells.min()),int(cells.max())])
        k=int(np.argmin(angular.mean(axis=1)))
        def length(x):
            su=f.six(j,[x],u,h)[2,0]
            return 2*np.pi*np.mean(np.linalg.norm(su,axis=-1))
        ix=minimize_scalar(length,method='bounded',bounds=(t[max(0,k-1)],t[min(nrad,k+1)]),options={'xatol':1e-12})
        upper.append(min((float(ix.fun),float(ix.x)),(length(t[k]),float(t[k]))))

    return dict(phase=h,lower_envelope=2*np.pi*np.min(lower,axis=0).mean(),
        individual_lower=[2*np.pi*w.mean() for w in lower],
        best_fixed_latitudes=upper,refined_candidate_cells=refined_ranges,charts_at_minimum=np.bincount(np.argmin(lower,axis=0),minlength=6).tolist())


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--factory',required=True,type=Path);p.add_argument('--inputs',nargs='+',type=Path,required=True)
    p.add_argument('--radial',type=int,default=256);p.add_argument('--angles',type=int,default=192)
    p.add_argument('--refinements',type=int,default=1)
    p.add_argument('--phases',nargs='+',type=float,default=[0.,.25,.5,.75,1.])
    a=p.parse_args()
    with TemporaryDirectory(prefix='systolic-grid-') as work:
        orig=sys.argv
        try:
            sys.argv=[*orig,'--out',work];f=E.read_module(a.factory).load_family(*a.inputs)
        finally:sys.argv=orig
    for phase in a.phases:
        print(json.dumps(dict(physical=f.physical,**scan(f,phase*np.pi/3,a.radial,a.angles,a.refinements),
            radial=a.radial,angles=a.angles,whole_continuous=False)),flush=True)
