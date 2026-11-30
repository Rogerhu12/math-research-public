"""Shortest sampled rim-to-rim paths, their full Cartesian variations, and a registration-independent length certificate."""
import argparse
import heapq
import json
import math
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from scipy.optimize import minimize

from r894_certified_mass_energy_on_registered_tangent_boxes import PI
from r937_repair_the_actual_bvp_contact_and_curvature import put
from r937_restore_the_true_limiting_radius_descent_return import restore
from r937_first_derivative_boxes_for_the_actual_twenty_cartesian_steps import FirstBoxes
from r937_transfer_the_swept_geometric_margins_to_seven_accepted_steps import checked,member
from r937_two_real_hard_rim_chords_on_the_original_eight_angle_metric import LEFT,RIGHT

ANGLE_CELLS=48
TARGET_ARCHIVE='eceb2df56081a0f13dc0cc0a0ca08355f10ff8606d33875ed9ac5ed0f0ef8d1f'
ETA=Q(1,10**6)


def material_length(path):
    with checked(path,TARGET_ARCHIVE) as archive:
        receipt=json.loads(member(archive,'summary.json'))
    if receipt['material']!='original eight-angle R937' or not receipt['complete']:
        raise ValueError('different fixed material length')
    lengths=[tuple(map(Q,row['H'])) for row in receipt['levels'] if row['full_partition']]
    return max(x for x,y in lengths),min(y for x,y in lengths)


def fields(world,t,p):
    t,p=np.broadcast_arrays(t,p);shape=t.shape;u=t.ravel();v=np.mod(p.ravel(),2*np.pi)
    return np.concatenate([world.field(u[i:i+128],v[i:i+128]) for i in range(0,len(u),128)]).reshape(*shape,6,3)


def nodes(model):
    # Include the actual analytic cut positions as well as an initially uniform spine.
    return sorted({LEFT,RIGHT}|{x for x in model.edges if LEFT<x<RIGHT}|
                 {LEFT+(RIGHT-LEFT)*j/24 for j in range(25)})


