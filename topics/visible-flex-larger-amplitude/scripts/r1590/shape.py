"""Direct finite conic duality for physical R1586 Codazzi constraints.
The primary cone yields the entire sampled shape, including its actual Gauss
determinant; the independent support audit differentiates its adjoint tests.
"""
import json
import os
from pathlib import Path

import clarabel
import cvxpy as cp
import numpy as np
from scipy.sparse import coo_matrix

from weak import SCALES, WeakSupport, profile


def operators(problem, angular):
    f = problem.f[0,:,0]
    width = problem.dx[:,0,0]
    nodes = len(width)
    j = problem.j
    m = len(j)
    q = 2*np.pi*(np.arange(angular)+.371)/angular
    co = np.cos(j[:,None]*q)
    si = np.sin(j[:,None]*q)
    nr = nodes*len(f)*angular
    shape=(nodes,len(f),angular)
    columns = np.arange(nr).reshape(shape)
    weight = np.broadcast_to(problem.weight,shape)
    p = np.broadcast_to(problem.p,shape)
    iq = np.broadcast_to(np.arange(angular),shape)
    triples=[[],[],[]]

    # Row order = [all nodal cosine phi coordinates, nonzero sine psi].
    # Columns are [H, (l-n)/2, m], each flattened meridian then angle.
    block = nodes*m
    for side in (0,1):
        step = f if side else 1-f
        derivative = (1 if side else -1)/width[:,None,None]
        index = np.arange(nodes)[:,None,None]+side
        valid = np.broadcast_to(index<nodes,shape)
        def append(row,col,values):
            triples[0].append(np.broadcast_to(row,shape)[valid])
            triples[1].append(np.broadcast_to(col,shape)[valid])
            triples[2].append(np.broadcast_to(weight*values,shape)[valid])
        for h,n in enumerate(j):
            c = co[h,iq]
            s = si[h,iq]
            phi = index*m+h
            N = step[None,:,None]
            append(phi,columns,(-derivative-2*p*N)*c)
            append(phi,columns+nr,derivative*c)
            if n:
                append(phi,columns+2*nr,-n*N*s)
                psi = block+index*(m-1)+h-1
                append(psi,columns,n*N*c)
                append(psi,columns+nr,n*N*c)
                append(psi,columns+2*nr,-derivative*s)
    values=[np.concatenate(arr) for arr in triples]
    rhs = np.zeros(block+nodes*(m-1))
    rhs[:m]=problem.mom
    matrix=coo_matrix((values[2],(values[0],values[1])),
                      shape=(len(rhs),3*nr)).tocsr()
    return matrix,rhs,shape


