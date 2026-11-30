"""Enclose all-phase motions of the actual microscopic held surfaces using every non-invariant angular coefficient."""
import argparse
from pathlib import Path
import json
import numpy as np

import reach10_m3_native_dn as dn
from reach10_m3_closed_reach import controls,bind_rim,up,EPS
from reach10_m3_micro_phase_certify import PREF,COLLAR,RAW,read,shared_left


def regional(data,boundary):
    modes=data[1].shape[1]-1
    k=np.arange(-modes,modes+1);out=0.;width=0.;worst=-1
    for i in range(len(data[0])-1):
        C=controls(data,i,False,boundary)[0]
        z=np.concatenate((C.c[:,:0:-1].conj(),C.c),axis=1)
        e=np.concatenate((C.e[:,:0:-1],C.e),axis=1)
        xy=z[:,:,0]+1j*z[:,:,1];high=(k!=1);vz=(k!=0)
        du=up((abs(xy[:,high])+e[:,high,0]+e[:,high,1]+16*EPS*(abs(z[:,high,0])+abs(z[:,high,1])))*(1+32*EPS))
        dz=up((abs(z[:,vz,2])+e[:,vz,2])*(1+32*EPS))
        du=up((du.sum(axis=1)+1e-270)*(1+(4*len(k)+32)*EPS))
        dz=up((dz.sum(axis=1)+1e-270)*(1+(4*len(k)+32)*EPS))
        bound=float(up((1+16*EPS)*np.sqrt(np.max(up(du*du+dz*dz)))))
        if bound>out:out=bound;worst=i
        width=max(width,float(np.max(du)))
    return dict(max_distance_to_rotation_equivariant_projection=out,max_horizontal=width,worst_span=worst)


def main(a):
    pre=dn.unique(a.phase,'micro-shoulder.npz');col=dn.unique(a.phase,'joined-micro-collar.npz')
    raw=dn.unique(a.cap,'outer-collar-jets-768.npz');info=dn.read(pre.parent/'return.json')
    if any(dn.hashfile(p)!=h for p,h in ((pre,PREF),(col,COLLAR),(raw,RAW))):raise ValueError('Different physical surface')
    p=read(pre,'s');c=read(col,'r');L,frame=shared_left(raw,c,info)
    out={'shoulder':regional(p,bind_rim(p,c)),'collar':regional(c,{'left':L})}
    result=dict(sources=[PREF,COLLAR,RAW],regions=out,
        two_phase_distance_upper_for_these_regions=float(up(2*max(v['max_distance_to_rotation_equivariant_projection'] for v in out.values()))),
        exact_frame=frame)
    a.out.mkdir();dn.dump(a.out/'return.json',result);print(json.dumps(result),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('phase','cap','out'):p.add_argument('--'+name,type=Path,required=True)
    main(p.parse_args())
