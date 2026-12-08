"""Compare complete fixed P6 meridians with the physical zero-moment radial tests."""
import argparse
import bisect
import json
from fractions import Fraction
from pathlib import Path
import numpy as np
from material_terminal_directed_rayleigh import Angular,digest,muladd,wave
from material_terminal_wave_energy import table
from material_terminal_moments import Bank
from r508_material_scalar import Ball,EPS


def leg(x,n):
    p=[x*0+1,x]
    for k in range(2,n+1):
        p.append(((2*k-1)*x*p[-1]-(k-1)*p[-2])/k)
    return p


def gl10():
    nodes=[];weights=[]
    for mid in np.polynomial.legendre.leggauss(10)[0]:
        lo,hi=float(mid)-3e-14,float(mid)+3e-14
        if leg(Fraction(lo),10)[-1]*leg(Fraction(hi),10)[-1]>=0:
            raise ArithmeticError("invalid Gauss bracket")
        x=Ball.endpoints(lo,hi);p=leg(x,10)
        d=10*(p[-2]-x*p[-1])/(1-x*x)
        nodes.append(x);weights.append(Ball(2.)/((1-x*x)*d*d))
    def stack(v):
        return Ball(np.array([a.c for a in v])[:,None],np.array([a.r for a in v])[:,None])
    return stack(nodes),stack(weights)


def integral_square(v,weights,half,n):
    return ((v*v).sum(axis=-1)*weights).sum()*half/n


def energies_by_mode(co,h):
    b=list(map(Ball,co));p=[Ball(0.) for _ in b]
    p[0]=(b[0]+b[1])*.5;p[1]=(b[1]-b[0])*.5
    for k in range(2,7):
        v=b[k]/(2*k-1);p[k]=p[k]+v;p[k-2]=p[k-2]-v
    val=sum((v*v/(2*k+1) for k,v in enumerate(p)),Ball(0.))*h
    der=(b[1]-b[0])*(b[1]-b[0])
    for k in range(2,7):
        der=der+4*b[k]*b[k]/(2*k-1)
    j=np.arange(355);w=Ball(np.where(j,.5,1.))
    return [der/h*w,val*Ball((3*j)**2)*w,val*w]


