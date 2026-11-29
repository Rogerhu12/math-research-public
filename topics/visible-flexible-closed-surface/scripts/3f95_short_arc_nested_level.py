#!/usr/bin/env python3
"""Double the actual physical radial knot space at fixed placement and fixed g.

The quintic knot insertion is exact rational arithmetic on the literal old and
new binary64 knots. Each control is rounded once into the fine binary64 field.
The six full physical jet differences caused by that conversion are bounded
using the B-spline derivative recurrence and partition of unity.
"""
from bisect import bisect_right
from fractions import Fraction as Q
import json
import numpy as np


def rational(v):
    return Q.from_float(float(v))


def knot_vector(n):
    return [rational(v) for v in np.r_[np.zeros(5),np.linspace(0.,1.,n+1),np.ones(5)]]


def insert(knots,control,value):
    p=5
    k=bisect_right(knots,value)-1
    if not knots[k]<value<knots[k+1]:
        raise ValueError('Only a missing simple interior knot can be inserted')
    out=control[:k-p+1]
    for i in range(k-p+1,k+1):
        alpha=(value-knots[i])/(knots[i+p]-knots[i])
        out.append([(1-alpha)*a+alpha*b for a,b in zip(control[i-1],control[i])])
    out.extend(control[k:])
    return knots[:k+1]+[value]+knots[k+1:],out


def lower_derivative(knots,control,degree):
    rows=[]
    for i in range(len(control)-1):
        den=knots[i+degree+1]-knots[i+1]
        if den<=0:
            raise ValueError('Unexpected zero derivative knot denominator')
        rows.append([degree*(v-u)/den for u,v in zip(control[i],control[i+1])])
    return knots[1:-1],rows


def upper_float(q):
    v=float(q)
    return float(np.nextafter(v,np.inf)) if rational(v)<q else v


def embed(x,old,new,L):
    oldn,oldm=old
    newn,newm=new
    if newn!=2*oldn or newm<oldm or L<=0:
        raise ValueError('Require the doubled radial space, all old channels, and positive width')
    oldch=3*oldm+2
    oldknots=knot_vector(oldn);target=knot_vector(newn)
    if any(t not in target for t in oldknots):
        raise ValueError('The new literal grid does not contain the original knots')
    added=sorted(set(target)-set(oldknots))
    zero=[Q(0)]*oldch
    control=[list(zero) for _ in range(3)]
    control.extend([list(map(rational,row)) for row in x.reshape(oldn-1,oldch)])
    control.extend([list(zero) for _ in range(3)])
    knots=oldknots
    for t in added:
        knots,control=insert(knots,control,t)
    if knots!=target or len(control)!=newn+5:
        raise ValueError('The actual fine knot vector or number of controls changed')
    if any(any(row) for row in control[:3]+control[-3:]):
        raise ValueError('Fixed physical endpoint two-jets changed')
    values=np.array([[float(z) for z in row] for row in control])
    fine=np.zeros((newn-1,3*newm+2))
    fine[:,:oldch]=values[3:-3]
    error=[[rational(v)-z for v,z in zip(row,exact)] for row,exact in zip(values,control)]
    # In the rotating cylindrical basis the Cartesian b-th angular derivative
    # of each planar channel is bounded in norm by (1+|m|)^b. A vertical
    # channel needs only |m|^b. The common larger bound also covers m=0.
    frequency=[3*k+1 for k in range(oldm+1) for ax in range(3) if ax!=1 or k]
    if len(frequency)!=oldch:
        raise ValueError('Incomplete physical angular-channel ordering')
    width=rational(L)
    cert={}
    for a in range(3):
        for b in range(3-a):
            q=max(sum(abs(c)*m**b for c,m in zip(row,frequency)) for row in error)/width**a
            cert[f'{a},{b}']=dict(rational=[str(q.numerator),str(q.denominator)],upper=upper_float(q))
        if a<2:
            knots,error=lower_derivative(knots,error,5-a)
    return fine.ravel(),dict(old=old,new=new,inserted=len(added),end_two_jets_zero=True,
                             physical_width=L,physical_jet_conversion_bounds=cert)


def self_test():
    from scipy.interpolate import BSpline
    rng=np.random.default_rng(262192)
    old=(6,2);new=(12,3)
    x=.002*rng.normal(size=(old[0]-1)*(3*old[1]+2))
    y,report=embed(x,old,new,.65)
    t=np.r_[np.linspace(0,1,79),np.linspace(0,1,7)]
    def spline(z,space):
        n,m=space
        v=z.reshape(n-1,3*m+2)
        return BSpline(np.asarray(knot_vector(n),float),np.pad(v,((3,3),(0,0))),5)
    a,b=spline(x,old),spline(y,new)
    errs=[float(np.max(abs(a(t,nu=j)-b(t,nu=j)[:,:3*old[1]+2]))) for j in range(3)]
    if max(errs)>1e-12:
        raise ArithmeticError(('Original and exactly inserted physical spline differ',errs,report))
    return dict(direct_BSpline_disagreements=errs,**report)


