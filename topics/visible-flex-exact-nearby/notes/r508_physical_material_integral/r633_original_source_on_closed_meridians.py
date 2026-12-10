"""Bound the original locked material source on the two closed physical fields.

The two true fields have identically zero outer traces and polar extensions.
The two H1 fitted corrections are part of the low transpose solve only.
"""
import argparse
import hashlib
import itertools
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

import r623_joint_material_reaction as joint
from r623_parameter_and_field_skew import dot, sqrt_upper, upper
from r633_closed_active_diagnostic import (
    block, box, calculate, finite_ray, read_sources
)
from r633_matched_plateau_components import SUMSHA, check

D = np.longdouble
UP = D("1.000012")
TINY = D("1e-79")
RHO = "4.79154e-10"
RAYS = [(Q(33, 64), Q(1)), (Q(1), -Q(5, 8))]
SECTORS = [("sn", "760f53ad9937286e0f81279f7b3a1a0e068f2c5db0a84a8afc1c659a8f44b59d"),
           ("ns", "fbfe9d15ee4c89a819fa94b0c6abf7a910c276167b83dd51aa20835b9b35631c")]
GEOM = "fa010596c75d6e4fb28e862ee9626a988d7e102b8807f6bfd4534ed38d022bec"
WEIGHT = "3b722cd74c8817af821c1a154a2fd195e2625374f7814d920f07c919e7a15231"
FITTED = "7fe4248c074cee72be019bd3886733b1bfdf69076dfb4e9aab17261d192892df"
CORRECTED = "fadc74317c79c60283978982e84bdfb1923baab5de59a4bf281c678b1a98fa09"


def unique(parent, name, sha):
    files = list(parent.rglob(name))
    if len(files) != 1:
        raise ValueError((name, files))
    return check(files[0], sha)


def norm(a, axis=None):
    return np.sqrt(np.sum(a*a, axis=axis, dtype=D))*UP+TINY


def projection_sectors(parent, nodes):
    central, rad, temporal, tail, whole = [], [], [], [], []
    for name, sha in SECTORS:
        with np.load(unique(parent, name+"-full-signed-projections.npz", sha)) as f:
            if not np.array_equal(f["nodes"], nodes):
                raise ValueError("different original nodes")
            central.append(f["projection"])
            rad.append(f["projectionRadius"])
            temporal.append(f["headTimeComplement"])
            tail.append(f["angularTail"])
            whole.append(f["fullNorm"])
    if any(t.shape != (4119, 2, 7, 513) for t in central):
        raise ValueError("incomplete signed spectral ranges")
    phi,hi = [],[]
    for raw in RAYS:
        v=np.array([float(a) for a in raw], dtype=D); av=abs(v)
        def blend(pay):
            return (av[0]*pay[0].astype(D)+av[1]*pay[1].astype(D))*UP+TINY
        er=blend(rad); tc=blend(temporal); at=blend(tail); full=blend(whole)
        low=np.empty((len(nodes)-1,3),dtype=D)
        high=low.copy(); z=low[:,0].copy(); hlow=low.copy()
        for start in range(0,4119,16):
            ss=slice(start,min(4119,start+16))
            p=v[0]*central[0][ss].astype(D)+v[1]*central[1][ss].astype(D)
            h=np.diff(nodes.astype(D))[ss,None,None]
            scale=np.sqrt(h/(1+2*np.arange(7))[None,:,None])
            def jet(j,k):
                a=p[:,:,:,j:k]*scale[:,None]
                h=a[:,1];return np.stack((norm(a[:,0],axis=(1,2)),norm(h*(3*np.arange(j,k)),axis=(1,2)),norm(h,axis=(1,2))),axis=1)
            l0=jet(0,355); l1=jet(355,513)
            # Dividing this implementation's upper norm by UP twice gives
            # a downward central norm, with an absolute summation guard.
            hlow[ss]=np.maximum(0,l1/UP**2-er[ss]-D("2e-12")*full[ss]-2*TINY)
            low[ss]=np.minimum(full[ss],np.hypot(l0+er[ss],tc[ss])*UP+TINY)
            high[ss]=np.minimum(full[ss],np.sqrt((l1+er[ss])**2+tc[ss]**2+at[ss]**2)*UP+TINY)
            zl=norm(p[:,0,6,:355]*scale[:,6],axis=1)
            z[ss]=np.minimum(low[ss,0],np.hypot(zl+er[ss,0],tc[ss,0])*UP+TINY)
        phi.append((low,z));hi.append((high,hlow))
    return phi,hi


