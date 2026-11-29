#!/usr/bin/env python3
"""Necessary simultaneous location bounds on any extension of a literal frozen bridge metric.

See the accompanying note for the squared-distance and tangent rolling-ball inequalities.
Numerical quadrature localizes witnesses. Rigor for a real obstruction additionally needs
outward enclosures of each participating port, normal and explicit material path length.
"""
import json

import numpy as np


def location_witness(points, normals, lengths, radius, iterations=100):
    """Return valid dual witnesses and a finite-iteration optimality gap for these input numbers."""
    if len(lengths)<2 or np.min(lengths)<=0 or not np.isfinite(lengths).all():
        raise ValueError('Need positive explicit path lengths to at least two anchored points')
    if radius<=0 or np.max(abs(np.linalg.norm(normals, axis=1)-1))>1e-8:
        raise ValueError('Need true unit endpoint normals and positive requested reach')
    n=len(lengths)
    p=points-points[np.argmin(lengths)]
    squared=lengths*lengths
    distances=np.linalg.norm(p[:,None,:]-p[None,:,:],axis=2)
    ratios=(distances/(lengths[:,None]+lengths[None,:]))**2
    i,j=np.unravel_index(np.argmax(ratios),ratios.shape)
    if i==j:
        raise ValueError('All material anchors map to the same point')
    pair=float(ratios[i,j])
    a=np.r_[1/squared, np.zeros(2*n)]
    # Every inequality has the numerator a*|Y|^2 - 2*b.Y + c.
    b=np.vstack((p/squared[:,None],-radius*normals/squared[:,None],radius*normals/squared[:,None]))
    d=np.einsum('ij,ij->i',p,normals)
    c=np.r_[np.einsum('ij,ij->i',p,p)/squared,-2*radius*d/squared,2*radius*d/squared]
    w=np.zeros(3*n)
    w[i]=lengths[i]/(lengths[i]+lengths[j]);w[j]=1-w[i]
    def dual():
        A=w@a;B=w@b;C=w@c
        y=B/A
        f=c-2*b@y+a*(y@y)
        return float(C-B@y),f,y
    def optimize(count):
        for _ in range(iterations):
            lower,f,_=dual()
            entering=int(np.argmax(f[:count]))
            active=np.flatnonzero(w[:count]>0)
            leaving=active[np.argmin(f[active])]
            if f[entering]-f[leaving]<=2e-12 or entering==leaving:
                break
            A=w@a;B=w@b
            da=a[entering]-a[leaving];db=b[entering]-b[leaving];dc=c[entering]-c[leaving]
            high=w[leaving]
            if da<0 and A+high*da <= 1e-12*A:
                high=min(high,(1-1e-12)*A/(-da))
            def differential(t):
                y=(B+t*db)/(A+t*da)
                return dc-2*db@y+da*(y@y)
            if differential(high)>=0:
                step=high
            else:
                low=0.
                for _ in range(32):
                    mid=(low+high)*.5
                    if differential(mid)>0:
                        low=mid
                    else:
                        high=mid
                step=.5*(low+high)
            if step<=0:
                break
            w[leaving]-=step
            w[entering]+=step
        lower,f,y=dual()
        return dict(lower=lower,trial_upper=float(np.max(f[:count])),
                    dual_gap=float(np.max(f[:count])-lower),center=(y+points[np.argmin(lengths)]).tolist())
    balls=optimize(n)
    full=optimize(3*n)
    # Positive weights give a checkable bound without assuming the solver attained an optimum.
    keep=np.flatnonzero(w>0)
    full['terms']=[dict(kind=('ball','positive_normal','negative_normal')[k//n],
                        index=int(k%n),weight=float(w[k])) for k in keep]
    return dict(two_ball=pair, pair=[int(i),int(j)], all_balls=balls, with_normals=full)


def probe(trace, ports, d, mesh, rule, gm, angles, radius):
    """Use existing oblique-path quadrature arrays, without reevaluating the frozen metric."""
    if angles<3 or len(rule)!=2:
        raise ValueError('Need at least three centers and two independent quadrature orders')
    L=d[3]
    h=np.diff(mesh)
    phases=(np.arange(angles)+.5)*np.pi/(3*angles)
    offsets=np.array([-.55,-.34,-.20,-.12,-.07,-.035,0.,.035,.07,.12,.20,.34,.55])
    positions=[];normals=[];tags=[]
    for side in (0,1):
        for offset in offsets:
            u=phases+offset
            table=ports.left(u) if side==0 else ports.right(*d[:3],u)
            p,_,n=trace(table,u)
            positions.append(p);normals.append(n);tags.append((side,float(offset)))
    positions=np.stack(positions,axis=1);normals=np.stack(normals,axis=1)
    E,G=gm.T
    profile=np.sqrt(E)/G
    rows=[]
    cuts=np.unique([int(np.argmin(abs(mesh-t))) for t in (.02,.04,.075,.115,.125,.16,1/6,.18,.25,.375,.4,.45,.5,.6,.75,.875,.925,.96,.98)])
    for k in cuts:
        if not 0<k<len(h):
            continue
        length=np.empty((2,len(tags)))
        for side in (0,1):
            span=slice(0,k) if side==0 else slice(k,len(h))
            norm=L*float(h[span]@profile[span])
            for j,offset in enumerate(offsets):
                slope=offset*profile[span]/norm
                for o,(g,w) in enumerate(rule):
                    speed=np.sqrt(g[span,:,0]+g[span,:,1]*slope[:,None]**2)
                    length[o,side*len(offsets)+j]=L*float(h[span]@(speed@w))
        greatest=None
        for j,angle in enumerate(phases):
            obs=location_witness(positions[j],normals[j],length[1],radius)
            if greatest is None or obs['with_normals']['lower']>greatest['with_normals']['lower']:
                greatest=dict(**obs,u=float(angle))
        for term in greatest['with_normals']['terms']:
            index=term['index']
            term['boundary'],term['angular_offset']=tags[index]
            term['path_length']=float(length[1,index])
        greatest.update(t=float(mesh[k]), largest_quadrature4_8=float(np.max(abs(length[1]-length[0]))))
        rows.append(greatest)
    worst=max(rows,key=lambda row:row['with_normals']['lower'])
    return dict(angles=angles,offsets=offsets.tolist(),reach=radius,worst=worst,rows=rows,
                necessary_relative=max(0.,worst['with_normals']['lower']-1.),
                interpretation='Floating multi-anchor trial paths. A positive obstruction requires outward verification of its finite weighted data.')


def self_test():
    p=np.array([[0.,0.,0.],[1.,0.,0.],[.5,np.sqrt(3)/2,0.]])
    n=np.tile([0.,0.,1.],(3,1))
    report=location_witness(p,n,np.full(3,.51),.113)
    predicted=1/(3*.51**2)
    if report['two_ball']>=1 or abs(report['all_balls']['lower']-predicted)>2e-10:
        raise ArithmeticError(('Three-anchor location fixture',report))
    p=np.array([[0.,0.,0.],[.5,0.,0.]])
    n=np.array([[1.,0.,0.],[0.,0.,1.]])
    report2=location_witness(p,n,np.array([.05,.46]),.113)
    # x <= s*.05^2/(2r) and x >= .5-.46*sqrt(s).
    c=.05**2/(2*.113)
    root=1/(np.sqrt(.46**2+2*c)+.46)
    if report2['all_balls']['lower']>=1 or abs(report2['with_normals']['lower']-root**2)>2e-8:
        raise ArithmeticError(('Tangent rolling-ball slab fixture',report2))
    return dict(equilateral_two=report['two_ball'],equilateral_three=report['all_balls']['lower'],
                rolling_pair=report2['two_ball'],rolling_normal=report2['with_normals']['lower'])


if __name__=='__main__':
    print(json.dumps(self_test(),allow_nan=False))
