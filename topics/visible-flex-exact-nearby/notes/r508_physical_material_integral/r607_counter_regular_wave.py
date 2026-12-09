"""Interval price of the regular part of the counterpropagating insertion on R607."""
import json
import math
import sys
from pathlib import Path

import numpy as np
from r508_material_inner import J
from r508_material_scalar import Ball,Scalar
from material_positive_poisson import intersect
from nonlinear_optical_exterior_mass import field_rows
from nonlinear_optical_root_mass import bp,hi,low,mag
from p24_wave_exterior import Angular
from r602_c2_meridian_frames import digest
from r607_negative_gauss_time import one

ROOT=(4.671418214845624,6.230920331077978)

def coefficient(V,e,metric,material=None):
    # d1 A3 belongs to the fixed reference when the pure new h''' is removed.
    u,q,qt,q2,q3,w=[bp(metric[k]) for k in ("u","q","qt","q2","q3","w")]
    xi=1.699863e-7
    pulse=(.00342**2,.00342,1.,2*2048*5.91,2*2048**2*5*5.91)
    def base(i,j):
        v=V[j][min(i,2)].a[max(i-2,0)]*(2 if i==4 else 1)
        on=metric["on"] if i<=2 else metric["edge"]
        eps=xi*pulse[i]*2.32*9.**j if on else 0.
        return v+Ball(0.,eps*1.0000001+1e-45)
    def full(i,j):
        return base(i,j)+Ball(0.,e[i,j])
    v,p,a,pp,pa,aa=[full(i,j) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
    W=intersect(2*v-(p*p+a*a)/(w*w),.6299,7.28)
    C=intersect((aa+u*p)/(w*w)-1,-20.,-.3859)
    M=(pa-u*a)/(w*w)
    z=math.sqrt(max(0.,hi(q)))*1.0000001+1e-20
    c=-M/C+Ball(0.,z)*W.sqrt()/(-w*C)
    # Direction slot 0 encloses both physical characteristic derivatives;
    # slot 1 is the pure theta derivative, with all radial metric rates zero.
    dr=Ball(np.array([[1.],[0.]]))
    da=Ball(np.stack((c.c,np.ones_like(c.c))),np.stack((c.r+np.zeros_like(c.c),np.zeros_like(c.c))))
    def jet(i,j):
        return J(full(i,j),dr*full(i+1,j)+da*full(i,j+1))
    v,p,a,pp,pa,aa=[jet(i,j) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
    ppa,paa,aaa=[jet(i,j) for i,j in ((2,1),(1,2),(0,3))]
    q=J(q,dr*qt); qp=J(qt,dr*q2); qpp=J(q2,dr*q3)
    w=J(w,dr*w*u); u=J(u,dr*q.a[0]); ww=w*w
    W=2*v-(p*p+a*a)/ww
    W.a[0]=intersect(W.a[0],.6299,7.28)
    sw=W.sqrt()
    S=(pp-u*p)/ww-1; M=(pa-u*a)/ww; C=(aa+u*p)/ww-1
    C.a[0]=intersect(C.a[0],-20.,-.3859)
    sa=(ppa-u*pa)/ww; ma=(paa-u*aa)/ww; ca=(aaa+u*pa)/ww
    Q=-w*C/sw; drift=-M/C
    wa=-2*(p*M+a*C); waa=-2*(pa*M+p*ma+aa*C+a*ca)
    Wd=-2*(p*S+a*M)+drift*wa
    L=(-waa/W+wa*wa/(W*W)+ca*wa/(C*W))/(2*Q*Q)
    T=S-M*M/C; F=C*T+q*W/ww
    g=2*p*T/W-u; H=u*S/C+p*F/(C*W)
    # Keep every derivative of h in the *other* terms. Only the pure
    # additional h''' in D0 S is removed before differentiating B.
    top=J(base(3,0),dr*base(4,0)+da*base(3,1))
    sd=(top-q*p-u*pp)/ww-2*u*(S+1)+drift*sa
    md=sa-q*a/ww-2*u*M+drift*ma
    cd=ma+u*(S-C)+q*p/ww+drift*ca
    td=sd+2*drift*md+drift*drift*cd
    gd=2*((pp+drift*pa)*T+p*td-p*T*Wd/W)/W-q
    volume=w*ww*(-2*q/(ww*sw)+3*F/(W*sw))/Q
    B=-gd/2-g*g/4-H*g/2+q*L+volume
    if material is not None:
        material(*(x.a[0] for x in (Q,H,B,W,p,pp,pa,wa,Wd,drift,w,u,q,qp,qpp)))
    return H,B,q,qp,qpp

def measure(root,shards,part):
    metrics=json.loads(one(root,"r607-wave-clock.json").read_text())
    sel=list(np.array_split(np.arange(len(metrics)),shards)[part])
    z=Scalar(one(root,"meta.json"),one(root,"jets.bin"))
    ang=Angular(z,256)
    with np.load(one(root,"actual-r607-bivariate-jets.npz")) as jf:
        nodes,reg,short,sl,sr,grid,lowjets=[jf[k] for k in ("nodes","regular","sleeve","sl","sr","lowGrid","low")]
    # Both inflated sleeve endpoints enter the time partition. 
    mesh=np.unique(np.r_[nodes,sl,sr,grid]); groups=[]; massrows=[]
    for side in (0,1):
        groups.append(dict(core={k:0. for k in ("H","DH","B","DB","Ha","Ba")},
                           integrated={k:Ball(0.) for k in ("P","DP","zP","sqrtzP","HP","Pa","Ha")},
                           rows=0,exteriorWidth=Ball(0.)))
    for ii in sel:
        m=metrics[int(ii)];side=m["side"];out=groups[side];a,b=m["l"],m["r"];i=m["i"]
        if a<z.times[i] or b>z.times[i+1] or not b>a:
            raise ValueError("scalar clock not aligned")
        pts=np.r_[a,mesh[np.searchsorted(mesh,a,"right"):np.searchsorted(mesh,b,"left")],b]
        for l,r in zip(pts,pts[1:]):
            n=np.searchsorted(nodes,l,"right")-1;k=np.searchsorted(grid,l,"right")-1
            if r>nodes[n+1] or r>grid[k+1]:raise ValueError("crossed data patch")
            e=reg[n]+lowjets[k]
            if l<sl[n]:e=e+short[n,0]
            if r>sr[n]:e=e+short[n,1]
            e=e*1.0000001+1e-130
            H,B,q,qp,qpp=coefficient(field_rows(ang,i,l,r),e,m)
            d0,d1=sorted((abs(l-ROOT[side]),abs(r-ROOT[side])))
            if d0<.00030001:
                for key,t in (("H",H.a[0]),("DH",H.a[1].at(0)),("B",B.a[0]),("DB",B.a[1].at(0)),("Ha",H.a[1].at(1)),("Ba",B.a[1].at(1))):
                    out["core"][key]=max(out["core"][key],mag(t))
            plo,phi=0.,0.
            if d1>.00029999:
                P=-qpp/(4*q*q)+5*qp*qp/(16*q*q*q)-H*qp/(4*q*q)+B/q
                plo,phi=low(P.a[0]),hi(P.a[0])
                dt=Ball(float(r))-float(l)
                for name,zr in (("P",P.a[0]),("DP",P.a[1].at(0)),("Pa",P.a[1].at(1)),("Ha",H.a[1].at(1)),("zP",q.a[0].sqrt()*P.a[0]),("sqrtzP",q.a[0].sqrt().sqrt()*P.a[0]),("HP",H.a[0]*P.a[0])):
                    out["integrated"][name]+=dt*mag(zr)
                out["exteriorWidth"]+=dt
            massrows.append((l,r,side,low(q.a[0]),hi(q.a[0]),low(H.a[0]),hi(H.a[0]),plo,phi,low(B.a[0]),hi(B.a[0])))
            out["rows"]+=1
    for g in groups:
        g["integrated"]={k:hi(v) for k,v in g["integrated"].items()}
        g["exteriorWidth"]=hi(g["exteriorWidth"])
    record=dict(part=part,shards=shards,first=int(sel[0]),end=int(sel[-1])+1,metricRows=len(metrics),sides=groups,
                metricSHA256=digest(one(root,"r607-wave-clock.json")),
                fieldSHA256=digest(one(root,"actual-r607-bivariate-jets.npz")))
    certificate=root/f"r607-integrated-wave-{part}.npz"
    np.savez_compressed(certificate, bounds=np.asarray(massrows,dtype="<f8"))
    record["signedCellSHA256"]=digest(certificate)
    outfile=root/f"r607-counter-regular-{part}.json"
    outfile.write_text(json.dumps(record,separators=(",",":"))+"\n")
    print("R607_REGULAR_INSERTION", json.dumps(record),digest(outfile),flush=True)

if __name__=="__main__":
    measure(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
