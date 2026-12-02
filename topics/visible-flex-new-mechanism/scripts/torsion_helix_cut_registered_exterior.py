"""Exact exterior face measures and the registered physical edge traces for the returned two knot polygons."""
import argparse
from collections import defaultdict
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import time

import numpy as np


HASH={'registration':'5d86e4e4a24a8c687124bf61b5568904a64ba99e8653eb19ce1dc6c2784e16b1',
      'knots':'43a076934f72b6247baa0fd00511a58f2754d1c2268a933147ee35f0a4bc1f64',
      'disk':'bcfd6eb2690080233314a1025b3fa24396bfd309ca65c1c342826143706ebe5f'}


def sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def floor(x):
    return x.numerator//x.denominator


def ceil(x):
    return -floor(-x)


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))


def det(a,b):
    return a[0]*b[1]-a[1]*b[0]


def lerp(a,b,t):
    return tuple(x+t*(y-x) for x,y in zip(a,b))


def shift(a,x,y):
    return a[0]+x,a[1]+y


def deck(lo,hi,a,b):
    return range(ceil(lo-max(a,b)),floor(hi-min(a,b))+1)


def bins(a,b,n):
    return range(max(0,min(n-1,floor(n*min(a,b)))),1+max(0,min(n-1,floor(n*max(a,b)))))


def lift(points):
    out=[points[0]]
    for a,b in zip(points,points[1:]+points[:1]):
        delta=tuple((q+Q(1,2))%1-Q(1,2) for q in sub(b,a))
        if max(map(abs,delta))>=Q(1,2):raise ValueError('Ambiguous deck lift')
        out.append(tuple(x+y for x,y in zip(out[-1],delta)))
    if sub(out[-1],out[0])!=(1,0):raise ValueError('Nonstandard longitudinal winding')
    return out


class Rings:
    def __init__(self,rows,n):
        self.n=n;self.pieces=[];self.tiles=defaultdict(list);self.columns=defaultdict(list)
        self.rows={};loops=[]
        for side in (-1,1):
            r=sorted((v for v in rows if v['side']==side),key=lambda w:Q(w['s']))
            self.rows[side]=r;loops.append(lift([tuple(map(Q,v['uv'])) for v in r]))
        for side,L in zip((-1,1),loops):
            for k,(a,b) in enumerate(zip(L,L[1:])):
                for ix in deck(0,1,a[0],b[0]):
                    x0=a[0]+ix;x1=b[0]+ix
                    A=(x0,a[1]);B=(x1,b[1])
                    for i in bins(x0,x1,n):self.columns[i].append((A,B))
                    for iy in deck(0,1,a[1],b[1]):
                        pa,pb=shift(a,ix,iy),shift(b,ix,iy);idx=len(self.pieces)
                        self.pieces.append((side,k,pa,pb))
                        for i in bins(x0,x1,n):
                            for j in bins(pa[1],pb[1],n):self.tiles[i,j].append(idx)
        self.ref=None
        for j in range(1,258):
            proposed=(Q((129+7*j)%257,257),Q((128+11*j)%257,257))
            try:
                self.ref=self.parity(proposed);self.base=proposed;break
            except ArithmeticError:continue
        if self.ref is None:raise ValueError('All proposed reference points lie on registered seams')

    def parity(self,p):
        # Periodized signed vertical intersection count. Each positive-x loop
        # has algebraic crossing count one, so their difference is periodic.
        # The signs can be omitted modulo two. Floors retain the actual decks,
        # including lines passing through the cuts of the old unit square.
        x=p[0]%1;y=p[1]%1;count=0
        for a,b in self.columns[min(self.n-1,floor(x*self.n))]:
            if a[0]==b[0]:
                if a[0]==x and list(deck(y,y,a[1],b[1])):
                    raise ArithmeticError('Classifying point lies on a vertical rim segment')
            elif min(a[0],b[0])<=x<max(a[0],b[0]):
                hit=a[1]+(x-a[0])*(b[1]-a[1])/(b[0]-a[0])
                if (y-hit).denominator==1:raise ArithmeticError('Classifying point lies on a rim segment')
                count+=floor(y-hit)
        return count%2

    def even(self,p):
        return self.parity(p)==self.ref

    def candidates(self,tri):
        x,y=zip(*tri)
        return {k for i in bins(min(x),max(x),self.n) for j in bins(min(y),max(y),self.n) for k in self.tiles[i,j]}


def bary(tri,p):
    a,b,c=tri;e,f=sub(b,a),sub(c,a);r=sub(p,a);g=det(e,f)
    t=det(r,f)/g;u=det(e,r)/g
    return (1-t-u,t,u)


