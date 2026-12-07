"""A pure integer-rational two-geodesic obstruction using only the original certified upper disk."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json
import numpy as np

S=10**8
R=F(3,8)
walk=F(21,100)
r0=F(32932,100000)
ratio=F(999998,1000000)
piup=F(22,7)


def norm(v,upper):
    den=1
    from math import lcm
    for x in v:den=lcm(den,x.denominator)
    z=sum(int(x*den)**2 for x in v)
    n=isqrt(z)
    if upper and n*n<z:n+=1
    return F(n,den)


def main():
    root=Path("out");root.mkdir(exist_ok=True)
    samples={}
    for file in Path("slab").rglob("enclosed-disk-*.npz"):
        with np.load(file) as arr:
            for i,item in zip(arr["theta_index"],arr["int_X_N_T_error"]):
                if item[-1,0]!=32800:raise ArithmeticError("wrong donor")
                samples[int(i)]=list(map(int,item[-1]))
    if not {0,128,256}.issubset(samples):raise ArithmeticError(sorted(samples))
    best={}
    for sign in (1,-1):
        choices=[]
        for idx,t in samples.items():
            X=[F(v,S) for v in t[1:4]];N=[F(v,S) for v in t[4:7]]
            ex,en=F(t[10],S),F(t[11],S)
            center=[x+sign*R*n for x,n in zip(X[:2],N[:2])]
            diameter=2*R+2*(norm(center,False)-ex-R*en)
            choices.append((diameter,idx))
        best[sign]=max(choices)
    # The stipulated outward normal is -N; its inside center at trial R is X+RN.
    trial,idx=best[1];rad=(trial-4*R)/6
    if rad<r0:raise ArithmeticError(f"hard trial does not force r0: {rad} {r0}")
    w=samples[256];terminal=samples[128]
    x=[F(v,S) for v in w[1:3]];T=[F(v,S) for v in w[7:9]]
    ex,et=F(w[10],S),F(w[11],S)
    straight=2*(norm([a+walk*b for a,b in zip(x,T)],True)+ex+walk*et)
    close=straight+walk**2/r0
    far=2*(norm([F(v,S) for v in terminal[1:3]],False)-F(terminal[10],S))
    intrinsic=ratio*far-2*walk
    assert ratio**2 < F(999999,1000001)
    assert close<2*r0 and intrinsic>piup*r0, (close,2*r0,intrinsic,piup*r0)
    data=dict(scale=S,source_rows={str(i):v for i,v in samples.items()},
              trial_r=str(R),trial_hard_diameter_lower_by_inside_raw_sign={str(i):[str(y),j] for i,(y,j) in best.items()},
              required_radius_lower=str(rad),chosen_radius=str(r0),duration=str(walk),
              initial_linearized_chord_upper=str(straight),complete_chord_upper=str(close),
              terminal_chord_lower=str(far),intrinsic_lower=str(intrinsic),pi_radius_upper=str(piup*r0),
              signed_slacks=[str(2*r0-close),str(intrinsic-piup*r0)])
    print("UPPER_HARD_ONLY_FREE_GEODESIC_OBSTRUCTION",
          "trial",float(trial),"theta",idx,"required_r",float(rad),"r0",float(r0),
          "straight",float(straight),"close",float(close),"twor",float(2*r0),
          "far",float(far),"intrinsic",float(intrinsic),"pi_r",float(piup*r0),
          "other_sign_trial",float(best[-1][0]),flush=True)
    (root/"strict-complete-upper-disk-obstruction-from-unchanged-directed-data.json").write_text(json.dumps(data,indent=2))

if __name__=="__main__":main()
