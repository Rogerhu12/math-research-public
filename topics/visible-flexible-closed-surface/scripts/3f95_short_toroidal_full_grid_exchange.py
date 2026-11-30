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


def coupled(peak,p,shape):
    # This solve supplies position proposals. The original tensors, target and
    # final six-grid/measure audit are used unchanged by the receiving search.
    X=peak.X
    clock=module("3f95_short_toroidal_chart_clock_continue")
    saved_init,saved_matrices=X.Strain.__init__,X.Strain.matrices
    prior_power,prior_ridge=getattr(X,"POWER",None),getattr(X,"RIDGE",None)
    ps=np.asarray([q["peak"] for q in p.result["after"]])
    u0=np.remainder(ps[:,1],2*np.pi/3)
    t=np.unique(np.r_[0.,1.,(np.arange(151)+.379)/151,np.linspace(.02,.23,70),ps[:,0]])
    u=np.unique(np.r_[(np.arange(115)+.417)*np.pi/(3*115),np.minimum(u0,2*np.pi/3-u0)])
    try:
        clock.clock(X)
        X.POWER,X.RIDGE=1.75,.004
        model=X.Strain(p,t,u,40,27)
        c,audit=model.solution(250)
        fit=X.correction(p,model,c,shape[0]+1,(shape[1]-2)//3)
    finally:
        X.Strain.__init__,X.Strain.matrices=saved_init,saved_matrices
        for key,v in (("POWER",prior_power),("RIDGE",prior_ridge)):
            if v is None:delattr(X,key)
            else:setattr(X,key,v)
    if fit.shape!=shape or not np.all(np.isfinite(fit)):
        raise ArithmeticError("The projected coupled physical displacement is invalid")
    m=(shape[1]-2)//3
    mode=np.array([k for k in range(m+1) for ax in range(3) if k or ax!=1])
    # Four disjoint frequency bands sum to the unscaled fitted position.
    # Clamped endpoint two-jets are inherited by each column.
    columns=[]
    for lo,hi in ((0,4),(5,14),(15,35),(36,m)):
        mask=(mode>=lo)&(mode<=hi)
        q=np.zeros(shape);q[:,mask]=fit[:,mask]
        mag=np.max(abs(q))
        if mag>1e-14:columns.append(q*min(1.,2e-4/mag))
    peak.emit("actual_coupled_material_and_normal_proposal",parent=p.result["selected_field"],
              target=p.frozen.identity,coefficients=X.D.arrsha(fit),material_coefficients=X.D.arrsha(c),
              physical_space=list(shape),columns=len(columns),samples=[len(t),len(u)],diagnostic=audit)
    return columns


def run():
    ap=argparse.ArgumentParser(add_help=False)
    ap.add_argument("--archive",type=Path,required=True)
    ap.add_argument("--with-marked-energies",action="store_true")
    ap.add_argument("--coupled-strain",action="store_true")
    ap.add_argument("--full-metric-lsmr",action="store_true")
    opt,_=ap.parse_known_args()
    if opt.coupled_strain:sys.argv.remove("--coupled-strain")
    if opt.full_metric_lsmr:sys.argv.remove("--full-metric-lsmr")
    if opt.with_marked_energies:
        sys.argv.remove("--with-marked-energies")
        solver=module("3f95_short_toroidal_marked_peak_solve")
        peak=solver.peak
    else:
        peak=solver=module("3f95_short_toroidal_peak_stress")
    six=module("3f95_short_toroidal_chart_measure_six")
    original=peak.grids_for
    original_columns=peak.stress.integral_directions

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
        t,u=six.staggered_grid()
        meshes.append(physical_mesh(peak,p,t,u,shape,"staggered"))
        return meshes

    peak.grids_for=matched
    if opt.coupled_strain or opt.full_metric_lsmr:
        def physical_columns(p,shape,inv):
            cols=original_columns(p,shape,inv)
            if opt.coupled_strain:cols+=coupled(peak,p,shape)
            if opt.full_metric_lsmr:
                full=module("3f95_short_toroidal_inlet_minimax" if os.environ.get("ASTRA_TORUS_INLET_MINIMAX")=="1" else "3f95_short_toroidal_full_metric_lsmr")
                actual,audits=full.directions(peak,p,shape)
                peak.emit("actual_full_space_nonlinear_metric_proposals",parent=p.result["selected_field"],
                          target=p.frozen.identity,source=peak.A.sha(Path(full.__file__)),
                          columns=[peak.D.arrsha(v) for v in actual],audit=audits)
                cols+=actual
            return cols
        peak.stress.integral_directions=physical_columns
    try:
        solver.main()
    finally:
        peak.grids_for=original
        peak.stress.integral_directions=original_columns


if __name__=="__main__":
    run()
