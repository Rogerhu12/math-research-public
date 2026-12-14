"""Finite geometry atlas for the trimmed initial body and its two short receivers.

The initial convex guard includes the full q-plane rim as described in the output.
Only that one-dimensional extra spherical set is added to the defining hull.
All prices from this script are numerical discretizations.
"""
import json
import os
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
from scipy.spatial import ConvexHull, cKDTree

from r940_register_a_whole_spindle_complement_on_its_actual_two_body_rolling_receiver import Receiver, norm, dot, unit
from r940_actual_marked_parabolic_initial_sphere_and_protected_polar_output_positions import original_points
from r940_pull_the_true_spindle_receiver_back_by_a_global_unwrapped_material_diffeomorphism import global_axis

B = .796
R = .204
LENGTH = 1.115
TARGET = 10.92336
LAT = 1.025
FLOOR = .475*B*np.cos(1.04)
TOP = B*np.sin(1.04)
Q = B*np.cos(brentq(lambda phi: B*(phi+np.sin(phi))+R*np.pi-2.814,1.735,1.80))
MARK_COS = np.cos(1.70)
MARK_SIN = np.sin(1.70)


def directions(count, shift=.5):
    index=np.arange(count)
    z=1-2*(index+shift)/count
    theta=(index+shift)*2.399963229728653
    u=np.sqrt(1-z*z)
    return np.column_stack((u*np.cos(theta),u*np.sin(theta),z))


def inside_hard(u):
    return (np.abs(u[:,2])<=np.sin(LAT)) & (u[:,0]>=-.157+.29*np.abs(u[:,2]))


def sphere_edges(size):
    v=np.linspace(-LAT,LAT,size)
    s=np.arccos((-.157+.29*abs(np.sin(v)))/np.cos(v))
    border=[original_points(sign*s,v) for sign in [-1,1]]
    for sign in [-1,1]:
        angles=np.linspace(-s[0],s[0],size)
        border.append(original_points(angles,np.full(size,sign*LAT)))
    return np.vstack(border)


def upper_regular_center(u):
    # The largest point xi*u on the shortcut corridor has an explicit positive root.
    y=abs(u[:,1])
    a=1-y*y
    b=(LENGTH-MARK_SIN)*y-MARK_COS*u[:,0]
    delta=LENGTH**2-1
    xi=delta/(np.sqrt(b*b+a*delta)+b)
    h=np.maximum(0.,np.minimum(1.,xi)-R)
    rear=u[:,0]<0
    h[rear]=np.minimum(h[rear],Q/u[rear,0])
    return h


class Guard:
    def __init__(self, size,eta):
        n=directions(size)
        boundary=sphere_edges(int(3*np.sqrt(size)))
        angle=np.linspace(0,2*np.pi,int(8*np.sqrt(size)),endpoint=False)
        circle=np.column_stack((0*angle+Q,np.cos(angle)*np.sqrt(B*B-Q*Q),np.sin(angle)*np.sqrt(B*B-Q*Q)))
        eq=np.linspace(-np.arccos(Q/B),np.arccos(Q/B),len(angle))
        equator=B*original_points(eq,eq*0)
        h=np.maximum(B*(1-eta),upper_regular_center(n))
        h[inside_hard(n)]=B
        points=np.vstack((h[:,None]*n,B*boundary,circle,equator))
        hull=ConvexHull(points)
        self.ns=hull.equations[:,:3]
        self.offset=-hull.equations[:,3]
        self.small=self.offset.min()
        self.tree=cKDTree(self.ns)
        self.dirs=np.vstack((directions(2*size,.371),directions(size,.81),boundary,circle/B,equator/B))
        self.base_radius=self.radius(self.dirs)

    def radius(self,u):
        result=np.empty(len(u))
        for start in range(0,len(u),3000):
            batch=u[start:start+3000]
            remaining=np.arange(len(batch))
            k=24
            while len(remaining):
                query=batch[remaining]
                distance,faces=self.tree.query(query,k=k)
                cos=1-distance**2/2
                bounds=np.min(self.offset[faces]/np.maximum(1.e-15,cos),axis=1)
                proved=bounds<=self.small/np.maximum(1.e-15,cos[:,-1])+1.e-13
                if k==len(self.ns):proved[:]=True
                result[start+remaining[proved]]=bounds[proved]
                remaining=remaining[~proved]
                k=min(len(self.ns),2*k)
        return result


