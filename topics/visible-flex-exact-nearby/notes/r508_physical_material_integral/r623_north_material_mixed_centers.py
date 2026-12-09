"""Signed mixed actions of the two northern high trials on the full material P4 basis."""
import argparse
import ctypes
import json
import math
from pathlib import Path

import numpy as np
from numpy.polynomial import legendre as leg

from r607_south_physical_dtn import CollarBank, digest
from r623_adaptive_cap_wave import BANK_SHA
from r623_adaptive_reference_residual import Synthesis
from r623_corrected_positive_row import cosgrid, quadrature
from r623_north_material_turn_basis import VALUES, SLOPES, mesh
from r623_remote_equilibrated_residuals import analyse, bound_coeff
from r623_remote_positive_ports import CUT_ERROR, PADS, real_geometry
from r623_remote_positive_trials import CAP, FACE
from r623_remote_radial_bubbles import loop_rows, value
from r623_zero_turn_physical_pairings import Primal
from r623_two_physical_turn_trace_prices import trace_kernel
from r623_native_reference_material_defects import WEIGHTS, EXTRA, MODE, only

UP = 1.000001
TINY = 1.e-100
M = 403
FREQ = 3*np.arange(M)
FILES = {"remote": "north-local-radial-bubbles.npz", "incident": "north-turn-trial-fields.npz"}


