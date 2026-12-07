"""Recover every true distance bracket and test simultaneous world placement at the prescribed times."""
from fractions import Fraction
import json,sys,subprocess,time
from pathlib import Path
import numpy as np
from r940_price_real_material_routes_across_the_complete_continuous_donor_cap_with_integer_chord_costs_and_enclosed_surface_vertices import Q,read,root,cdiv
from r940_shorten_the_actual_continuous_cap_routes_between_all_cropped_rim_stations_with_directed_terminal_chord_and_true_surface_prices import smooth_rim
D=10**7
def dual(center,radius,ii,w):
    idx=list(map(int,ii));weight=np.maximum(w,0);u=list(map(int,np.rint(weight/weight.sum()*D)))
    j=int(np.argmax(u));u[j]+=D-sum(u);assert min(u)>=0 and sum(u)==D
    var=0;rs=0
    for a,j in enumerate(idx):
        rs+=D*u[a]*int(radius[j])**2
        for b in range(a):
            d=center[j]-center[idx[b]]
            var+=u[a]*u[b]*sum(int(z)**2 for z in d)
    return var-rs,u
def main(cfg,out):
    tic=time.perf_counter();d=read("distances.zip",cfg["distances"],"whole-fixed-metric-boundary-distance-brackets.npz")
    bank=read("bank.zip",cfg["bank"],"directed-native-entire-disk-and-both-normal-centers.npz");X,E=smooth_rim(bank)
    X=np.asarray(X,dtype=np.int64);E=np.asarray(E,dtype=np.int64);lo=d["lower"].astype(np.int64);hi=d["upper"].astype(np.int64)
    hi_ppm=hi+cdiv(hi*1000002,10**12);take=d["source_angular_index"];phase=np.arange(0,129,16)
    ids=(phase[:,None]+take[None,:])%len(X);C=np.ascontiguousarray(X[ids]);ee=np.ascontiguousarray(E[ids])
    n,K=lo.shape;assert n==24335 and K==256 and int(d["Q"])==Q
    with open("four-ball-input.bin","wb") as b:
        for v in (np.array([len(phase),n,K,Q],np.int64),C,ee,lo,hi_ppm):np.ascontiguousarray(v,dtype=np.int64).tofile(b)
    subprocess.run(["./four-world-balls","four-ball-input.bin","four-ball-output.bin"],check=True)
    result=np.fromfile("four-ball-output.bin",dtype=float).reshape(len(phase),n,2,14);assert np.isfinite(result).all()
    Y=np.rint(Q*result[:,:,:,0:3]).astype(np.int64);report=[];proof=[]
    angular=int(np.ceil(2*3.999*355/113/256*Q))+3
    temporal=int(np.ceil(3.999*355/113/64*Q))+3
    min_slack=np.empty((len(phase),n,2),np.int64)
    for t,T in enumerate(phase):
        for i in range(0,n,256):
            sel=slice(i,i+256)
            for g in (0,1):
                z=Y[t,sel,g,None,:]-C[t,None,:,:];l=root(np.einsum("ijk,ijk->ij",z,z),True)
                # Inner primal certifies original true balls even with unscaled initial distance; outer is a necessary relaxation.
                free=(lo[sel]-ee[t]-l) if g==0 else (hi_ppm[sel]+ee[t]-l)
                min_slack[t,sel,g]=free.min(axis=1)
        raw=result[t,:,1,3];chosen=np.unique(np.r_[np.flatnonzero(raw>0),np.argsort(-raw)[:12]])
        best=None;positives=0
        for j in chosen:
            rr=result[t,j,1];s=int(rr[5]);ix=rr[6:6+s].astype(int)
            gap,w=dual(C[t],hi_ppm[j]+ee[t],ix,rr[10:10+s])
            if gap>0:
                positives+=1
                # Reprice the same strict witness at increasing length factors by exact integer arithmetic.
                left=10000010;right=20000000
                while left+1<right:
                    mid=(left+right)//2;R=cdiv(hi[j]*mid,10**7)+ee[t]
                    v,_=dual(C[t],R,ix,rr[10:10+s])
                    if v>0:left=mid
                    else:right=mid
                proof.append(dict(phase=int(T),material=int(j),hard_angle_index=take[ix].astype(int).tolist(),weight=w,
                    positive_power_numerator=str(gap),denominator=str(D*D*Q*Q),length_factor_lower_numerator=left,length_factor_denominator=10**7,
                    old_upper_distance_lattice=hi[j,ix].tolist(),new_hard_center=C[t,ix].tolist(),new_hard_error=ee[t,ix].tolist()))
            if best is None or gap>best[0]:best=gap,int(j),take[ix].tolist(),w
        if t==0 and positives:raise ArithmeticError("a strict obstruction appeared in the known true initial embedding")
        a=min_slack[t,:,0];b=min_slack[t,:,1];row=dict(phase_index=int(T),tested=n,strict_empty_outer=positives,feasible_outer_primal=int((b>=0).sum()),
          genuinely_feasible_inner_256=int((a>=0).sum()),genuinely_feasible_inner_whole_rim=int((a>=angular).sum()),
          genuinely_feasible_whole_rim_to_midtimes=int((a>=angular+temporal).sum()),nearest_outer_slack_q=int(b.min()),
          max_four_site_dual=float(Fraction(best[0],D*D*Q*Q)),worst_free_point=best[1],worst_hard_material=best[2],dual_weight=best[3])
        report.append(row);print("SIMULTANEOUS_RIM_BALL_PHASE",json.dumps(row),flush=True)
    file=out/"actual-free-point-and-four-hard-rim-balls.json";file.write_text(json.dumps(proof,separators=(",",":")))
    np.savez_compressed(out/"all-simultaneous-hard-ball-centers-and-power-duals.npz",outer_and_inner_solution=result,
        certified_integer_center=Y,minimum_signed_slack_lattice=min_slack,material_query_nominal=d["endpoint"],query_error=d["query_error"],
        source_angular_index=take,phase=phase,hard_world_center=C,hard_world_error=ee,Q=Q)
    ret=dict(phases=report,strict_witnesses=len(proof),all_time_entire_rim_individual_points=int(np.sum(np.all(min_slack[:,:,0]>=angular+temporal,axis=0))),
      candidate_points=n,rim_stations=K,data="Every upper distance is an already retained true path. A positive four-site power dual excludes this initial material metric and the prescribed disk motion for every physical completion. Feasible inner rows only place one point at a time; they do not enforce distances between different free points.",seconds=time.perf_counter()-tic)
    (out/"summary.json").write_text(json.dumps(ret,indent=2));print("FOUR_BALL_COMPLETE",json.dumps({k:v for k,v in ret.items() if k!="phases"}),flush=True)
if __name__=="__main__":main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