def measure(rings,tri,fid):
    area=det(sub(tri[1],tri[0]),sub(tri[2],tri[0]))
    if area<=0:raise ValueError('Green triangle has wrong orientation')
    edges=[{Q(0),Q(1)} for _ in range(3)];cut=Q(0);trace=[]
    mi=tuple(min(x[j] for x in tri) for j in range(2))
    ma=tuple(max(x[j] for x in tri) for j in range(2))
    for idx in rings.candidates(tri):
        side,k,A,B=rings.pieces[idx]
        if any(max(A[j],B[j])<mi[j] or min(A[j],B[j])>ma[j] for j in range(2)):continue
        a,b=bary(tri,A),bary(tri,B);lo,hi=Q(0),Q(1)
        for v,w in zip(a,b):
            if w>v:lo=max(lo,-v/(w-v))
            elif w<v:hi=min(hi,-v/(w-v))
            elif v<0:hi=-1;break
        if hi<lo:continue
        L,H=lerp(a,b,lo),lerp(a,b,hi)
        if hi>lo and any(v==w==0 for v,w in zip(L,H)):
            raise ArithmeticError('A positive-length rim lies on a native edge')
        for h in (L,H):
            for j in range(3):
                if h[(j+2)%3]==0:edges[j].add(h[(j+1)%3])
        if hi>lo:
            u,v=lerp(A,B,lo),lerp(A,B,hi)
            cut+=side*det(u,v)
            trace.append([fid,side,k,str(lo),str(hi),list(map(str,L)),list(map(str,H))])
    if not trace:
        q=tuple(sum(v[j] for v in tri)/3 for j in range(2))
        fixed=area if rings.even(q) else Q(0)
        return area,fixed,Q(0),trace
    fixed=Q(0)
    for j in range(3):
        a,b=tri[j],tri[(j+1)%3];values=sorted(edges[j])
        for lo,hi in zip(values,values[1:]):
            if rings.even(lerp(a,b,(lo+hi)/2)):
                fixed+=det(lerp(a,b,lo),lerp(a,b,hi))
    return area,fixed,cut,trace


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in HASH:p.add_argument('--'+k,required=True)
    p.add_argument('--output',required=True);o=p.parse_args();beg=time.perf_counter_ns()
    if any(sha(getattr(o,k))!=v for k,v in HASH.items()):raise ValueError('Returned registration changed')
    reg=json.loads(Path(o.registration).read_text());kn=json.loads(Path(o.knots).read_text())
    topo=reg['chart_topology']
    if (reg['chart_state_sha256']!=HASH['knots'] or kn['inputs']!=reg['inputs'] or
            kn['inputs']['disk']!=HASH['disk'] or reg['located']!=reg['frozen_input_anchors'] or
            topo['zero_edges'] or topo['polygon_contact_pairs'] or topo['integer_windings']!=[[1,0],[1,0]]):
        raise ValueError('The two frozen registered polygons did not pass')
    R=Rings(kn['records'],64)
    with np.load(o.disk,allow_pickle=False) as z:
        uv=[tuple(Q.from_float(float(y)) for y in a) for a in z['uv']];fs=z['faces']
    det0=det(sub(uv[fs[0][1]],uv[fs[0][0]]),sub(uv[fs[0][2]],uv[fs[0][0]]))
    perm=(0,1,2) if det0>0 else (0,2,1)
    allrows=[];traces=[];signs={-1,1};durations=defaultdict(list)
    for i,F in enumerate(fs):
        tri=[uv[int(F[j])] for j in perm];area,fixed,cut,trace=measure(R,tri,i)
        signs={sign for sign in signs if 0<=fixed+sign*cut<=area}
        if not signs:raise ArithmeticError('Green orientation inconsistent with disjoint torus polygons')
        allrows.append((area,fixed,cut))
        for row in trace:
            durations[row[1],row[2]].append((Q(row[3]),Q(row[4])))
            for k in (5,6):
                row[k]=[row[k][perm[j]] for j in range(3)]
        traces.extend(trace)
    if len(signs)!=1:raise ArithmeticError('Boundary sign was not uniquely decided')
    if set(durations)!={(s,k) for s,r in R.rows.items() for k in range(len(r))}:
        raise ArithmeticError('An entire true registered edge has no trace')
    for pieces in durations.values():
        pieces.sort()
        if pieces[0][0]!=0 or pieces[-1][1]!=1 or any(a[1]!=b[0] for a,b in zip(pieces,pieces[1:])):
            raise ArithmeticError('Trace intervals contain a gap or overlap')
    sign=signs.pop();total=sum(r[0] for r in allrows)
    if total!=2:raise ArithmeticError('Prior chart does not cover the exact unit square')
    ref=[];sparse=[];area0=Q(0)
    for i,(A,F,C) in enumerate(allrows):
        B=F+sign*C;area0+=B/2
        if B==A:ref.append(i)
        elif B:sparse.append([i,str(B/A)])
    out=Path(o.output);out.mkdir(parents=True,exist_ok=True)
    state=out/'exact_two_registered_domains.json'
    state.write_text(json.dumps(dict(inputs=HASH,reference_point=list(map(str,R.base)),full_faces=ref,
        cut_face_fractions=sparse,trace_segments=traces,total_native_faces=len(fs)),
        separators=(',',':'))+'\n')
    result=dict(inputs=HASH,reference_point=list(map(str,R.base)),green_orientation=sign,faces=len(fs),
        full_reference_faces=len(ref),full_other_faces=len(fs)-len(ref)-len(sparse),
        cut_faces=len(sparse),trace_subsegments=len(traces),all_registered_segments=len(durations),
        exact_trace_parameters_sum_to_one=True,chart_reference_component_area=float(area0),
        exact_positive_both_components=0<area0<1,state_sha256=sha(state),science_ns=time.perf_counter_ns()-beg,
        scope='Exact unit-chart measures and native P1 trace addresses for the two frozen disjoint polygons. Physical entropy projection, the genuine continuous seam and all metric integration remain separate.')
    (out/'return.json').write_text(json.dumps(result,sort_keys=True,separators=(',',':'))+'\n')
    print('REGISTERED_EXTERIOR_GREEN_RETURN '+json.dumps(result,sort_keys=True),flush=True)


if __name__=='__main__':main()
