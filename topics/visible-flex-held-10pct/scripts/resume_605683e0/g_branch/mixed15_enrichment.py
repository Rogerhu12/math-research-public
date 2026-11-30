"""Test 16 extra threefold modes on an unchanged recovered mixed15 M48 physical field."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from mixed15_metric import install_value_projection, reverse_lift
from restore import digest, read


def velocity_packet(flow, pp, point, q, basis):
    B,B1,B2=basis
    n=B.shape[1]
    s=np.array([point])
    frame=flow.frame(s,q*pp(s),B1,B2)
    g=frame["geo"]
    W=frame["V"].copy()
    W[:,:,2]-=np.mean(W[:,:,2],axis=1)[:,None]
    W-=g["s1"]
    base=flow.values(flow.project(W,B),B)
    psi=2*np.pi*np.arange(n)/n
    er=np.stack([np.cos(psi),np.sin(psi),np.zeros(n)],axis=1)
    et=np.stack([-np.sin(psi),np.cos(psi),np.zeros(n)],axis=1)
    components=np.stack([np.sum(W[0]*er,axis=1),np.sum(W[0]*et,axis=1),W[0,:,2]],axis=1)
    spectra=np.fft.rfft(components,axis=0)/n
    factor=2*frame["d"][0]/(g["rho"][0,:,None]**2*flow.profile(s)[0][0]**2)
    k=np.fft.fftfreq(n)*n

    def rate(vector):
        derivative=np.fft.ifft(1j*k[:,None]*np.fft.fft(vector,axis=0),axis=0).real
        return np.fft.fft((factor*derivative).sum(axis=1))/n

    def contribution(j):
        m=3*j
        wr,wt,wz=spectra[m]
        cosine=np.cos(m*psi)[:,None]
        sine=np.sin(m*psi)[:,None]
        value=2*(wr.real*cosine*er-wt.imag*sine*et)
        value[:,2]=2*wz.real*cosine[:,0]
        return value

    return W[0]-base[0],rate,contribution


def greedy(rates, responses, candidates, n_add):
    residual=rates.copy()
    remaining=list(range(len(candidates)))
    chosen=[]
    worst=[]
    for _ in range(n_add):
        after=residual[:,None,:]-responses[:,remaining,:]
        scores=np.max(np.sum(np.abs(after),axis=2),axis=0)
        best=remaining.pop(int(np.argmin(scores)))
        residual-=responses[:,best,:]
        chosen.append(candidates[best])
        worst.append(float(np.max(np.sum(np.abs(residual),axis=1))))
    return chosen,worst


def measure(packet,extra):
    initial,rate,contribution=packet
    tail=initial.copy()
    for j in extra:
        tail-=contribution(j)
    return dict(velocity_linf=float(np.linalg.norm(tail,axis=1).max()),
                speed_metric_rate_l1=float(np.abs(rate(tail)).sum()))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ("archive","work","port48","port64","observations","out"):
        parser.add_argument("--"+name,type=Path,required=True)
    args=parser.parse_args()
    observed=read(args.observations)
    directory=args.archive/"stage-returns/gauge-011-M48-G0.0076696715"
    rec=read(directory/"run.json")
    if observed["source_run"]!=digest(directory/"run.json") or observed["case"]!="lifted48":
        raise ValueError("Expected the measured peaks on this exact M48 field")
    training=[v["s"] for v in observed["components"]]
    validation=[float(x) for x in np.linspace(.165,.265,41)]
    if set(training)&set(validation):
        raise ValueError("Validation and fitting points overlap")
    with TemporaryDirectory() as temp:
        args.peaks=Path(temp)/"requested.json"
        args.peaks.write_text(json.dumps(dict(components=[dict(s=s) for s in training+validation])))
        model,p,pp,orig=reverse_lift(args,rec,args.archive/"accepted",directory)
    install_value_projection(model,p)
    flow=model.flow(p[0])
    basis=flow.basis(2320)
    candidates=list(range(49,97))
    rates=[]
    changes=[]
    for s in training:
        initial,rate,contribution=velocity_packet(flow,pp,s,model.q,basis)
        rates.append(rate(initial))
        changes.append([rate(contribution(j)) for j in candidates])
    selected,history=greedy(np.array(rates),np.array(changes),candidates,16)
    choices=dict(base48=[],contiguous64=list(range(49,65)),selected64=sorted(selected),contiguous96=candidates)
    outcome={}
    for key,points in (("fit",training),("held_out",validation)):
        maximum={name:{"velocity_linf":0.,"speed_metric_rate_l1":0.} for name in choices}
        rows=[]
        for s in points:
            packet=velocity_packet(flow,pp,s,model.q,basis)
            row={}
            for name,extra in choices.items():
                row[name]=measure(packet,extra)
                for statistic,value in row[name].items():
                    maximum[name][statistic]=max(maximum[name][statistic],value)
            rows.append(row)
        outcome[key]=dict(points=points,maximum=maximum,
              selected_below_contiguous_rate_count=sum(r["selected64"]["speed_metric_rate_l1"]<r["contiguous64"]["speed_metric_rate_l1"] for r in rows),
              selected_below_contiguous_velocity_count=sum(r["selected64"]["velocity_linf"]<r["contiguous64"]["velocity_linf"] for r in rows))
    result=dict(case="unchanged_mixed15_M48_field_sparse_velocity_study",source_run=digest(directory/"run.json"),
                original_field=orig,angles=2320,selection_candidates=candidates,chosen_in_order=selected,
                fit_rate_history=history,results=outcome,field_or_metric_changed=False,new_BVP_solved=False)
    args.out.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print(json.dumps(result,allow_nan=False),flush=True)


if __name__=="__main__":
    main()
