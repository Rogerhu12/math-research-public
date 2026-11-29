"""Marked geodesic length trials and physical shape rows on the full frozen strong bridge."""
import argparse
import copy
import importlib.util
import json
import os
from pathlib import Path

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np
from numpy.polynomial import Polynomial

HERE = Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location("fixed_boundary_energy", HERE/"3f95_strong_99958_boundary_energies.py")
energy = importlib.util.module_from_spec(sp)
sp.loader.exec_module(energy)


def quadrature(field, n):
    if n < 2:
        raise ValueError("Use at least two Gauss nodes per actual radial interval")
    edges = [0, 1, .0001/3, .0001, 1-.0001, 1-.0001/3, .095]
    for state in (field.seed, field.frozen):
        edges.extend(np.linspace(0,1,state[1]+1))
    for region, _, C in (field.core, (field.meta["window"],field.M,field.W)):
        edges.extend(np.linspace(*region,len(C)+2))
    edges = np.unique(edges)
    x, w = np.polynomial.legendre.leggauss(n)
    x, w = (1+x)/2, w/2
    dt = np.diff(edges)
    t = (edges[:-1,None]+dt[:,None]*x).ravel()
    g = np.concatenate([field.chart.fixed_metric(field.ref,field.frozen,t[i:i+8]) for i in range(0,len(t),8)])
    B = np.empty((n,n))
    for j in range(n):
        lj = Polynomial.fromroots(np.delete(x,j))
        primitive = (lj/lj(x[j])).integ()
        B[:,j] = primitive(x)-primitive(0)
    return t,g,field.L*dt,w,B


def clairaut(g, ds, w, B, c):
    """c is an angular momentum in physical length units; all integrals use s."""
    E, G = g.T
    if np.any(G <= c*c):
        raise ValueError("Angular momentum reaches a sampled turning radius")
    speed = np.sqrt(E*G/(G-c*c))
    rate = c*speed/G
    rates = rate.reshape(len(ds),len(w))
    pieces = ds*(rates@w)
    shift = (np.r_[0.,np.cumsum(pieces)[:-1]][:,None] + ds[:,None]*(rates@B.T)).ravel()
    angle = float(np.sum(pieces))
    if abs(angle) >= np.pi-1e-7:
        raise ValueError("A different angular lift may be shorter than this curve")
    return rate, shift, angle, float(np.dot(speed,(ds[:,None]*w).ravel()))


def jets(field,t,u):
    return energy.canon.legacy.Field.original_jets(field,t,u)