def form_moments(base, kind, library, out, side="north", high=None, nodes=None):
    north = side == "north"
    if nodes is None:
        nodes = mesh()
    geom = base / "geometry"
    models = base / "model"
    if high is None:
        high = Primal(side, kind == "incident", models, geom,
                      only(base / "base", "remote-positive-trial.npz"),
                      only(base / kind, FILES[kind]))
    bank = CollarBank(models, nodes[0], nodes[-1])
    if sorted(bank.files.values()) != sorted(BANK_SHA):
        raise ValueError("wrong original 24-bank input")
    transfer = real_geometry(geom, side)
    # No model mode above 708 couples a trial mode >1110 to a test <=402.
    # The geometry and arithmetic use the complete archived high trace.
    fft = Synthesis(ctypes.CDLL(str(library.resolve())), 4096)
    x, w, _ = quadrature()
    actions = np.zeros((len(nodes)-1, 5, M))
    absolute = np.zeros_like(actions)
    errors = np.zeros((len(nodes)-1, 3, 3))
    steps = 0
    stops = np.unique(np.r_[high.nodes, FACE[side]+(.06249 if north else -.06249),
                            7.11 if north else 4.29])
    for e, (a, b) in enumerate(zip(nodes,nodes[1:])):
        for l, r, row in loop_rows(bank, a, b, stops):
            fields = high.evaluate(l,r,x)
            if fields is None:
                continue
            f, p, hm, tm, fe, pe = fields
            full_frequency = 3*np.arange(len(hm))
            full = np.array([np.linalg.norm(hm),np.linalg.norm(tm),
                             np.linalg.norm(full_frequency*hm)])*UP+TINY
            trial_round = np.array([np.linalg.norm(fe),np.linalg.norm(pe),
                                    np.linalg.norm(full_frequency*fe)])*UP+TINY
            max_mode = min(M+708, len(hm))
            freq = 3*np.arange(max_mode)
            f = f[:,:max_mode]
            p = p[:,:max_mode]
            h0 = cosgrid(fft, f)
            ht = cosgrid(fft, p)
            ha = cosgrid(fft, -f*freq, True)
            raw, _, (D,S,G,V) = value(bank,row,l,r,x,fft)
            pressure = analyse(fft,-D*ht-S*ha,M,False)
            angular = analyse(fft,-S*ht-G*ha,M,True)
            zero = analyse(fft,-V*h0,M,False)
            weighted = .5*(r-l)
            u = ((l-a)+(l-b)+2*(r-l)*x)/(b-a)
            basis = leg.legvander(u,4) @ VALUES.T
            slope = (leg.legvander(u,4) @ SLOPES.T)/(b-a)
            radial = (w[:,None]*slope).T @ pressure
            angle = (w[:,None]*basis).T @ (angular*FREQ)
            val = (w[:,None]*basis).T @ zero
            actions[e] += 2*weighted*(radial-angle+val)
            absolute[e] += 2*weighted*((w[:,None]*abs(slope)).T @ abs(pressure) +
                         (w[:,None]*abs(basis)).T @ (abs(angular)*FREQ+abs(zero)))
            hdr = bank.rows[row][0]
            near = max(abs(l-FACE[side]),abs(r-FACE[side]))+PADS[side] < .06249
            dd,ds,dg,dv = bound_coeff(raw,hdr,l,r,near,side,transfer)[0]
            h,t,v = full
            errors[e,0] += (r-l)*np.array([dd*t+ds*v,ds*t+dg*v,dv*h])*UP
            cm = 2*np.sum(abs(raw),axis=(1,2))*UP+TINY
            d,s,g,vv = cm
            h,t,v = trial_round
            errors[e,1] += (r-l)*np.array([d*t+s*v,s*t+g*v,vv*h])*UP
            # Pointwise synthesis majorants give the same physical L2 bound.
            # Charge 2e-9 per output component and all 403 retained coefficients.
            h,t,v = 1.415*np.array([sum(hm),sum(tm),sum(full_frequency*hm)])*UP+TINY
            errors[e,2] += (r-l)*math.sqrt(M)*2e-9*np.array([d*t+s*v,s*t+g*v,vv*h])*UP+TINY
            steps += 1
    c = np.zeros(M)
    m = min(M,len(high.cut))
    c[:m] = high.cut[:m]
    cut_index = (-1,1) if north else (0,0)
    actions[cut_index] += CAP[side]*FREQ*c
    absolute[cut_index] += abs(CAP[side]*FREQ*c)
    cutnorm = math.sqrt(np.dot(high.cut**2,np.sqrt(1+(3*np.arange(len(high.cut)))**2)))*UP+TINY
    hz = 3*np.arange(len(high.root))
    h,va = np.linalg.norm(high.root)*UP,np.linalg.norm(hz*high.root)*UP
    # Both extensions are constant in physical tau on the true root pad.
    # The high local reference may have a short additional flat segment,
    # which evaluate() covers above. The weak pad itself is geometric.
    root_bound = PADS[side]*np.array([0.,3.*va,66.*h])*UP+TINY
    out.mkdir(parents=True,exist_ok=True)
    dest=out/(kind+"-positive-mixed-moments.npz")
    np.savez_compressed(dest, nodes=nodes, actions=actions, absolute=absolute,
                        errors=errors*UP+TINY, cutError=(CUT_ERROR[side]+2e-13)*cutnorm,
                        rootPad=root_bound, primalEnergy=high.energy, cutHeight=high.cut)
    detail=dict(steps=steps,kind=kind,sha256=digest(dest),fullMaterial=True,
                role="mother mixed form on all physical orders 0..402, positive tau")
    (out/(kind+"-positive-mixed-moments.json")).write_text(json.dumps(detail))
    print("NORTH_HIGH_TEST_MOMENTS",json.dumps(detail),flush=True)


def material_kernels(base, side=1):
    from r623_two_material_responses import TURN
    with np.load(only(base/"weights","installed-weights.npz",WEIGHTS),allow_pickle=False) as f:
        ns=f["nodes"].astype(np.longdouble); P=f["principal"].astype(np.longdouble)
    with np.load(only(base/"extra","extra-physical-principal-weights.npz",EXTRA),allow_pickle=False) as f:
        if not np.array_equal(ns,f["nodes"]):raise ValueError("different physical nodes")
        keys=f["key"].tolist();ex=f["extra"].astype(np.longdouble)
    out=[]
    ld=np.longdouble
    for rho in (4.79154174e-10,2.43e-10):
        for ray in (4,9):
            W=(P/(2*(1+1/ld(".90")))+rho)*ld(".99999999")
            key='%g:%g:%d:%g:%g'%(rho,2.1e-6,ray,.90,.065)
            W[:,:2]+=ld(".25")*ex[keys.index(key)]*ld(".99999999")
            out.append(np.asarray(trace_kernel(ns,W*ld(".99999999"),side,np.asarray(TURN[side],dtype=ld)),dtype=float)*UP)
    return np.asarray(out)


