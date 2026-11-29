#!/usr/bin/env python3
"""Test the remaining actual R358 donor as a new physical direction at one fixed toroidal target."""
import argparse
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
from types import SimpleNamespace

for name in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[name]="1"
import numpy as np
from scipy.optimize import linprog

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("torus96",HERE/"3f95_short_toroidal_spectral_96.py")
S=importlib.util.module_from_spec(spec);spec.loader.exec_module(S)
B=S.B
design=B.design
K=tuple(B.KEYS)
sha=B.torus.inc.core.arc.hashfile
EXPECTED={
 "pairs":("37adc59c61a222d9572860cd533021652ee3b4351ba036b1138be3ea77ef969b",
          "3a9f581b9f1cb0f9d06e8bd24e2adf2135385a151ad0464eb47670e85ce1a89d",
          "a3a95dff0770970c2f87d8830fabcf6b3972f9f6c607ed181a446a413a972a28"),
 "turning":("c73093f0903b91a139adc4fb1fba9fe51edfea9184287667c0570e431ce9d0d5",
            "46ea1c2b1f8c9dc40f606759d57357495d2608943b6156a5c6d7876a817384b1",
            "940afcf7f4a9357c4a1196a5f6b1f2394a1e58dafb52520a6b9f5cb4f8b83294")}
# Physical s on the return, measured at unit speed from the original cut.
# Every weight is constant near zero and has a genuine zero two-jet at its end.
WINDOWS=((.015,.103),(.085,.205),(.185,.315),(.245,.315))
ANGLES=(0,3,6)
LAYOUT=tuple((i,k,vertical) for i in range(len(WINDOWS)) for k in ANGLES for vertical in (False,True))
SPACE=(96,39)

def native_table(source,s,u):
    """Genuine (Gamma+s e_z+D) position derivatives in the rotating frame."""
    if not hasattr(source,"_torus_native_rows"):source._torus_native_rows={}
    for q in s:
        key=float(q)
        if key not in source._torus_native_rows:source._torus_native_rows[key]=source.at(key,0).actual
    rows=np.stack([source._torus_native_rows[float(q)] for q in s])
    m=3*np.arange(rows.shape[-1])
    co=np.cos(np.outer(m,u));si=np.sin(np.outer(m,u))
    gamma=source.original.curve(u)
    ans={}
    for a,b in K:
        R,T,Z=rows[:,a,0],rows[:,a,1],rows[:,a,2]
        if b==0:
            r,tt,z=R@co,T@si,Z@co
        elif b==1:
            r,tt,z=-(R*m+T)@si,(T*m+R)@co,-(Z*m)@si
        else:
            r,tt,z=-(R*(m*m+1)+2*T*m)@co,-(T*(m*m+1)+2*R*m)@si,-(Z*m*m)@co
        w=np.stack((r,tt,z),axis=-1)
        if a==0:w+=gamma[b][None]
        if b==0 and a<2:w[:,:,2]+=(s if a==0 else np.ones_like(s))[:,None]
        ans[a,b]=w
    return ans

def window(s,i,a):
    l,h=WINDOWS[i]
    q=np.clip((s-l)/(h-l),0.,1.)
    if a==0:return 1-B.torus.smooth(q)
    if a==1:return -30*q*q*(1-q)**2/(h-l)
    return -60*q*(1-q)*(1-2*q)/(h-l)**2

def angle(u,k,b):
    if b==0:return np.cos(k*u)
    if b==1:return -k*np.sin(k*u)
    return -(k*k)*np.cos(k*u)

def coefficient_grid(space):
    n,m=space
    return (np.unique(np.r_[0.,1.,B.FRACTION,np.arange(n+1)/n,(np.arange(3*n+3)+.5)/(3*n+3)]),
            np.unique(np.r_[0.,np.pi/3,(np.arange(3*m+41)+.271)*np.pi/(3*(3*m+41))]))

class JetView:
    def __init__(self,t,u,j):
        self.t,self.u,self.j=t,u,j
        self.shape=len(t),len(u)
    def jets(self,x,keys):
        return [self.j[k].reshape(-1,3) for k in keys]

