"""Read the first five physical rows after the complete reference port solve."""
import argparse
import hashlib
import io
import json
from fractions import Fraction as F
from pathlib import Path
import zipfile

import numpy as np


def binary_integer_matrix(values):
    pairs=[float(v).as_integer_ratio() for v in values.flat]
    bits=max(b.bit_length()-1 for _,b in pairs)
    return np.array([a<< (bits-(b.bit_length()-1)) for a,b in pairs],
                    dtype=object).reshape(values.shape),bits


def run(parent,archive):
    path=parent/'center.npy'
    raw=path.read_bytes()
    C=np.load(io.BytesIO(raw),allow_pickle=False)
    if C.shape!=(357,357) or hashlib.sha256(raw).hexdigest()!='5876d560da7e4c0c1c876dc0b448f57e0a8745a661fa58024b2ad0b55db89d48':
        raise ValueError('different reference port')
    with zipfile.ZipFile(archive) as z:
        b=z.read('complete-signed-costs.json')
    if hashlib.sha256(b).hexdigest()!='1ff8579b5b34036a6beb3b412727f6f0f3fc24c43297a090424658361ea78bf6':
        raise ValueError('different physical actions')
    a=json.loads(b)
    R=np.zeros((357,5));R[:5]=np.eye(5)
    U=np.linalg.solve(C,R)
    ci,p=binary_integer_matrix(C)
    def residual(u):
        ui,q=binary_integer_matrix(u)
        scale=1<<(p+q)
        du=R.astype(int).astype(object)*scale-ci@ui
        return ui,du,scale
    for _ in range(2):
        _,du,d=residual(U)
        U+=np.linalg.solve(C,np.array(du/d,dtype=float))
    ui,du,d=residual(U)
    # For every entire dyadic column, an l1 residual bounds its l2 residual.
    # The published directed singular-value certificate for C gives < 584.
    radii=[584*F(sum(abs(a) for a in du[:,j]),d) for j in range(5)]
    max_center=F(0)
    max_radius=F(0)
    rows=[]
    for i in range(5):
        row=[]
        for j in range(5):
            u=F(float(U[i,j]))
            cv=F(float(a["center"][i][j]))
            lo=u-radii[j]+F(float(a["lo"][i][j]))
            hi=u+radii[j]+F(float(a["hi"][i][j]))
            max_center=max(max_center,abs(cv+u)+radii[j])
            max_radius=max(max_radius,abs(lo),abs(hi))
            row.append([float(np.nextafter(float(lo),-np.inf)),float(np.nextafter(float(hi),np.inf))])
        rows.append(row)
    return dict(center=np.asarray(U[:5]).tolist(),
                inverseEntryRadius=np.nextafter(float(max(radii)),np.inf),
                centerDifference=np.nextafter(float(max_center),np.inf),
                actualMaxAbsDifference=np.nextafter(float(max_radius),np.inf),
                actualIntervals=rows)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('directory',type=Path)
    p.add_argument('physical_actions',type=Path)
    args=p.parse_args()
    print(json.dumps(run(args.directory,args.physical_actions),indent=2))
