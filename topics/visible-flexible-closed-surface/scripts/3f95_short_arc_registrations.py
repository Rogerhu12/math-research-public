"""Screen the two D3 registrations of the real donor and the entire R349 cap.

Return the actual right-hand material jets after one rigid rotation and one
material reindexing. Both registrations preserve the same closed cap proof.
Keep these distinct design inputs separate from all fixed-target refinements.
"""
import argparse
import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):os.environ[key]="1"
import numpy as np
HERE=Path(__file__).resolve().parent

def module(stem):
    sp=importlib.util.spec_from_file_location(stem,HERE/(stem+".py"));m=importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m
arc=module("3f95_short_arc_r349")
design,api=arc.design,arc.api
BASE=(1.84,1.015,-.055,.73)

class RegisteredReceiver:
    """Rotate the old entire cap by -delta and use native u+delta.

    Vectors returned by the native source are Cartesian jets expressed in
    the cylindrical basis at the evaluation angle. Its basis at u+delta is
    taken into that at u by the same fixed rotation, so no component matrix
    remains in these arrays. Use a plain Setup for native_entrance's own
    separate six-jet check so it cannot apply the shift twice.
    """
    def __init__(self,raw,half_turn):
        self.__dict__.update(raw.__dict__)
        self.delta=np.arccos(api.joint.LD(-1))/3 if half_turn else api.joint.LD(0)
    def source(self):
        obj=api.Setup.__new__(api.Setup);obj.__dict__.update(self.__dict__)
        return obj
    def native_entrance(self,u):
        return self.source().native_entrance(np.asarray(u,dtype=api.joint.LD)+self.delta)
    def point(self,s,u):
        return self.source().point(s,np.asarray(u,dtype=api.joint.LD)+self.delta)


def registered(ports,half_turn):
    other=copy.copy(ports)
    other.raw=RegisteredReceiver(ports.raw,half_turn)
    other.native_tables={}
    return other


def cut_data(ports,early):
    if early is None:
        cert=design.retained(ports,[1.84])[1.84]
        out={}
        for l in (.985,1.015,1.045):
            for h in (-.225,-.175,-.125,-.085,-.055):
                c=design.cap_bounds(cert,(1.84,l,h,1.))
                if c["cap_norm_gate"]:out[1.84,l,h]=c
        return out
    rec=json.loads(early.read_text())
    if rec["schema"]!="native-R21-pre-common-complete-early-cap-geometry-v1" or rec["input_sha"]!=api.joint.ad.base.DATA_SHA:
        raise ValueError("Different actual earlier-cap certificate")
    out={}
    for q in rec["rows"]:
        if not q["pass"]:continue
        out[q["cut"],q["scale"],q["height"]]=dict(retained_norm_upper=q["whole_norm"],
            retained_mixed_upper=q["whole_mixed"],retained_W_lower=q["whole_W"],
            retained_z_lower=q["whole_z"],retained_arm_height_gap=q["whole_z"]-.463,
            retained_original_K=q["whole_K"],complete_retained_proof=True,cap_norm_gate=True)
    return out


def verify_ports(ports,d):
    u=np.linspace(0,np.pi/3,89);t=np.array([0.,1.])
    fld=design.Field(ports,d,t,u,4,2,False)
    direct=copy.copy(ports.raw);direct.scale=d[1];direct.height=d[2]
    expected=direct.point(d[0],u)
    left=ports.left(u)
    errs=[]
    for key,Z,other in zip(api.KEYS,fld.jets(None,api.KEYS),expected):
        Y=Z.reshape(2,len(u),3)
        errs.append([float(np.linalg.norm(Y[0]-left[key],axis=1).max()),
                     float(np.linalg.norm(Y[1]-other,axis=1).max())])
    if np.max(errs)>2e-9:raise ArithmeticError("Native phase or radial jet convention differs")
    return errs