def opnorm(data):
    # The estimate is used as an upper bound on all linear combinations.
    # Sum of the absolute entries of each Gram row controls lambda_max.
    x=np.asarray(data,dtype=float)
    gram=x.T@x
    absolute=abs(x).T@abs(x)
    return math.sqrt(max(np.sum(abs(gram)+2e-12*absolute,axis=1))*UP+TINY)


def price_columns(base, fields, receipt_path, out):
    meta=json.loads(only(receipt_path.parent,receipt_path.name).read_text())
    nodes=mesh();K=material_kernels(base)
    centers=np.zeros((355,2));received=[]
    block_errors=[];floating=[]
    files=sorted(fields.rglob("north-material-turn-trials-*.npz"))
    for path in files:
        n=int(path.stem.rsplit("-",1)[-1]);spec=meta["bands"][n]
        if spec["sha256"]!=digest(path):raise ValueError("changed low test block")
        with np.load(path,allow_pickle=False) as f:
            J=f["launches"];m=f["modes"];y=f["coefficients"]
            if not np.array_equal(nodes,f["nodes"]) or not np.array_equal(y[0,0],np.eye(len(m))[:,J-m[0]]):
                raise ValueError("trial is not the prescribed trace on the fixed north face")
        received.extend(J.tolist());per_block=np.zeros((4,2,6))
        # Both source moments use positive physical tau. Exterior pressure
        # here is the positive-wing outward derivative, no negative-wave row.
        for ii,kind in enumerate(("remote","incident")):
            src=only(base/"moments",kind+"-positive-mixed-moments.npz")
            hdr=json.loads(only(base/"moments",kind+"-positive-mixed-moments.json").read_text())
            if digest(src)!=hdr["sha256"]:raise ValueError("wrong high mixed moments")
            with np.load(src,allow_pickle=False) as f:
                if not np.array_equal(nodes,f["nodes"]):raise ValueError("different integration mesh")
                act=f["actions"][:,:,m];mag=f["absolute"][:,:,m];er=f["errors"]
                cf=float(f["cutError"]);pad=f["rootPad"]
            centers[J,ii]=np.einsum("eab,eabj->j",act,y,optimize=True)
            ar=np.einsum("eab,eabj->j",mag,abs(y),optimize=True)*2e-9+TINY
            floating.append([n,kind,float(np.max(ar))])
            for k,scale in enumerate(np.sqrt(K[:,J])):
                local=per_block[k,ii]
                for e,h in enumerate(np.diff(nodes)):
                    c=y[e]*scale
                    v=np.einsum("dp,djb->pjb",VALUES,c)
                    p=np.einsum("dp,djb->pjb",SLOPES,c)/h
                    t=sum(opnorm(a) for a in p)
                    a=sum(opnorm(vj*(3*m[:,None])) for vj in v)
                    z=sum(opnorm(vj) for vj in v)
                    local[:3]+=er[e]@np.array([t,a,z])
                local[3]=cf*opnorm(y[-1,1]*scale*(1+(3*m[:,None])**2)**.25)
                local[4]=pad[1]*max(3*J*scale)+pad[2]*max(scale)
                local[5]=np.linalg.norm(ar*scale)*UP+TINY
        block_errors.append(per_block*UP+TINY)
    if not files or len(set(received))!=len(received):
        raise ValueError("empty or repeated low test batch")
    out.mkdir(parents=True,exist_ok=True)
    tag="-".join(str(i) for i in (min(received),max(received)))
    dest=out/("signed-north-material-form-"+tag+".npz")
    np.savez_compressed(dest,launches=received,center=centers[received],
                        weightedBlockErrors=block_errors,kernels=K[:,received])
    print("SIGNED_NORTH_MATERIAL_MIXED",json.dumps(dict(range=tag,memberSHA=digest(dest),
        errors=np.sqrt(np.sum(np.sum(block_errors,axis=-1)**2,axis=0)).tolist(),
        centerMax=np.max(abs(centers),axis=0).tolist(),casting=floating)),flush=True)


