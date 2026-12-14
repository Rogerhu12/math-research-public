"""Bound all labelled point motions of the fixed B geodesic with its two vertical mirrors."""
import csv
import hashlib
import io
import json
import math
import sys
import zipfile
from pathlib import Path

import numpy as np
from flint import arb, ctx


def same_labels(meshzip):
    raw = Path(meshzip).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == '14f4f195b06be027b83bf22a1b8d70129f558220370514f7e1ab68d57ea16cb9'
    with zipfile.ZipFile(io.BytesIO(raw)) as outer:
        payload = outer.read('B-live.zip')
    assert hashlib.sha256(payload).hexdigest() == '01404c0ef1a7efdcb63caf72ebc9f952ace9190d20fc5add6dec77debeb72cf6'
    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
        poses = []
        for name in sorted(x for x in archive.namelist() if x.endswith('.ply')):
            binary = archive.read(name)
            marker = b'end_header\n'
            start = binary.index(marker) + len(marker)
            header = binary[:start].decode('ascii')
            assert 'format binary_little_endian' in header and 'element vertex 18306' in header
            positions = np.frombuffer(binary,offset=start,count=3*18306,dtype='<f8').reshape(-1,3)
            poses.append(positions.copy())
        assert len(poses) == 5
        for j,Y in enumerate(poses):
            differences = np.linalg.norm(Y-poses[0],axis=1)
            i = int(np.argmax(differences))
            print('PAIRED_VERTICES',j,i,poses[0][i].tolist(),Y[i].tolist(),float(differences[i]),flush=True)


def price(jets):
    ctx.prec = 110
    raw = Path(jets).read_bytes()
    z = json.loads(raw)
    add = lambda x: arb(x)
    B = [[[add(x) for x in h] for h in row] for row in z]
    count=8192
    step=arb.pi()/(2*count)
    R=arb('.3300')
    k=len(B[0])
    i0=range(0,k,2)
    i1=range(1,k,2)
    ds=[]; turns=[]; old=[]
    def weights(j,id,h,sign,deriv,trig):
        return sum((sign*m**deriv*B[j][m][h]*trig[m] for m in id),arb(0))
    for j in range(count):
        a=(arb(j)+arb('.5','.5'))*step
        S=[(m*a).sin() for m in range(k)]
        C=[(m*a).cos() for m in range(k)]
        X=weights(0,i1,0,1,0,C)
        Y=weights(0,i1,1,1,0,S)
        Xq=weights(0,i1,0,-1,1,S)
        Yq=weights(0,i1,1,1,1,C)
        Xqq=weights(0,i1,0,-1,2,C)
        Yqq=weights(0,i1,1,-1,2,S)
        Xrr=weights(2,i1,0,1,0,C)
        Yrr=weights(2,i1,1,1,0,S)
        Zr=weights(1,i0,2,1,0,C)
        speed2=Xq**2+Yq**2
        K=(Xq*Yqq-Yq*Xqq)*(Xq*Yrr-Yq*Xrr)/(speed2**2*Zr**2)
        assert K<0 and abs(K)*R*R<1 and speed2>0
        ds.append(step*speed2.sqrt());turns.append(R*abs(K)*ds[-1]);old.append((X,Y))
    # Prefix/suffix integrals use actual interval arithmetic, not midpoint jets.
    def sums(data):
        forward=[arb(0)]
        for value in data:
            forward.append(forward[-1]+value)
        backward=[arb(0)]
        for value in reversed(data):
            backward.append(backward[-1]+value)
        return forward,list(reversed(backward))
    P,Q=sums(ds)
    A,B=sums(turns)
    quarter=arb.pi()/2
    sx=[]; cy=[]
    for j in range(count):
        lower=max(0.,float(A[j].lower())-1e-12,float((quarter-Q[j]/R).lower())-1e-12)
        upper=min(float(quarter.upper())+1e-12,float((P[j+1]/R).upper())+1e-12,float((quarter-B[j+1]).upper())+1e-12)
        assert lower<upper
        # Endpoint trig evaluations and the portion inside the true quadrant
        # are covered even when the wider numeric endpoint exceeds pi/2.
        angle=arb(lower).union(arb(upper))
        sx.append(ds[j]*angle.sin());cy.append(ds[j]*angle.cos())
    _,suffix=sums(sx);prefix,_=sums(cy)
    best=(0.,0)
    for j,(X,Y) in enumerate(old):
        xn=suffix[j].union(suffix[j+1])
        yn=prefix[j].union(prefix[j+1])
        bound=((xn-X)**2+(yn-Y)**2).abs_upper().sqrt()
        pair=(float(bound.upper())+1e-12,j)
        if pair>best:best=pair
    print('SMOOTH_MIRROR_WAIST',count,str(P[-1]),str(A[-1]),best,flush=True)


if __name__=='__main__':
    same_labels(sys.argv[1])
    price(sys.argv[2])