class Initial:
    def __init__(self,guard,c):
        self.guard=guard
        self.center=np.zeros(3)
        self.c=c
        u=guard.dirs
        rad=self.clip(u,guard.base_radius)
        self.p=rad[:,None]*u
        # True sampled generators along the plane/plane and graph/plane seams.
        edges=[]
        levels=[TOP]
        if c>0 and (FLOOR+Q)/c<TOP*TOP:
            levels.append(np.sqrt((FLOOR+Q)/c))
        for h in levels:
            for sign in [-1,1]:
                z=sign*h
                x=max(Q-c*z*z,-FLOOR)
                y=np.linspace(-np.sqrt(B*B-x*x-z*z),np.sqrt(B*B-x*x-z*z),501)
                edge=np.column_stack((0*y+x,y,0*y+z))
                edge=edge[norm(edge)<=guard.radius(unit(edge))+1.e-12]
                edges.append(edge)
        self.p=np.vstack([self.p]+edges)
        self.tree=cKDTree(self.p)

    def clip(self,u,cap):
        lo=np.zeros(len(u))
        hi=np.minimum(cap,TOP/np.maximum(1.e-15,abs(u[:,2])))
        for _ in range(38):
            mid=(lo+hi)/2
            inside=mid*u[:,0]>=np.maximum(Q-self.c*(mid*u[:,2])**2,-FLOOR)
            lo=np.where(inside,mid,lo)
            hi=np.where(inside,hi,mid)
        return (lo+hi)/2

    def axis(self,s,v):
        return original_points(s,v)

    def surface(self,u):
        u=unit(u)
        # Exact on the supplied closed hard patch. Outside it evaluate the radial
        # exit of the sampled offset and its active spherical center normal.
        valid=inside_hard(u)
        X=u.copy()
        N=u.copy()
        use=np.flatnonzero(~valid)
        if len(use):
            v=u[use]
            lo=self.clip(v,self.guard.radius(v))
            hi=np.full(len(v),B+R)
            for _ in range(29):
                mid=(lo+hi)/2
                d,_=self.tree.query(mid[:,None]*v)
                inside=d<=R
                lo=np.where(inside,mid,lo)
                hi=np.where(inside,hi,mid)
            X[use]=(hi+lo)[:,None]*v/2
            d,j=self.tree.query(X[use])
            if abs(d-R).max()>.007:
                raise ArithmeticError(('radial sample distance',float(abs(d-R).max())))
            N[use]=unit(X[use]-self.p[j])
        return X,N


class Short:
    def __init__(self,a,sigma):
        self.receiver=Receiver(a,sigma)
        self.a=a
        self.center=np.zeros(3)
    def axis(self,s,v):
        return global_axis(self.receiver,s,v)
    def surface(self,u):
        X,N,_=self.receiver.surface(u)
        return X,N


def area(o,u):
    X,N=o.surface(u)
    radius=norm(X)
    cosine=dot(u,N)
    if cosine.min()<=0: raise ArithmeticError(('visibility',cosine.min()))
    return float(4*np.pi*np.mean(radius**2/cosine))


def build(size,eta=.001):
    guard=Guard(size,eta)
    centers=directions(4500,.356)
    cache={}
    def at(c):
        if c not in cache:
            o=Initial(guard,c)
            cache[c]=area(o,centers)
        return cache[c]-TARGET
    left,right=0.,.35
    if at(left)*at(right)>0:right=1.15
    c=brentq(at,left,right,xtol=3.e-5)
    print('SHORT_INITIAL_CALIBRATION',json.dumps(dict(c=c,theta=eta,full_area_price=cache)),flush=True)
    return Initial(guard,c),Short(.83,.9294921875),Short(.66,.9091796875)


def main():
    size=int(os.environ.get('CENTERS','36000'))
    objs=build(size)
    checks=[area(o,directions(14000,.814)) for o in objs]
    row=dict(centers=size,c=objs[0].c,areas=checks)
    print('SHORT_RECEIVER_GEOMETRY',json.dumps(row),flush=True)
    Path('short-receiver-geometry.json').write_text(json.dumps(row,indent=2))

if __name__=='__main__':
    main()