def native_nine(ports,d):
    """Compare all nine physical vectors with a separately rotated old chart.

    Its six direct jets come from CommonCutSource.point. The three higher
    slots use fourth-order angular differences of those physical vectors,
    after expressing their two displaced bases in the center basis. Two
    step sizes and extrapolation quantify this diagnostic's numerical error.
    """
    end,scale,shift,_=d
    u=np.linspace(0,np.pi/3,45)
    delta=ports.raw.delta
    src=ports.raw.source();src.scale=scale;src.height=shift
    def rotate(v,angle):
        co,si=np.cos(angle),np.sin(angle)
        a=np.empty_like(v)
        a[...,0]=co*v[...,0]-si*v[...,1]
        a[...,1]=si*v[...,0]+co*v[...,1]
        a[...,2]=v[...,2]
        return a
    def at(off):
        v=np.asarray(u,dtype=api.joint.LD)+off+delta
        q=src.point(end,v)
        # Explicit original-world conversion, ambient -delta rotation and
        # final return to the unshifted frame at this center angle u.
        return rotate(rotate(rotate(q,v),-delta),-u)
    zero=at(0.)
    E=ports.right(end,scale,shift,u)
    errors={str(k):float(np.linalg.norm(E[k]-q,axis=1).max()) for k,q in zip(api.KEYS,zero)}
    def high(h):
        m2,m1,p1,p2=[at(x*h) for x in (-2,-1,1,2)]
        d1=(m2-8*m1+8*p1-p2)/(12*h)
        d2=(-p2+16*p1-30*zero+16*m1-m2)/(12*h*h)
        return {(1,2):d1[4],(2,1):d1[3],(2,2):d2[3]}
    h1=high(.0012);h2=high(.0006)
    convergence={}
    for key in h2:
        q=(16*h2[key]-h1[key])/15
        err=float(np.linalg.norm(q-E[key],axis=1).max())
        ref=float(np.linalg.norm(E[key],axis=1).max())
        errors[str(key)]=err
        convergence[str(key)]=float(np.linalg.norm(h2[key]-h1[key],axis=1).max())
        if err>3e-5*(1+ref):raise ArithmeticError(f"Registered native high derivative {key}: {err} versus scale {ref}")
    if max(errors[str(k)] for k in api.KEYS)>1e-9:raise ArithmeticError("Registered literal original six jets")
    return dict(errors=errors,two_step_change=convergence,approximate_only=["(1, 2)","(2, 1)","(2, 2)"])


def run(o):
    o.work.mkdir(parents=True,exist_ok=True)
    dpath=o.data or o.work/"m12-prefix-data.npz.gz"
    if not dpath.exists():
        recover=module("2ecf-r262-four-field-reconstruction")
        recover.fetch_blob(recover.PREFIX_BLOB,3112330,recover.PREFIX_SHA,dpath)
    ports=arc.ArcPorts(o.manifest,dpath)
    if ports.payload_sha!="eb08b027b0d8f09e4a57ee5a31986a8a41757980844e019daebac9d10f7c2a36":
        raise ValueError("Different complete incoming finite donor")
    caps=cut_data(ports,o.early)
    u=np.linspace(0,np.pi/3,53);t=np.unique(np.r_[np.linspace(0,1,37),.007,.021,.979,.993])
    rows=[];checks=[];right_checks=[]
    for flip in (0,1):
        cfg=registered(ports,flip)
        for key in sorted(caps):
            end,scale,shift=key
            right_checks.append(dict(registration=flip,cut=end,scale=scale,height=shift,
                                    **native_nine(cfg,(*key,1.))))
            for L in (.34,.44,.54,.65,.73,.83,.95,1.08,1.24):
                d=tuple((*key,L));cap=dict(caps[key],L=L)
                fld=design.Field(cfg,d,t,u,4,2,False)
                g=design.mean_metric(fld,None)
                obs=design.observe(fld,None,g,cap)
                viol=(max(obs["k"]-8.53,0.)+max(.13-obs["support"],0.)+
                    max(obs["norm"]-1.8795,0.)+max(obs["mixed"]-3.759,0.))
                score=design.score(obs,cap)+2*viol
                rows.append(dict(registration_half_sector=flip,design=d,observed=obs,score=score))
        best=min((q for q in rows if q["registration_half_sector"]==flip),key=lambda x:x["score"])
        d=best["design"]
        vx=verify_ports(cfg,d)
        checks.append(dict(registration=flip,design=d,native_sixjet=vx,max_error=float(np.max(vx))))
        Z=cfg.right(d[0],d[1],d[2],np.array([0.,np.pi/3]))
        P=cfg.left(np.array([0.,np.pi/3]))[0,0]
        print(json.dumps(dict(stage="receiver_axes",registration=flip,d=d,
              donor_radii=P[:,0].tolist(),receiver_radii=Z[0,0,:,0].tolist(),
              donor_height=P[:,2].tolist(),receiver_height=Z[0,0,:,2].tolist())),flush=True)
    for cut in sorted(set(k[0] for k in caps)):
        for flip in (0,1):
            group=[q for q in rows if q["design"][0]==cut and q["registration_half_sector"]==flip]
            q=min(group,key=lambda a:a["score"])
            print(json.dumps(dict(stage="best_at_cut",**q)),flush=True)
    for q in rows:
        if tuple(q["design"])==BASE:print(json.dumps(dict(stage="same_historical_placement",**q)),flush=True)
    result=dict(schema="whole-cap-two-D3-registrations-screen-v1",donor_sha=ports.payload_sha,
        early_sha=None if o.early is None else arc.hashfile(o.early),source_sha=arc.hashfile(Path(__file__)),
        checks=checks,all_nine_native_checks=right_checks,rows=rows)
    with o.out.open("x") as f:json.dump(result,f);f.write("\n")
    print(json.dumps(dict(stage="actual_screen",rows=len(rows),checks=checks,unique_nine_tables=len(right_checks),\n        max_nine_comparison={k:max(q["errors"][k] for q in right_checks) for k in right_checks[0]["errors"]})),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--work",type=Path,required=True);p.add_argument("--manifest",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True);p.add_argument("--early",type=Path);p.add_argument("--data",type=Path)
    run(p.parse_args())
