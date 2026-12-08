"""Linearize the compact R596 material form on two coupled P6 meridians."""
import argparse
import decimal
import json
from pathlib import Path
import numpy as np
from material_terminal_signed_wave_hessian import (
    Basis, PhysicalField, Scalar, Ball, Taylor, EPS, on_cell, sha,
    wave_basis, wave_data, evaluate_wave, complex_wave, complex_rows,
    rows as raw_rows, projection, save_rows)

class Cutoff:
    """Convolve a linear ramp with the normalized even flat bump on [-1/16,1/16]."""
    def __init__(self,count=2048):
        c=decimal.Context(prec=64)
        mesh=np.linspace(-1.,1.,count+1)
        def weight(x):
            z=decimal.Decimal.from_float(float(x))
            if abs(z)==1:return 0.
            # z is dyadic with denominator 1024; its square and 1-z*z are exact.
            a=c.divide(decimal.Decimal(-1),1-z*z)
            return float(c.exp(a))
        v=np.array([weight(x) for x in mesh])
        self.l,self.r=mesh[:-1],mesh[1:]
        self.mi=np.maximum(0.,np.minimum(v[:-1],v[1:])*(1-4e-15)-1e-305)
        self.ma=np.maximum(v[:-1],v[1:])*(1+4e-15)+1e-305
        self.dlo=np.sum(self.mi)*(1-1e-11)
        self.dhi=np.sum(self.ma)*(1+1e-11)
        self.dz=2/count
    def ramp(self,l,r,center):
        # The two decimal centers are represented with an outward endpoint pad.
        a=16*(l-center)-2e-13;b=16*(r-center)+2e-13
        if b<=-2:return Ball(0.),Ball(0.)
        if a>=2:return Ball(1.),Ball(0.)
        small=self.mi@np.clip((a-self.r+1)/2,0,1)/self.dhi
        large=self.ma@np.clip((b-self.l+1)/2,0,1)/self.dlo
        inside=np.maximum(0.,np.minimum(self.r,a+1)-np.maximum(self.l,b-1))
        outside=np.maximum(0.,np.minimum(self.r,b+1)-np.maximum(self.l,a-1))
        ds=self.mi@inside*8/(self.dhi*self.dz)
        dl=self.ma@outside*8/(self.dlo*self.dz)
        return (Ball.endpoints(max(0.,small-2e-10),min(1.,large+2e-10)),
                Ball.endpoints(max(0.,ds-2e-9),min(8.,dl+2e-9)))
    def values(self,l,r):
        if r<=4.29-3e-13 or l>=7.11+3e-13:return None
        if l>=4.54+3e-13 and r<=6.86-3e-13:return Ball(1.),Ball(0.)
        a,b=self.ramp(l,r,4.415);c,d=self.ramp(l,r,6.985)
        return a-c,b-d

def strip_rows(fields,wr,ws):
    w,u,k,p,a,W,C,M,X,J,v,q=fields
    mag=lambda z:float(np.max(z.rng().mag()))
    value,pt,tt=[96*mag(z) for z in (v,p,q)]
    iw=mag(w.recip());t=iw*iw;uu=mag(u);kk=mag(k);ka=kk*t;va=768*value
    cv=1+t*((64*96**2+80*96)*value+uu*pt)
    mv=t*(768*pt+uu*va);xv=1+t*(tt+uu*pt)
    maxW=2*value+t*(pt**2+va**2)
    invC=50.;Y=(mv**2+ka*maxW)*invC
    r,rt,ra,rta=wr;s,st,sa,sta=ws
    aa=ra*sa;cross=rt*sa+ra*st
    H=2.34*(cv*rt*st+mv*cross+(xv+Y)*aa+2*kk*r*s)
    N=1.5*1.77*H+2.34*ka*aa*invC
    A=2.34*t*(rt*st+Y*invC*aa)
    B=2.34*t*(cross+2*mv*invC*aa)
    D=2.34*t*aa
    Dt=(2*uu+3*1.77*(pt*xv+va*mv)+8)*D+2.34*t*(rta*sa+ra*sta)
    return np.array([2*N,2*pt*t*N+uu*(A+D)+Dt,B,2*va*t*N+uu*B,A,D])*1.02+1e-180