class Grid:
    def __init__(self,name,t,u,source,port,x,frozen):
        self.name,self.t,self.u,self.port=name,np.asarray(t),np.asarray(u),port
        self.g=frozen(self.t);frozen.port.modal_cache.clear();self.s=self.t*port.length
        self.active=self.s<max(h for _,h in WINDOWS)
        self.w=[[window(self.s,i,a) for a in range(3)] for i in range(len(WINDOWS))]
        self.q={k:[angle(self.u,k,b) for b in range(3)] for k in ANGLES}
        p={k:[] for k in K};diff={k:[] for k in K}
        for low in range(0,len(self.u),64):
            v=self.u[low:low+64]
            model=design.Field(port,port.d,self.t,v,*SPACE)
            raw={k:h.reshape(len(t),len(v),3) for k,h in zip(K,model.jets(x,K))}
            nt=native_table(source,B.TRUE_CUT+self.s[self.active],v)
            for k in K:
                p[k].append(raw[k])
                diff[k].append(nt[k]-raw[k][self.active])
            port.modal_cache.clear()
        self.p={k:np.concatenate(v,axis=1) for k,v in p.items()}
        self.delta={k:np.concatenate(v,axis=1) for k,v in diff.items()}
        self.ids=np.flatnonzero(self.active)
        self.idx=np.cumsum(self.active)-1
        if np.any(self.t==0):
            self.seam=max(float(np.linalg.norm(v[self.idx[self.t==0]],axis=-1).max()) for v in self.delta.values())
            if self.seam>2e-11:raise ArithmeticError(("Native and fitted left two-jets disagree",self.seam))
        else:self.seam=0.

    def scalar(self,c):
        # Horizontal and vertical projections commute with both physical derivatives.
        shape=(len(self.ids),len(self.u),2)
        z={k:np.zeros(shape) for k in K}
        coeff=c.reshape(len(WINDOWS),len(ANGLES),2)
        for a,b in K:
            radial=np.stack([w[a][self.ids] for w in self.w],axis=1)
            angular=np.stack([self.q[k][b] for k in ANGLES])
            z[a,b]=np.einsum("ri,ikv,ku->ruv",radial,coeff,angular,optimize=True)
        return z

    def actual(self,c,keys=K):
        z=self.scalar(c);out={}
        for a,b in keys:
            h=self.p[a,b].copy()
            for i in range(a+1):
                for j in range(b+1):
                    mult=math.comb(a,i)*math.comb(b,j)*z[i,j]
                    q=self.delta[a-i,b-j]
                    h[self.ids,:,:2]+=mult[:,:,0,None]*q[:,:,:2]
                    h[self.ids,:,2]+=mult[:,:,1]*q[:,:,2]
            out[a,b]=h
        return out

    def observe(self,c):
        row=B.torus.observe_field(self.port,JetView(self.t,self.u,self.actual(c)),None,self.g,.115)
        return dict(gram=row["gram"],peak=row["peak"],K=row["k"],W=row["support"],area=row["area"],
            norm=row["norm"],mixed=row["mixed"],minimum_offset_radius=row["minimum_offset_radius"],
            violation=max(row["geometry_violations"].values()),target=design.arrsha(self.g))

    def site_derivative(self,a,b,ii,jj):
        # Exact Jacobian of the position-based linear family, restricted to selected sites.
        out=np.zeros((len(ii),3,len(LAYOUT)))
        use=self.active[ii]
        ri,ui=ii[use],jj[use]
        for n,(w,m,vertical) in enumerate(LAYOUT):
            cols=slice(2,3) if vertical else slice(0,2)
            for i in range(a+1):
                for j in range(b+1):
                    y=(math.comb(a,i)*math.comb(b,j)*self.w[w][i][ri]*self.q[m][j][ui])
                    out[use,cols,n]+=y[:,None]*self.delta[a-i,b-j][self.idx[ri],ui,cols]
        return out

    def cuts(self,c,unit,top):
        d=self.actual(c,((1,0),(0,1)))
        tables=S.spectral.spectral(d[1,0],d[0,1],self.g)
        rows=[];levels=[]
        for val,p,q in tables:
            which=np.argpartition(val.ravel(),-min(top,val.size))[-min(top,val.size):]
            # Keep a representative extremum from every material latitude.
            ir=np.arange(len(self.t));ju=np.argmax(val,axis=1)
            which=np.unique(np.r_[which,np.ravel_multi_index((ir,ju),val.shape)])
            i,j=np.unravel_index(which,val.shape)
            v=self.site_derivative(1,0,i,j)
            u=self.site_derivative(0,1,i,j)
            rows.append((np.einsum("nc,ncp->np",p[i,j],v)+np.einsum("nc,ncp->np",q[i,j],u))/unit)
            levels.append(val[i,j]/unit)
        return np.vstack(rows),np.concatenate(levels)

