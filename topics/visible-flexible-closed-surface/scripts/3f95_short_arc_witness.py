"""A one-point directed lower bound on the actual fixed-target collar error.

For the radial Gram entry the exact arc Gamma drops out. Use exact rational
Hermite derivative weights and directed circular functions on the literal
binary PVA. At the witness s both shoulder cutoffs already vanish.
"""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from mpmath import iv

iv.dps=62
S=Q(".7752449375")
U=Q("-.05437041504581863")
POLY=((1,0,0,-10,15,-6),(0,1,0,-6,8,-3),(0,0,Q(1,2),Q(-3,2),Q(3,2),Q(-1,2)),
      (0,0,0,10,-15,6),(0,0,0,-4,7,-3),(0,0,0,Q(1,2),-1,Q(1,2)))
COARSE="8db3ddc8828cbf1ea7fe68e75b307c9d7ee98624ba69633367a66c272cd82938"
FINE="eb08b027b0d8f09e4a57ee5a31986a8a41757980844e019daebac9d10f7c2a36"
def sha(p):
    h=hashlib.sha256()
    with p.open("rb") as fp:
        for a in iter(lambda:fp.read(2**20),b""):h.update(a)
    return h.hexdigest()
def I(q):return iv.mpf(q.numerator)/q.denominator

def run(man):
    rec=json.loads(man.read_text())
    payload=man.parent/rec["payload_file"];ident=sha(payload)
    if rec["payload_sha256"]!=ident or ident not in (COARSE,FINE):
        raise ValueError("Require actual public coarse or fine material field")
    mesh=[Q(float(x)) for x in rec["s"]]
    i=next(i for i in range(len(mesh)-1) if mesh[i]<=S<=mesh[i+1])
    h=mesh[i+1]-mesh[i];t=(S-mesh[i])/h
    w=[sum(Q(k)*v[k]*t**(k-1) for k in range(1,6))*h**(j%3-1) for j,v in enumerate(POLY)]
    block=np.memmap(payload,mode="r",dtype="<f8",shape=tuple(rec["shape"]))[i:i+2].reshape(6,3,-1)
    V=[iv.mpf(0),iv.mpf(0),iv.mpf(1)]
    for k in range(block.shape[-1]):
        u=3*k*I(U);c,s=iv.cos(u),iv.sin(u)
        for a,ang in enumerate((c,s,c)):
            q=sum(w[j]*Q(float(block[j,a,k])) for j in range(6))
            V[a]+=I(q)*ang
    E=sum(x*x for x in V)-1
    l=float(np.nextafter(float(E.a),-np.inf));r=float(np.nextafter(float(E.b),np.inf))
    low=max(l,-r,0.)
    if ident==COARSE and not low>3e-6:raise ArithmeticError("This chosen point failed to separate the coarse field")
    return dict(field=ident,source=sha(Path(__file__)),span=i,physical_s=str(S),material_u=str(U),
                radial_gram_minus_one=[l,r],relative_operator_lower=low)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest",type=Path,nargs="+")
    for m in p.parse_args().manifest:print(json.dumps(run(m)),flush=True)
