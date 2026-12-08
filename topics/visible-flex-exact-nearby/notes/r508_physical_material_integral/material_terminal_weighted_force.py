"""A continuous weighted time dual for the signed reference-force uncertainty."""
import argparse
import json
from pathlib import Path
import numpy as np
from material_terminal_refined_source import one,sha


def diagonal(q2,h,j,W):
    m=np.where(j,.5,1.)
    nu=W[:,2,None]+9*j*j*W[:,1,None]
    dt=W[:,0,None]
    s2=h[:,None]**2*nu/dt
    s=np.sqrt(s2)*(1+2e-12)+1e-140
    # Exact harmonic endpoint stiffness equals k |b-a|^2 + g(|a|^2+|b|^2).
    # s/sinh(s) >= max(0,1-s^2/6), tanh(s/2) >= s/(2+s).
    k=(m*dt/h[:,None])*np.maximum(0.,1.-s2*(1+2e-12)/6-2e-12)*(1-2e-12)
    g=(m*h[:,None]*nu/(2+s))*(1-2e-12)
    b=np.zeros((len(h)+1,len(j)));b[:-1]=g;b[1:]+=g;b*=1-2e-12
    # Harmonic shape lies under the affine height joining its two boundary values.
    fi=np.sqrt(q2*h[:,None]/3)*(1+2e-12)+1e-158
    f=np.zeros_like(b);f[:-1]=fi;f[1:]+=fi;f*=1+2e-12
    # Positive elimination of a grounded one-dimensional resistor chain.
    ground=b.copy();source=f.copy()
    for i in range(len(h)):
        fwd=k[i]/(ground[i]+k[i])
        ground[i+1]+=fwd*ground[i]
        source[i+1]+=fwd*source[i]
    x=np.zeros_like(b);x[-1]=source[-1]/ground[-1]
    for i in range(len(h)-1,-1,-1):
        x[i]=(source[i]+k[i]*x[i+1])/(ground[i]+k[i])
    # Verify the dyadic candidate by a componentwise supersolution. Difference
    # is rounded after subtraction of exact binary inputs. The local error is
    # proportional to the absolute FLUX, including a harmless underflow floor.
    X=x.astype(np.longdouble);mass=b.astype(np.longdouble)
    edge=k.astype(np.longdouble)*(X[:-1]-X[1:])
    raw=mass*X;rad=np.abs(raw);raw[:-1]+=edge;raw[1:]-=edge
    rad[:-1]+=abs(edge);rad[1:]+=abs(edge)
    short=np.maximum(0,(f.astype(np.longdouble)-raw+
                        2e-14*(rad+f)+1e-145)/mass).max(axis=0)
    X+=short*(1+1e-10)+1e-140
    nodal=np.sum(f.astype(np.longdouble)*X,axis=0)*(1+2e-10)
    zero=np.sum(q2/(m[None,:]*(nu+9*dt/(h[:,None]**2))),axis=0)*(1+2e-10)
    direct=np.sum(q2/(m*nu),axis=0)*(1+2e-10)
    both=np.asarray(nodal+zero,dtype=float)*(1+2e-10)+1e-145
    squares=np.minimum(direct,both)*(1+2e-10)+1e-145
    return squares,both,direct,np.asarray(short,float)


def run(root):
    grid=None;Q=np.zeros((4119,355))
    for tag,l,r in (("low",0,25),("middle",25,47),("high",47,355)):
        path=one(root,"signed-q-integrals-"+tag+".npz")
        if tag=="high" and sha(path)!="1b9ab1c8900618bf1c0ee4a8307c0dc2ce6cdde5b7cfe541ec7758ab96de2af7":
            raise ValueError("old measured high force")
        with np.load(path,allow_pickle=False) as data:
            if not np.array_equal(data["order"],np.arange(l,r)):raise ValueError("angular order")
            if grid is not None and not np.array_equal(grid,data["nodes"]):raise ValueError("radial mesh")
            grid=data["nodes"];Q[:,l:r]=data["q2"]
    if len(grid)!=4120 or np.any(np.diff(grid)<=0) or np.any(Q<0) or not np.isfinite(Q).all():
        raise ValueError("invalid norm input")
    h=np.diff(grid);out=[];j=np.arange(355)
    for name,digest in (("new.ndjson","e1d25e939ef186ea52d6fd6c3e98e3758618e7187dfcf23c0e7fd483cb4b1848"),
                        ("posterior.ndjson","fcca04d56dea6bef5cc1e339709f36c147fc336091e7616230bdd19dbf64b0ff")):
        p=one(root,name)
        if sha(p)!=digest:raise ValueError("different weight table")
        rows=np.array([json.loads(line) for line in p.read_text().splitlines()])
        W=np.stack([np.max(rows[(rows[:,0]<r)&(rows[:,1]>l)][:,[2,4,5]],axis=0)
                    for l,r in zip(grid[:-1],grid[1:])])
        W=(.05*W+[1e-10,1e-10,1e-9])*(1-1e-10)
        sq,both,direct,resid=diagonal(Q,h,j,W)
        groups=[float(np.sqrt(np.sum(sq[l:r]))*(1+1e-10)) for l,r in ((0,1),(1,25),(25,47),(47,355))]
        wv=W[:,2,None]+9*j*j*W[:,1,None];m=np.where(j,.5,1.)
        # The direct local ordering identifies precise original force cells
        # where more input resolution could reduce the remaining radius.
        direct_local=Q/(wv*m)
        hot=np.argsort(direct_local[:,:47].sum(axis=1))[-12:][::-1]
        out.append(dict(table=name,angularGroups=groups,all=float(np.sqrt(sq.sum())*(1+1e-10)),
            direct=float(np.sqrt(direct.sum())*(1+1e-10)),maxSupersolutionShift=float(resid.max()),
            dominantOrders=np.argsort(sq)[-12:][::-1].tolist(),directLowHotCells=hot.tolist(),
            directLowHotFractions=(direct_local[hot,:47].sum(axis=1)/direct_local[:,:47].sum()).tolist()))
    print(json.dumps(dict(field="R596",method="harmonic trace and all zero-boundary functions",
                          groups=["0","1..24","25..46","47..354"],results=out)),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("folder",type=Path)
    run(p.parse_args().folder)
