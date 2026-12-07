"""Reevaluate true nodal calibrations and analytic all-time chords on each surviving rim rectangle's children."""
import ast,itertools,json,math
from fractions import Fraction
from pathlib import Path
import numpy as np
from flint import arb,ctx
from prepare_oblique import Q,grid_endpoint
ctx.prec=140
S=10**8
def up(x):
    k=math.ceil(float(x.upper()))+1
    if not x<=k:raise ArithmeticError("undirected upper bound")
    return k
def down(x):
    return -up(-x)
def chord_table(n,T):
    # In units S, A and B are the two coefficients of the *squared* chord.
    # Keep A upper and both endpoints for B and cos(4m+4t).
    pi=arb.pi();q=arb(43)/40;a=[];bl=[];bh=[];c=[]
    for k in range(n):
        d=2*pi*k/n
        si=(d/2).sin()
        A=4*q*q*si**2+4*q**6*(3*d/2).sin()**2/9+2*q**4*d.sin()**2
        B=8*q**4*si**4/3
        m=(2*k)%n;arg=2*pi*m/n
        C=min(arg.cos(),(arg+4*T).cos()) if 2*m>n or arg+4*T<pi else arb(-1)
        a.append(up(A*S));bl.append(max(0,down(B*S)));bh.append(max(0,up(B*S)));c.append(max(-S,down(C*S)))
    return tuple(np.array(z,np.int64) for z in [a,bl,bh,c])
def integer_sqrt_up(x):
    y=np.maximum(0,np.floor(np.sqrt(x)).astype(np.int64))
    y-=y*y>x;y+=(y+1)*(y+1)<=x
    if np.any(y*y>x) or np.any((y+1)*(y+1)<=x):raise ArithmeticError("squared chord bounds out of range")
    return y+(y*y<x)
def matrix_rim(n,pot,norm,sp,nodes,codes,box,dep):
    ids=[];weights=[];errs=[]
    for i in range(n):
        v,w,e,_=grid_endpoint(None,88,arb(128)*(2*i+1)/n,0,box,dep,codes,nodes)
        ids.append(v);weights.append(w);errs.append(e)
    ids=np.array(ids);weights=np.array(weights);e=np.array(errs)
    # Boundary interpolation numerator is divided by Q*norm. Keep raw numerator
    # and subtract world-coordinate uncertainty with the full spatial norm.
    pay=np.einsum("sf,ksf->sk",weights,pot[:,ids],optimize=True)
    return pay,e
def main():
    cfg=json.loads(Path("input.json").read_text());out=Path("out");out.mkdir(exist_ok=True)
    details={row[0]:row[-1] for row in json.loads(next(Path("fine").rglob("38-repriced-certified-potential-norms.json")).read_text())}
    files=sorted(Path("stage").rglob("calibration-*.npz"))+sorted(Path("world").rglob("verified-Enneper-free-tangent-potential-*.npz"))
    p=[np.load(f) for f in files];norm=np.array([details[f.name] for f in files]);sp=np.array([int(x["global_spatial_norm_ceil"]) for x in p])
    pot=np.stack([x["integer_potential"] for x in p]);nodes=p[0]["nodes"];dep=int(p[0]["depth"]);stride=(1<<dep)+1
    codes=(nodes[:,0]*stride+nodes[:,1])*stride+nodes[:,2]
    cubes=np.load(next(Path("world").rglob("entire-true-free-cap-tangent-cones-over-all-tetrahedra.npz")))["cube_indices"]
    box=set(map(tuple,cubes));allstats=[];bank={}
    q=arb(43)/40;P=q*(1+q*q);BPI=2*arb.pi()*P
    for nom,num,den in [("3-5",3,5),("31-50",31,50)]:
        coarse=np.load(next(Path("fine").rglob("all-verified-rim-margins-"+nom+".npz")))["pending"]
        half_file=next(Path("half").rglob("half-plane-and-axial-"+nom+".npz"),None)
        half=np.load(half_file)["proof_type"] if half_file is not None else np.zeros(coarse.shape,np.uint8)
        I,J=np.where(coarse&(half==0));n=len(coarse);parent=np.arange(len(I),dtype=np.int64)
        rootI,rootJ=I.copy(),J.copy()
        stats=[]
        for depstep in range(cfg["angle_levels"]):
            if not len(I) or len(I)>cfg["maximum_parent_count"]:break
            n*=2
            I=np.repeat(2*I,4)+np.tile([0,0,1,1],len(I));J=np.repeat(2*J,4)+np.tile([0,1,0,1],len(J));parent=np.repeat(parent,4)
            if n not in bank:bank[n]=matrix_rim(n,pot,norm,sp,nodes,codes,box,dep)
            pay,ee=bank[n];T=arb(num)/den;A,bl,bh,cc=chord_table(n,T)
            a=(I+J+1)%n;d=(J-I)%n
            # Integer upper for S^2*dmax^2. Products here are bounded by 2e17.
            cs=cc[a];squared=S*A[d]-np.where(cs>=0,bl[d],bh[d])*cs
            upper=integer_sqrt_up(np.maximum(squared,0))
            lower=np.zeros(len(I),np.int64)
            for pos in range(0,len(I),24000):
                ix=I[pos:pos+24000];jx=J[pos:pos+24000]
                numerator=np.abs(pay[ix]-pay[jx])-(ee[ix]+ee[jx])[:,None]*sp
                # numerator can have magnitude 1e13. Divide by norm before scaling by S
                # to avoid int64 overflow; the lost fractional world lattice unit is safe.
                low=(numerator//norm).max(axis=1)*S//Q
                lower[pos:pos+len(ix)]=low
            allowance=2*up(BPI*S/n)
            margin=lower-upper-allowance
            old=len(I);mask=margin<0
            I,J,parent=I[mask],J[mask],parent[mask]
            np.savez_compressed(out/f"continuous-residual-angle-rectangles-{nom}-{n}.npz",i=I,j=J,original_i=rootI[parent],original_j=rootJ[parent],
                    upper_center_chord=upper[mask],lower_center_cap=lower[mask],endpoint_cover_cost=allowance,scale=S,n=n)
            rec=dict(interval=nom,n=n,tested=old,pending=len(I),persistent_original=len(np.unique(parent)),
                     worst_gap=max(0,-int(margin.min()))/S,median_gap=0. if not mask.any() else -float(np.median(margin[mask]))/S)
            stats.append(rec);print("CONTINUOUS_ANGULAR_REFINEMENT_ON_THE_TRUE_ENNEPER_CAP",json.dumps(rec),flush=True)
        allstats.append(dict(interval=nom,initial_cells=len(rootI),stages=stats))
    (out/"remaining-continuous-angle-cells.json").write_text(json.dumps(allstats,indent=2))
if __name__=="__main__":main()
