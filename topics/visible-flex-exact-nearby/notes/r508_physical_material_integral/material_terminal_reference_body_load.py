"""Integrate the signed reference high forcing on every retained material trial and its radial complement."""
import argparse
import json
from pathlib import Path
import numpy as np
from material_terminal_directed_rayleigh import gl8,digest
from r508_material_scalar import Ball


def upper(value):
    return np.maximum(0.,value.c+value.r)*(1+4e-14)+1e-175


def run(o):
    if digest(o.nodes)!="83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff":
        raise ValueError("unexpected material endpoints")
    nodes=np.load(o.nodes)
    data=[]
    hashes=[]
    for path in sorted(o.force.rglob("force-*.json")):
        rows=json.loads(path.read_text())
        binary=path.with_suffix(".bin")
        coeff=np.memmap(binary,dtype="<f8",mode="r")
        if coeff.size!=len(rows)*308*10:raise ValueError("different high source dimensions")
        hashes.append([digest(path),digest(binary)])
        coeff=coeff.reshape(-1,308,10)
        data.extend((r[0],r[1],coeff[k]) for k,r in enumerate(rows))
    data.sort(key=lambda x:x[0])
    if len(data)!=11906 or data[0][0]!=nodes[0] or data[-1][1]!=nodes[-1] or any(x[1]!=y[0] for x,y in zip(data,data[1:])):
        raise ValueError("incomplete signed material source")
    x,w=gl8()
    one=Ball(np.ones_like(x.c))
    freq=3*np.arange(47,355)
    energy=[]
    pos=0
    with o.output.open("wb") as f:
        f.write(b"HBOD0355")
        for l,r in zip(nodes,nodes[1:]):
            h=Ball(r)-l
            moment=[Ball(np.zeros(308)) for _ in range(7)]
            radii=[Ball(np.zeros(308)) for _ in range(7)]
            weight=[h*(1+freq**2)/112]*2+[Ball(2.)/(h*(2*k-1)) for k in range(2,7)]
            anchor=data[pos][2][:,0].copy()
            zero=Ball(0.);whole=Ball(0.)
            a=l
            while a<r:
                lo,hi,c=data[pos];b=min(hi,r)
                if not lo<=a<b or np.min(c[:,9])<0:raise ValueError("bad physical force cell")
                length=Ball(b)-a
                loc=lambda e,t:((Ball(a)-e)+(Ball(b)-t)+length*x)/(Ball(t)-e)
                s=loc(l,r);y=loc(lo,hi)
                L=[one,s]
                for k in range(2,7):L.append(((2*k-1)*s*L[-1]-(k-1)*L[-2])/k)
                basis=[(one-s)/2,(one+s)/2]+[(L[k]-L[k-2])/(2*k-1) for k in range(2,7)]
                poly=Ball(c[:,8])
                for k in range(7,-1,-1):poly=poly*y+c[:,k]
                for k,phi in enumerate(basis):
                    moment[k]=moment[k]-(w*poly*phi).sum(axis=0)*length/2
                    # Positive Gauss coefficients integrate phi^2 exactly.
                    rms=np.sqrt(upper((w*phi*phi).sum()/2))*(1+5e-15)+1e-170
                    radii[k]=radii[k]+length*rms*c[:,9]
                tail=(Ball(np.abs(c[:,1:9])).sum(axis=1)+c[:,9])
                delta=np.abs(c[:,0]-anchor)*(1+2e-15)+1e-175
                zon=tail+delta;allmag=tail+np.abs(c[:,0])
                zero=zero+2*(zon*zon).sum()*length*(h/11)*(h/11)
                whole=whole+2*(allmag*allmag/(1+freq**2)).sum()*length
                a=b
                if b==hi:pos+=1
            ersq=Ball(0.)
            for k in range(7):
                # Record the exact binary64 center; all evaluation and
                # arbitrary physical time remainders enter the dual fee.
                e=Ball(moment[k].r)+radii[k]
                ersq=ersq+(e*e/weight[k]).sum()
                f.write(np.asarray(moment[k].c,dtype="<f8").tobytes())
            energy.append([l,r,float(upper(ersq)),float(upper(zero)),float(upper(whole))])
    if pos!=len(data):raise ValueError("unused source intervals")
    eb=np.array(energy,dtype="<f8")
    epath=o.output.with_suffix(".energy")
    epath.write_bytes(b"HBENER01"+eb.tobytes())
    ans=dict(panels=len(eb),sourceCells=pos,fileSHA=digest(o.output),energySHA=digest(epath),
             normalizedLow=47,normalizedHigh=354,physicalSign="-w^2 F W^(-3/2)",
             sha256OfInputList=__import__("hashlib").sha256(json.dumps(hashes).encode()).hexdigest(),
             normsUpper=(np.sqrt(np.sum(eb[:,2:],axis=0)*(1+2e-11))*(1+1e-13)).tolist())
    o.output.with_suffix(".json").write_text(json.dumps(ans)+"\n")
    print(json.dumps(ans),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("force","nodes","output"):p.add_argument("--"+k,type=Path,required=True)
    run(p.parse_args())
