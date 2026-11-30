"""Recover the accepted f09b spacetime exchange fields from authentic compact controls."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("exchange",HERE/"3f95_strong_temporal_exchange_continuation.py")
X=importlib.util.module_from_spec(sp);sp.loader.exec_module(X)
T,C,P=X.T,X.C,X.P


def accepted(path,baseline,expected):
    history=list(baseline);steps=[];ends=[]
    for line in path.read_text().splitlines():
        at=line.find("{")
        if at<0:continue
        try:r=json.loads(line[at:])
        except ValueError:continue
        if not isinstance(r,dict):continue
        kind=r.get("stage")
        if kind not in ("accepted-f7-true-coupled-spacetime-position","actual-f7-exchange-terminal"):continue
        if r["metric"]!=X.METRIC or r["complete_metric"]!=X.COMPLETE:raise ValueError("Authentic log belongs to a different material problem")
        if kind=="actual-f7-exchange-terminal":
            if r["position_groups"]!=history:raise ValueError("Terminal log has missing physical levels")
            ends.append(r);continue
        if ends or r["step"]!=len(steps)+1:raise ValueError("Unexpected physical ancestry")
        history.append(r["physical_increment"]);steps.append(r)
        if r["position_groups"]!=history or r["exchange"] not in (0,1,2):raise ValueError("Different group membership or control")
        if list(r["space"]) not in ([96,32,16],[128,40,21]):raise ValueError("Unexpected spatial/temporal trial space")
        if len(r["before"])!=4 or len(r["after"])!=4:raise ValueError("Missing physical observer")
    if len(ends)!=1 or history[-1]!=expected:
        raise ValueError(("Missing authenticated actual terminal",history[-1],expected))
    return steps


def proposal(data,obs,record):
    initial=[g.scan() for g in obs]
    if max(abs(z[0][0]-val) for z,val in zip(initial,record["before"],strict=True))>2e-12:
        raise ArithmeticError("The four restored parent grids differ")
    rows,seen=zip(*X.selected([q[2] for q in initial],160))
    rows,seen=list(rows),set(seen)
    n,m,bands=record["space"]
    for it in range(record["exchange"]+1):
        solver=P.Green(rows,n,m,data.L,bands)
        rates=(2.,12.) if it==0 else (6.,34.)
        if it==record["exchange"]:
            if record["tau"] not in rates:raise ValueError("Unrecorded trust parameter")
            d,_=solver.propose(record["tau"])
            return d
        # Only the two unit proposals determine the next exchange. All
        # rejected line-search amplitudes and unused exchanges can be skipped.
        probes=[]
        for tau in rates:
            d,_=solver.propose(tau)
            val=max(g.scan(d,(1.,),need_rows=False)[0][0] for g in obs)
            probes.append((val,d))
        picked=min(probes,key=lambda z:z[0])[1]
        tables=[g.scan(picked,(1.,),cut=1.)[2] for g in obs]
        added=0
        for row,key in X.selected(tables,120):
            if key in seen:continue
            rows.append(row);seen.add(key);added+=1
            if added==70:break
        if added==0:raise ArithmeticError("Original active-set exchange did not occur")
    raise RuntimeError("No physical proposal")


def main(o):
    o.work.mkdir(parents=True,exist_ok=False)
    data=T.Actual(None,o.prefix);X.fixed_identity(data,o.prefix)
    old,history=P.load_groups(o.chain_log,o.groups,data)
    old,history=X.replay(data,old,history,X.events(o.original),o.work)
    records=accepted(o.exchange_log,history,o.expect)
    obs=[X.Grid(data,old,monitor) for monitor in X.grids(data,True)]
    for rec in records:
        d=proposal(data,obs,rec)
        alpha=float.fromhex(rec["alpha_hex"])
        if alpha not in (.03125,.0625,.125,.25,.5,.75,1.,1.5,2.):raise ValueError("Unknown physical ray")
        trial=C.scale(d,alpha)
        code=C.save_group(o.work/f"restored-exchange-{rec['step']:02d}.npz",trial)
        if code!=rec["physical_increment"]:
            raise ValueError(("Reconstructed physical increments differ",rec["step"],code,rec["physical_increment"]))
        check=[g.m.sweep(old,d,(alpha,))[alpha]["peak"] for g in obs]
        if max(abs(v-w) for v,w in zip(check,rec["after"],strict=True))>2e-12:
            raise ArithmeticError("Independent nonlinear observer differs on the restored shape")
        old.append(trial);history.append(code)
        for g in obs:g.append(trial)
        T.emit("recovered-actual-f09b-spacetime-support-exchange",step=rec["step"],group=code,
               real_grids=check,selected_exchange=rec["exchange"],source_alpha=rec["alpha_hex"])
    if history[-1]!=o.expect:raise ValueError("Different terminal position")
    T.emit("recovered-full-physical-f09b-parent-for-phase-Jacobians",position_groups=history,metric=X.COMPLETE)


def fixture():
    class F:
        def __init__(self,rows):self.rows=rows
        def read_text(self):return "\n".join("2026-11-30Z "+json.dumps(x) for x in self.rows)
    base=list(X.ZERO)+["abc"]
    def record():
        return dict(stage="accepted-f7-true-coupled-spacetime-position",metric=X.METRIC,complete_metric=X.COMPLETE,
                    position_groups=base+["def"],physical_increment="def",step=1,exchange=2,space=[128,40,21],before=[1]*4,after=[.9]*4)
    end=dict(stage="actual-f7-exchange-terminal",metric=X.METRIC,complete_metric=X.COMPLETE,position_groups=base+["def"])
    assert len(accepted(F([record(),end]),base,"def"))==1
    rejected=0
    for records,terminal in (([record()],"def"),([record(),end],"different"),([dict(record(),physical_increment="different"),end],"def")):
        try:accepted(F(records),base,terminal)
        except ValueError:rejected+=1
    if rejected!=3:raise ArithmeticError("Incomplete, tampered or foreign history accepted")
    T.emit("compact-temporal-exchange-history-fixture",histories_rejected=rejected)


if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("--fixture",action="store_true")
    for x in ("original","prefix","chain-log","groups","exchange-log","work"):a.add_argument("--"+x,type=Path)
    a.add_argument("--expect")
    o=a.parse_args()
    if o.fixture:fixture()
    elif all((o.original,o.prefix,o.chain_log,o.groups,o.exchange_log,o.work,o.expect)):main(o)
    else:a.error("Supply both authentic logs, the matching initial three fields, and the actual exchange terminal SHA")