def physical_comparison(q,nodes):
    nidx=(nodes[:-1]<6.23092033110)&(nodes[1:]>4.67141821480)
    pidx=(nodes[:-1]<4.67141821490)|(nodes[1:]>6.23092033100)
    extra=np.zeros(4119,dtype=bool)
    for a,b in ((608,624),(3168,3184),(3200,3232),(3280,3312),
                (3328,3360),(3392,3408),(3744,4112)):
        extra[a:b]=True
    if not np.all(pidx[extra]):
        raise ValueError("a measured comparison window leaves the positive region")
    def slot(mask,negative):
        J=norm(q[mask],axis=0)
        d,s,g=(26,3.1,24) if negative else (3.212,.451,2.082)
        return norm(np.array([d*J[0]+s*J[1],s*J[0]+g*J[1],130*J[2]]))
    # Include every native element meeting either original 2^-16 cut collar.
    edges=(nodes[:-1]<nodes[0]+2.0**-16*1.00001)|(nodes[1:]>nodes[-1]-2.0**-16*1.00001)
    edges[[0,-1]]=True
    alljets=norm(q,axis=0)
    scalar=(D("1.444e-19")+D("4.989246e-19"))*np.hypot(slot(nidx,True),slot(pidx,False))
    scalar+=D("3.917e-17")*slot(edges,False)+D("4.059814e-18")*slot(extra,False)
    eta=np.sqrt(D("11.971"))*(D("1.935")*alljets[0]+D("188.512")*alljets[2])
    kap=np.sqrt(D("11.971"))*66*alljets[2]
    return (scalar+D("1.444e-19")*np.hypot(eta,kap)+D("7.223e-20")*kap)*UP+TINY


