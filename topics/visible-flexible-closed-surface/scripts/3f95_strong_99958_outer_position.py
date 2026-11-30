"""Repair the measured outer bridge using only full-length physical basis columns supported there."""
import argparse
import importlib.util
import json
import os
from fractions import Fraction as Q
from pathlib import Path
from types import SimpleNamespace as NS

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"

import numpy as np
from scipy.linalg import cho_factor,cho_solve

ROOT=Path(__file__).resolve().parent
LEFT=Q(.72)


def load(stem):
    spec=importlib.util.spec_from_file_location(stem,ROOT/(stem+".py"))
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def support(n):
    knots=[Q(0)]*5+[Q(q) for q in np.linspace(0.,1.,n+1)]+[Q(1)]*5
    rows=[i for i in range(n-1) if knots[i+3]>=LEFT]
    if not rows or rows!=list(range(rows[0],n-1)):
        raise ArithmeticError("Missing the true clamped exterior column space")
    return np.asarray(rows,dtype=int),knots[rows[0]+3]


class Restricted:
    def __init__(self,F,kernel,smoothing):
        H=kernel.RadialRiesz(F,smoothing)
        self.rows,self.start=support(F.nw)
        self.mode=H.mode;self.factors={}
        worst=0.
        for k,p in H.chol.items():
            L=np.zeros((len(F.W),len(F.W)))
            for j in range(6):
                x=np.arange(len(F.W)-j)
                L[x+j,x]=p[j,:len(x)]
            L=L[self.rows,:]
            A=L@L.T
            chol=cho_factor(A,lower=True,check_finite=False)
            self.factors[k]=chol
            b=np.cos(np.arange(len(self.rows))*.31+.24)
            worst=max(worst,float(np.max(abs(A@cho_solve(chol,b)-b))))
        if worst>2e-7:
            raise ArithmeticError(("Physical exterior principal submatrix inverse failed",worst))
        self.inverse_error=worst

    def inverse(self,G):
        nr=len(self.rows)
        z=np.zeros_like(G)
        for k,p in self.factors.items():
            ids=np.flatnonzero(self.mode==k)
            Y=G[:,self.rows][:,:,ids]
            result=cho_solve(p,Y.transpose(1,0,2).reshape(nr,-1),check_finite=False)
            for q,idx in enumerate(ids):
                z[:,self.rows,idx]=result.reshape(nr,len(G),len(ids))[:,:,q].T
        return z


def score(D,q,ker,ix):
    spec=ker.wall(q)
    j=ix[np.argmax(spec[ix])]
    return float(spec[j]),int(j)


def active(D,q,ix,cap,kernel):
    mid=(q[ix,0]+q[ix,2])/2
    rad=np.hypot((q[ix,0]-q[ix,2])/2,q[ix,1])
    by={}
    for side in (-1,1):
        h=side*mid+rad
        order=np.lexsort((-h,D.bins[ix]))
        keep=order[np.r_[True,np.diff(D.bins[ix][order])!=0]]
        for j in keep[np.argsort(-h[keep])[:cap]]:
            if h[j]>0:
                by[int(ix[j]),side]=float(h[j])
    choices=sorted(by,key=by.get,reverse=True)[:cap]
    if not choices:
        raise ArithmeticError("No signed exterior shape supports")
    J,side=np.array(choices,dtype=int).T
    c,s=kernel.sections(q[J],side)
    return [(int(i),int(v),float(a),float(b)) for i,v,a,b in zip(J,side,c,s)]


def projection(S,D,q,controls):
    if controls.get("kind")=="reference-transplant":
        ans=D.transplant.direction(S,D,controls)
        if S.green.array_sha(ans)!=controls["direction"]:
            raise ArithmeticError("The true reference-transfer direction changed")
        return ans
    kernel=S.kernel
    cuts=[(i,side,float.fromhex(c),float.fromhex(s)) for i,side,c,s in controls["cuts"]]
    w=np.zeros(len(cuts))
    for i,x in controls["dual"]:
        w[i]=float.fromhex(x)
    if np.any(w<0) or abs(w.sum()-1)>2e-11:
        raise ArithmeticError("Invalid exterior dual weights")
    H=Restricted(D.F,kernel,float.fromhex(controls["smoothing"]))
    G,_=kernel.rows(D,q,cuts)
    step=-(float.fromhex(controls["factor"]))*np.tensordot(w,H.inverse(G),axes=1)
    mag=float(abs(step).max())
    if mag>1e-4:
        step*=1e-4/mag
    return step