def run(o):
    if digest(o.local)!="eb2144198e18b67149e8bc52e410aaf0a75a6e78c39e7145d53ba30f1aeb7fa0":
        raise ValueError("different complete field envelope")
    fee=table(o.local);rem=table(o.remainder)
    bank=Bank(o.bank,o.clock,o.head);ang=Angular(4096)
    q,gw=gl10();wt=Ball(gw.c[:,0],gw.r[:,0]);freq=3*np.arange(355)
    nd,vv=o.trace/"nodes.npy",o.trace/"values.npy"
    if digest(nd)!="83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff" or digest(vv)!="7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad":
        raise ValueError("changed frozen trace")
    nodes=np.load(nd);values=np.load(vv,mmap_mode="r")
    folder=o.inside;ref=json.loads((folder/"summary.json").read_text());f=folder/"interiors.npy"
    if digest(f)!=o.interior_sha or ref["interiorSha256"]!=o.interior_sha:
        raise ValueError("changed frozen lifts")
    a,b=ref["first"],ref["end"];ins=np.load(f,mmap_mode="r")
    tests=[(1,1),(3,3),(1,3)];acc=[Ball(0.) for _ in tests]
    energies={k:Ball(np.zeros(355)) for k in (1,3)}
    tape=[];old=-1
    for i in range(a,b):
        l,r=nodes[i:i+2];h=Ball(r)-l
        original=fee(l,r)[:4];delta=rem(l,r);coeff={};en={}
        for k in (1,3):
            co=np.vstack((values[i:i+2,:,k],ins[i-a,:,:,k]))
            field=ang.series(co);tang=ang.series(-co*freq,odd=True)
            tang.r=tang.r+np.sum(np.abs(co)*freq,axis=-1,keepdims=True)*4*EPS+1e-223
            coeff[k]=(field,tang)
            ek=energies_by_mode(co,h);energies[k]=energies[k]+sum(ek,Ball(0.))
            en[k]=np.sqrt([float(z.sum().mag()) for z in ek])*(1+12*EPS)+1e-150
        direct=np.zeros(3)
        for z,(j,k) in enumerate(tests):
            t,s,v=en[j];u,y,w=en[k];d,m,g,p=delta
            direct[z]=d*t*u+m*(s*u+t*y)+g*s*y+(p+original[3])*v*w
        mm=[0.,0.,0.,0.];left=l;j=bisect.bisect_right(bank.starts,l)-1
        pieces=[];proj={k:[np.zeros((m+1,ang.n)) for m in (5,4,4)] for k in coeff}
        while left<r:
            row=bank.rows[j][0];u,v=row[:2];right=min(v,r)
            if not u<=left<right:raise ValueError("missing physical cell")
            if j!=old:
                inp=bank.data(j);sy=[ang.series(inp[:,k],odd=(k==1),half=True) for k in range(4)];old=j
            seg=Ball(right)-left
            def local(x,y):return ((Ball(left)-x)+(Ball(right)-y)+seg*q)/(Ball(y)-x)
            x=local(l,r);y=local(u,v);pval=leg(x,5)
            d,s,g,p=[muladd(z,y) for z in sy]
            fun={}
            for k,(field,tang) in coeff.items():
                rv,rt,ra=wave(field,tang,x,h);terms=(d*rt+s*ra,s*rt+g*ra,p*rv)
                fun[k]=terms
                for fit,z in zip(proj[k],terms):
                    for n in range(len(fit)):
                        fit[n]+=(2*n+1)*.5*float(seg.c/h.c)*np.sum(gw.c*pval[n].c*z.c,axis=0)
            pieces.append((pval,fun,seg/2))
            mm=np.maximum(mm,row[2:6]);left=right;j+=1
        out=[]
        for sidx,(j,k) in enumerate(tests):
            t,s,v=en[j];u,y,w=en[k]
            direct[sidx]+=mm[0]*t*u+mm[1]*(s*u+t*y)+mm[2]*s*y+mm[3]*v*w
            acc[sidx]=acc[sidx]+(1+40*EPS)*direct[sidx]+1e-225
        e=(mm+original)*(1+2e-10)+1e-140
        for k in coeff:
            er=[Ball(0.),Ball(0.),Ball(0.)]
            for basis,fun,half in pieces:
                for m,(fit,z) in enumerate(zip(proj[k],fun[k])):
                    diff=z
                    for n,c in enumerate(fit):
                        diff=diff-basis[n]*Ball(c[None,:])
                    er[m]=er[m]+integral_square(diff,wt,half,ang.n)
            norms=np.sqrt([float(v.mag()) for v in er])
            t,th,v=en[k]
            raw=norms[0]+(e[0]*t+e[1]*th)
            raw+=float(h.mag())/11*(1062*(norms[1]+e[1]*t+e[2]*th)+norms[2]+e[3]*v)
            out.append(raw*raw/.0998*(1+1e-11)+1e-225)
        tape.append([l,r,*out])
    summary={"first":a,"end":b,"remainderAndBank":[float(z.mag()) for z in acc],"tests":tests,
             "remainderInput":digest(o.remainder)}
    for k,vec in energies.items():
        sums=[vec.at(slice(l,r)).sum().hull() for l,r in ((0,47),(47,129),(129,257),(257,355))]
        summary["bands"+str(k)]=sums
        summary["radial"+str(k)]=float(Ball(np.array(tape)[:,2 if k==1 else 3]).sum().mag())
    arr=np.array(tape,dtype="<f8");o.out.write_bytes(b"ZTEST001"+arr.tobytes())
    mode=np.array([[vec.c,vec.r] for vec in energies.values()],dtype="<f8")
    np.save(o.out.with_suffix(".npy"),mode);summary["modeSha"]=digest(o.out.with_suffix(".npy"))
    summary["tapeSha"]=digest(o.out);print(json.dumps(summary),flush=True)
    o.out.with_suffix(".json").write_text(json.dumps(summary)+"\n")


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("clock","head","local","remainder","trace","inside","out"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--bank",type=Path,required=True,action="append");p.add_argument("--interior-sha",required=True)
    run(p.parse_args())
