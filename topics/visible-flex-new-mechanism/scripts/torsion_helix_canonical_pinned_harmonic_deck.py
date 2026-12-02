"""Recover the exact periodic deck of the returned pinned harmonic chart, without solving either field."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import time
import numpy as np

PINNED='af135ee031f104e860f3d104f645db4526587c5fc212b6f170a1d60c1d294875'
FINAL='1d419030e84246ed50b63e3008e4e7a9bebadfe059bd05e96f6a31c30a2645e2'
NATIVE='c68a6bcd985b7607ea8318d72a4ac08beeadae111267c864340d70ddc3c56134'
DISK='bcfd6eb2690080233314a1025b3fa24396bfd309ca65c1c342826143706ebe5f'
CORE='58e42bef4b9727835b7eabe0c9f78967de39a24ecfcdd227b35b7e9a4a7b40ad'


def sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def dy(a):
    return Q.from_float(float(a))


def scaled(values):
    d=max(v.denominator for v in values)
    if d&(d-1):raise ArithmeticError('Expected binary rational coordinates')
    return [v.numerator*(d//v.denominator) for v in values],d


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('pinned-return','pinned-state','native-return','disk','core-return','output'):
        ap.add_argument('--'+key,required=True)
    o=ap.parse_args();dst=Path(o.output);dst.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter_ns()
    names={'pinned_return':PINNED,'pinned_state':FINAL,'native_return':NATIVE,'disk':DISK,'core_return':CORE}
    if any(sha(getattr(o,k))!=v for k,v in names.items()):raise ArithmeticError('Source artifact SHA mismatch')
    parent=json.loads(Path(o.pinned_return).read_text());native=json.loads(Path(o.native_return).read_text())
    core=json.loads(Path(o.core_return).read_text());L=4*Q(core['quarter_length'])
    if parent['actual_state_sha256']!=FINAL or parent['parent_native_return_sha256']!=NATIVE or parent['parent_disk_sha256']!=DISK:
        raise ArithmeticError('Pinned conjugate ancestry differs')
    if native['status']!='complete_positive_PL_chart' or native['whole_physical_material_chart']['archive_sha256']!=DISK:
        raise ArithmeticError('Missing previously verified physical cut')
    with np.load(o.pinned_state,allow_pickle=False) as z:
        H=z['H'];p=z['disk_conjugate'];f=z['f'];rb=list(map(int,z['rim0']));rt=list(map(int,z['rim1']))
        if str(z['source_disk_sha256'])!=DISK or str(z['source_annulus_sha256'])!=parent['parent_cut_annulus_sha256']:
            raise ArithmeticError('Marked cuts do not match')
    with np.load(o.disk,allow_pickle=False) as z:
        uv=z['uv'];df=z['faces'];src=z['source_annulus_vertex']
        if str(z['annulus_sha256'])!=parent['parent_cut_annulus_sha256']:
            raise ArithmeticError('Parent disk names another cut')
    if not np.array_equal(src[df],f) or len(src)!=len(p) or np.min(src)<0 or np.max(src)>=len(H):
        raise ArithmeticError('Annulus and disk incidences differ')
    N=len(H);reps=np.full(N,-1,dtype=np.int64);deck=np.zeros(len(src),dtype=np.int64)
    for i,v0 in enumerate(src):
        v=int(v0);j=int(reps[v])
        if j<0:reps[v]=i;continue
        step=dy(uv[i,0])-dy(uv[j,0])
        if step.denominator!=1 or abs(step)>1 or dy(uv[i,1])!=dy(uv[j,1]):
            raise ArithmeticError('The original disk copies disagree on their rational deck')
        deck[i]=int(step)
    if np.min(reps)<0:raise ArithmeticError('Some physical vertex is absent from the disk')
    pdy=[dy(v) for v in p];pq,ps=scaled(pdy+[L]);period=pq.pop();hh,hs=scaled([dy(v) for v in H])
    x=[pq[int(reps[v])]+int(m)*period for v,m in zip(src,deck)]
    height=[hh[int(v)] for v in src];max_change=max(abs(u-v) for u,v in zip(x,pq))
    minabs=None;pos=neg=zero=old_area=area=0
    edges={};edge_mismatch=0
    for raw in df:
        a,b,c=map(int,raw);dyb=height[b]-height[a];dyc=height[c]-height[a]
        val=(x[b]-x[a])*dyc-(x[c]-x[a])*dyb
        old_area+=(pq[b]-pq[a])*dyc-(pq[c]-pq[a])*dyb
        pos+=int(val>0);neg+=int(val<0);zero+=int(val==0);area+=val
        minabs=abs(val) if minabs is None else min(abs(val),minabs)
        for i,j in ((a,b),(b,c),(c,a)):
            m,n=int(src[i]),int(src[j])
            if m==n:raise ArithmeticError('Collapsed material annulus edge')
            sign=1 if m<n else -1;key=(min(m,n),max(m,n))
            inc=(sign*(x[j]-x[i]),sign*(height[j]-height[i]))
            if key not in edges:edges[key]=[inc,1,sign]
            else:
                prev=edges[key];edge_mismatch+=int(prev[0]!=inc);prev[1]+=1;prev[2]+=sign
    if edge_mismatch:raise ArithmeticError('A circle-coordinate edge has inconsistent integer transitions')
    border={edge for edge,(_,n,_) in edges.items() if n==1}
    if any(n not in (1,2) or (n==2 and s!=0) for _,n,s in edges.values()):
        raise ArithmeticError('Input is not the oriented two-rim complex')
    rims=set(rb)|set(rt)
    if len(rims)!=len(rb)+len(rt):raise ArithmeticError('The two cut rims share vertex indices')
    closure=set();rimdata=[]
    for cycle,h in ((rb,0),(rt,hs)):
        dx=[]
        for i,j in zip(cycle,cycle[1:]+cycle[:1]):
            edge=(min(i,j),max(i,j));closure.add(edge)
            if edge not in border or hh[i]!=h:raise ArithmeticError('Incorrect copy of a marked rim')
            val=edges[edge][0][0];dx.append(val if i<j else -val)
        rimdata.append(dict(winding=str(Q(sum(dx),period)),minimum_angular_step=str(Q(min(dx),period)),
                            strict_degree_one=bool(min(dx)>0 and sum(dx)==period)))
    expected=2*period*hs
    if closure!=border:raise ArithmeticError('The saved rims do not account for the actual boundary')
    interior=[v for j,v in enumerate(hh) if j not in rims]
    accepted=bool(pos==len(f) and area==expected and min(interior)>0 and max(interior)<hs and all(q['strict_degree_one'] for q in rimdata))
    out=dst/'canonical_pinned_harmonic_deck.npz'
    np.savez_compressed(out,physical_vertex_anchor=p[reps],integer_deck=deck,physical_H=H,
                        physical_L_num=str(L.numerator),physical_L_den=str(L.denominator),
                        pinned_state_sha256=FINAL,disk_sha256=DISK)
    report=dict(inputs=names,actual_period=str(L),source_locally_lifted_double_area_ratio=str(Q(old_area,expected)),
                canonical_double_area_ratio=str(Q(area,expected)),positive_faces=pos,negative_faces=neg,zero_faces=zero,
                minimum_absolute_double_area_in_unit_cylinder=str(Q(minabs,period*hs)),corrected_disk_copies=sum(u!=v for u,v in zip(x,pq)),
                largest_physical_angle_change=str(Q(max_change,ps)),largest_angle_change_over_period=str(Q(max_change,period)),
                coherent_edge_transitions=True,actual_rims=rimdata,all_interior_heights_strict=bool(min(interior)>0 and max(interior)<hs),
                exact_periodic_PL_annulus_chart_proved=accepted,phase_orbit_was_evaluated=False,
                archive_sha256=sha(out),science_ns=time.perf_counter_ns()-start,
                scope='Fixed material labels and the same returned physical PL triangles. Only redundant cut copies have their period restored exactly. Positive degree one on the doubled periodic chart gives a PL homeomorphism if every displayed gate passes. No potential or 22-control update was recomputed, and the chart alone does not prove conformality or an isometric slide.')
    (dst/'return.json').write_text(json.dumps(report,sort_keys=True,allow_nan=False,separators=(',',':'))+'\n')
    print('CANONICAL_PINNED_HARMONIC_DECK_RETURN '+json.dumps(report,sort_keys=True),flush=True)


if __name__=='__main__':
    started=time.perf_counter_ns()
    try:main()
    finally:print('CANONICAL_PINNED_HARMONIC_DECK_NS',time.perf_counter_ns()-started,flush=True)