def choices(S,D,q,limit):
    ker=S.kernel
    ix=np.flatnonzero(D.t>=float(LEFT))
    if len(ix)==0:
        raise ArithmeticError("Empty full marked exterior")
    old,i0=score(D,q,ker,ix)
    current=active(D,q,ix,limit,ker)
    out=[]
    if getattr(D,"reference_difference",None) is not None:
        desc=D.transplant.decomposition(S,D,q,ix)
        S.emit("actual-exterior-reference-mean-and-anisotropy",rings=desc)
        transplant_rows=[]
        for start,width in ((LEFT,Q(1,16)),(Q(13,16),Q(1,32)),(Q(7,8),Q(1,32))):
            for part in ("all","mean","ripple"):
                controls=D.transplant.packet(start,width,part)
                P=D.transplant.direction(S,D,controls)
                controls["direction"]=S.green.array_sha(P)
                dv,du=D.delta(P,ix)
                _,lin,quad=S.legacy.quadratics(D.V[ix],D.U[ix],dv,du)
                rows=[]
                for a in (-.5,.125,.25,.5,.75,1.,1.25):
                    peak=float(ker.wall(q[ix]+a*lin+a*a*quad).max())
                    if peak<old*(1-1e-7):rows.append((peak,a))
                if rows:
                    peak,a=min(rows);out.append((peak,a,controls,P))
                transplant_rows.append(dict(start=str(start),width=str(width),part=part,baseline=old,
                                            best=(min(rows) if rows else None)))
        S.emit("full-outer-frozen-position-transfer-nonlinear-lines",tests=transplant_rows)
    for sm in (.012,.045):
        H=Restricted(D.F,ker,sm)
        cuts=current.copy()
        for j in range(2):
            G,y=ker.rows(D,q,cuts)
            Z=H.inverse(G)
            A=G.reshape(len(G),-1)@Z.reshape(len(G),-1).T
            scale=float(np.median(A.diagonal()[A.diagonal()>0]))
            if not scale>0 or abs(A-A.T).max()>2e-8*max(A.diagonal()):
                raise ArithmeticError("Exterior Green matrix did not retain its true adjoint")
            A=(A+A.T)/(2*scale)
            new=None
            for trust in (1.,12.,96.):
                w,info=ker.pairwise_simplex(A,y/old,trust)
                factor=trust*old/scale
                P=-factor*np.tensordot(w,Z,axes=1)
                mag=float(np.max(abs(P)))
                if mag>1e-4:
                    P*=1e-4/mag
                dv,du=D.delta(P,ix)
                _,lin,quad=S.legacy.quadratics(D.V[ix],D.U[ix],dv,du)
                favorable=[]
                for a in (1./64,1./16,.25,.5,.8,1.,1.4,2.):
                    q1=q[ix]+a*lin+a*a*quad
                    wall=ker.wall(q1)
                    peak=float(wall.max())
                    if peak<old*(1-1e-7):
                        favorable.append((peak,a))
                if not favorable:
                    continue
                peak,a=min(favorable)
                packet=dict(smoothing=sm.hex(),factor=float(factor).hex(),cuts=[[i,e,c.hex(),z.hex()] for i,e,c,z in cuts],
                            dual=[[int(l),float(w[l]).hex()] for l in np.flatnonzero(w)],direction=S.green.array_sha(P))
                out.append((peak,a,packet,P))
                if new is None or peak<new[0]:
                    new=(peak,q[ix]+a*lin+a*a*quad)
            if j==0 and new is not None:
                qproxy=q.copy()
                qproxy[ix]=new[1]
                cuts.extend(active(D,qproxy,ix,max(18,limit//2),ker))
    return sorted(out,key=lambda row:row[0]),(old,i0),ix


def fixture(S):
    F=NS(nw=32,L=1.23,cap=1.,br=S.module("3f95_short_bridge"),desc=[(0,0),(2,0),(0,3),(1,3),(2,3)])
    F.W=np.zeros((31,5))
    D=object.__new__(S.legacy.Observer);D.F=F
    M,N=41,23;t,u=np.meshgrid(np.linspace(0.,1.,M),(np.arange(N)+.31)*np.pi/(3*N),indexing="ij")
    D.t=t.ravel();D.ph=u.ravel();D.u=D.ph
    D.bounds=np.array([0,len(D.t)]);D.bins=(D.t*100).astype(int)*40+(D.ph*20).astype(int)
    D.J=np.tile([1.,0.,0.,1.],(len(D.t),1))
    D.lo=np.clip(np.searchsorted(np.linspace(0.,1.,F.nw+1),D.t,side="right")-4,0,len(F.W)-6)
    ids=D.lo[:,None]+np.arange(6)
    D.r=np.take_along_axis(F.br.radial(D.t,F.nw,0),ids,axis=1)
    D.dr=np.take_along_axis(F.br.radial(D.t,F.nw,1)/F.L,ids,axis=1)
    true=np.zeros_like(F.W);row,start=support(F.nw);true[row[1],1]=.00007;true[row[2],4]=-.000024
    D.V,D.U=D.delta(true)
    D.V[:,2]+=1;D.U[:,1]+=1
    q=S.legacy.components(D.V,D.U)
    proposals,old,ix=choices(S,D,q,34)
    if not proposals:
        raise ArithmeticError("No physical exterior witness on the analytic cylinder")
    peak,a,packet,P=proposals[0]
    restored=projection(S,D,q,packet)
    if S.green.array_sha(restored)!=packet["direction"] or np.any(P[:row[0]]):
        raise ArithmeticError("The exact support or physical direction replay changed")
    dv,du=D.delta(a*P)
    left=D.t<float(start)
    if np.any(dv[left]) or np.any(du[left]):
        raise ArithmeticError("Exterior position touched the protected cylinder")
    real,_=score(D,S.legacy.components(D.V+dv,D.U+du),S.kernel,ix)
    if abs(real-peak)>2e-12 or real>=old[0]:
        raise ArithmeticError("Mismatch of the actual nonlinear exterior field")
    return dict(previous=old[0],actual=real,first_exact_support=str(start),direction=packet["direction"],
                frozen_inner_derivatives_zero=True,true_reference_transfer=load("3f95_strong_99958_reference_transplant").fixture(S))


def run(o):
    S=load("3f95_strong_99958_sobolev_continuation")
    if o.fixture:
        print(json.dumps(dict(stage="full-position-exterior-scientific-fixture",**fixture(S))),flush=True)
        return
    if not o.manifest or not o.work:
        raise ValueError("Need the selected whole physical manifest and a new output directory")
    entry=load("3f95_strong_99958_whole_manifest")
    data=json.loads(o.manifest.read_text());files=entry.checked(data)
    if not files.get("background"):
        raise ValueError("This continuation needs the actual new full-bridge position")
    inp=NS(**{k:Path(v) for k,v in files.items()},work=o.work,
           nest_parent=Path(data["exact_nest_parent"]) if data["exact_nest_parent"] else None)
    inp.work.mkdir(parents=True,exist_ok=False)
    inp.rational_bounds=S.nest.validate(inp.physical,inp.nest_parent,1.23)
    S.full.install_quadrature(S.prod.step)
    F=S.actual_field(inp);D=S.prod.independent_observer(F)
    D.transplant=load("3f95_strong_99958_reference_transplant")
    sources=D.transplant.prepare(S,D)
    S.emit("actual-outer-two-positions-compared-at-six-complete-jets",**sources)
    meter=S.prod.step.PhysicalTrials(F,NS(radial_degree=4,energy_angles=379,energy_modes=S.prod.step.shape.DEFAULT_MODES,
             marker_angles=91,momenta=(0.,.22,-.22),minimum_violation=7.5e-7,mark_limit=4))
    W=F.W.copy();accepted=[];selected=inp.physical
    for step in range(o.steps):
        q=S.legacy.components(D.V,D.U)
        common,_=D.scores(q)
        D.outer_current_coefficients=W
        proposals,base,ix=choices(S,D,q,o.active)
        current,_=meter.prepare(W);success=False
        max_all=max(common)
        margin=S.nest.spectral_roundoff(D,inp.rational_bounds,max_all)
        S.emit("outer-measured-real-collar-profile",level=step+1,selected=S.digest(selected),tail=base[0],
               t=float(D.t[base[1]]),u=float(D.u[base[1]]),all=common,descents=len(proposals),rational_margin=margin)
        for trial,(peak,a,packet,P) in enumerate(proposals[:5],1):
            C=W+a*P
            now=meter.trial_values(C)
            if peak+2*margin>=base[0] or not meter.allowed(now,current):
                continue
            dv,du=D.delta(C-F.W)
            V,U=D.V0+dv,D.U0+du
            allq=S.legacy.components(V,U)
            newcommon,_=D.scores(allq);outer,site=score(D,allq,S.kernel,ix)
            if outer+2*margin>=base[0] or max(newcommon)>max_all+1e-15 or newcommon[0]>common[0]+1e-15:
                continue
            xp=inp.work/f"tail-{step+1}-{trial}.npz";proof=xp.with_suffix(".json")
            S.full.save_child(F,xp,C,S.digest(selected),S.digest(Path(__file__)),inp.nest_parent,S.nest)
            if not S.certify(inp,xp,proof):
                continue
            R=projection(S,D,q,packet)
            if S.green.array_sha(R)!=packet["direction"] or not np.array_equal(W+a*R,C):
                raise ArithmeticError("The chosen physical exterior update does not replay exactly")
            rec=dict(level=step+1,previous=S.digest(selected),position=S.digest(xp),chart=F.ids[-1],frozen=F.ids[2],
                     frozen_spatial_group=S.digest(inp.background),prior_outer=base[0],actual_outer=outer,
                     all_before=common,all_after=newcommon,tail_peak_site=[float(D.t[site]),float(D.u[site])],
                     alpha=a.hex(),controls=packet,whole_geometry=S.digest(proof),rational_margin=margin)
            S.emit("actual-outer-position-with-own-whole-geometry",**rec)
            rec["geometry_path"]=str(proof.resolve())
            accepted.append(rec);W=C;selected=xp;D.V,D.U=V,U;success=True
            break
        if not success:
            break
    if accepted:
        last=accepted[-1]
        res=dict(data,files=dict(data["files"],physical=str(selected.resolve())),sha256=dict(data["sha256"],physical=S.digest(selected)))
        res.update(parent=S.digest(inp.physical),position=str(selected.resolve()),physical_sha=S.digest(selected),
                   terminal_geometry_path=last["geometry_path"],terminal_whole_geometry=last["whole_geometry"],
                   terminal_common_grid_peak=last["all_after"][0],terminal_accepted_count=len(accepted),accepted_total=len(accepted))
        ref=dict(physical=inp.physical,chart=inp.chart,background=inp.background,nest_parent=inp.nest_parent)
        res["comparison_parent"]={k:(str(v.resolve()) if v else None) for k,v in ref.items()}
        res["comparison_parent_sha256"]={k:(S.digest(v) if v else None) for k,v in ref.items()}
        entry.checked(res)
        (inp.work/"outer-selected.json").write_text(json.dumps(res,indent=2,allow_nan=False)+"\n")
    S.emit("actual-outer-position-result",accepted=len(accepted),field=S.digest(selected),frozen=F.ids[2],chart=F.ids[-1],
           physical=str(selected),qualification="tail-only objective; the entire former physical image below the exact support is retained")
    return accepted


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--manifest",type=Path);p.add_argument("--work",type=Path)
    p.add_argument("--fixture",action="store_true");p.add_argument("--steps",type=int,default=3);p.add_argument("--active",type=int,default=90)
    run(p.parse_args())
