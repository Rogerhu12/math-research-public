"""Evaluate the new centrally paired upper/lower physical Hu caps, their radial metric and marks."""
import json
import math
import sys
from pathlib import Path

import numpy as np


def module(name,path):
    import importlib.util
    spec=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m


class Paired:
    def __init__(self,phase,finite,rad,c,H):
        self.phase=phase.PhaseData(finite,rad,c,H)
        self.n=len(self.phase.rings)*self.phase.na
        self.zc=-(H+.58)/2
        a=np.arange(24)*2*np.pi/24
        self.rim=np.c_[1.06*np.cos(a),1.06*np.sin(a),np.zeros_like(a)]
        self.P=self.pair(self.phase.P[:self.n])
        self.spectral_tail=self.phase.spectral_tail
    def pair(self,p):
        y=np.r_[p,self.rim]-np.array([0.,0.,self.zc])
        return np.r_[y,-y]
    def points(self,a):
        return self.pair(self.phase.points(a)[:self.n])


def read(art):
    cfg=next(art.rglob('hard-feasible-physical-hu-worlds.json'),None)
    if cfg is not None:
        records=json.loads(cfg.read_text())
        ix=sorted(set([0,len(records)//3,2*len(records)//3,len(records)-1]))
        return [(f'hard-{i:03d}',np.load(cfg.parent/records[i]['archive'])['coefficient']) for i in ix]
    cfg=next(art.rglob('finite-physical-hu-disks.json'),None)
    if cfg is not None:
        return [('physical-%02d'%r['stage'],np.asarray(r['coefficient'])) for r in json.loads(cfg.read_text())[:3]]
    raise ValueError('Missing previous true Cartesian fields')


def main(finite_path,profile_path,primitive_path,phase_path,hard_path,art,out):
    F=module('finite_hu',finite_path);P=module('hu_modes',profile_path)
    primitive=module('single_position',primitive_path);phase=module('true_marks',phase_path)
    hard=module('true_pressure',hard_path)
    rad=primitive.verify(F,P,out)
    H=.86;rho=.29;R=1.06
    # The planar zero-height top rim and its central opposite are actual fixed labels.
    # Each side dent preserving central inversion can be placed in the stationary belt.
    rings=np.unique(np.r_[.004,.013,.025,.041,rad.breaks,np.linspace(rad.a,rad.b,82),
                         np.asarray(rad.g[0][0])+.00019,np.asarray(rad.g[0][0])+.00063,1.0041,1.0166])
    f=F.Fit(rad,rings,98,15,6,12)
    saved=[]
    for key,c in read(art):
        field=Paired(phase,F,rad,c,H)
        _,phi,sg,up,w=phase.search(field)
        Y=field.points(phi)
        # Averaging the two antipodal weights retains their original cross-moment
        # and forces exact zero barycenters for each cloud.
        n=len(Y)//2
        merged=[(v[:n]+v[n:])/2 for v in w]
        ww=[np.r_[v,v]/(2*sum(v)) for v in merged]
        mi=phase.base_moments(field.P,Y)
        true_lower=[math.sqrt(max(0.,phase.pose(wj@mi,ss)[0])) for wj,ss in zip(ww,[1,-1])]
        X,T,G,eig,D,k,dirs,proj=hard.eigen_data(f,c)
        band=H+.58+2*float(X[:,2].min())
        rec=dict(key=key,phase=float(phi),independent_full_metric=float(np.abs(eig-1).max()),
                 independent_focal=float(rho*np.abs(k).max()),positive_horizontal_det=float(proj.min()),
                 physical_projection_radius=float(np.linalg.norm(X[:,:2],axis=1).max()),
                 upper_z_min=float(X[:,2].min()),upper_z_max=float(X[:,2].max()),
                 vertical_two_cap_gap_lower_on_sample=band,
                 two_uniform_parallels_need_gap=2*rho,
                 centered_signed_lower=true_lower,finite_label_signed_upper=up,
                 material_marks=len(Y),d_cap_if_reference_hull=.58+math.hypot(2.122,H),
                 residual_frequency_of_positions=field.spectral_tail)
        np.savez_compressed(out/('two-actual-hu-caps-'+key+'.npz'),coefficient=c,first=field.P,terminal=Y,
                            phi=phi,positive_weights=ww[0],negative_weights=ww[1],height=H)
        saved.append(rec)
        (out/'whole-centrally-paired-hu-caps.json').write_text(json.dumps(saved,indent=2))
        print('TWO PHYSICAL HU CAPS',json.dumps(rec),flush=True)


if __name__=='__main__':
    a=list(map(Path,sys.argv[1:]));a[-1].mkdir(parents=True,exist_ok=True);main(*a)