def diagnostic(field,W,nt=4,angles=151,momenta=(0.,.22,-.22,.40,-.40),selection=3,gradient=True):
    if angles<5 or selection<1:
        raise ValueError("At least five marker angles and one witness are needed")
    F = copy.copy(field)
    F.W = W
    t,g,spans,w,B = quadrature(F,nt)
    ds = (spans[:,None]*w).ravel()
    starts = (np.arange(angles)+.371)*2*np.pi/angles
    all_curves = []
    summaries = []
    for c in momenta:
        rate,shift,angle,distance = clairaut(g,spans,w,B,c)
        lengths = np.zeros(angles)
        if c == 0:
            loc = energy.mod("3f95_strong_local_bridge")
            oracle = F.rp.Replay(F.br,F.ends,starts)
        for i in range(0,len(t),7):
            z = slice(i,min(i+7,len(t)))
            if c==0:
                key = ((1,0),)
                v = oracle.jets(F.seed,t[z],key)[0]
                core = loc.extension(F.br,*F.core,t[z],starts,key,F.L)[0]
                overlay = loc.extension(F.br,F.meta["window"],F.M,W,t[z],starts,key,F.L)[0]
                tangent = v+core+overlay
            else:
                tt = np.repeat(t[z],angles)
                uu = (shift[z,None]+starts).ravel()
                v,u = jets(F,tt,uu)
                tangent = (v + np.repeat(rate[z],angles)[:,None]*u).reshape(-1,angles,3)
            lengths += np.sum(ds[z,None]*np.linalg.norm(tangent,axis=-1),axis=0)
        signed = 1-(lengths/distance)**2
        order = np.argsort(-signed)
        picked = []
        for j in order:
            # Distinct D3 orbits. All marker angles were observed.
            fold = min(starts[j]%(2*np.pi/3),2*np.pi/3-starts[j]%(2*np.pi/3))
            if any(abs(fold-q)<.08 for q in picked):
                continue
            picked.append(fold)
            all_curves.append(dict(c=float(c),start=float(starts[j]),sweep=angle,
                                   target_distance=distance,actual_trial=float(lengths[j]),
                                   signed_lower=float(signed[j])))
            if len(picked)>=selection:
                break
        summaries.append(dict(c=float(c),sweep=angle,distance=distance,minimum_trial=float(lengths.min()),
                              maximum_trial=float(lengths.max()),max_signed_lower=float(signed.max()),
                              argmax=float(starts[order[0]])))
    result=dict(radial_nodes=len(t),angles=angles,profile=summaries,witnesses=all_curves,
                min_sample_warp=float(np.sqrt(g[:,1].min())))
    if not gradient:
        return result
    rr = [F.br.radial(np.clip(t/F.cap,0,1),F.nw,k)/(F.cap*F.L)**k for k in (0,1)]
    for b in rr:
        b[t>F.cap] = 0
    rows=[]
    for q in all_curves:
        rate,shift,angle,distance = clairaut(g,spans,w,B,q["c"])
        u = q["start"]+shift
        v,b = jets(F,t,u)
        tangent = v+rate[:,None]*b
        length = np.sum(ds*np.linalg.norm(tangent,axis=1))
        if abs(length-q["actual_trial"])>3e-12:
            raise ArithmeticError("Independent paired and product physical evaluations disagree")
        unit = tangent/np.linalg.norm(tangent,axis=1)[:,None]
        A=F.br.angular(F.desc,u,0)
        dA=F.br.angular(F.desc,u,1)
        ps=np.einsum("nc,nck->nk",unit,A)
        pu=np.einsum("nc,nck->nk",unit,dA)
        row=rr[1].T@(ds[:,None]*ps)+rr[0].T@((ds*rate)[:,None]*pu)
        rows.append((-2*length/distance**2)*row)
    return result,np.stack(rows)


def verify_row(field,W,data,rows,nt,angles):
    r=np.arange(len(W))[:,None]
    k=np.arange(W.shape[1])[None,:]
    delta=2e-6*np.sin((r+1)*.21+(k+1)*.127)*np.exp(-k/27)
    h=.03
    t,g,spans,w,B=quadrature(field,nt)
    weights=(spans[:,None]*w).ravel()
    errors=[]
    for test,row in zip(data["witnesses"],rows):
        rate,shift,_,target=clairaut(g,spans,w,B,test["c"])
        u=test["start"]+shift
        values=[]
        for a in (-h,h):
            F=copy.copy(field)
            F.W=W+a*delta
            v,b=jets(F,t,u)
            length=np.sum(weights*np.linalg.norm(v+rate[:,None]*b,axis=1))
            values.append(1-(length/target)**2)
        errors.append(float(abs((values[1]-values[0])/(2*h)-np.sum(row*delta))))
    if max(errors)>1e-9:
        raise ArithmeticError(("Actual marked length derivative disagrees",errors))
    return errors


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ("collar","port","frozen","seed","core","physical"):
        ap.add_argument(name,type=Path)
    ap.add_argument("--radial-degree",type=int,default=4)
    ap.add_argument("--angles",type=int,default=151)
    ap.add_argument("--momenta",type=float,nargs="+",default=[0.,.22,-.22,.40,-.40])
    ap.add_argument("--selections",type=int,default=3)
    ap.add_argument("--check-actual",action="store_true")
    o=ap.parse_args()
    field, ids=energy.input_field(o)
    data,rows=diagnostic(field,field.W,o.radial_degree,o.angles,o.momenta,o.selections)
    errors=verify_row(field,field.W,data,rows,o.radial_degree,o.angles) if o.check_actual else None
    print(json.dumps(dict(stage="whole-bridge-marked-clairaut-trials",identities=ids,
                          numerical=data,actual_fd_errors=errors),allow_nan=False),flush=True)


if __name__=="__main__":
    main()
