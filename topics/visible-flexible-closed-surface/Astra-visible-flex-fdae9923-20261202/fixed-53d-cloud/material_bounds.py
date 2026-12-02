"""Directed whole-image diameter and three-label material bounds for stored Cartesian annuli."""
import argparse
import hashlib
import importlib
import json
from pathlib import Path

import numpy as np

S=importlib.import_module("3f95_short_waist_child_tensor_bounds").S
I=S.I


def norm(z):
    return (z[...,0].square()+z[...,1].square()+z[...,2].square()).sqrt()


def roll(z,axis):
    return I(np.roll(z.l,-1,axis=axis),np.roll(z.h,-1,axis=axis))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def measure(path,cut):
    with np.load(path,allow_pickle=False) as raw:
        p=np.asarray(raw["p"]);a=np.asarray(raw["cartesian_jets"])
    if (a.ndim!=4 or a.shape[0]!=len(p) or a.shape[1]!=3 or a.shape[-1]!=3
            or a.dtype!=np.float64 or not np.isfinite(a).all()
            or not np.isfinite(p).all() or np.any(np.diff(p)<=0)):
        raise ValueError("incorrect physical input")
    n=a.shape[2]
    if n%3 or n%2 or not 0<cut<n//2:raise ValueError("invalid angular bandwidth")
    labels=I(a[0,0,[0,n//3,2*n//3]])
    delta=labels-roll(labels,0)
    var=sum((delta[j,0].square()+delta[j,1].square()+delta[j,2].square()) for j in range(3))/9
    rad=var.sqrt()
    center=a[0,0,[0,n//3,2*n//3]].mean(0)  # Any finite chosen center gives an upper bound.
    # Fourier tail after four periodic differences. sin(pi*k/n)>=2*k/n.
    # Sum_{k>cut} k^{-4} <= (3*cut^3)^{-1}.
    tailfactor=(I(n)*n*n*n)/(384*cut**3)
    theta=I(22)*cut/(7*n)
    gap=1-theta.square()/2
    if float(gap.l)<=0:raise ValueError("invalid Bernstein overshoot")
    maximum=rawmax=delta4=tailmax=0.
    for start in range(0,len(p)-1,8):
        end=min(start+8,len(p)-1)
        width=I(p[start+1:end+1,None,None])-I(p[start:end,None,None])
        left,right=I(a[start:end]),I(a[start+1:end+1])
        v,w=width*left[:,1]/5,width*right[:,1]/5
        d,e=width.square()*left[:,2]/20,width.square()*right[:,2]/20
        controls=(left[:,0],left[:,0]+v,left[:,0]+2*v+d,right[:,0]-2*w+e,right[:,0]-w,right[:,0])
        for item in controls:
            z=item-I(center)
            b=float(np.max(norm(z).h));diff=z
            for _ in range(4):
                diff=roll(diff,1)-diff
            m=float(np.max(norm(diff).h));tail=I(m)*tailfactor
            bound=(I(b)+tail)/gap+tail
            maximum=max(maximum,float(bound.h));rawmax=max(rawmax,b)
            delta4=max(delta4,m);tailmax=max(tailmax,float(tail.h))
    return dict(path=path.name,archive=digest(path),sphere_center=center.tolist(),
                radius_upper=maximum,diameter_upper=float((2*I(maximum)).h),
                triangle_radius=[float(rad.l),float(rad.h)],nodes=n,radial_cells=len(p)-1,
                low_cutoff=cut,raw_control_radius=rawmax,fourth_difference_upper=delta4,
                angular_tail_upper=tailmax)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("first",type=Path,nargs=2);p.add_argument("last",type=Path,nargs=2)
    p.add_argument("--cut",type=int,default=32);p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    ends=[]
    for pair in (a.first,a.last):
        r=[measure(x,a.cut) for x in pair]
        if r[0]["sphere_center"]!=r[1]["sphere_center"] or r[0]["triangle_radius"]!=r[1]["triangle_radius"]:
            raise ValueError("two physical charts lack the same literal triangle")
        ends.append(r)
    x,y=[I(*row[0]["triangle_radius"]) for row in ends]
    difference=max(float((x-y).l),float((y-x).l),0.)
    diameter=max(row["diameter_upper"] for pair in ends for row in pair)
    result=dict(ends=ends,source=digest(Path(__file__)),material_lower=difference,
                diameter_upper=diameter,ratio_lower=float((I(difference)/I(diameter)).l))
    tmp=a.out.with_suffix(".tmp");tmp.write_text(json.dumps(result,allow_nan=False)+"\n");tmp.replace(a.out)
    print(json.dumps(result,allow_nan=False),flush=True)


if __name__=="__main__":main()