def solve(model,cuts,D,blend,level,angular,gauss):
    C=10/D
    w=WeakSupport(model,cuts,C,level,blend,angular,gauss)
    matrix,rhs,shape=operators(w,angular)
    def flatten(raw):return np.broadcast_to(raw,shape).ravel()
    A,B,curv=(flatten(raw) for raw in (w.A,w.B,w.sqrtK))
    negative=flatten(w.neg)
    nr=np.prod(shape)
    x=cp.Variable(3*nr)
    H=x[:nr]
    y1=x[nr:2*nr]
    y2=x[2*nr:]
    factor=cp.Variable()
    eq=matrix@x==rhs*factor
    con=[eq,H<=A,H[negative]>=-A[negative]]
    minus=np.flatnonzero(negative)
    plus=np.flatnonzero(~negative)
    con.append(cp.SOC(B[minus],cp.vstack([y1[minus],y2[minus]]),axis=0))
    con.append(cp.SOC(H[plus],cp.vstack([curv[plus],y1[plus],y2[plus]]),axis=0))
    obj=cp.Problem(cp.Maximize(factor),con)
    val=obj.solve(solver=cp.CLARABEL,tol_gap_abs=1e-8,tol_gap_rel=1e-8,
                  tol_feas=1e-8,max_iter=250)
    if x.value is None:
        raise ValueError("no finite shape response: "+str(obj.status))
    xf=np.asarray(x.value).ravel()
    tensor=xf.reshape(3,*shape)
    diag=tensor[0]**2-tensor[1]**2-tensor[2]**2
    K=C*(2*w.A-C)
    err=diag-K
    v=np.asarray(eq.dual_value).ravel()
    scale=rhs@v
    if abs(scale)<.01:raise ValueError("unnormalized adjoint")
    v=v/scale
    ns,m=w.shape
    ph=v[:ns*m].reshape(ns,m)
    ps=np.zeros_like(ph);ps[:,1:]=v[ns*m:].reshape(ns,m-1)
    xdual=np.stack([ph,ps]).ravel()
    adj=[]
    for nang,ng in ((angular,gauss),(261,15),(542,24)):
        check=WeakSupport(model,cuts,C,level,blend,nang,ng)
        got,axis=check.value(xdual,1e-12,False)
        adj.append([nang,ng,got,axis-ph[0,0]])
    # Saving symmetry-reduced horizontal phases is insufficient to reproduce
    # sampled determinant defects, so all three whole quadrature arrays stay
    # in this job's compressed original artifact.
    name=f"shape-{blend}-{level}.npz"
    np.savez_compressed(name,shape_tensor=tensor,gauss=K,nodes=w.nodes,
                        harmonics=w.j,phi=ph,psi=ps)
    physical={}
    if val>=1-1e-7:
        axis_l=flatten(w.l)
        axis_n=flatten(w.n)
        reference=np.r_[(axis_l+axis_n)/2,(axis_l-axis_n)/2,np.zeros(nr)]
        physical_problem=cp.Problem(cp.Minimize(cp.sum_squares(x-reference)),con+[factor==1])
        physical_value=physical_problem.solve(solver=cp.CLARABEL,tol_gap_abs=1e-7,
                              tol_gap_rel=1e-7,tol_feas=1e-8,max_iter=200)
        if x.value is not None:
            at=np.asarray(x.value).ravel().reshape(3,*shape)
            defect=at[0]**2-at[1]**2-at[2]**2-K
            np.savez_compressed("physical-"+name,shape_tensor=at,gauss=K,nodes=w.nodes)
            physical=dict(status=physical_problem.status,distance=physical_value,
                          max=float(np.max(abs(defect))),
                          rms=float(np.sqrt(np.mean(defect**2))))
    return dict(level=level,blend=blend,C=C,D=D,status=obj.status,physical=physical,
                optimum=val,dual_realization=adj,weak_residual=float(np.max(abs(matrix@xf-rhs*val))),
                determinant_max=float(np.max(abs(err))),
                determinant_rms=float(np.sqrt(np.mean(err**2))),
                nodes=w.nodes.tolist(),phi=ph.tolist(),psi=ps.tolist(),
                sample_artifact=name)


def main():
    tag=os.environ["SCIENCE_INPUT"]
    model,cuts,D=profile(SCALES[tag])
    record=dict(tag=tag,rows=[])
    for blend,level,nq,ng in ((0.,"base",26,3),(1.,"base",36,4),(1.,"fine",50,4)):
        try:
            row=solve(model,cuts,D,blend,level,nq,ng)
            print("SHAPE_CONE",tag,blend,level,row["status"],row["optimum"],
                  row["dual_realization"],row["weak_residual"],row["determinant_max"],
                  row["determinant_rms"],row["physical"],flush=True)
        except (ValueError, RuntimeError, ArithmeticError, cp.SolverError) as exc:
            row=dict(blend=blend,level=level,guard=repr(exc))
            print("SHAPE_GUARD",tag,blend,level,repr(exc),flush=True)
        record["rows"].append(row)
        Path("conic.json").write_text(json.dumps(record,allow_nan=False)+"\n")


if __name__=="__main__":
    main()