def typed(b,base,rv,sv,analytic,cut):
    w,u,k,p,a,W,C,M,X,J,v,q=base
    R,Rt,Ra,Rta=rv;S,St,Sa,Sta=sv
    chi,cp=map(Taylor.const,cut)
    iw=(w*w).recip();K=k*iw;ic=C.recip();iW=W.recip()
    Y=(M*M+K*W)*ic;aa=Ra*Sa;cross=Rt*Sa+Ra*St
    H=-J*(C*Rt*St-M*cross+((1-chi)*X+chi*Y)*aa+2*k*R*S)
    N=-1.5*H*iW-J*chi*K*ic*aa
    A=-J*iw*(Rt*St-chi*Y*ic*aa)
    B=J*iw*(cross-2*chi*M*ic*aa)
    D0=-J*iw*aa
    Dt=(1-chi)*((-2*u+3*(p*X+a*M)*iW)*D0-J*iw*(Rta*Sa+Ra*Sta))-cp*D0
    D=(1-chi)*D0
    z=[2*N,-2*p*iw*N+u*(A-D)-Dt,B,-2*a*iw*N-u*B,A,D]
    v,g,B,s,A,d=[projection(b,x,h,j in (2,3)) for j,(x,h) in enumerate(zip(z,analytic))]
    n=Ball(3*np.arange(47))
    return v-(s+A*n)*n,g-B*n,d

def energies(f,g,length):
    n=3*np.arange(47);w=Ball(np.where(n,.5,1.))
    def square(row,weight):
        s=Ball(0.)
        for i in range(4):
            for j in range(i%2,4,2):s=s+(row.a[i]*row.a[j]*weight).sum()/(1+i+j)
        rem=(Ball(row.e)*Ball(row.e)*weight).sum().mag()
        return (np.sqrt(max(0.,float(s.mag())))+np.sqrt(float(rem)))**2
    return float(length.mag()*(square(f,w/(1+n*n))+square(g,w))*(1+500*EPS)+1e-220)

def old_rows(tape,index,a,b):
    row=tape[index]
    if row[0]!=a or row[1]!=b:raise ValueError("different complete physical clock")
    out=[]
    for t in row[2:].reshape(2,5,47):
        out.append(Taylor([Ball(x) for x in t[:4]],t[4]))
    return out

