"""Differentiate the full fixed-metric collocation system and recover its physical 74 by 24 end map."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate._bvp import prepare_sys
from scipy.sparse.linalg import splu

from regular_cap_darboux import digest,write
from threefold_micro_annulus import Annulus,RadialUnits,R,W

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("design","disk","annulus","out"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--matched-packet",type=Path,help="Recomputed physical response at the identical final annular inner H")
    p.add_argument("--packet",type=Path);a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    dfile,=a.design.rglob("microtail-linear-design.json");d=json.loads(dfile.read_text())
    state,=a.disk.rglob("state.npz");report=json.loads(next(a.annulus.rglob("annulus-return.json")).read_text())
    afile,=a.annulus.rglob("annulus-2.npz");last=report["stages"][-1]
    assert last["accepted"] and digest(afile)==last["field_sha256"] and digest(dfile)==report["connector_sha256"]
    d["_connector_sha256"]=digest(dfile)
    assert digest(state)==report["actual_regular_seed_sha256"]==d["actual_regular_field"]
    if a.packet is not None and report.get("native_packet_sha256")!=digest(a.packet):
        raise ValueError("Annular Jacobian requires its identical native tangent packet")
    if ("true tangent" in report["inner_model"])!=(a.packet is not None):
        raise ValueError("Need the same inner operator as the accepted annular field")
    with np.load(afile) as f:
        t=f["t"].copy();physical=f["states"].copy();H=f["outer_H"].copy();scaled=bool(f["radial_units"])
    if a.matched_packet is not None:
        from threefold_micro_binding import read_physical_packet
        actual=read_physical_packet(a.matched_packet,d,digest(dfile))
        with np.load(afile) as f:
            if not np.array_equal(f["inner_H"],actual["request"]["height"]):
                raise ValueError("A coupled tangent requires the actual same terminal height")
        if not actual["source"]["input_origin"].endswith(digest(afile)):
            raise ValueError("The final native response is not from the accepted outer annulus")
    tangent_packet=a.matched_packet or a.packet
    A=Annulus(d,state,H,tangent_packet);model=RadialUnits(A) if scaled else A
    y=physical/model.units(t) if scaled else physical.copy()
    n,m=y.shape;assert n==49
    empty=np.empty(0)
    def fun(t,y,p):return model.rhs(t,y)
    def bc(ya,yb,p):return model.bc(ya,yb)
    def jac(t,y,p):return model.jac(t,y),None
    def jb(ya,yb,p):return *model.bc_jac(ya,yb),None
    collocate,linear=prepare_sys(n,m,0,fun,bc,jac,jb,t,np.diff(t))
    residual,middle,F,G=collocate(y,empty);edge=bc(y[:,0],y[:,-1],empty)
    native_bc=float(np.max(abs(edge[24:])))
    J=linear(y,empty,middle,F,G,edge);D=np.zeros((n*m,24))
    D[-49:-25]=np.eye(24)/(R*W)
    X=splu(J).solve(D)
    rel=float(np.max(abs(J@X-D))/np.max(abs(D)))
    if not np.isfinite(X).all() or rel>2e-8:raise ValueError("Inaccurate complete annular implicit derivative: "+str(rel))
    # Collocation unknowns are stacked node by node; the outer physical units are one.
    v0=X[:49]*((A.ri/R) if scaled else 1.);vb=X[-49:]
    outer=physical[:,-1];Z=A.rhs(t[-1:],outer[:,None])[:,0];K=A.jac(t[-1:],outer[:,None])[:,:,0]
    _,_,ratio=A.background(t[-1:])
    slope=W*outer[24:];second=(W/R)*(Z[24:]+ratio[0]*outer[24:])
    Js=W*vb[24:];Jss=(W/R)*(K[24:]@vb+ratio[0]*vb[24:])
    Jphys=np.vstack([Js[1:],Jss[1:],Js[0],Jss[0],np.eye(24)])
    assert Jphys.shape==(74,24)
    T=A.ri*A.wi*v0[:24];test=np.cos(np.arange(1,25)*.91)/np.arange(1,25)**3;test/=np.linalg.norm(test)
    direction=(X@test).reshape((n,m),order="F")
    def original_residual(z,h):
        rr,*_=collocate(z,empty);cb=bc(z[:,0],z[:,-1],empty).copy()
        cb[:24]-=h/(R*W)
        return np.r_[rr.ravel(order="F"),cb]
    steps=[]
    for eps in (1e-8,3e-9,1e-9):
        plus=original_residual(y+eps*direction,eps*test);minus=original_residual(y-eps*direction,-eps*test)
        steps.append(dict(step=eps,normalized_centered_residual=float(np.max(abs(plus-minus))*R*W/(2*eps))))
    output=a.out/"full-outer-dn.npz";np.savez_compressed(output,outer_H=H,slope=slope,second=second,physical_DN=Jphys,
                  micro_height_transfer=T,all_state_derivatives=X.reshape((m,n,24)),t=t,radial_units=scaled)
    ret=dict(source_annulus=digest(afile),connector=digest(dfile),inner_model=report["inner_model"],complete_matrix=[74,24],
             local_DN_solve_relative=rel,centered_original_collocation_checks=steps,full_file=digest(output),
             frontier_H3=float(H[0]),slope3=float(slope[1]),slope6=float(slope[2]),mean_perturbation=float(slope[0]),
             D33=float(Js[1,0]),D63=float(Js[2,0]),D36=float(Js[1,1]),D66=float(Js[2,1]),
             micro_H3_per_outer_H3=float(T[0,0]),micro_H3_per_outer_H6=float(T[0,1]),
             source_nonlinear_DN_at_accepted_inner_H=bool(a.matched_packet),native_packet_sha256=digest(tangent_packet) if tangent_packet else None,
             actual_inner_boundary_residual_in_solver_units=native_bc,
             scope="Derivative of the complete 49-state finite annulus with its identified inner boundary model")
    write(a.out/"return.json",ret);print(json.dumps(ret),flush=True)
if __name__=="__main__":main()