def combine(base,out):
    from r623_two_material_responses import VOLUME,BEFORE,PORT
    old=only(base/"previous","two-full-scalar-material-columns.npz",BEFORE)
    bore=only(base/"negative","two-negative-material-loads.npz",VOLUME)
    north=only(base/"remote","north-corrected-physical-row.npz",PORT["north"])
    ref=np.zeros((355,2));native=ref.copy()
    with np.load(old,allow_pickle=False) as f:
        ref[:,1]=f["ns_n"]
    with np.load(north,allow_pickle=False) as f:
        ref[:,0]=f["signedWeakPort"]
    with np.load(bore,allow_pickle=False) as f:
        native[:,0]=f["sn_n"][:355,1]
        native[:,1]=f["ns_n"][:355,1]
    paths=sorted((base/"columns").rglob("signed-north-material-form-*.npz"))
    center=np.empty_like(ref);K=np.empty((4,355));seen=[];errors=[]
    for path in paths:
        with np.load(path,allow_pickle=False) as f:
            ids=f["launches"];seen.extend(ids.tolist())
            center[ids]=f["center"];K[:,ids]=f["kernels"];errors.extend(f["weightedBlockErrors"])
    if sorted(seen)!=list(range(355)) or len(errors)!=23:raise ValueError("incomplete material basis")
    # Outward conormal on the north positive wing has sign -tau. The
    # negative meridian contributes its +tau canonical stress at this end.
    correction=(center+native)-ref
    arithmetic=2e-13*(1+abs(center)+abs(native)+abs(ref))
    groups=np.sqrt(np.sum(np.asarray(errors)**2,axis=0))*UP+TINY
    blockwise=np.sqrt(np.sum(np.sum(errors,axis=-1)**2,axis=0))*UP+TINY
    radii=blockwise+np.sqrt(K@(arithmetic**2))*UP+TINY
    names=("remote forward","incident reverse")
    rays=np.array([[33/64,1],[1,-5/8]])
    weighted=[]
    for k,w in enumerate(rays[[0,1,0,1]]):
        v=correction@w
        c=math.sqrt(float(K[k]@(v*v)))*UP+TINY
        er=float(radii[k]@abs(w))*UP+TINY
        weighted.append(dict(centerNorm=c,formEvaluationError=er,ray=w.tolist(),
                             perUnitSquaredCenter=c*c/(w@w),energyDualProduct="separate"))
    dest=out/"north-all-material-mixed-centers.npz";out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(dest,order=np.arange(355),fields=names,trueFormTrialCenter=center,
                        nativePositiveTau=native,originalEncodedRow=ref,
                        correction=correction,kernels=K,weightedFormEvaluationError=radii,
                        components=groups,all23BlockErrors=errors)
    detail=dict(memberSHA=digest(dest),ranges=[0,354],fields=names,
                weightedFormEvaluationError=radii.tolist(),components=groups.tolist(),rays=weighted,
                componentsOrder=["physical coefficient", "high polynomial", "synthesis", "polar", "root", "sum"],
                bandMaximum=[np.max(abs(correction[l:r]),axis=0).tolist()
                             for l,r in ((0,1),(1,47),(47,97),(97,258),(258,355))],
                scope="Signed full trial bilinear centers. The true DtN also requires the product of the two zero-turn energy errors.")
    (out/"north-all-material-mixed-centers.json").write_text(json.dumps(detail,sort_keys=True))
    print("ALL_NORTH_MATERIAL_MIXED",json.dumps(detail,sort_keys=True),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    s=p.add_subparsers(dest="task",required=True)
    q=s.add_parser("moments")
    q.add_argument("base",type=Path);q.add_argument("kind",choices=tuple(FILES))
    q.add_argument("library",type=Path);q.add_argument("out",type=Path)
    q=s.add_parser("columns")
    for name in ("base","fields","receipt_path","out"):q.add_argument(name,type=Path)
    q=s.add_parser("join");q.add_argument("base",type=Path);q.add_argument("out",type=Path)
    a=vars(p.parse_args());task=a.pop("task")
    {"moments":form_moments,"columns":price_columns,"join":combine}[task](**a)
