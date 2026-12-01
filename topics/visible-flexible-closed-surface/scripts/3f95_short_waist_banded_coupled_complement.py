"""Exact nested initialization and banded full-metric normal steps on the R433 complement."""
import argparse
import importlib.util
from pathlib import Path
import sys
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import cholesky_banded,cho_solve_banded

def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+".py"))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod

B=module("3f95_short_waist_coupled_complement_steps");P=B.P;F=P.F

def elevate(old,spans,modes):
    with np.load(old,allow_pickle=False) as f:
        cs=f["c"].copy();src=str(f["src"]);s=int(f["spans"]);k=int(f["modes"]);target=str(f["target"])
    if spans!=2*s or modes<k:raise ValueError("require exact dyadic radial elevation and no angular truncation")
    class Model: q0=1.
    before=F.Shape(Model(),s,k);after=F.Shape(Model(),spans,modes)
    out=np.zeros(after.shape)
    extra=np.linspace(0,1,spans+1)[1::2]
    if not np.array_equal(np.linspace(0,1,spans+1)[::2],np.linspace(0,1,s+1)):raise ValueError("unmatched stored knots")
    for col,(_,axis) in enumerate(before.columns):
        base=BSpline(before.b.t,before.T[col]@cs[:,col],5)
        fine=base
        for t in extra:fine=fine.insert_knot(t)
        if not np.array_equal(fine.t,after.b.t):raise ValueError("unexpected elevated knot vector")
        if axis in (0,1):
            out[0,col]=fine.c[0];out[1:,col]=fine.c[2:-3]
        else:
            out[0,col]=fine.c[1];out[1:-1,col]=fine.c[3:-3]
        rebuilt=BSpline(after.b.t,after.T[col]@out[:,col],5)
        t=np.unique(np.r_[after.b.t,np.linspace(0,1,309)+0.00007]);t=t[t<=1]
        for a in range(3):
            err=np.max(abs(base(t,a)-rebuilt(t,a)))
            if err>4e-11*max(1.,np.max(abs(base(t,a)))):raise ValueError("physical derivative mismatch")
    return dict(c=out,src=src,spans=spans,modes=modes,target=target)

def add(B,ids,matrix):
    if not len(ids):return  # The clamped opening has no observable position columns.
    i,j=np.tril_indices(len(ids));dis=ids[i]-ids[j]
    if np.min(dis)<0 or np.max(dis)>=len(B):raise ValueError("physical radial support exceeds band")
    B[dis,ids[j]]+=matrix[i,j]

def directions(grids,c,cap):
    n,m=c.shape;s=c.size;dim=8*m
    normal=np.zeros((dim,s));rhs=np.zeros(s);pen=np.zeros_like(normal);reg=np.zeros_like(normal);rb=np.zeros(s)
    total=0
    for grid in grids:
        g,V,U,err=grid.calc(c);w=np.sqrt(1+15*(err/max(err.max(),1e-15))**4)
        total+=err.size
        for ri in range(len(grid.q)):
            r=grid.rad[0][ri];dr=grid.rad[1][ri]
            rr=np.flatnonzero(np.any((r!=0)|(dr!=0),axis=1));r=r[rr];dr=dr[rr]
            a,b=grid.ang[0],grid.ang[1]/grid.f[ri]
            def inner(q,o):return np.einsum("ui,uic->uc",q,o,optimize=True)[:,None,:]
            J=np.stack((2*inner(V[ri],a)*dr,np.sqrt(2)*(inner(U[ri],a)*dr+inner(V[ri],b)*r),2*inner(U[ri],b)*r),axis=1)
            mat=(w[ri,:,None,None,None]*J).reshape(3*grid.nu,-1)
            ids=(rr[:,None]*m+np.arange(m)).ravel()
            add(normal,ids,mat.T@mat);rhs[ids]-=mat.T@(g[ri]*w[ri,:,None]).ravel()
        rows,bounds=grid.curvature_contacts(c,c,cap-.04)
        for jac,b in zip(rows,bounds):
            ids=np.flatnonzero(jac);f=np.clip((.04-b)/.04,0.,2.)**2/max(1,len(rows))
            if len(ids):
                row=jac[ids];add(pen,ids,np.outer(row,row)*f)
                rb[ids]+=f*min(0.,b+.038)*row
    normal/=total;rhs/=total
    grid=grids[0];num=len(grid.q)
    for col,(k,_) in enumerate(grid.shape.columns):
        R=[grid.rad[j][...,col] for j in range(3)];f=grid.f[:,None]
        H=R[1].T@R[1]+(1+k*k)*(R[0]/f).T@(R[0]/f)
        H+=.001*(R[2].T@R[2]+2*k*k*(R[1]/f).T@(R[1]/f)+k**4*(R[0]/f**2).T@(R[0]/f**2))
        H.flat[::n+1]+=1e-7
        for off in range(n):
            coeff=np.diagonal(H,offset=-off)/num
            if np.any(coeff):
                if off*m>=dim:raise ValueError("Riesz support")
                reg[off*m,col:(n-off)*m:m]+=coeff
    out=[]
    for mu,wall in ((.002,0),(.002,1),(.0002,.2),(.0002,4),(.02,4),(.02,.1)):
        L=normal+mu*reg+wall*pen;L[0]+=1e-12
        fac=cholesky_banded(L,lower=True,overwrite_ab=True,check_finite=False)
        out.append(cho_solve_banded((fac,True),rhs+wall*rb,check_finite=False))
    return out

if __name__=="__main__":
    if "--lift" in sys.argv:
        p=argparse.ArgumentParser();p.add_argument("--lift",action="store_true");p.add_argument("parent",type=Path);p.add_argument("out",type=Path)
        p.add_argument("--spans",type=int,required=True);p.add_argument("--modes",type=int,required=True)
        o=p.parse_args();np.savez(o.out,**elevate(o.parent,o.spans,o.modes));print(F.digest(o.out))
    else:
        B.directions=directions;P.subproblem=B.solve;P.main()

