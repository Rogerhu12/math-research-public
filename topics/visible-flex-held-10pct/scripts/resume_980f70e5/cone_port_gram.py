"""Read each actual truncated angular port's three physical Gram entries without radial interpolation."""
import argparse
import json
from pathlib import Path
import numpy as np
from arc_port_jet import evaluate,sha
from project_inner_cone_port import parameters


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ("port","raw","fixed","physical","out"):p.add_argument("--"+key,type=Path,required=True)
    p.add_argument("--orders",type=int,nargs="+",default=[175,387]);p.add_argument("--quarter",type=int,default=2048)
    a=p.parse_args()
    meta=json.loads(a.port.with_suffix(".json").read_bytes())
    assert sha(a.port)==meta["arrays"] and sha(a.raw)==meta["raw"] and sha(a.fixed)==meta["fixed"] and sha(a.physical)==meta["physical"]
    with np.load(a.port) as f:odd,even,co,s=f["odd"],f["even"],f["jets"],f["inner_end"].item()
    d,R,W,rad,warp=parameters(a.raw,a.fixed,a.physical,s)
    r,rs,_=[float(v.mid) for v in rad];e,ep,_=map(float,warp);hp=abs(rs)*np.sqrt(1+W*W)
    t=np.arange(a.quarter+1)*np.pi/(2*a.quarter);p1=1-e*np.cos(2*t);ps=-ep*np.sin(2*t)/2
    results=[]
    for cut in a.orders:
        assert cut%2==1 and cut<=odd[-1]
        o=odd[odd<=cut];v=even[even<=cut+1];n=len(odd)
        def projected(row):return np.r_[row[:len(o)],row[n:n+len(o)],row[2*n:2*n+1+len(v)]]
        V=evaluate(projected(co[1]),o,v,t,0);T=evaluate(projected(co[0]),o,v,t,1)
        X=(V-(ps/p1)[:,None]*T)/hp;Y=T/(r*p1[:,None])
        aa=(X*X).sum(-1)-1;bb=(X*Y).sum(-1);cc=(Y*Y).sum(-1)-1
        err=abs((aa+cc)/2)+np.hypot((aa-cc)/2,bb)
        j=np.argmax(err)
        results.append(dict(order=cut,maximum=float(err[j]),angle=float(t[j]),
            signed_gram=[float(row[j]) for row in (aa,bb,cc)],axis0=float(err[0]),axis_pi2=float(err[-1])))
    doc=dict(source=sha(Path(__file__)),port=sha(a.port),raw=sha(a.raw),fixed=sha(a.fixed),physical=sha(a.physical),
        material_s=s,quarter=a.quarter,stages=results,scope="Independent floating physical-Gram evaluation of Fourier truncated material ports, without any radial interpolation.")
    a.out.write_text(json.dumps(doc,indent=2)+"\n");print(results,flush=True)


if __name__=="__main__":
    main()
