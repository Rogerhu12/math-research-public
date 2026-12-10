"""Cover four original metric intervals by their directed radial subdivisions.

The original R607 scalar and actual angular-jet enclosures are retained.
The time-weighted sums and supremum of each separate differential price
are returned independently so an old row may be intersected directly.
"""
import argparse
import json
from pathlib import Path
import numpy as np
from r508_material_scalar import Scalar
from p24_wave_exterior import Angular
from nonlinear_optical_exterior_mass import field_rows
from r634_continuous_source import pos, sha
from r634_nominal_angular_price import evaluate as angular_price
from r634_nominal_crossing_derivative import evaluate as derivative_price

def run(core, metric, output):
    clock = core / "r607-wave-clock.json"
    jets = core / "actual-r607-bivariate-jets.npz"
    assert sha(clock) == "c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599"
    assert sha(jets) == "d15767269365d312b06b2f8c374a9e2910b4649476f700a91b12fa644a9b8a59"
    assert sha(metric) == "c5273ee674988d4fa22fe04a6099c348659f0e8359ffbc573f64a72277d30a78"
    rows = sorted(json.loads(clock.read_text()), key=lambda v: v["l"])
    table = json.loads(metric.read_text())
    with np.load(jets) as f:
        nodes, reg, sleeve, sl, sr, low_nodes, low = [f[k] for k in
            ("nodes","regular","sleeve","sl","sr","lowGrid","low")]
    scalar = Scalar(core / "meta.json", core / "jets.bin")
    grids = [Angular(scalar,n) for n in (64,256)]
    values = []
    for ix, l0, r0 in table["original"]:
        true = rows[ix]
        assert [true["l"],true["r"]] == [l0,r0] and not true["on"] and not true["edge"]
        subs = sorted((r for r in table["rows"] if r["index"]==ix),key=lambda r:r["part"])
        assert len(subs)==64 and subs[0]["l"]==l0 and subs[-1]["r"]==r0
        assert all(r["r"] == s["l"] for r,s in zip(subs,subs[1:]))
        for sub in subs:
            a,b = sub["l"],sub["r"]
            m = dict(true,l=a,r=b)
            for k in ("u","q","qt","q2","q3"):
                m[k] = [max(true[k][0],sub[k][0]),min(true[k][1],sub[k][1])]
                assert m[k][0]<=m[k][1]
            cuts = np.unique(np.r_[a,b,*[v[np.searchsorted(v,a,"right"):
                       np.searchsorted(v,b)] for v in (nodes,low_nodes,sl,sr)]])
            left,right = cuts[:-1],cuts[1:]
            n,j = np.searchsorted(nodes,left,"right")-1,np.searchsorted(low_nodes,left,"right")-1
            assert np.all(right<=nodes[n+1]) and np.all(right<=low_nodes[j+1])
            e = (reg[n]+low[j]+(left<sl[n])[:,None,None]*sleeve[n,0]
                             +(right>sr[n])[:,None,None]*sleeve[n,1])
            er = pos(np.max(e,axis=0))
            for grid in grids:
                try:
                    v = field_rows(grid,m["i"],a,b)
                    derivative = derivative_price(v,er,m)
                    dx = angular_price(v,er,m)[0]
                    break
                except (ValueError,ArithmeticError):
                    if grid is grids[-1]:raise
            values.append([ix,a,b,*derivative,dx,pos(np.sqrt(m["q"][1]))])
    data = np.array(values)
    assert len(data)==256 and np.isfinite(data).all() and np.min(data[:,3:])>=0
    np.savez_compressed(output,rows=data)
    for ix in sorted(set(data[:,0])):
        t=data[data[:,0]==ix]
        print("R634_FOUR_ACTUAL_ROWS", int(ix), float(np.max(t[:,3])),
              pos((t[:,2]-t[:,1])@t[:,3:]).tolist())
    print("R634_FOUR_ACTUAL_SHA",sha(output))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for name in ("core","metric","output"):p.add_argument(name,type=Path)
    a=p.parse_args();run(a.core,a.metric,a.output)