def continue_level(proj,ports,cap,old_space,x,common,frozen,work,steps,peak_steps,top):
    if tuple(old_space)!=(96,30):
        raise ValueError('This continuation expects the actual finest 96/30 state')
    if min(steps,top)<1 or peak_steps<0:
        raise ValueError('Positive fixed-stage count and active quota required')
    design=proj.design
    fine=(192,42)
    work.mkdir()
    stage=proj.Stage(ports,cap,fine,work/'frozen-192',common,frozen)
    original=proj.Stage(ports,cap,old_space,work/'observer-96',common,frozen)
    # Constructing this original Stage gives exactly the previous independent
    # training sites. Common sites retain the one frozen driver identity.
    target=proj.metric_id(ports,*frozen,'frozen')
    common_sha=design.arrsha(stage.fixed[1])
    x0,transfer=embed(x,old_space,fine,proj.D[3])
    proj.emit('exact_nested_physical_transfer',target_sha=target,common_target_sha=common_sha,
              old_coefficients=design.arrsha(x),fine_coefficients=design.arrsha(x0),**transfer)
    def physical(space,coeff,observer):
        m=design.Field(ports,proj.D,observer.t,observer.u,*space)
        g=design.target_frozen(ports,proj.D,observer.t,*frozen)
        return design.observe(m,coeff,g,cap)
    old_on_child=physical(old_space,x,stage.train)
    old_on_old=design.observe(original.train,x,original.fixed[0],cap)
    old_on_common=design.observe(original.common,x,original.fixed[1],cap)
    prior=(old_on_old,old_on_child,old_on_common)
    proj.emit('same_g_ancestor_on_union',target=target,common_target_sha=common_sha,
              old_grid=original.train_grid,new_grid=stage.train_grid,common_grid=stage.common_grid,
              prior=[proj.compact(o) for o in prior],peak=max(o['gram'] for o in prior),
              feasible=[proj.geo.sample_feasible(o) for o in prior])
    y,row=stage.run(x0,steps,top)
    stages=[stage]
    if peak_steps:
        mm=proj.module('3f95_short_arc_frozen_spectral')
        spectral=proj.Stage(ports,cap,fine,work/'minimax-192',common,frozen)
        y,row=mm.refine(proj,spectral,y,peak_steps,top)
        stages.append(spectral)
    records=[]
    for st in stages:
        for line in st.records.read_text().splitlines():
            r=json.loads(line)
            if r['target_sha']!=target or r['common_target_sha']!=common_sha or r['common_grid']!=stage.common_grid:
                raise ValueError('A fine physical field used another fixed target or common observer')
            if r['feasible']:
                records.append((max(r['training']['gram'],r['common']['gram']),st.work,r))
    best=None
    # Current child/common peaks bound the three-grid union from below, so
    # the remaining archived fields need no original-grid reevaluation once
    # their lower bounds exceed the selected three-grid peak.
    tried=0
    for lower,directory,r in sorted(records,key=lambda v:v[0]):
        if best is not None and lower>=best[0]:
            break
        path=directory/('step-%03d.npz'%r['step'])
        if proj.arc.hashfile(path)!=r['field_sha']:
            raise ValueError('The actual selected-history archive changed')
        with np.load(path,allow_pickle=False) as archive:
            y=archive['x'].copy()
        if design.arrsha(y)!=r['coefficient_sha']:
            raise ValueError('The actual selected-history coefficients changed')
        extra=physical(fine,y,original.train)
        tried+=1
        if not proj.geo.sample_feasible(extra):
            continue
        peak=max(lower,extra['gram'])
        if best is None or peak<best[0]:
            best=peak,r,extra,y
    if best is None:
        proj.emit('no_three_grid_feasible_child',target=target,tested=tried,
                  prior_peak=max(q['gram'] for q in prior),fine_feasible_records=len(records))
        return None
    peak,r,extra,y=best
    old_peak=max(q['gram'] for q in prior)
    proj.emit('same_g_three_grid_successor',target=target,common_target_sha=common_sha,
              actual=r,original_grid=proj.compact(extra),union_peak=peak,
              ancestor_union_peak=old_peak,union_decreased=bool(peak<old_peak),
              fine_feasible_records=len(records),checked_on_original_grid=tried,
              endpoint_two_jets=proj.seam(ports,fine,y,common[1]))
    return y,r


if __name__=='__main__':
    print(json.dumps(self_test(),allow_nan=False))
