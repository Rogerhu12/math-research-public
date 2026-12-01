"""Finite two-label constraints on the original B11 metric and actual returned physical endpoint bodies."""
import argparse
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
import json
from math import isqrt
from pathlib import Path
from time import perf_counter_ns
import numpy as np
from r940b_exact_seven_radial_tangents_on_the_flat_upper_annulus_of_the_two_returned_endpoint_bodies import circle
from r940b_rigorous_radii_for_disjoint_upper_disk_replacements_on_the_actual_wide_endpoint_body import polar

EPS=Q(1,10**6)
INNER,OUTER=Q(305,1000),Q(113,100)
SCALE=1<<55


def down(x):return Q((x*SCALE).__floor__(),SCALE)


def up(x):return -down(-x)


def roots(x):
    k=isqrt((x.numerator*SCALE*SCALE)//x.denominator)
    return Q(k,SCALE),Q(k+(k*k*x.denominator<x.numerator*SCALE*SCALE),SCALE)


def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))


@lru_cache(maxsize=None)
def radii(w):
    return polar((w,Q(0),1))[0]


def material_sites():
    labels=[];sphere=[];native=[];mid=[];clear=[];errors=[];seen=set()
    for k in range(40,134,3):
        w=Q(k,1024);ct,st=circle(w);r,R=radii(w)
        if not INNER<r<=R<OUTER:continue
        for h in range(-9,10):
            for sign in (-1,1):
                p=Q(h,10);c,s=(sign*x for x in circle(p));pos=(st*c,st*s,-ct)
                if pos in seen:continue
                seen.add(pos)
                labels.append([str(w),str(p),str(sign)]);sphere.append(pos)
                xy=tuple(down((r+R)*v/2) for v in (c,s))
                native.append(xy);mid.append([float(x) for x in xy])
                errors.append(up((R-r)/2+Q(2,SCALE)));clear.append(down(min(r-INNER,OUTER-R)))
    return labels,sphere,native,np.array(mid),errors,clear


def exact_controls(P,A):
    q=[[Q(float(v)) for v in p] for p in P]
    cols=[[Q(float(v)) for v in col] for col in A.T]
    return [[dot(row,col) for col in cols] for row in q]


def shortlist(X,xy,clear,tube):
    # All numerical choices here merely propose distinct material label pairs.
    i,j=np.tril_indices(len(xy),-1)
    d=np.linalg.norm(xy[i]-xy[j],axis=1)
    ok=(d>.012)&(d<.48)&(d<clear[i]+clear[j])
    i,j,d=i[ok],j[ok],d[ok]
    c=np.linalg.norm(X[i]-X[j],axis=1)
    scores=[c-d]
    if tube>0.:
        scores.append(np.where(d*(1.+float(EPS))<2*tube,d*(1.-d*d/(24*tube*tube))-c,-np.inf))
    result=set()
    for rank in scores:
        # Retain several spatially distinct proposals, as well as the leading values.
        order=np.argsort(rank)[::-1]
        used=set()
        for k in order[:24]:
            if np.isfinite(rank[k]):result.add((int(i[k]),int(j[k])))
        for k in order:
            if not np.isfinite(rank[k]):break
            a,b=int(i[k]),int(j[k])
            if a in used or b in used:continue
            result.add((a,b));used.update((a,b))
            if len(used)>=36:break
    return sorted(result)


