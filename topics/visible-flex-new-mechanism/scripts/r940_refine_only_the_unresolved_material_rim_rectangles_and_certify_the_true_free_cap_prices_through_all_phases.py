"""Resolve only previously unclassified rim rectangles by directed angular subdivision of the same continuous motion."""
import json, math, sys, time
from fractions import Fraction
from pathlib import Path
import numpy as np
from r940_determine_the_entire_native_minimizing_angle_window_and_compare_every_other_moving_rim_chord_against_true_cap_calibrations import all_station_potential
from r940_price_real_material_routes_across_the_complete_continuous_donor_cap_with_integer_chord_costs_and_enclosed_surface_vertices import Q, root, read

def refined_coordinates(X,E,second,sub):
    n=len(X); nr=n*sub
    base,off=np.divmod(np.arange(nr),sub); nxt=(base+1)%n
    Y=((sub-off[:,None])*X[base]+off[:,None]*X[nxt]+sub//2)//sub
    b=Fraction(second,10**8); step=2*Fraction(355,113)/n
    v=np.array([math.ceil(b*Q*step**2*k*(sub-k)/(2*sub**2)) for k in range(sub)],dtype=np.int64)
    err=((sub-off)*E[base]+off*E[nxt]+sub-1)//sub+v[off]+1
    return Y,err

def main(cfg,out):
    tick=time.perf_counter()
    prior=read("stage.zip",cfg["stage"],"updated-complete-rim-pair-ledger.npz")
    co=read("cones.zip",cfg["cones"],"true-normal-cones-and-hard-only-cubes-7.npz")
    bank=read("bank.zip",cfg["bank"],"directed-native-entire-disk-and-both-normal-centers.npz")
    n=len(prior["nominal_x"]);sub=32
    if n!=1024 or sub%2:raise ArithmeticError("incompatible registered angular circle")
    second=int(bank["cell_derivative_upper"][-1,3])
    X,E=refined_coordinates(prior["nominal_x"],prior["position_errors"],second,sub)
    nr=len(X);P=Fraction(3999,1000);pi_hi=Fraction(355,113)
    phase_err=math.ceil(Fraction(second,10**8)*(2*pi_hi/n)**2*Q/4)
    pp=[]
    for file,desc,items in (("cones.zip",cfg["cones"],cfg["previous"]),("stage.zip",cfg["stage"],cfg["new"])):
        for f in items:
            p=read(file,desc,f)
            v,M,S=all_station_potential(p,co,None,X,E)
            pp.append((v,M,S))
    ii,jj=np.triu_indices(n,1)
    mask=prior["nonlocal_cell"][ii,jj]&(prior["certified_continuum_margin"][ii,jj]<0)
    parent=np.column_stack([ii[mask],jj[mask]])
    todo=np.column_stack([np.arange(len(parent)),parent*sub])
    if len(parent)!=cfg["prior_unresolved"]:raise ArithmeticError("unexpected earlier ledger")
    levels=[];cost=[];saved={}
    shifts=np.arange(n//8+1)*sub
    for half in (4,1):
        offsets=np.array(np.meshgrid(np.array([-3,-1,1,3])*half,np.array([-3,-1,1,3])*half)).reshape(2,-1).T
        todo=np.column_stack([np.repeat(todo[:,0],16),((todo[:,None,1:]+offsets[None,:,:])%nr).reshape(-1,2)])
        idx,ip,iq=todo.T
        delta=np.abs(ip-iq);near=np.minimum(delta,nr-delta)+2*half<=113*sub
        Xp=X[ip];Xq=X[iq];err=E[ip]+E[iq]
        y=Xp-Xq
        lower=np.maximum(0,root(np.einsum("ij,ij->i",y,y),False)-err)
        for v,M,S in pp:
            lower=np.maximum(lower,(abs(v[ip]-v[iq])-S*err)//M)
        upper=np.zeros(len(todo),dtype=np.int64)
        for start in range(0,len(todo),256):
            sl=slice(start,start+256);a=(ip[sl,None]+shifts)%nr;b=(iq[sl,None]+shifts)%nr
            d=X[a]-X[b]
            vv=np.einsum("ijk,ijk->ij",d,d)
            upper[sl]=(root(vv,True)+E[a]+E[b]).max(axis=1)
        arc=math.ceil(2*P*(2*pi_hi/nr)*half*Q)
        margin=lower-upper-2*arc-phase_err
        bad=(~near)&(margin<0)
        remaining=np.unique(idx[bad])
        row=dict(half_width_units=half,total=len(todo),native=int(near.sum()),calibrated=int((~near&~bad).sum()),
                 open_children=int(bad.sum()),open_original_rectangles=len(remaining),endpoint_budget=arc,phase_budget=phase_err,
                 worst_lattice=int(margin[~near].min()) if np.any(~near) else 0)
        levels.append(row)
        saved[f"labels_{half}"]=todo;saved[f"lower_{half}"]=lower;saved[f"upper_{half}"]=upper
        saved[f"native_{half}"]=near;saved[f"margin_{half}"]=margin
        print("RIM_INTERVAL_REFINEMENT",json.dumps(row),flush=True)
        todo=todo[bad]
        if not len(todo):break
    np.savez_compressed(out/"nested-material-rim-price-certificates.npz",original=parent,nr=nr,Q=Q,**saved)
    result=dict(stages=levels,original_rectangles=len(parent),unresolved_original=len(remaining),
                unresolved_final_children=len(todo),minimum_separation_window="113/1024 turns",source_potentials=len(pp),
                seconds=time.perf_counter()-tick)
    (out/"summary.json").write_text(json.dumps(result,indent=2))
    print("ACTUAL_FINAL_NESTED_RIM_CERTIFICATE",json.dumps(result),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
