#!/usr/bin/env python3
"""Use all six actual original matched grids within the nonlinear torus position search."""
import argparse
import importlib.util
import json
import os
from pathlib import Path
import sys
for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np

HERE=Path(__file__).resolve().parent


def module(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    obj=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


def physical_mesh(peak,p,t,u,shape,name):
    # Allocate each physical factor once. The original full-circle evaluators
    # see exactly their genuine material nodes through the bounded blocks.
    m=object.__new__(peak.wall.Mesh)
    m.p,m.t,m.u,m.name,m.shape=p,t,u,name,(len(t),len(u))
    m.ch=[(a,3*k) for k in range((shape[1]-2)//3+1) for a in range(3) if k or a!=1]
    m.g=np.concatenate([p.frozen(t[j:j+16]) for j in range(0,len(t),16)])
    m.old=[np.empty((len(t),len(u),3)) for _ in peak.A.K]
    for it in range(0,len(t),12):
        for iu in range(0,len(u),64):
            st,su=slice(it,it+12),slice(iu,iu+64)
            jets=peak.X.field(p,t[st],u[su])
            for dest,source in zip(m.old,jets,strict=True):
                dest[st,su]=source
    n=shape[0]+1;L=p.port.length
    radial=[peak.D.base.radial(t,n,a)/L**a for a in range(3)]
    angular=[peak.D.base.angular(m.ch,u,b) for b in range(3)]
    m.fac={(a,b):(radial[a],angular[b]) for a,b in peak.A.K}
    reduced=np.remainder(u,2*np.pi/3)
    m.folded_angles=np.minimum(reduced,2*np.pi/3-reduced)
    return m


def run():
    ap=argparse.ArgumentParser(add_help=False)
    ap.add_argument("--archive",type=Path,required=True)
    ap.add_argument("--with-marked-energies",action="store_true")
    opt,_=ap.parse_known_args()
    if opt.with_marked_energies:
        sys.argv.remove("--with-marked-energies")
        solver=module("3f95_short_toroidal_marked_peak_solve")
        peak=solver.peak
    else:
        peak=solver=module("3f95_short_toroidal_peak_stress")
    six=module("3f95_short_toroidal_chart_measure_six")
    original=peak.grids_for

    def matched(p,shape):
        sd=opt.archive/"spectral-pairs"
        report=json.loads((sd/"actual-torus-spectral-96.json").read_bytes())
        sets=six.original_grids(p,sd,report)
        z=np.zeros(shape)
        meshes=[]
        for (name,t,u),prior in zip(sets,p.result["after"],strict=True):
            if name!=prior["grid"]:
                raise ValueError(("Different original physical grid",name,prior["grid"]))
            mesh=physical_mesh(peak,p,np.asarray(t),np.asarray(u),shape,name)
            old=mesh.observe(z)
            if old[1]!=0 or abs(old[0]-prior["gram"])>3e-12:
                raise ArithmeticError(("Different current physical parent on original grid",name,old,prior))
            peak.emit("genuine_full_grid_joined_to_peak_search",grid=name,shape=list(mesh.shape),parent=p.result["selected_field"],
                      target=p.frozen.identity,spectral_maximum=old[0],independent_parent_maximum=prior["gram"])
            meshes.append(mesh)
        # One offset grid remains in the search even though it is independent
        # of the six exact audit grids and their final independent re-evaluation.
        t=np.unique(np.r_[0.,1.,(np.arange(231)+.714)/231,np.linspace(.015,.214,88)])
        u=np.unique(np.r_[0.,np.pi/3,(np.arange(139)+.651)*np.pi/(3*139)])
        meshes.append(physical_mesh(peak,p,t,u,shape,"staggered"))
        return meshes

    peak.grids_for=matched
    try:
        solver.main()
    finally:
        peak.grids_for=original


if __name__=="__main__":
    run()
