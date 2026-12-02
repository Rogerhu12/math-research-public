"""Install fitted physical Cartesian splines, the nonlinear equator, and the common cone/cap placement."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from arc_port_jet import sha
from inner_port_basis import InnerPorts, core_modes_for
from smallcut_c2_representative import SharedJetQuintic


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("shoulder","control","out"):
        p.add_argument("--"+n,type=Path,required=True)
    p.add_argument("--core-modes",nargs="+",help="Optional assertion against the mode list recorded by the fit")
    a=p.parse_args()
    receipt=json.loads(a.shoulder.with_suffix(".json").read_bytes())
    assert receipt["arrays"]==sha(a.shoulder)
    with np.load(a.shoulder) as z:data={k:z[k] for k in z.files}
    with np.load(a.control) as z:
        assert z["shoulder"].item()==receipt["arrays"]
        knots=z["knots"];q=z["coeff"];comp=z["components"];freq=z["frequencies"]
        direction=z["ports"];end=z["end"].item();tied=z["tied"].item();labels=z["port_labels"].tolist()
        modes=z["core_modes"].tolist() if "core_modes" in z.files else [4,8]
    if a.core_modes is not None and core_modes_for(data,a.core_modes)!=modes:
        raise ValueError("Requested support modes differ from the actual control")
    old=data["knots"];k=np.union1d(old,knots)
    assert old[0]==knots[0]==0 and knots[-1]==end and end in old
    inside=k<=end
    slots=np.searchsorted(k,old)
    for name in ("jets","radius_jets"):
        source=data[name];original=SharedJetQuintic(old,source)
        fresh=np.stack([np.concatenate([original(k[j:j+96],d) for j in range(0,len(k),96)],axis=1) for d in range(3)])
        fresh[:,:,slots]=source
        data[name]=fresh
    data["knots"]=k
    spl=BSpline(knots,np.eye(len(knots)-6),5)
    odd=data["odd"];even=data["even"];m=len(odd)
    for d in range(3):
        values=np.zeros((len(k),len(freq)))
        values[inside]=spl(k[inside],d)[:,3:-3]@q
        assert np.max(abs(values[k==0]))==0 and np.max(abs(values[k==end]))==0
        for col,(group,f) in enumerate(zip(comp,freq)):
            if group==2:idx=2*m if f==0 else 2*m+1+int(np.flatnonzero(even==f)[0])
            else:idx=group*m+int(np.flatnonzero(odd==f)[0])
            data["jets"][d,idx]+=values[:,col]
    ports=InnerPorts(data,end,np.array([0.0]),np.array([0.0,end]),tied,core_modes=modes)
    assert ports.labels==labels
    ports.install(data,direction)
    arr=a.out.with_suffix(".npz");tmp=arr.with_suffix(".partial")
    with tmp.open("wb") as f:np.savez_compressed(f,**data)
    tmp.replace(arr)
    dz=float(direction[-1])
    receipt.update(arrays=sha(arr),prior=sha(a.shoulder),source=sha(Path(__file__)),
        port_source=sha(Path(__file__).with_name("inner_port_basis.py")),control=sha(a.control),
        radial_spans=len(k)-1,inner_end=end,port_labels=labels,core_modes=modes,finite_port_shift=direction.tolist(),
        cap_and_cone_height_increment=dz,common_height_shift=float(receipt.get("common_height_shift",0.))+dz,
        scope="New complete material shoulder. The common cone and cap must both use the recorded rigid vertical placement for the exact shared boundary.")
    a.out.write_text(json.dumps(receipt,indent=2)+"\n")

if __name__=="__main__":
    main()