def shortest_graph(shape,knots):
    n=ANGLE_CELLS;states=np.arange(n);cost=np.zeros(n);parents=[]
    shifts=np.arange(-3,4)
    tt=np.array(knots,dtype=float)
    for a,b in zip(tt[:-1],tt[1:],strict=True):
        mid=2*np.pi*(states[:,None]+.5*shifts[None,:])/n
        Y=fields(shape,np.full_like(mid,(a+b)/2),mid)
        Z=(b-a)*Y[:,:,1]+(2*np.pi*shifts/n)[None,:,None]*Y[:,:,2]
        proposal=cost[:,None]+np.linalg.norm(Z,axis=-1)
        # For each destination j, the edge was evaluated at start j-k.
        tab=proposal[(states[:,None]-shifts)%n,np.arange(len(shifts))]
        move=shifts[np.argmin(tab,axis=1)]
        cost=tab.min(axis=1);parents.append(move)
    selections=[]
    for terminal in np.argsort(cost):
        if any(min((terminal-z[0])%n,(z[0]-terminal)%n)<n//8 for z in selections):continue
        path=[int(terminal)]
        for delta in reversed(parents):path.append(path[-1]-int(delta[path[-1]%n]))
        selections.append((int(terminal),np.array(path[::-1],float)/n))
        if len(selections)==3:break
    return [v for j,v in selections]


def quadrature(shape,knots,turns,order,save=None):
    t=np.array(knots,float);v=np.asarray(turns);width=np.diff(t)
    q,w=np.polynomial.legendre.leggauss(order);q=(1+q)/2;w=w/2
    ts=t[:-1,None]+width[:,None]*q
    p=2*np.pi*((1-q)*v[:-1,None]+q*v[1:,None])
    # Work in the segment coordinate u, not dt; this remains well conditioned on tiny knots.
    angle=2*np.pi*np.diff(v)
    y=fields(shape,ts,p);der=width[:,None,None]*y[:,:,1]+angle[:,None,None]*y[:,:,2]
    speed=np.linalg.norm(der,axis=-1)
    if not np.isfinite(speed).all() or speed.min()<=0:raise ArithmeticError('path is not regular')
    unit=der/speed[:,:,None]
    cur=width[:,None,None]*y[:,:,4]+angle[:,None,None]*y[:,:,5]
    tilt=(unit*y[:,:,2]).sum(axis=-1)
    pos=(unit*cur).sum(axis=-1)
    grad=np.zeros(len(v))
    grad[:-1]=2*np.pi*((pos*(1-q)-tilt)@w)
    grad[1:]+=2*np.pi*((pos*q+tilt)@w)
    length=float((speed@w).sum())
    if save is not None:
        # Exact formula differentiated in each local spatial coefficient, discretized
        # on the same physical path; the full derivative is retained, not only its norm.
        spatial=np.zeros_like(save.q)
        for j in range(len(width)):
            B=save.basis(ts[j],p[j])
            db=width[j]*B[:,1]+angle[j]*B[:,2]
            spatial+=np.einsum('n,nk,nj->kj',w,db,unit[j])
        return length,grad,spatial
    return length,grad


def segments(t,p):
    # Split both at parameter knots and at every angular seam of this lifted path.
    for a,b,l,r in zip(t[:-1],t[1:],p[:-1],p[1:],strict=True):
        cuts={a,b}
        if r!=l:
            lo=min(l,r);hi=max(l,r)
            for k in range(math.floor(lo)+1,math.ceil(hi)):
                cuts.add(a+(b-a)*(k-l)/(r-l))
        cuts=sorted(cuts)
        for c,d in zip(cuts[:-1],cuts[1:],strict=True):
            x=l+(r-l)*(c-a)/(b-a);y=l+(r-l)*(d-a)/(b-a)
            k=math.floor((x+y)/2);yield c,d,x-k,y-k


def enclosure(model,ts,turn,L,out,seconds=780):
    heap=[];checked_cells=0;upper=Q(0);unbounded=0;serial=0;stop=time.monotonic()+seconds
    def push(a,b,x,y):
        nonlocal checked_cells,upper,unbounded,serial
        checked_cells+=1;serial+=1
        try:
            u,v=model.field(a,b,min(x,y),max(x,y))
            z=[(b-a)*xx+2*PI*(y-x)*yy for xx,yy in zip(u,v,strict=True)]
            sq=sum(zz.sq() for zz in z);lo,hi=sq.sqrt().lo,sq.sqrt().hi;upper+=hi
            rank=float(hi-lo)
        except ArithmeticError:
            lo=hi=None;rank=float('inf');unbounded+=1
        heapq.heappush(heap,(-rank,serial,(a,b,x,y),lo,hi))
    def report():
        # heap is a disjoint complete ordered-path cover, including all failed cells.
        result=dict(checked=checked_cells,live=len(heap),without_bound=unbounded,
            upper=None if unbounded else str(upper),target_lower=str(L),eta=str(ETA),
            excludes_all_paired_material_registrations_at_eta=not unbounded and upper**2<(1-ETA)*L**2,
            registration_independent_eta_lower=None if unbounded else str(max(Q(0),1-(upper/L)**2)))
        put(out/'directed-path-summary.json',result)
        return result
    for a,b,x,y in segments(ts,turn):push(a,b,x,y)
    while (unbounded or upper**2>=(1-ETA)*L**2) and time.monotonic()<stop and checked_cells<20000:
        _,_,(a,b,x,y),lo,hi=heapq.heappop(heap)
        if hi is None:unbounded-=1
        else:upper-=hi
        m=(a+b)/2;v=(x+y)/2
        push(a,m,x,v);push(m,b,v,y)
        if checked_cells%50<2:report()
    # Store every terminal cell, including when the work budget expires.
    put(out/'complete-path-cover.json',[[list(map(str,box)),None if lo is None else str(lo),
        None if hi is None else str(hi)] for _,_,box,lo,hi in heap])
    return report()


def main():
    ap=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','twenty_four','radius_run','radius_sha','material','out'):
        ap.add_argument(k,type=str if k=='radius_sha' else Path)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True);state=dict(complete=False,actual_physical_steps=28,paths=[])
    try:
        actual=restore(a,a.radius_sha);state["original_fifth_direction_stop"]=actual.former_failure;shape=actual.registered;L,H=material_length(a.material)
        if not 0<L<=H:raise ValueError('invalid original target interval')
        ts=nodes(actual.parent.base.model);proposal=shortest_graph(shape,ts)
        state.update(material_length=list(map(str,(L,H))),radial=list(map(str,ts)),source_steps=actual.receipt)
        best=None
        for i,initial in enumerate(proposal):
            z=minimize(lambda v:quadrature(shape,ts,v,4),initial,jac=True,method='L-BFGS-B',
                       bounds=[(x-.14,x+.14) for x in initial],options=dict(maxiter=45,ftol=1e-11,maxls=12))
            p=[Q(int(round(x*2**24)),2**24) for x in z.x];turn=np.array(p,float)
            # Three finite length integrals on the saved rational candidate, two independent orders.
            before=quadrature(shape,ts,initial,12)[0];small=quadrature(shape,ts,turn,5)[0]
            high,grad,space=quadrature(shape,ts,turn,12,actual.extra[-1])
            np.savez_compressed(a.out/f'physical-path-variation-{i}.npz',radial=np.array(ts,float),turns=turn,
                centres=np.array(actual.extra[-1].centres),d_length_d_spatial_q=space,d_length_d_turns=grad)
            state['paths'].append(dict(initial=before,low_order=small,high_order=high,turns=list(map(str,p)),
                                       optimizer=z.message,iterations=int(z.nit)))
            if best is None or high<best[0]:best=(high,p)
            put(a.out/'summary.json',state)
        # A numerical observation cannot exclude a fixed shape. Spend directed work only
        # when the explicit path actually looks short enough to meet a target lower bound.
        state['directed']=enclosure(FirstBoxes(actual),ts,best[1],L,a.out) if best[0]<float(H) else None
        state['whole_reach']=False;state['whole_solution']=False;state['complete']=True
    except Exception as ex:
        state['error']=type(ex).__name__+': '+str(ex);raise
    finally:
        put(a.out/'summary.json',state)
        print(json.dumps(dict(complete=state['complete'],error=state.get('error'),lengths=[s['high_order'] for s in state['paths']],
            target=state.get('material_length'),directed=state.get('directed'),whole_solution=False),separators=(',',':')),flush=True)

if __name__=='__main__':main()
