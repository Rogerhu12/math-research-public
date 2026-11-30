"""Recover every selected physical neighbor before interpolating the high-variance phase intervals."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("whole_blend",HERE/"3f95_short_nonruled_physical_position_interpolation.py")
B=importlib.util.module_from_spec(spec)
spec.loader.exec_module(B)
N,D,C,S=B.N,B.D,B.C,B.states


def phase_events(path):
    out={}
    for line in path.read_text().splitlines():
        if '"stage": "evaluated_continuous_phase"' not in line:
            continue
        data=json.loads(line[line.index("{"):])
        k=int(round(64*data["t"]/np.pi))
        if data["t"]!=np.linspace(0.,np.pi,65)[k] or k in out:
            raise ArithmeticError("real phase record")
        out[k]=data
    if set(out)!=set(range(65)):
        raise ArithmeticError("incomplete original 65-phase observation")
    return out


def main(args):
    space=N.Fixed(7);seed=D.SEED.build()
    train=D.Grid(seed,space,0);audit=D.Grid(seed,space,2)
    projector=N.H.Project(train.m)
    first=N.original_chain(args.five,train.n)
    extra=S.previous17(args.seventeen,first,train.n)
    events=phase_events(args.sixty_five)
    anchors=B.anchors(args.seventeen,train.n)
    schedule=sorted(set(range(0,65,4))|set(range(20,45)))
    w=B.weight(audit);worst=np.zeros(4);same_count=0;target="original R407 48 native phases"
    prev=None;ends=[];identities=[];recombined_gap=0.
    for k in schedule:
        t=np.linspace(0.,np.pi,65)[k]
        if k%4==0:
            c=N.between(first,t)+N.between(extra,t)
            known=N.sha(c)==events[k]["actual"]
            if not known:raise ArithmeticError(("unchanged 65-phase input identity",k,N.sha(c),events[k]["actual"]))
            recombined_gap=max(recombined_gap,float(np.max(np.abs(c-anchors[k//4]))))
            js,pose=N.read_fields(t,[audit])
        else:
            ev=events[k]
            c=N.between(first,t)+N.between(extra,t)
            if N.sha(c)!=ev["original"]:
                raise ArithmeticError(("17-phase original array",k,N.sha(c),ev["original"]))
            js,pose=N.read_fields(t,[train,audit])
            for method,s,_,_ in ev["steps"]:
                if s:
                    v=S.direction(train,js[0],c,projector,method)
                    c=c+s*(ev["gain"]*(v-c))
            known=N.sha(c)==ev["actual"]
            if not known and not args.allow_recomputed:
                raise ArithmeticError(("65-phase correction array",k,N.sha(c),ev["actual"]))
        P=audit.position(js[-1],c)
        plus,minus,curv=B.true_metrics(P,audit.g)
        gm=float(max(plus.max(),minus.max()));K=float(curv.max())
        old=events[k]["third_child"]
        if abs(gm-old["gram"])>2e-10 or abs(K-old["K"])>1e-6:
            raise ArithmeticError(("independent true endpoint observables",k,gm,K,old))
        ang=np.arctan2(pose["basis"][1][2],pose["basis"][1][1]);center=np.asarray(pose["center"])
        if k in (0,64):ends.append((center,ang))
        identities.append(N.sha(c));same_count+=known
        print(json.dumps(dict(stage="selected_real_position",k=k,sha=N.sha(c),historical_sha=events[k]["actual"],
                              reproduced=known,third_gram=gm,third_K=K)),flush=True)
        if prev is not None:
            k0,L,oldang,oldcenter=prev
            A=L;lp,lm,_=B.true_metrics(L,audit.g);peak=np.zeros(4)
            for i in range(1,args.divisions+1):
                f=i/args.divisions;q=B.interpolate(L,P,oldang,ang,w,f)
                rp,rm,cv=B.true_metrics(q,audit.g)
                bound=B.time_cell(A,q,(ang-oldang)/args.divisions,w,audit.g,lp,lm,rp,rm)
                hold=B.check_grip(audit,q,(1.-f)*oldcenter+f*center,B.arc((1.-f)*oldang+f*ang))
                peak=np.maximum(peak,[max(rp.max(),rm.max()),cv.max(),bound.max(),hold])
                A,lp,lm=q,rp,rm
            worst=np.maximum(worst,peak)
            print(json.dumps(dict(stage="nonuniform_complete_positions",interval=[k0,k],maximum=peak.tolist())),flush=True)
        prev=k,P,ang,center
    (a,ai),(b,af)=ends;gap=ai-af
    held=(.70960-a[1])*np.sin(gap)-2.*.228056473465*np.sin(gap/2)**2+a[2]*np.cos(gap)-b[2]
    print(json.dumps(dict(stage="whole_nonuniform_real_positions",target=target,sha=identities,
        number=len(schedule),historical=same_count,recombined_anchor_gap=recombined_gap,spatial=[len(audit.x),len(audit.y)],subdivision=args.divisions,
        sample_gram=float(worst[0]),sample_K=float(worst[1]),all_time_at_spatial_sites=float(worst[2]),
        grip_jet=float(worst[3]),held=held)),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--five",type=Path,required=True)
    p.add_argument("--seventeen",type=Path,required=True)
    p.add_argument("--sixty-five",type=Path,required=True)
    p.add_argument("--divisions",type=int,default=16)
    p.add_argument("--allow-recomputed",action="store_true")
    main(p.parse_args())
