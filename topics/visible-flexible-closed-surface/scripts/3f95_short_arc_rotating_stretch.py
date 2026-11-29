#!/usr/bin/env python3
"""Frozen-field physical stretch exchange with a trial-specific polar frame.

At a trial tangent pair A1 the lower support sym(Q1.T A) uses Q1 from
polar(A1).  This lower model is exact at A1 and permits finite rotations
of A relative to the unperturbed position.  The upper support is global.
"""
import numpy as np


def coefficient_row(model,i,j,dv,du):
    rv,av=model.factors[1,0]
    ru,au=model.factors[0,1]
    return (rv[i,:,None]*(dv@av[j])[None,:]+ru[i,:,None]*(du@au[j])[None,:]).ravel()


def exchange(proj,spectral,models,metrics,x,goals,dx,chol,sc,grad,y0,guide,top,rounds):
    if not 1<=rounds<=4:
        raise ValueError('Use one to four rotating-frame exchanges')
    base=[]
    for m,g in zip(models,metrics):
        V,U=[j.reshape(*m.shape,3) for j in m.jets(x,[(1,0),(0,1)])]
        base.append((V,U,V/np.sqrt(g[:,0,None,None]),U/np.sqrt(g[:,1,None,None])))
    persistent={}
    branches=[]
    for step in range(rounds):
        A,b,sites=proj.geo.cuts(guide,dx,top)
        for key,a,h in zip(sites,A,b):
            persistent[('geometry',*tuple(key))]=(a,h)
        # A lower support at the previous orientation is a different
        # sufficient local model. Only this trial's lower supports are used.
        lower={}
        for grid,(m,g,goal,vals) in enumerate(zip(models,metrics,goals,base)):
            V,U,v,w=vals
            dV=spectral.velocity(m,(1,0),dx)
            dU=spectral.velocity(m,(0,1),dx)
            q0,q1=spectral.polar_columns(V+dV,U+dU,g)[2:]
            result=spectral.stretch_separators(proj.geo,m,(v,w,q0,q1),g,dV,dU,goal,top)
            for side,i,j,stamp,dv,du,rhs in result:
                table=persistent if side=='upper' else lower
                table[(side,grid,i,j,stamp)]=(coefficient_row(m,i,j,dv,du),rhs)
        cuts=list(persistent.values())+list(lower.values())
        if not cuts:
            break
        A=np.stack([a for a,_ in cuts])
        b=np.array([h for _,h in cuts])
        proposed,diag=proj.geo.linear_projection(chol,sc,grad,A,b,y0=y0,tol=1e-7)
        if not np.isfinite(proposed).all():
            raise ArithmeticError('Nonfinite rotated stretch direction')
        branches.append((proposed,dict(exchange=step+1,retained=len(persistent),
                                       local_lower=len(lower),**diag)))
        dx=proposed
    return branches


def self_test(spectral):
    # The same orthonormal tangent plane rotated 60 degrees about its common
    # second axis has zero metric defect. A fixed base polar would incorrectly
    # reject its first column as too short; the trial polar attains equality.
    class Site:
        shape=(1,1)
        @staticmethod
        def sites(a,top):
            return [(0,0)]
    g=np.ones((1,2))
    V=np.array([[[1.,0.,0.]]]);U=np.array([[[0.,1.,0.]]])
    angle=np.pi/3
    V1=np.array([[[np.cos(angle),0.,np.sin(angle)]]])
    U1=U.copy()
    dV=V1-V;dU=U1-U
    limit=.006
    v,w,q0,q1=spectral.polar_columns(V,U,g)
    old=spectral.stretch_separators(Site,Site,(v,w,q0,q1),g,dV,dU,limit,1)
    p0,p1=spectral.polar_columns(V1,U1,g)[2:]
    new=spectral.stretch_separators(Site,Site,(v,w,p0,p1),g,dV,dU,limit,1)
    if not any(k[0]=='lower' for k in old) or any(k[0]=='lower' for k in new):
        raise ArithmeticError('A physical isometric frame rotation was misclassified')
    short=.90*V1
    dV=short-V
    p0,p1=spectral.polar_columns(short,U1,g)[2:]
    rows=spectral.stretch_separators(Site,Site,(v,w,p0,p1),g,dV,dU,limit,1)
    lv=next(r for r in rows if r[0]=='lower')
    actual=float(lv[-3]@dV[0,0]+lv[-2]@dU[0,0]-lv[-1])
    expected=np.sqrt(1-limit)-.90
    if abs(expected-actual)>1e-13:
        raise ArithmeticError(('Shortened rotated singular direction',actual,expected))
    return dict(old_false_lower_violation=float(np.sqrt(1-limit)-np.cos(angle)),
                rotated_isometry_has_lower_violation=False,
                exact_rotated_shortfall=actual,fixture_error=abs(expected-actual))
