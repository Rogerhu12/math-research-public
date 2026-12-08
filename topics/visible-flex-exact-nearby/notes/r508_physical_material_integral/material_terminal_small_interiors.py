"""Interior coefficients and quadratic costs of the retained real trace trials."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from material_terminal_moments import MomentMeridian,Bank
from material_terminal_load_budget import field_local,radial_file,sources
from material_terminal_radial_complement import Q,add,leg,product,integral,derivative


def reconstruct(bank,e,l,r,left,right):
    p=e.p+1;n=e.m+1;h=r-l
    bank.prepare(l,r,e.p,e.nodes)
    blocks=[[0. for _ in range(p)] for _ in range(p)]
    for t,w,der,val in zip(e.nodes,e.weights,e.der,e.val):
        D,S,X,_,_=e.forms(bank,l+h*t)
        for i in range(p):
            for j in range(i,p):
                blocks[i][j]-=w*(der[i]*der[j]*D/h+der[i]*val[j]*S+
                                  val[i]*der[j]*S.T+h*val[i]*val[j]*X)
    mult={}
    for k in range(p-1,1,-1):
        pivot=cho_factor(blocks[k][k],lower=True,check_finite=False)
        Y=cho_solve(pivot,np.column_stack([blocks[i][k].T for i in range(k)]),check_finite=False)
        mult[k]=Y
        for i in range(k):
            for j in range(i,k):
                blocks[i][j]-=blocks[i][k] @ Y[:,j*n:(j+1)*n]
    a=[left,right]
    for k in range(2,p):
        a.append(-mult[k] @ np.concatenate(a))
    return np.array(a)


def masses():
    polys=[[Q(1),Q(-1)],[Q(0),Q(1)]]+[
        [c/Q(2*k-1) for c in add(leg(k),leg(k-2),-1)] for k in range(2,7)]
    return [np.array([[float(integral(product(u,v))) for u in basis] for v in basis])
            for basis in (polys,[derivative(x) for x in polys])]


def endpoint_cost(weights,j2,U,coeff):
    f=coeff.reshape(len(U),3)
    d=weights*(f[:,0,None]+j2[None,:]*(f[:,1,None]+f[:,2,None]*j2[None,:]))
    return U.reshape(-1,U.shape[-1]).T @ (d[:,:,None]*U).reshape(-1,U.shape[-1])


def gram(U,M,angular):
    flat=U.reshape(len(U),-1)
    v=(M @ flat).reshape(U.shape)
    return U.reshape(-1,U.shape[-1]).T @ (angular[None,:,None]*v).reshape(-1,U.shape[-1])


def integrate(bank,local,rd,mid,trial,out,part,jobs):
    nodes=np.load(trial/"nodes.npy",mmap_mode="r")
    values=np.load(trial/"values.npy",mmap_mode="r")
    summary=json.loads((trial/"summary.json").read_text())
    if not np.array_equal(nodes,np.r_[rd[:,0],rd[-1,1]]):
        raise ValueError("trial and material cells differ")
    if values.shape[:2]!=(len(nodes),355):raise ValueError("incomplete real trace")
    if summary["files"]!={"nodes.npy":"83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff","values.npy":"7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad","anchor-graphs.npy":"0ac1b2fec285d272db800dc57352002e75c01d334a3cdff786304876cd8c5ff6"}:
        raise ValueError("different source trial table")
    for name in ("nodes.npy","values.npy"):
        with (trial/name).open("rb") as stream:
            if hashlib.file_digest(stream,"sha256").hexdigest()!=summary["files"][name]:
                raise ValueError("changed frozen nodal trial")
    c=values.shape[-1];a=part*(len(nodes)-1)//jobs;b=(part+1)*(len(nodes)-1)//jobs
    out.mkdir(exist_ok=True,parents=True)
    U0=np.lib.format.open_memmap(out/"interiors.npy",mode="w+",dtype="<f8",shape=(b-a,5,355,c))
    mv,md=masses();e=MomentMeridian(354,6);j2=(3*np.arange(355))**2;w=e.weight
    g={k:np.zeros((c,c)) for k in ("material","gradientAndPotential","oldRadial","midpointRadial","caps")}
    for i in range(a,b):
        l,r=nodes[i:i+2];h=r-l
        v=reconstruct(bank,e,l,r,values[i],values[i+1])
        U0[i-a]=v[2:]
        U=v.copy();U[0]=.5*(v[0]+v[1]);U[1]=.5*(v[1]-v[0])
        g["oldRadial"]+=endpoint_cost(w,j2,v,rd[i,2:])
        g["midpointRadial"]+=endpoint_cost(w,j2,U,mid[i,2:])
        disp=gram(v,mv,w)*h
        ang=gram(v,mv,w*j2)*h
        time=gram(v,md,w)/h
        g["material"]+=disp+ang+time
        # Same diagonal field charges as the complete ordered endpoint comparison.
        (d,k,p),_,_=sources(bank,l,r,local)
        g["gradientAndPotential"]+=d*time+k*ang+p*disp
    if a==0:g["caps"]+=values[0].T @ ((9e-5*w*np.sqrt(1+j2))[:,None]*values[0])
    if b==len(nodes)-1:g["caps"]+=values[-1].T @ ((2.5e-5*w*np.sqrt(1+j2))[:,None]*values[-1])
    U0.flush()
    with (out/"interiors.npy").open("rb") as f:digest=hashlib.file_digest(f,"sha256").hexdigest()
    obj=dict(first=a,end=b,eigenvalues=summary["matchingEigenvalues"],interiorSha256=digest,
             note="floating Gram centers on the represented meridians",forms={k:v.tolist() for k,v in g.items()})
    (out/"summary.json").write_text(json.dumps(obj)+"\n")
    print(json.dumps(dict(first=a,end=b,interiorSha256=digest,
              material=np.diag(g["material"]).tolist(),oldRadial=np.diag(g["oldRadial"]).tolist(),
              midpointRadial=np.diag(g["midpointRadial"]).tolist())),flush=True)


def read_midpoints(paths,rd):
    digest=["900d957563db40444ef7b52bc33b08989e0bd2278f16a3be0f9a38c4a196df8e","9d0c6d13655a939f47fef471444a51428667543090af6a33da24549df7f4c924","7a77d965abef26c016fde5c7f18e99d2d73eace62ddd2f5e2f9bc752715b9c28","f7dff5122e98ae623fa1545c3680e948ea89a27d695250df52bd039f5684868d"]
    if len(paths)!=len(digest):raise ValueError('need all midpoint pieces')
    parts=[]
    for path,sha in zip(paths,digest):
        raw=path.read_bytes()
        if raw[:8]!=b'MIDJ0001' or hashlib.sha256(raw).hexdigest()!=sha:
            raise ValueError('changed midpoint data')
        parts.append(np.frombuffer(raw,'<f8',offset=8).reshape(-1,23))
    frame=np.concatenate(parts)
    if not np.array_equal(frame[:,:2],rd[:,:2]):
        raise ValueError('changed subdivision')
    return frame[:,2:]


if __name__=="__main__":
    q=argparse.ArgumentParser()
    for k in ("clock","head","radial","local","trial","out"):
        q.add_argument("--"+k,type=Path,required=True)
    for k in ("bank","low-border","high-border","midpoint"):
        q.add_argument("--"+k,type=Path,required=True,action="append")
    q.add_argument("--part",type=int,required=True);q.add_argument("--jobs",type=int,required=True)
    z=q.parse_args()
    if not 0<=z.part<z.jobs:raise ValueError("invalid part index")
    cur=radial_file(z.radial)
    mid=read_midpoints(z.midpoint,cur)
    frames=np.column_stack((cur[:,:2],mid))
    b=Bank(z.bank,z.clock,z.head,None,z.low_border,z.high_border)
    integrate(b,field_local(z.local),cur,frames,z.trial,z.out,z.part,z.jobs)
