"""Write the fitted full-shoulder modal correction into actual shared endpoint data without changing its metric."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from cartesian_band_domain import read,sha


def modes(odd,even,n):
    width=2*len(odd)+1+len(even)
    zindex=2*len(odd);modes=[]
    for k in 2*np.arange(n+1):
        radial=np.zeros(width);height=np.zeros(width);az=np.zeros(width)
        height[zindex+k//2]=1
        for j,sgn in ((k+1,1),(k-1,-1)):
            i=(abs(j)-1)//2
            radial[i]+=.5;radial[len(odd)+i]+=.5*sgn*np.sign(j)
            az[i]+=.5*sgn;az[len(odd)+i]+=.5*np.sign(j)
        modes.extend((radial,height))
        if k:modes.append(az)
    return np.stack(modes)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('tensor','controls','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();orig=read(a.tensor.with_suffix('.json'));assert sha(a.tensor)==orig['arrays']
    with np.load(a.tensor) as z:data={k:z[k] for k in z.files}
    with np.load(a.controls) as z:
        Q=z['coefficients'];r=z['knots'];n=z['angular_modes'].item();assert not z['vertical'] and not len(z['cap_amplitudes'])
    s=data['knots'];assert s[0]<=r[0]<r[-1]==s[-1] and r[0] in s
    active=s>=r[0]
    angular=modes(data['odd'],data['even'],n);spline=BSpline(r,np.eye(len(r)-6),5)
    for h in range(3):
        values=np.zeros((len(s),angular.shape[1]));values[active]=spline(s[active],h)[:,3:-3]@Q@angular
        assert np.all(values[[0,-1]]==0)
        data['jets'][h]+=values.T
    raw=a.out.with_suffix('.npz');np.savez_compressed(raw,**data)
    result={**orig,'source':sha(Path(__file__)),'prior':sha(a.tensor),'controls':sha(a.controls),'arrays':sha(raw),
            'scope':'The recorded finite Hermite field includes the full fitted correction sampled on its original knots. The outer material two jets and the true nonlinear equator are preserved.'}
    a.out.write_text(json.dumps(result,indent=2)+'\n');print(sha(raw))


if __name__=='__main__':main()
