"""Endpoint angular derivatives of the two actual material impulses, on real closed arcs."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

from r508_material_scalar import Ball, Scalar
from p24_wave_exterior import Angular
from nonlinear_optical_exterior_mass import field_rows


def checked(path, expected):
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(path)
    return path


def box(lo, hi):
    return Ball.endpoints(float(lo), float(hi))


def upper(x):
    return float(np.max(np.nextafter(x.c+x.r, np.inf)))*(1+1e-13)+1e-120


def mag(x):
    return upper(Ball(x.mag()))


def main(folder):
    pins = {"r607-wave-clock.json": "c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599",
            "actual-r607-bivariate-jets.npz": "d15767269365d312b06b2f8c374a9e2910b4649476f700a91b12fa644a9b8a59",
            "meta.json": "ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b",
            "jets.bin": "55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5"}
    for name, sha in pins.items():
        checked(folder/name, sha)
    scalar=Scalar(folder/"meta.json",folder/"jets.bin")
    af=Angular(scalar,1024)
    waves=json.loads((folder/"r607-wave-clock.json").read_bytes())
    assert len(waves)==3483
    answer=[]
    with np.load(folder/"actual-r607-bivariate-jets.npz") as tape:
        for side,row in enumerate([waves[0],waves[-1]]):
            l,r,i=row["l"],row["r"],row["i"]
            if row["side"]!=side or row["on"] or row["edge"] or not row["core"]:
                raise ValueError(row)
            # Enclose the first/last ordinary clock row. Both R607 root brackets are interior.
            rootlo,roothi = [(4.67141821484532,4.67141821484593),
                             (6.23092033107607,6.23092033107989)][side]
            if not l<=rootlo<roothi<=r or not scalar.times[i]<=l<r<=scalar.times[i+1]:
                raise ValueError("physical turn outside enclosed row")
            nodes,grid=tape["nodes"],tape["lowGrid"]
            qi=int(np.searchsorted(nodes,l,side="right")-1)
            li=int(np.searchsorted(grid,l,side="right")-1)
            if r>nodes[qi+1] or r>grid[li+1]:
                raise ValueError("unhandled tape interface")
            err=tape["regular"][qi]+tape["low"][li]
            if l<tape["sl"][qi]:
                err=err+tape["sleeve"][qi,0]
            if r>tape["sr"][qi]:
                err=err+tape["sleeve"][qi,1]
            err=err*(1+1e-10)+1e-124
            V=field_rows(af,i,l,r)
            def f(a,b):
                return V[b][a].a[0]+Ball(0.,err[a,b])
            v,p,ang,pa,aa,paa,aaa=[f(*ij) for ij in ((0,0),(1,0),(0,1),(1,1),(0,2),(1,2),(0,3))]
            u,w=box(*row["u"]),box(*row["w"]);ww=w*w
            W=2*v-(p*p+ang*ang)/ww
            C=(aa+u*p)/ww-1
            M=(pa-u*ang)/ww
            Ma=(paa-u*aa)/ww
            Ca=(aaa+u*pa)/ww
            Wa=-2*(p*M+ang*C)
            Waa=-2*(pa*M+p*Ma+aa*C+ang*Ca)
            logW=Wa/W
            logW2=Waa/W-logW*logW
            logC=Ca/C
            # The radial root Qbar and beta depend only on the radius.
            qbar=box(*[(1.007002,1.007006),(.919526,.919529)][side])
            beta=box(*[(2.64999,2.75001),(1.33999,1.41001)][side])
            pp=box(*[(.81038797,1.52922262),(.90156109,1.13941658)][side])
            dd=Ball(0.,[11.36401,3.36401][side])
            ddd=Ball(0.,[9110.01,5582.01][side])
            # Evaluate products per physical arc before maximizing. Absolute derivative
            # bounds on p=psi' keep their correlations with the same material arc optional.
            ss=pp*qbar*W.sqrt()/(-3*w*C)
            ll=dd/pp
            sd=ss*(ll-ss*(logC-logW*.5))
            gl=ll/6-ss*logW*.5
            glp=(ddd/pp-ll*ll)/6-(ss*ss*logW2+sd*logW)*.5
            # m=pp^(1/6)*sqrt(qbar*beta/(w*W)). Verify a rational sixth-root cap.
            sixth=Ball([1.075,1.0222][side])
            if float(sixth.c)**6*(1-1e-12) < float(pp.c+pp.r):
                raise ValueError("sixth-root guard")
            mm=sixth*(qbar*beta/(w*W)).sqrt()
            answer.append(dict(side=side,wholeRow=[l,r],arcs=1024,logW=mag(logW),
                               logW2=mag(logW2),logC=mag(logC),thetaZ=mag(ss),m1=mag(mm*gl),
                               m2=mag(mm*(gl*gl+glp))))
    print(json.dumps(dict(waveRows=len(waves),data=pins,endpoints=answer),sort_keys=True))


if __name__=="__main__":
    main(Path(sys.argv[1]))
