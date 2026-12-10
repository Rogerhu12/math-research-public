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
    unit=np.zeros_like(rhs);unit[0]=1.
    direction=rhs-unit
    test_scale=np.sqrt(np.asarray(matrix.multiply(matrix).sum(axis=1)).ravel())
    test_scale=np.maximum(test_scale,np.maximum(abs(unit),abs(direction)))
    if np.min(test_scale)<=0:raise ValueError("zero weak test")
    normalized=matrix.multiply((1/test_scale)[:,None]).tocsr()
    eq=normalized@x==unit/test_scale+(direction/test_scale)*factor
    con=[eq,H<=A,H[negative]>=-A[negative],factor>=0,factor<=2]
    minus=np.flatnonzero(negative)
    plus=np.flatnonzero(~negative)
    con.append(cp.SOC(B[minus],cp.vstack([y1[minus],y2[minus]]),axis=0))
    con.append(cp.SOC(H[plus],cp.vstack([curv[plus],y1[plus],y2[plus]]),axis=0))
    obj=cp.Problem(cp.Maximize(factor),con)
    try:
        val=obj.solve(solver=cp.CLARABEL,tol_gap_abs=2e-6,tol_gap_rel=2e-6,
                      tol_feas=2e-7,max_iter=400)
    except cp.SolverError:
        val=obj.solve(solver=cp.SCS,eps=2e-5,max_iters=12000,acceleration_lookback=10)
    print("PERIODIC_OPTIMUM",os.environ["SCIENCE_INPUT"],level,obj.status,val,flush=True)
    if x.value is None:
        raise ValueError("no finite shape response: "+str(obj.status))
    xf=np.asarray(x.value).ravel()
    tensor=xf.reshape(3,*shape)
    diag=tensor[0]**2-tensor[1]**2-tensor[2]**2
    K=C*(2*w.A-C)
    err=diag-K
    v=np.asarray(eq.dual_value).ravel()/test_scale
    scale=direction@v
    if abs(scale)<.0001:raise ValueError("zero dual boundary action")
    v=v/scale
    ns,m=w.shape
    ph=v[:ns*m].reshape(ns,m)
    ps=np.zeros_like(ph);ps[:,1:]=v[ns*m:].reshape(ns,m-1)
    xdual=np.stack([ph,ps]).ravel()
    adj=[]
    for nang,ng in ((angular,gauss),(261,15),(542,24)):
        check=WeakSupport(model,cuts,C,level,blend,nang,ng)
        # Evaluate the exact signed ph/ps arrays without weak.value's
        # single full-boundary normalization, by overriding only that lift.
        check.matrices=lambda _: (np.vstack([ph,np.zeros(m)]),
                                  np.vstack([ps,np.zeros(m)]))
        got,axis=check.value(xdual,1e-12,False)
        adj.append([nang,ng,got-float(unit@v),axis-ph[0,0]])
    # Saving symmetry-reduced horizontal phases is insufficient to reproduce
    # sampled determinant defects, so all three whole quadrature arrays stay
    # in this job's compressed original artifact.
    name=f"shape-{blend}-{level}.npz"
    np.savez_compressed(name,shape_tensor=tensor,gauss=K,nodes=w.nodes,
                        harmonics=w.j,phi=ph,psi=ps)
    physical={}
    # A least-squares physical start is also produced below the limiting
    # tilt, protecting all previous output against a guarded endpoint solve.
    for physical_t in sorted(set((min(1.,max(0.,.80*val)),min(1.,max(0.,.98*val)),1.))):
        if physical_t>val+1e-5:
            physical[str(physical_t)]={"guard":"outside computed relaxed amplitude"}
            continue
        axis_l=flatten(w.l)
        axis_n=flatten(w.n)
        reference=np.r_[(axis_l+axis_n)/2,(axis_l-axis_n)/2,np.zeros(nr)]
        physical_problem=cp.Problem(cp.Minimize(cp.sum_squares(x-reference)),con+[factor==physical_t])
        try:
            physical_value=physical_problem.solve(solver=cp.CLARABEL,tol_gap_abs=2e-5,
                                  tol_gap_rel=2e-5,tol_feas=1e-6,max_iter=350)
        except cp.SolverError:
            physical_value=physical_problem.solve(solver=cp.SCS,eps=3e-5,max_iters=14000)
        if x.value is not None:
            at=np.asarray(x.value).ravel().reshape(3,*shape)
            defect=at[0]**2-at[1]**2-at[2]**2-K
            np.savez_compressed(f"physical-{physical_t:.8f}-"+name,shape_tensor=at,gauss=K,nodes=w.nodes)
            physical[str(physical_t)]=dict(status=physical_problem.status,distance=physical_value,
                          max=float(np.max(abs(defect))),
                          rms=float(np.sqrt(np.mean(defect**2))))
    return dict(level=level,blend=blend,C=C,D=D,status=obj.status,physical=physical,
                optimum=val,dual_realization=adj,weak_residual=float(np.max(abs(matrix@xf-unit-direction*val))),
                determinant_max=float(np.max(abs(err))),
                determinant_rms=float(np.sqrt(np.mean(err**2))),
                nodes=w.nodes.tolist(),phi=ph.tolist(),psi=ps.tolist(),
                sample_artifact=name)


def main():
    tag=os.environ["SCIENCE_INPUT"]
    model,cuts,D=profile(SCALES[tag])
    record=dict(tag=tag,rows=[])
    for blend,level,nq,ng in ((1.,"base",34,4),(1.,"fine",48,4)):
        try:
            row=solve(model,cuts,D,blend,level,nq,ng)
            print("PERIODIC_SHAPE_CONE",tag,blend,level,row["status"],row["optimum"],
                  row["dual_realization"],row["weak_residual"],row["determinant_max"],
                  row["determinant_rms"],row["physical"],flush=True)
        except (ValueError, RuntimeError, ArithmeticError, cp.SolverError) as exc:
            row=dict(blend=blend,level=level,guard=repr(exc))
            print("PERIODIC_SHAPE_GUARD",tag,blend,level,repr(exc),flush=True)
        record["rows"].append(row)
        Path("conic.json").write_text(json.dumps(record,allow_nan=False)+"\n")


if __name__=="__main__":
    main()
