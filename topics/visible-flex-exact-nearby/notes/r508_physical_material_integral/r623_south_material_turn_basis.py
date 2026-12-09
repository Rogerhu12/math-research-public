"""Full physical P4 material turning extensions on the southern positive wing."""
import argparse
import json
from pathlib import Path

import numpy as np
from numpy.polynomial import legendre as leg
from scipy.linalg import solve

from r607_south_physical_dtn import CollarBank, digest
from r623_adaptive_cap_wave import BANK_SHA
from r623_north_material_turn_basis import BATCH,HEAD,MARGIN,NATIVE,ORDER,VALUES,WEIGHT,XI,element
from r623_remote_positive_trials import CAP,CUT,FACE

SIDE = "south"


def mesh():
    extent = FACE[SIDE]-CUT[SIDE]
    distances=[0.]
    for end,count in ((.001,12),(.008,24),(.03,32),(.08,25),(.20,20),
                      (.50,18),(1.,16),(2.,16),(extent,45)):
        distances.extend(np.linspace(distances[-1],end,count+1)[1:])
    # All archived fields and moments use increasing physical tau.
    nodes=(FACE[SIDE]-np.asarray(distances))[::-1].copy()
    nodes[0],nodes[-1]=CUT[SIDE],FACE[SIDE]
    if np.any(np.diff(nodes)<=0):raise ValueError("invalid complete southern wing")
    return nodes


def moments(archive,out):
    nodes=mesh()
    bank=CollarBank(archive,nodes[0],nodes[-1])
    if sorted(bank.files.values())!=sorted(BANK_SHA):
        raise ValueError("incorrect original signed 709 mother")
    A=np.zeros((len(nodes)-1,ORDER+1,4,NATIVE))
    j=0;hits=0
    for e,(l,r) in enumerate(zip(nodes,nodes[1:])):
        left=l
        while left<r:
            a,b=bank.rows[j][0][:2]
            right=min(b,r)
            if not a<=left<right:raise ValueError("missing native time")
            h=right-left
            x=((left-l)+(right-r)+h*XI)/(r-l)
            t=((left-a)+(right-b)+h*XI)/(b-a)
            tpow=np.column_stack((np.ones_like(t),t,t*t,t**3))
            weights=leg.legvander(x,ORDER).T@((.5*h*WEIGHT)[:,None]*tpow)
            A[e]+=np.einsum("kd,cdj->kcj",weights,bank.coeff(j)[:,:,:NATIVE])
            left=right;hits+=1
            if right==b:j+=1
    if j not in (len(bank.rows),len(bank.rows)-1):
        raise ValueError("incomplete southern meridian")
    out.mkdir(parents=True,exist_ok=True)
    p=out/"south-physical-legendre-moments.npz"
    np.savez_compressed(p,nodes=nodes,moments=A,hashes=sorted(bank.files.values()))
    h=dict(sha256=digest(p),banks=bank.files,range=[float(nodes[0]),float(nodes[-1])],
           nativeCount=len(bank.rows),intersections=hits,shape=list(A.shape),
           outwardTurn="positive physical tau",cap=CAP[SIDE])
    (out/"south-physical-legendre-moments.json").write_text(json.dumps(h,sort_keys=True))
    print("SOUTH_MATERIAL_MOMENTS",json.dumps(h,sort_keys=True),flush=True)


def fields(base,out,number):
    h=json.loads((base/"south-physical-legendre-moments.json").read_text())
    p=base/"south-physical-legendre-moments.npz"
    if digest(p)!=h["sha256"] or sorted(h["banks"].values())!=sorted(BANK_SHA):
        raise ValueError("altered southern moment library")
    with np.load(p,allow_pickle=False) as f:
        nodes=f["nodes"];A=f["moments"]
    if not np.array_equal(nodes,mesh()) or A.shape!=(208,9,4,709):
        raise ValueError("different southern mesh")
    J=np.arange(BATCH*number,min(HEAD,BATCH*(number+1)))
    if not len(J) or J[0]<0:raise ValueError("material band is empty")
    modes=np.arange(max(0,J[0]-MARGIN),J[-1]+MARGIN+1)
    n=len(modes);nc=len(nodes)-1
    diag=np.zeros((nc+1,n,n));link=np.empty((nc,n,n))
    bub=np.empty((nc,3*n,2*n))
    for i,width in enumerate(np.diff(nodes)):
        # The signs of both mixed-derivative slots in element() are
        # already for increasing physical tau. No reflection is applied.
        a=element(A[i],width,modes)
        bub[i]=-solve(a[2*n:,2*n:],a[2*n:,:2*n],assume_a="sym")
        front=a[:2*n,:2*n]+a[:2*n,2*n:]@bub[i]
        front=.5*(front+front.T)
        diag[i]+=front[:n,:n];diag[i+1]+=front[n:,n:]
        link[i]=front[:n,n:]
    # In the south the true outer cut is the first node and the true
    # turning datum belongs to the last one. Retain its physical mean.
    diag[0]+=np.diag(CAP[SIDE]*3*modes)
    for e in range(nc):
        lr=link[e].copy()
        link[e]=-solve(diag[e],lr,assume_a="sym")
        upd=lr.T@link[e]
        diag[e+1]+=.5*(upd+upd.T)
    state=np.eye(n)[:,J-modes[0]]
    modelP=diag[-1]@state
    y=np.empty((nc,5,n,len(J)))
    for e in range(nc-1,-1,-1):
        prev=link[e]@state
        y[e,0]=prev;y[e,1]=state
        y[e,2:]=(bub[e]@np.concatenate((prev,state))).reshape(3,n,len(J))
        state=prev
    if not np.array_equal(y[:-1,1],y[1:,0]) or not np.array_equal(y[-1,1],np.eye(n)[:,J-modes[0]]):
        raise ArithmeticError("lost southern root or shared trace")
    if not np.isfinite(y).all() or not np.isfinite(modelP).all():raise ArithmeticError("nonfinite trial")
    out.mkdir(parents=True,exist_ok=True)
    dest=out/f"south-material-turn-trials-{number:02d}.npz"
    np.savez_compressed(dest,nodes=nodes,modes=modes,launches=J,coefficients=y,
                        outerHeight=y[0,0],modelRestrictedOutwardPressure=modelP,
                        legendreCoefficients=VALUES,momentSHA=h["sha256"])
    rec=dict(block=number,first=int(J[0]),last=int(J[-1]),modes=[int(modes[0]),int(modes[-1])],
             degree=4,shape=list(y.shape),literalC0jump=0,fieldMax=float(np.max(abs(y))),
             farHeightMax=float(np.max(abs(y[0,0]))),meanIncluded=bool(modes[0]==0),
             cap=CAP[SIDE],momentSHA256=h["sha256"],sha256=digest(dest),scope="trial")
    (out/dest.with_suffix(".json").name).write_text(json.dumps(rec,sort_keys=True))
    print("SOUTH_MATERIAL_TURN_TRIALS",json.dumps(rec,sort_keys=True),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("task",choices=("moments","trials"));p.add_argument("base",type=Path)
    p.add_argument("out",type=Path);p.add_argument("block",nargs="?",type=int)
    a=p.parse_args()
    if a.task=="moments":moments(a.base,a.out)
    else:fields(a.base,a.out,a.block)