def main(o):
    if sha(o.clock)!="279e53c1f37d8317e61f2ac62dfe4720a554c3f44d3c6eeb85e47e3b2662af6a":
        raise ValueError("different meridian clock")
    frames=json.loads((o.inside/"summary.json").read_text())
    ip=o.inside/"interiors.npy"
    if sha(ip)!=o.interior_sha or o.interior_sha!=frames["interiorSha256"]:raise ValueError("different frozen meridians")
    left,right=frames["first"],frames["end"]
    npth=o.trace/"nodes.npy";vp=o.trace/"values.npy"
    if sha(npth)!="83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff" or sha(vp)!="7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad":raise ValueError("different trace")
    receipt=json.loads((o.first_bank/"signed.json").read_text())
    bankfile=o.first_bank/"row.bin"
    with bankfile.open("rb") as reader:
        header=reader.read(8)
    digest=sha(bankfile)
    usable=(digest==receipt["rowSha256"] and header==b"HESSR046" and
            bankfile.stat().st_size==8+472*8*receipt["pieces"] and
            (receipt["first"],receipt["end"],receipt["test"],receipt["other"],
             receipt["input"])==(left,right,1,1,o.interior_sha))
    print(json.dumps(dict(priorDensityUsed=usable,priorSize=bankfile.stat().st_size,
                         priorHeader=header.hex(),priorDigest=digest,expected=receipt["rowSha256"])),flush=True)
    tape=np.memmap(bankfile,"<f8","r",offset=8).reshape((-1,472)) if usable else None
    nodes=np.load(npth);tr=np.load(vp,mmap_mode="r");inside=np.load(ip,mmap_mode="r")
    z=Scalar(o.area/"meta.json",o.area/"jets.bin");b=Basis(4096);af=PhysicalField(z,b)
    basis=wave_basis(b);cutoff=Cutoff()
    clock=[json.loads(x) for x in o.clock.read_text().splitlines()]
    ends=np.array([d["r"] for d in clock]);idx=0;tot=np.zeros(3);edges=[[],[],[]]
    target=[(1,1),(1,3),(3,3)]
    o.output.mkdir(parents=True,exist_ok=True)
    banks=[(o.output/f"rows{k}.bin").open("wb") for k in range(3)]
    for f in banks:f.write(b"HESSR046")
    for i in range(left,right):
        l,r=nodes[i:i+2];h=Ball(r)-l
        def wave(j):
            a=np.vstack((tr[i:i+2,:,j],inside[i-left,:,:,j]))
            return wave_data(a,basis),complex_wave(a,float((h.c-h.r)*(1-EPS)))
        waves={j:wave(j) for j in (1,3)};last=l
        at=np.searchsorted(ends,l,side="right")
        while at<len(clock) and clock[at]["l"]<r:
            c=clock[at];at+=1;lo=max(l,c["l"]);hi=min(r,c["r"])
            cuts=np.unique(np.r_[lo,z.times[(lo<z.times)&(z.times<hi)],[x for x in (5.05,6.) if lo<x<hi],hi])
            for low,high in zip(cuts,cuts[1:]):
                points=np.unique(np.linspace(low,high,3))
                for a,e in zip(points,points[1:]):
                    if a!=last or e<=a:raise ValueError("discontinuous time partition")
                    last=e
                    base=on_cell(af,c,a,e,physical=True);ch=cutoff.values(a,e)
                    act={j:evaluate_wave(waves[j][0],l,r,a,e) for j in (1,3)}
                    for k,(js,jt) in enumerate(target):
                        if k==0 and ch is None and tape is not None:
                            f,g=old_rows(tape,idx,a,e)
                            d=None
                        else:
                            ac=(strip_rows if ch else complex_rows)(base,waves[js][1],waves[jt][1])
                            args=(b,base,act[js],act[jt],ac)
                            f,g,d=typed(*args,ch) if ch else raw_rows(*args)
                        save_rows(banks[k],a,e,(f,g))
                        tot[k]=np.nextafter(tot[k]+energies(f,g,Ball(e)-a),np.inf)
                        if (i==0 and a==l) or (i==len(nodes)-2 and e==r):
                            side=-1 if i==0 else 1
                            if d is None:val=dict(receipt["cut46ProjectedSquared"])[side]
                            else:
                                point=sum((v*side**n for n,v in enumerate(d.a)),Ball(0.))
                                bd=Ball(point.mag())+d.e;val=float((Ball(np.r_[1.,np.full(46,.5)])*bd*bd).sum().mag())
                            edges[k].append([side,val])
                    idx+=1
        if last!=r:raise ValueError("missing hierarchical time cell")
    if tape is not None and idx!=len(tape):raise ValueError("unused first-column rows")
    for f in banks:f.close()
    ans=dict(first=left,end=right,cells=idx,dualSquared=tot.tolist(),endSquared=edges,
             hashes=[sha(o.output/f"rows{k}.bin") for k in range(3)])
    (o.output/"report.json").write_text(json.dumps(ans)+"\n")
    print(json.dumps(ans),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for key in ("clock","area","trace","inside","first-bank","output"):
        p.add_argument("--"+key,required=True,type=Path)
    p.add_argument("--interior-sha",required=True);main(p.parse_args())
