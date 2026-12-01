"""Signed 129–192 and two-component waist outputs after the actual R200 97–128 elimination."""
import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

import numpy as np


def up(x):
    d = 1 << 225
    n=(x.numerator*d*d+x.denominator-1)//x.denominator
    k=isqrt(n)
    return F(k+(k*k<n),d)


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--repo",type=Path,required=True)
    p.add_argument("--work",type=Path,required=True)
    a=p.parse_args()
    helper=a.repo/"topics/visible-flex-exact-nearby/scripts/fourfold_codazzi_waist_receipt_arithmetic.py"
    spec=importlib.util.spec_from_file_location("r200_ar",helper)
    ar=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ar)
    R=ar.Rat.from_array
    raw=(a.work/"anchors/negative_state_192/3073.bin").read_bytes()
    ar.check(len(raw)==385*128*8 and ar.sha(raw)=="95ee3fd1759f9334cd97a2e1e3145c91eb4626085f7a1334cca5be58f4ced4ac","verified R200 signed 192-mode terminal")
    state=np.frombuffer(raw,dtype="<f8").reshape(385,128)
    W=R([[-F(float(x))/(4*j) for x in row] for j,row in enumerate(state[:192],1)])
    A,B,C,D=W[:96,:96],W[:96,96:],W[96:128,:96],W[96:128,96:]
    d=F(".000018044897")
    s=F(".00013580074699")
    X0=R(np.linalg.solve(D.numeric(),C.numeric()))
    defect=C-D@X0
    X=X0-R(-np.linalg.solve(D.numeric(),defect.numeric()))
    r=up((C-D@X).frob2())/d
    S0=A-B@X
    ar.check(r<F("1e-27"),"full accurately certified eliminated graph solve")
    results={}
    # Each aperture is checked on the original physical component or the separate old even mean.
    rows={"primitive":W[128:192,:],"odd":R(state[128:192]),"even":R(state[321:385]),"even_mean":R(state[192:193])}
    rates={"primitive":("4.69e-18","4.34e-15"),"odd":("2.871e-15","2.625e-12"),
           "even":("3.802e-15","3.179e-12"),"even_mean":("2.36e-14","6.90e-11")}
    for name,U in rows.items():
        L,H=U[:,:96],U[:,96:]
        Q0=L-H@X
        e=up(H.frob2())*r
        unscaled,solved=map(F,rates[name])
        ar.upper(Q0,unscaled-e)
        T=R(np.linalg.solve(S0.numeric().T,Q0.numeric().T).T)
        scale=(up((Q0-T@S0).frob2())+up((T@B-H).frob2())*r)/s
        ar.check(0<unscaled-e and 0<solved-scale,"strict positive exact comparison radii")
        ar.upper(T,solved-scale)
        results[name]={"with_original_low_input":str(unscaled),"with_raw_low_waist_target":str(solved),
                       "first_charge":str(e),"second_charge":str(scale)}
    result={"source":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),"terminal":ar.sha(raw),
            "graph_inverse_error_upper":str(r),"rows":results}
    out=ar.canonical(result)
    (a.work/"signed-lift.json").write_bytes(out)
    print("New R200 signed finite lifting:",len(out),ar.sha(out),flush=True)
    for k,v in results.items():
        print(k,float(F(v["with_original_low_input"])),float(F(v["with_raw_low_waist_target"])),flush=True)


if __name__=="__main__":
    main()