def source_prices(base, previous, corrected, obtained):
    with np.load(unique(base,"installed-weights.npz",WEIGHT)) as f:
        nodes=f["nodes"]; weights=(f["principal"].astype(D)/34+D("4.79154174e-10"))*UP
    with np.load(unique(base,"complete-material-stress-sums.npz",SUMSHA)) as f:
        if not np.array_equal(nodes,f["nodes"]):
            raise ValueError("different per-element stress partition")
        energies={s:f[s].astype(D) for s in f.files if s.endswith("_1_energy")}
    p,q=projection_sectors(base,nodes)
    with np.load(unique(base,"extra-physical-principal-weights.npz","1565cfd18968f640b66f16a3e8f6bfced380b670fb4d16260928bb5f0fa37bd3")) as ex:
        negative_key=f"{RHO}:2.1e-06:9:0.9:0.065"
        extra=ex["extra"][ex["key"].tolist().index(negative_key)].astype(D)
    with np.load(unique(base,"installed-weights.npz",WEIGHT)) as f:
        reweighted=(f["principal"].astype(D)/(2*(1+1/D(".90")))+D("4.79154174e-10"))
        reweighted[:,:2]+=D(".25")*extra
        reweighted=reweighted*UP+TINY
    (active,forms,raw,_,phase,dual)=obtained
    out=[]
    for i,ray in enumerate((4,9)):
        key=f"{RHO}:2.1e-06:{ray}:0.9:0.065"
        v=RAYS[i]; hi,hi0=q[i]; lp,z=p[i]
        total=np.concatenate([energies[key+"_"+s+"_1_energy"] for s in ("south","north")])
        if total.shape!=(4119,3):
            raise ValueError("incomplete actual transpose field")
        # P(H-Y0) and QH are orthogonal both for values and for derivatives
        # since Y0 is the original physical P355 field. Account for outward
        # storage, signed synthesis and cancellation before square subtraction.
        low=np.sqrt(np.maximum(0,(total*UP+TINY)**2-hi0**2)
                    +D("2e-11")*(total**2+hi0**2))*UP+TINY
        # I is nodal P6 with derivative projection through degree 5.
        # Y0 is already in its range; the fitted zeta has I zeta=0.
        hp=np.diff(nodes.astype(D))/D("3.14159265358979")*UP
        interpolated=low.copy()
        interpolated[:,1]+=1062*hp*z
        interpolated[:,2]+=hp*z
        ordinary=norm(interpolated*np.sqrt(weights))
        fit=previous["rows"][key]
        row=corrected["rows"][key]["best"]
        for g,scale in zip(fit["cells"],row["scales"],strict=True):
            if g["cell"] not in (1216,3159): raise ValueError("unexpected fitted support")
            z[g["cell"]]+=abs(D(scale))*D(g["energy"][0])*UP+TINY
        comp=norm(z)
        # The physical low adjoint carries the two true equation multipliers.
        # Its scalar field part above already debits both normalizations.
        gamma=D("2.241e-20")
        yi=np.array([float(dot(list(map(Q,r[2:])),v)) for r in raw["parameterCoordinates"]],dtype=D)
        retained=D("5.807254e-14")*ordinary
        if i==1:
            retained=min(retained,D("4.717841e-14")*norm(interpolated*np.sqrt(reweighted)))
        e_actions=(retained
                   +(D("5.498117e-16")+D("8.218105e-19"))*comp+gamma*norm(yi))*UP
        shape,_,_=finite_ray(active,forms,raw,row,phase,dual,i,key,None)
        trans=shape["transposeSquare"]
        pt=[box(*x) for x in zip(row["originalBorders"]["pi"]["center"],row["originalBorders"]["pi"]["radius"])]
        gnorm=max(max(a[j][j]+abs(a[2][3]) for j in (2,3)) for a in active)
        gc=max(sqrt_upper(sum(dot(a[j][:2],x)**2 for j in (2,3))) for a in active for x in itertools.product(*pt))
        # This weight dominates the common retained P0/34+rho weight in
        # both directions; its continuous coefficient is below 306/.0998.
        source_gamma=Q("6.559012e-14") if i==0 else Q("5.587302e-14")
        reaction=source_gamma*sqrt_upper(2*trans)+Q("2.241e-20")*2*(gc+sqrt_upper(gnorm*trans))
        rawQ=D("5.70e-16")*norm(hi)
        comparison=physical_comparison(hi,nodes)
        # Alternative bound using the complete unprojected raw H and its
        # comparison would require a separate retained source evaluation.
        amount=(rawQ+comparison+e_actions+D(float(upper(reaction))))*UP+TINY
        out.append(dict(rawQ=float(rawQ),comparison=float(comparison),weightedP6=float(ordinary),retainedSource=float(retained),
                        derivativeComplement=float(comp),lowSource=float(e_actions),
                        residualReaction=upper(reaction),total=float(amount)))
    return out


