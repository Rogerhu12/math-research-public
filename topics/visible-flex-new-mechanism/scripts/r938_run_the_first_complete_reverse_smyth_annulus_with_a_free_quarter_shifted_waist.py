"""First whole reverse-Smyth trial. No older shoulder, axes, or pole optimization."""
import hashlib
import json
import sys
import time
from pathlib import Path
import numpy as np
from r938_restore_two_near_cylindrical_smyth_disks_and_their_first_negative_cauchy_circles import Donor
from r938_solve_the_complete_codazzi_moments_and_the_quarter_shifted_smyth_seam import Bridge,grid,rotated
from r938_recover_one_complete_cartesian_double_and_all_quarter_seam_jets_from_the_polar_shape import World,ordered


def ident(f):
    with f.open("rb") as io:
        return dict(file=f.name,size=f.stat().st_size,sha256=hashlib.file_digest(io,"sha256").hexdigest())


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2])
    tic=time.perf_counter_ns()
    low=Donor(*cfg["donor_coarse"],cfg["collar_width"])
    high=Donor(*cfg["donor_fine"],cfg["collar_width"])
    sep={}
    for key in ["X","F","ell","m","n"]:
        l=getattr(low,key);h=getattr(high,key)
        sep[key]=float(np.max(abs(l-h[::len(high.u)//len(low.u)])))
    for name,d in [("coarse",low),("fine",high)]:
        np.savez_compressed(out/("inverse-donor-"+name+".npz"),u=d.u,X=d.X,F=d.F,
                            ell=d.ell,m=d.m,n=d.n,P=d.P,v=d.v,K=d.K,
                            cloud_X=d.cloud_X,cloud_N=d.cloud_N,q=d.qrad,a=d.arad,
                            width=d.width)
    B=Bridge(high,cfg)
    z,iterations=B.solve()
    np.savez_compressed(out/"fit-checkpoint.npz",parameters=z,correction=B.modes(z,B.xproj)["coef"])
    print("REVERSE_SMYTH_FIT",json.dumps(iterations),flush=True)
    Xw=World(B,z,*cfg["world"])
    held=[]
    for count,n,phase,dr in cfg["held"]:
        x=grid(int(count)); x[1:-1]+=dr*np.minimum(x[1:-1]-x[:-2],x[2:]-x[1:-1])
        row,X,N=Xw.read(x,int(n),phase)
        row.update(radial=len(x),angular=int(n),angle_shift=phase,radial_shift=dr)
        held.append(row)
    x=grid(cfg["balls"][0]);n=cfg["balls"][1]
    _,A,NN=Xw.read(x,n,.125)
    # An upper seam ring is represented once: the lower shifted copy
    # gives the same material points. x=0 comes from the donor cloud.
    A1=A[1:].reshape(-1,3);NN1=NN[1:].reshape(-1,3)
    A2=rotated(A[1:-1].reshape(-1,3));NN2=rotated(NN[1:-1].reshape(-1,3))
    XX=np.concatenate([high.cloud_X,rotated(high.cloud_X),A1,A2])
    normals=np.concatenate([high.cloud_N,rotated(high.cloud_N),NN1,NN2])
    balls=ordered(XX,normals,.29)
    hcones=float(np.max(np.linalg.norm(high.cloud_X,axis=-1)))
    angles=high.u
    idx=[0,len(angles)//4,len(angles)//2,3*len(angles)//4]
    # Exactly a=1 is the positive rim, while the finite endpoint of the
    # negative collar differs from those labels by at most collar_width.
    xy=high.X[idx]
    macro=dict(quarter_label_positions=xy.tolist(),donor_cloud_max_radius=hcones)
    np.savez_compressed(out/"fixed-inverse-world.npz",parameters=z,x=Xw.x,u=Xw.u,
                        X0=Xw.X0,T0=Xw.T0,end_patch=Xw.fix.c,
                        end_interval=Xw.fix.x,coef=Xw.coeff,frame_end=Xw.frame_end,
                        raw_end=Xw.development_end,inner_acc_correction=Xw.input_correction,
                        P=Xw.profile["P"],v=Xw.profile["v"],K=Xw.profile["K"],
                        comparison_X=XX,comparison_N=normals)
    for j,(a,b) in enumerate(zip(np.linspace(0,len(Xw.x),5,dtype=int)[:-1],
                                 np.linspace(0,len(Xw.x),5,dtype=int)[1:])):
        np.savez_compressed(out/("world-acceleration-"+str(j)+".npz"),
                            x=Xw.x[a:b],acc=Xw.acc[a:b])
    data=dict(meaning="First finite whole reverse-Smyth GC/C2-space trial; no interval proof of the numerical donor width or whole metric or reach.",
              donor_coarse=low.diagnosis,donor_fine=high.diagnosis,donor_difference=sep,
              fit=iterations,params=z.tolist(),V_projection_stations=cfg["projection_stations"],
              angular_modes=cfg["modes"],seam=Xw.seams(),before_quarter_projection=Xw.preseam,
              max_raw_ray_vs_twice_integrated_X=Xw.raw_ray_diff,
              inner_radial_acceleration_correction=Xw.left_fix,held=held,balls=balls,macro=macro,
              new_full_pole_developments=2,new_negative_cauchy_runs=2,new_whole_solves=1,
              historical_evaluations=0,files=[ident(f) for f in sorted(out.glob("*.npz"))],
              elapsed_ns=time.perf_counter_ns()-tic)
    (out/"summary.json").write_text(json.dumps(data,indent=2,allow_nan=False)+"\n")
    print("INVERSE_SMYTH_FULL_ANNULUS",json.dumps(data,allow_nan=False),flush=True)


if __name__=="__main__":
    main()
