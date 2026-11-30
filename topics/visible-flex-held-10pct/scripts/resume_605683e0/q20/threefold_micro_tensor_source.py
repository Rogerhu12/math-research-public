"""Recover a stable finite Cartesian representation from the accepted microscopic threefold field."""
import argparse
import json
from pathlib import Path

import numpy as np
from regular_cap_darboux import digest,write
from threefold_micro_development import scalar_fields,develop

EXPECTED="f1e52c0036fb960613a9bf98251231312bb8e3da7705b4f3d8b9f13a5d4b0799"
EXPECTED_ANN="8e8ffab9998796f174248ac39d3e7fc293152f7f70b103aba6469d8d46f65e7d"
EXPECTED_NATIVE="69c0eec5206cd7b6dd3e74f3cd0ea30ada4c97f5c0d429cd675e746a6e08982a"

def build(c,a):
    with np.load(a.collar) as z:
        assert digest(a.collar)==EXPECTED and z["annulus_field_sha256"].item()==c.af==EXPECTED_ANN
        rb=float(z["r"][0]);N=len(z["theta"]);assert N==768
    def capture(rad,mat):
        intended=c.scalar.x[(c.scalar.x>c.lo)&(c.scalar.x<rb)]
        j=np.searchsorted(rad,intended);j=np.where(abs(rad[j]-intended)<abs(rad[j-1]-intended),j,j-1)
        ib=int(np.searchsorted(rad,rb))
        assert rad[ib]==rb
        idx=np.unique(np.r_[j,ib]);idx=idx[(rad[idx]>c.lo)&(rad[idx]<=rb)]
        grid=np.r_[c.lo,rad[idx]];M=len(c.source_H);ms=np.arange(-M,M+1)*3
        if np.min(np.diff(grid))<=0 or grid[-1]!=rb:raise ValueError("Incorrect physical radial mesh")
        C=np.zeros((3,len(grid),len(ms)));H=np.empty((3,len(grid),M));p=np.empty((2,len(grid)))
        for d in range(3):
            for start in range(0,len(idx),128):
                sl=slice(start,min(start+128,len(idx)))
                vals=np.fft.fft(mat[d,idx[sl]],axis=1)/N
                C[d,start+1:sl.stop+1]=vals[:,ms%N].real
            H[d]=c.scalar(grid,d)
            H[d,0]=0
        for d in range(2):
            p[d]=c.mean(grid,d)
            p[d,0]=0
        dest=a.out/"inner-cartesian-tensor.npz"
        np.savez_compressed(dest,r=grid,C=C,H=H,mean=p,m=ms,rb=rb,collar_sha=EXPECTED,
            annulus_sha=c.af,connector_sha=c.connector,native_sha=EXPECTED_NATIVE,
            exact_form="X+iY=e^{i theta}(r+sum C_m exp(i m theta)); Z=z0+integral(mean)+sum H_m cos(m theta).")
        report=dict(tensor_sha256=digest(dest),collar_sha256=EXPECTED,annulus_sha256=c.af,native_sha256=EXPECTED_NATIVE,
            positive_radii=len(grid),total_native_modes=M,inner_radius=float(grid[0]),outer_radius=float(grid[-1]),min_width=float(np.diff(grid).min()),
            last_width=float(grid[-1]-grid[-2]),largest_horizontal_displacement=np.max(abs(C[0]),axis=0).max().item(),
            orientation="Local chart before exterior rigid placement. All perturbations vanish through the inner radius.",
            definition="At all nodes the stored full physical radial two-jets define piecewise quintic Hermite coefficients. Mean derivative uses cubic Hermite. At the outer radius the last interval also receives the exact full Fourier C2 difference to the bound 768-angle collar. Its vertical mean is anchored at the outer rim.")
        write(a.out/"tensor-source.json",report);print(json.dumps(report),flush=True)
        return report
    return capture

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("annulus","disk","design","raw","background","collar","out"):p.add_argument("--"+k,type=Path,required=True)
    a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True);c=scalar_fields(a)
    assert json.loads((a.raw.parent/"all-raw-layers.json").read_text())["source_packet"]==EXPECTED_NATIVE
    develop(c,768,2,a.out,capture=build(c,a))

if __name__=="__main__":main()