def pulse_bound(rows,five):
    mag=[Q(float(r["total"])) for r in rows]
    norm2=[dot(v,v) for v in RAYS]
    x0=Q("1.503783e-9")
    ps=[Q(five["post"][i])*norm2[i] for i in range(2)]
    k=Q(five["skew"])*sqrt_upper(norm2[0]*norm2[1])
    q=[Q(x) for x in five["phase"]];c=[Q(x) for x in five["pulse"]]
    rhs=[mag[i]+c[i]*x0 for i in range(2)]
    # The two actual six-observable rows are applied to the raw vectors
    # RAYS. finite_ray returns c and phi before dividing the quadratic
    # action by norm2. Only the post and the skew here have unit rays.
    def observe(g):
        bound=Q(0)
        # Simultaneous reversal of the two input coordinates costs nothing.
        for sign in (-1,1):
            hr=[rhs[0],sign*rhs[1]]
            A=g[0]*hr[0]/ps[0];B=-g[1]*hr[1]/ps[1]
            C=abs(g[0]*hr[1]-g[1]*hr[0])*k/(ps[0]*ps[1])
            E=(g[0]*hr[1]+g[1]*hr[0])**2/(ps[0]*ps[1])
            # For the raw signed matrix [[p,a+k],[a-k,-n]], let
            # u=P/p, v=N/n, z=a/sqrt(pn). For every z a candidate m
            # bounds the absolute contraction provided it satisfies the
            # envelope m^2 >= m|Au+Bv|+(mC+E/4+m^2 K^2/(PN))uv.
            # This comes from the discriminant of the quadratic in |z|
            # after multiplying the positive 1+z^2-K^2uv/(PN).
            # The RHS is separately convex, so four corners suffice.
            for u,v in itertools.product((0,1),repeat=2):
                d=1-k*k*u*v/(ps[0]*ps[1])
                if d<=0:raise ValueError('lost the strictly negative determinant')
                H=abs(A*u+B*v)+C*u*v
                m=(H+sqrt_upper(H*H+d*E*u*v))/(2*d)
                bound=max(bound,m)
        return bound
    last=max(observe([q[0],sg*q[1]]) for sg in (-1,1))
    # V^T S V has source coordinates V^T(f-c x0). Convert with V^-T,
    # including signs, before using the original Euclidean inverse.
    T=RAYS
    det=T[0][0]*T[1][1]-T[0][1]*T[1][0]
    inv=[[T[1][1]/det,-T[0][1]/det],[-T[1][0]/det,T[0][0]/det]]
    def original_magnitude(r):
        return max(sqrt_upper(sum(dot(a,corn)**2 for a in inv)) for corn in itertools.product(*[(-t,t) for t in r]))
    no_geometry=22667*original_magnitude(rhs)
    euclid=x0+original_magnitude(q)*no_geometry/Q(".0054792144706")
    sharp=x0+last/Q(".0054792144706")
    # Support of y on exact rational unit directions. Adjacent angles
    # differ by at most 2/16, from angle=2 atan(t), 0<=t<=1. The support
    # observed on this net at a nearest angle is >=(1-(1/16)^2/2)||y||.
    coord=[observe([r[j] for r in T]) for j in range(2)]
    tested=[]
    for h in range(17):
        t=Q(h,16)
        a=(1-t*t)/(1+t*t);b=2*t/(1+t*t)
        for sign in (-1,1):
            tested.append(observe([a*r[0]+sign*b*r[1] for r in T]))
    ycost=min(no_geometry,sqrt_upper(sum(x*x for x in coord)),max(tested)*Q(512,511))
    return dict(rawRays=list(map(upper,rhs)),deltaXi=upper(min(sharp,euclid)),
                totalXi=upper(Q("1.699864e-7")+min(sharp,euclid)),
                highOriginalNorm=upper(ycost),componentBounds=list(map(upper,coord)),
                geometricSupportXi=upper(sharp),euclideanXi=upper(euclid),
                inverseNormOnlyHigh=upper(no_geometry))



def main(root,out):
    current=unique(root,"corrected-bare-force-and-material-reactions.json",CORRECTED)
    proj=unique(root,"two-turn-complete-material-responses.json",FITTED)
    # Keep a single flat directory for the original exact endpoint reader.
    inputs=read_sources(current.parent,current.name,CORRECTED)
    fivetable=calculate(inputs,RHO,None)
    rows=source_prices(root,json.loads(proj.read_bytes()),json.loads(current.read_bytes()),inputs)
    result=dict(physicalTests=rows,schur=fivetable,extended=pulse_bound(rows,fivetable))
    dest=out/"original-source-on-both-closed-meridians.json"
    dest.write_text(json.dumps(result,sort_keys=True,allow_nan=False)+"\n")
    print("ORIGINAL_SOURCE_ON_CLOSED_MERIDIANS",dest.read_text(),hashlib.sha256(dest.read_bytes()).hexdigest(),flush=True)

if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument("root",type=Path);a.add_argument("out",type=Path)
    args=a.parse_args();main(args.root,args.out)