def check_body(data,P,A,field,diameter_lower):
    labels,sphere,native,xy,errors,clear=data
    C=[[Q(float(v)) for v in c] for c in field['centres']]
    H=[Q(float(v)) for v in field['squared_radii']]
    controls=exact_controls(P,A)
    extent=sum(max(row[k] for row in controls)-min(row[k] for row in controls) for k in range(3))
    sw=np.asarray(sphere,float);dc=sw[:,None,:]-np.array(C,float)[None,:,:]
    raw=(np.array(H,float)+(dc*dc).sum(axis=2))**-3
    observed=(raw/raw.sum(axis=1)[:,None])@np.asarray(controls,float)
    if not diameter_lower>0:raise ValueError('need a positive true initial diameter lower bound')
    T=diameter_lower/20
    pairs=shortlist(observed,xy,np.array(clear,float),float(T))

    @lru_cache(maxsize=None)
    def physical(i):
        s=sphere[i];weights=[]
        for c,h in zip(C,H,strict=True):
            d=h+sum((a-b)**2 for a,b in zip(s,c,strict=True))
            weights.append((1<<62)//d**3)
        mass=sum(weights)
        if mass<=0:raise ArithmeticError('rational partition has no retained mass')
        v=tuple(down(sum(k*row[j] for k,row in zip(weights,controls,strict=True))/mass) for j in range(3))
        err=up(len(C)*extent/mass+Q(3,SCALE))
        return v,err

    maxima={};tested=0;out=[]
    for i,j in pairs:
        y=tuple(a-b for a,b in zip(native[i],native[j],strict=True));dl,du=roots(dot(y,y))
        dl=down(dl-errors[i]-errors[j]);du=up(du+errors[i]+errors[j])
        if not Q(1,100)<dl<=du<clear[i]+clear[j]:continue
        vi,ei=physical(i);vj,ej=physical(j)
        x=tuple(a-b for a,b in zip(vi,vj,strict=True));cl,cu=roots(dot(x,x))
        cl=max(Q(0),down(cl-ei-ej));cu=up(cu+ei+ej)
        tested+=1
        # Expansion uses the original flat geodesic; no reach condition is needed.
        expansion=max(Q(0),down((cl-(1+EPS)*du)/2))
        compression=Q(0);minchord=Q(0)
        if (1+EPS)*du<=2*T:
            minchord=down((1-EPS)*dl*(1-((1+EPS)*du)**2/(24*T*T)))
            compression=down(min(diameter_lower/4,max(Q(0),(minchord-cu)/2)))
        row=dict(labels=[labels[i],labels[j]],original_distance=[str(dl),str(du)],
                 physical_chord=[str(cl),str(cu)],short_chord_required_if_close=str(minchord),
                 expansion_correction=str(expansion),compression_correction=str(compression))
        for name,value in [('expansion',expansion),('compression',compression)]:
            if name not in maxima or value>Q(maxima[name][name+'_correction']):maxima[name]=row
        if expansion or compression:out.append(row)
    return dict(selected_pairs=len(pairs),exact_geodesic_pairs=tested,initial_diameter_lower=str(diameter_lower),
                protected_tube_radius=str(T),witnesses=maxima,all_positive_pairs=out,
                correction_lower=str(max([Q(v[k+'_correction']) for k,v in maxima.items()]+[Q(0)])))


def arrhash(a):return sha256(np.ascontiguousarray(a).tobytes()).hexdigest()


def retained(row,spd):
    receipt=row['complete_endpoint_certificate' if spd else 'end_certificate']
    if spd:
        old=receipt['rounded_rational_receipt']
        dl=Q(old['endpoint_diameters'][0]['lower'])-2*Q(receipt['exact_endpoint_product_errors'][0])
    else:dl=Q(receipt['endpoint_diameters'][0]['lower'])
    grids=row['observations' if spd else 'grids']
    def peaks(rows):
        return {k:[max(rows,key=lambda x:x[k])['time'],max(x[k] for x in rows)] for k in ('eta','curvature','ball')}
    held=[]
    for grid in grids:
        reg=grid['registered'] if spd else grid['observations']['phases'];phys=grid['physical'] if spd else reg
        held.append(dict(sampled_D=grid['sampled_initial_D' if spd else 'sampled_D'],
            diameter_labels=grid['diameter_labels'],registered_peaks=peaks(reg),physical_peaks=peaks(phys)))
    return dl,dict(initial_D_lower=str(dl),initial_D_upper=receipt['initial_diameter_upper'],
        material_over_D=receipt['material_over_whole_D_lower'],image_over_D=receipt['image_over_whole_D_lower'],
        full_union=row['union'],received_grid_peaks=held)


def main(parent,spd,bzero,out):
    out.mkdir(exist_ok=True,parents=True)
    def read(p):return json.loads((p/'summary.json').read_bytes())
    old,positive,zero=map(read,(parent,spd,bzero))
    fees=[3237758771524,2657373722204,2685215424384]
    if ([v['exclusive_scientific_ns'] for v in (old,positive,zero)]!=fees or not all(v['complete'] for v in (old,positive,zero))
        or positive['source_run']!=46739532659 or zero['parent_run']!=46727719789 or zero['new_selections']!=0
        or positive['frozen_metric']!=old['frozen_metric'] or zero['frozen_metric']!='original B0 registered physical B11.Y and its first form'
        or old['rational_field']['power']!=3 or zero['field']['power']!=3):raise ValueError('different official fields')
    state=dict(complete=False,epsilon=str(EPS),source_runs=[46739532659,46754306346,46751783562],received_fees=fees,
        original_metrics=[positive['frozen_metric'],zero['frozen_metric']],b1_rules_and_clocks=[positive['rules'],positive['times']],
        b0_rules_and_clocks=[zero['rules'],zero['clocks']],bodies=[],exclusive_scientific_ns=0)
    def write():
        dst=out/'state.tmp';dst.write_text(json.dumps(state,separators=(',',':'),allow_nan=False)+'\n');dst.replace(out/'summary.json')
    tick=perf_counter_ns()
    try:data=material_sites()
    finally:state['exclusive_scientific_ns']+=perf_counter_ns()-tick
    with np.load(parent/'two-full-rational-physical-endpoint-positions.npz',allow_pickle=False) as qp, \
         np.load(spd/'positive-whole-physical-matrices.npz',allow_pickle=False) as am, \
         np.load(bzero/'two-complete-B0-physical-ends.npz',allow_pickle=False) as qb:
        cases=[]
        for branch in positive['branches']:
            for tag in sorted({branch['best'][0],branch['broad'][0]}):
                row=next(r for r in branch['full'] if r['tag']==tag and 'union' in r)
                cases.append(('B1',tag,branch['parent'],qp[branch['parent']],am[tag],old['rational_field'],row))
        for tag in [zero['best'][0],zero['independent_broad'][0]]:
            row=next(r for branch in zero['branches'] for r in branch['full'] if r['tag']==tag and 'union' in r)
            cases.append(('B0',tag,None,qb[tag],np.array([np.eye(3),np.eye(3)]),zero['field'],row))
        for kind,tag,source,P,A,field,r in cases:
            dl,record=retained(r,kind=='B1')
            record.update(branch=kind,tag=tag,source_position_tag=source,raw_position_float64_sha256=arrhash(P),
                raw_matrix_float64_sha256=arrhash(A) if kind=='B1' else None,endpoints=[])
            state['bodies'].append(record)
            print('R940_RETURNED_ENDPOINT_RECEIPT',json.dumps({k:v for k,v in record.items() if k!='endpoints'}),flush=True)
            for k,time in [(0,0),(3,1)]:
                tick=perf_counter_ns()
                try:
                    report=check_body(data,P[k],A[0 if k==0 else -1],field,dl);report['time']=time
                    record['endpoints'].append(report)
                finally:state['exclusive_scientific_ns']+=perf_counter_ns()-tick;write()
    state['complete']=True;write()
    print('R940_EXACT_FINITE_MATERIAL_POSITIONS',json.dumps(dict(exclusive_scientific_ns=state['exclusive_scientific_ns'],
        bodies=[dict(tag=b['tag'],endpoints=[dict(time=e['time'],exact_pairs=e['exact_geodesic_pairs'],
        correction_lower=e['correction_lower'],witnesses=e['witnesses']) for e in b['endpoints']]) for b in state['bodies']])),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for arg in ('parent','spd','bzero','out'):p.add_argument(arg,type=Path)
    a=p.parse_args();main(a.parent,a.spd,a.bzero,a.out)
