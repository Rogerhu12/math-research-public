#!/usr/bin/env python3
"""Shortest planar oriented curvature-bounded connection for a true mirror meridian.

L. E. Dubins, American Journal of Mathematics 79 (1957), 497-516,
doi:10.2307/2372560. Candidates are constructed geometrically from circle
centers, common oriented tangent lines, and the two middle-circle positions.
"""
import numpy as np


def J(t):
    return np.array([-t[1],t[0]])


def angle(v):
    return np.arctan2(v[1],v[0])


def turn(s,a,b):
    x=float(np.remainder(s*(b-a),2*np.pi))
    return 0. if min(x,2*np.pi-x)<3e-13 else x


def solutions(p,t,q,v,r):
    p,t,q,v=(np.asarray(z,dtype=float) for z in (p,t,q,v))
    if any(z.shape!=(2,) for z in (p,t,q,v)) or r<=0 or min(np.linalg.norm(t),np.linalg.norm(v))<=0:
        raise ValueError('Need two planar points, directed tangents and a positive curvature radius')
    t=t/np.linalg.norm(t);v=v/np.linalg.norm(v)
    a,b=angle(t),angle(v)
    candidates=[]
    def add(word,parts):
        pos=p.copy();heading=a
        for c,d in zip(word,parts):
            if c=='S':pos+=d*np.array([np.cos(heading),np.sin(heading)])
            else:
                sign=1 if c=='L' else -1
                end=heading+sign*d/r
                pos+=sign*r*np.array([np.sin(end)-np.sin(heading),np.cos(heading)-np.cos(end)])
                heading=end
        error=max(np.linalg.norm(pos-q),r*abs(np.sin((heading-b)/2)))
        if error>5e-10*(1+r+np.linalg.norm(q-p)):
            raise ArithmeticError(('Planar candidate did not reach prescribed boundary data',word,error))
        candidates.append(dict(word=word,parts=list(map(float,parts)),length=float(sum(parts)),endpoint_error=float(error)))
    for s,c in ((1,'L'),(-1,'R')):
        A=p+s*r*J(t)
        for z,w in ((1,'L'),(-1,'R')):
            D=q+z*r*J(v)-A
            d=np.linalg.norm(D)
            cross=(z-s)*r
            if d<abs(cross)-5e-14*r:continue
            ell=np.sqrt(max(0.,(d-abs(cross))*(d+abs(cross))))
            if d<5e-14*r:
                if s==z:
                    add(c+'S'+w,(r*turn(s,a,b),0.,0.))
                continue
            h=angle(D)-np.arctan2(cross,ell)
            add(c+'S'+w,(r*turn(s,a,h),ell,r*turn(z,h,b)))
        B=q+s*r*J(v)
        D=B-A;d=np.linalg.norm(D)
        if d<5e-14*r or d>4*r+5e-14*r:continue
        gap=np.sqrt(max(0.,(2*r-d/2)*(2*r+d/2)))
        for side in (-1,1):
            mid=(A+B)/2+side*(gap/d)*J(D)
            h1=angle(s*J(mid-A));h2=angle(s*J(mid-B))
            middle='R' if c=='L' else 'L'
            add(c+middle+c,(r*turn(s,a,h1),r*turn(-s,h1,h2),r*turn(s,h2,b)))
    if not candidates:raise ArithmeticError('No curvature-bounded planar candidate')
    return sorted(candidates,key=lambda z:z['length'])


def endpoints(P,V,t,g,L,r):
    out=[]
    target=float(L*np.trapezoid(np.sqrt(g[:,0]),t))
    for j in (0,-1):
        p,q=P[0,j],P[-1,j];a,b=V[0,j],V[-1,j]
        # Original bridge positions and s derivatives are in the cylindrical
        # moving frame, whose two in-plane components are radial and vertical.
        ij=[0,2]
        result=solutions(p[ij],a[ij],q[ij],b[ij],r)
        best=result[0]
        axis_error=float(max(np.max(abs(P[:,j,1])),np.max(abs(V[:,j,1]))))
        out.append(dict(axis=j,radius=r,shortest=best['length'],word=best['word'],
                        target_meridian=target,epsilon_lower_observed=max(0.,(best['length']/target)**2-1),
                        length_ratio=best['length']/target,observed_off_plane=axis_error,
                        maximum_path_endpoint_error=max(x['endpoint_error'] for x in result)))
    return out


def self_test():
    origin=np.zeros(2);v=np.array([1.,0.]);r=.113
    tests=[]
    for q,t,expected in (([.7,0.],[1.,0.],.7),([r,r],[0.,1.],r*np.pi/2),
                          ([0.,0.],[-1.,0.],r*7*np.pi/3)):
        candidates=solutions(origin,v,q,t,r)
        tests.append(abs(candidates[0]['length']-expected))
    rng=np.random.default_rng(36331)
    for _ in range(50):
        vals=solutions(*rng.normal(size=(4,2)),r)
        tests.append(max(o['endpoint_error'] for o in vals))
    if max(tests)>2e-12:raise ArithmeticError(('Oriented planar shortest-path fixture failed',max(tests)))
    return dict(maximum_boundary_or_length_fixture_error=max(tests))