def compact_source(source,port,frozen):
    fs=source.at(B.TRUE_CUT,0).raw
    s=np.unique(np.r_[np.linspace(0.,.315,65),np.asarray(WINDOWS).ravel()])
    z=frozen(s/port.length);mu=math.sqrt(fs.mu2)
    f=fs.f*np.cosh(mu*s)+fs.p*np.sinh(mu*s)/mu
    return dict(cut=B.TRUE_CUT,physical_s_upper=float(s[-1]),end_of_original=float(source.end),
        source_range=[B.TRUE_CUT,float(B.TRUE_CUT+s[-1])],angular_chart="u unchanged; same rotating cylindrical basis",
        material_clock="native_sigma=literal_cut+physical_s; d_sigma/ds=1, d2_sigma/ds2=0",
        axis_transform="identity; same XYZ origin, no extra z or radial shift",
        max_relative_donor_E_to_frozen_E=float(np.max(abs(1/z[:,0]-1))),
        max_relative_donor_G_to_frozen_G=float(np.max(abs(f*f/z[:,1]-1))),samples=len(s),
        donor_target_values_at_knots=[[float(v),1.,float(f0*f0),float(a),float(b)] for v,f0,(a,b) in zip(s,f,z) if v in np.asarray(WINDOWS).ravel()])

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ("manifest","data","base-work","spectral-work","out"):
        parser.add_argument("--"+name,type=Path,required=True)
    parser.add_argument("--kind",required=True,choices=tuple(EXPECTED))
    parser.add_argument("--allow-rebound-parent",action="store_true")
    parser.add_argument("--rounds",type=int,default=10)
    parser.add_argument("--top",type=int,default=96)
    o=parser.parse_args()
    o.out.mkdir(parents=True,exist_ok=False)
    rr=json.loads((o.spectral_work/"actual-torus-spectral-96.json").read_text())
    identity=rr["target"],rr["child"],rr["child_coefficient"]
    exact=identity==EXPECTED[o.kind]
    if not rr["all_five_geometry_and_decrease"] or (not exact and not o.allow_rebound_parent):
        raise ArithmeticError(("Different parent or did not pass five actual grids",identity))
    archive=[p for p in (o.spectral_work/"spectral-96").glob("step-*.npz") if sha(p)==rr["child"]]
    if len(archive)!=1:raise ValueError("Cannot find unique accepted 96 field")
    with np.load(archive[0],allow_pickle=False) as q:
        x=q["x"].copy();shape=q["shape"].copy()
        if tuple(q["space"])!=SPACE or str(q["target_sha"])!=rr["target"] or design.arrsha(x)!=rr["child_coefficient"]:
            raise ArithmeticError("Actual 96 archive differs from its receipt")
    metric=o.base_work/"complete-frozen-metric.npz"
    if sha(metric)!=rr["target_packet"]:raise ValueError("Numerical frozen packet changed")
    with np.load(metric,allow_pickle=False) as q:
        info=json.loads(str(q["definition"]));ref=q["x"].copy();refshape=q["shape"].copy()
        refspace=tuple(map(int,q["space"]));selected=str(q["selected_design_field"])
    source=B.torus.inc.IncomingCuts(o.manifest,o.data)
    if source.original.payload_sha!=B.DONOR or source.end<B.TRUE_CUT+max(t[1] for t in WINDOWS):
        raise ValueError("Require the canonical native positive-length remainder")
    o.decay,o.threshold,o.reach=info["rate"],info["threshold"],.115
    donor=source.at(B.TRUE_CUT,0)
    port=B.Modal(donor,o,shape,{})
    refport=B.Modal(donor,o,refshape,{})
    frozen=B.Frozen(refport,refspace,ref,selected,o.out)
    if frozen.identity!=rr["target"] or frozen.packet["sha"]!=rr["target_packet"]:
        raise ValueError("The entire frozen radial function failed to reproduce")
    actual_s=np.array([B.TRUE_CUT,B.TRUE_CUT+.05637,B.TRUE_CUT+.17543,B.TRUE_CUT+.29111])
    actual_u=np.array([0.,.103,.772,.93,1.031,1.8])
    vals=native_table(source,actual_s,actual_u)
    original=np.stack([source.at(v,0).left(actual_u) for v in actual_s])
    err=[float(abs(vals[a,b]-original[:,a,b]).max()) for a,b in K]
    if max(err)>2e-11:raise ArithmeticError(("Actual native jets failed the independent physical oracle",err))
    common=B.common_grid(port)
    wide,_,angles=B.torus.grid(139,631,port,True)
    lines=(o.spectral_work/"spectral-96"/"accepted.jsonl").read_text().splitlines()
    final=next(json.loads(line) for line in reversed(lines) if json.loads(line)["field_sha"]==rr["child"])
    rings={.045906474820143886,.16101438848920863}
    rings.update(row["at"][0] for row in rr["comparison"]["independent_full_circle"][:2])
    rings.update([final["common"]["peak"][0],final["training"]["peak"][0]])
    dense_n=rr["comparison"]["dense_matched_circles"][2]["angular"]
    sets=[("parent_training",*coefficient_grid((48,27))),("child_training",*coefficient_grid(SPACE)),
        ("original_common",*common),("independent_full_circle",wide,angles),
        ("dense_matched_circles",np.array(sorted(rings)),2*np.pi*np.arange(dense_n)/(3*dense_n))]
    grids=[Grid(k,t,u,source,port,x,frozen) for k,t,u in sets]
    c=np.zeros(len(LAYOUT));original=[g.observe(c) for g in grids];current=original
    for g,v in zip(grids,original):
        expected=rr["comparison"][g.name][2]
        if abs(v["gram"]-expected["gram"])>2e-12 or v["violation"]>0:
            raise ArithmeticError(("Parent observer did not reproduce",g.name,v,expected))
    cfg=compact_source(source,port,frozen)
    B.emit("real_torus_native_atom_parent",kind=o.kind,history_match=exact,identity=identity,
        donor=source.original.payload_sha,analytic_position_oracle_error=err,base_observations=original,
        maximum_six_seam_discrepancy=max(g.seam for g in grids),native_material=cfg,windows=WINDOWS,
        degrees=len(LAYOUT),basis="horizontal and vertical projections times cos(0u),cos(3u),cos(6u) of the displaced full native minus fitted 96 parent")
    accepted=0
    history=[]
    for it in range(o.rounds):
        matrices=[g.cuts(c,v["gram"],o.top) for g,v in zip(grids,current)]
        A=np.vstack([a for a,b in matrices]);z=np.concatenate([b for a,b in matrices])
        candidate=None
        for radius in (.35,.10,.025,.006):
            limits=[(-radius,radius)]*len(c)+[(0,1.000001)]
            lp=linprog(np.r_[np.zeros(len(c)),1.],A_ub=np.c_[A,-np.ones(len(A))],
                       b_ub=-z,bounds=limits,method="highs")
            if not lp.success:continue
            for fac in (1.,.5,.25,.125,.0625,.03125,.015625):
                q=c+fac*lp.x[:-1]
                trial=[g.observe(q) for g in grids]
                if all(v["violation"]==0 and v["gram"]<old["gram"]*(1-3e-10) for v,old in zip(trial,current)):
                    candidate=q,trial,fac,radius
                    break
            if candidate:break
        if candidate is None:break
        c,current,fac,radius=candidate;accepted+=1
        history.append([x["gram"] for x in current])
        B.emit("true_native_atom_accepted",step=accepted,coefficient=design.arrsha(c),
               infinity_norm=float(np.max(abs(c))),five=current,factor=fac,radius=radius)
    heldt=np.unique(np.r_[0.,1.,np.linspace(0.,.225,122),(.533+np.arange(97))/97])
    heldu=np.unique(np.r_[0.,np.pi/3,(np.arange(233)+.417)*np.pi/(3*233)])
    unseen=Grid("holdout",heldt,heldu,source,port,x,frozen)
    hold=[unseen.observe(np.zeros_like(c)),unseen.observe(c)]
    pos=unseen.actual(c,((0,0),))[0,0]-unseen.p[0,0]
    displacement=float(np.max(np.linalg.norm(pos,axis=2)))
    output=design.save_field(o.out,"native-atom-field",x=x,atoms=c,space=SPACE,shape=shape,
        windows=np.asarray(WINDOWS),angles=np.asarray(ANGLES),target_sha=frozen.identity,parent_sha=rr["child"],
        formula="parent96+projected_harmonic_windows*(native_at_cut_plus_s-parent96)")
    rec=dict(kind=o.kind,historical_match=exact,source=sha(Path(__file__)),parent=identity,
        native_source=source.original.payload_sha,target_packet=sha(metric),extended_field=output["sha"],
        atom_sha=design.arrsha(c),atom_coordinates=c.tolist(),observations=current,old=original,accepted=accepted,
        history=history,holdout=hold,physical_displacement_sample=displacement,native_material=cfg,
        native_oracle_error=err,maximum_seam_check=max(g.seam for g in grids),
        five_strict=accepted>0 and displacement>0 and all(v["gram"]<old["gram"] for v,old in zip(current,original)),
        unseen_strict=accepted>0 and hold[1]["gram"]<hold[0]["gram"] and hold[1]["violation"]==0)
    file=o.out/"native-atom-result.json";file.write_bytes(B.canonical(rec)+b"\n")
    B.emit("true_torus_native_atom_result",receipt=sha(file),**rec)
if __name__=="__main__":main()
