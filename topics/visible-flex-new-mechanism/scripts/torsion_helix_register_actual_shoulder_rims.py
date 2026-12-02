"""Register the original physical shoulder NPZ rims on the already released native triangle chart."""
import argparse
from collections import defaultdict
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import time

import numpy as np


HASH = {
    'degree': 'cdea18d05fc83f36fc88a6fac2ff43c45a0b46ec37e90a2fa4bc75e653da187a',
    'native': '63fb66a6ddd80c87c0278410c06f50479080c3b4a83658ce23691d270733a805',
    'annulus': '477dc7ae7f61af30b1194a4b79d2cd9e1f4a40f433792700e1c185b772c4b5b8',
    'disk': 'bcfd6eb2690080233314a1025b3fa24396bfd309ca65c1c342826143706ebe5f',
    'shoulder': '0f1745c67501d25016609307555d9942a12c00d83ecbc5fb23523a38770a903d',
    'shoulder_return': '66bf6184d83ce8cfe1d0201f6ed497f76e518e759ae72a587dda923e1d43dd4b',
    'native_return': 'c68a6bcd985b7607ea8318d72a4ac08beeadae111267c864340d70ddc3c56134',
    'graft': '8adf343032fc4a71349952752478d94bcb91944b8d55abb6cadeb169d57a55c8',
}


def sha(p):
    return sha256(Path(p).read_bytes()).hexdigest()


def dy(x):
    return Q.from_float(float(x))


def sub(a,b):
    return tuple(i-j for i,j in zip(a,b))


def cross(a,b):
    return a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]


def det(a,b):
    return a[0]*b[1]-a[1]*b[0]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def cover(lo,hi,scale):
    # Round outward in the same dyadic integer coordinates as the native vertices.
    a=lo*scale;b=-hi*scale
    return a.numerator//a.denominator,-(b.numerator//b.denominator)


class Pullback:
    def __init__(self,o):
        native=json.loads(Path(o.native_return).read_text())
        if (native['native_cartesian_torus']['archive_sha256']!=HASH['native'] or
            native['actual_cut_annulus']['archive_sha256']!=HASH['annulus'] or
            native['whole_physical_material_chart']['archive_sha256']!=HASH['disk'] or
            not native['whole_physical_material_chart']['diffeomorphic_PL_rectangle']):
            raise ValueError('Missing previously addressed material rectangle')
        with np.load(o.native,allow_pickle=False) as d:
            p=[tuple(map(dy,row)) for row in d['p']]
            self.f=[tuple(map(int,t)) for t in d['f']]
        self.scale=max(x.denominator for row in p for x in row)
        self.p=[tuple(int(x*self.scale) for x in row) for row in p]
        self.lo=[];self.hi=[]
        for t in self.f:
            row=list(zip(*(self.p[v] for v in t)))
            self.lo.append(tuple(map(min,row)));self.hi.append(tuple(map(max,row)))
        ns=len(p)
        with np.load(o.annulus,allow_pickle=False) as a:
            if str(a['native_sha256'])!=HASH['native']:
                raise ValueError('Cut annulus does not address this native mesh')
            edge=a['source_edges'];t=a['edge_fractions'];h=len(t)
            if not (np.array_equal(a['rim0'],np.arange(ns,ns+h)) and
                    np.array_equal(a['rim1'],np.arange(ns+h,ns+2*h))):
                raise ValueError('Unrecognized source ordering of the two cut copies')
        with np.load(o.disk,allow_pickle=False) as d:
            if str(d['annulus_sha256'])!=HASH['annulus']:
                raise ValueError('Cut disk does not address this physical annulus')
            self.uv=[tuple(map(dy,row)) for row in d['uv']]
            self.df=[tuple(map(int,k)) for k in d['faces']]
            src=d['source_annulus_vertex']
        if not all(Q(0)<dy(v)<Q(1) for v in t):
            raise ValueError('A cut point is not strictly interior to its old physical edge')
        self.repr=[]
        for jj in src:
            j=int(jj)
            if j<0 or j>=ns+2*h:raise ValueError('Invalid cut address')
            if j<ns:self.repr.append({j:Q(1)})
            else:
                k=(j-ns)%h;w=dy(t[k]);a,b=map(int,edge[k])
                self.repr.append({a:1-w,b:w})
        index={tuple(sorted(t)):i for i,t in enumerate(self.f)}
        if len(index)!=len(self.f):raise ValueError('Repeated indexed physical triangle')
        self.children=defaultdict(list)
        areas=[Q(0)]*len(self.f)
        for j,t0 in enumerate(self.df):
            S=tuple(sorted({a for v in t0 for a in self.repr[v]}))
            if S not in index:raise ValueError('Cut child does not lie in a single original face')
            i=index[S];f=self.f[i]
            tri=[tuple(self.repr[v].get(k,Q(0)) for k in f[1:]) for v in t0]
            area=det(sub(tri[1],tri[0]),sub(tri[2],tri[0]))
            if area<=0:raise ValueError('Nonpositive physical child in original barycentric coordinates')
            areas[i]+=area;self.children[i].append((j,tri,area))
        if any(a!=1 for a in areas):raise ValueError('Incomplete physical subdivision')
        # Check that the subtriangles form the standard exact subdivision of every parent.
        # A family of positive triangles with coherent internal edges and the once-covered
        # boundary has degree one in the interior; this also rules out internal overlaps.
        for rows in self.children.values():
            directed={}
            for _,tri,_ in rows:
                for a,b in zip(tri,tri[1:]+tri[:1]):
                    key=tuple(sorted((a,b)));directed[key]=directed.get(key,0)+(1 if a<b else -1)
            for (a,b),w in directed.items():
                if not w:continue
                ba=(1-sum(a),*a);bb=(1-sum(b),*b)
                if abs(w)!=1 or not any(s==t==0 for s,t in zip(ba,bb)):
                    raise ValueError('Unmatched interior cut child edge')

    def at(self,x,normal,cap):
        n=normal
        if not Q(1,2)<dot(n,n)<2:raise ValueError('Weak or invalid stored normal')
        box=[cover(q-cap*abs(t),q+cap*abs(t),self.scale) for q,t in zip(x,n)]
        positions=[[b[0] for b in box],[b[1] for b in box]]
        # Both the broad and narrow filters are exact for the frozen addresses.
        work=[i for i,(a,b) in enumerate(zip(self.lo,self.hi)) if
              not any(b[k]<positions[0][k] or positions[1][k]<a[k] for k in range(3))]
        hits={};coplanar=[]
        for i in work:
            f=self.f[i];a,b,c=[self.p[j] for j in f]
            e1,e2=sub(b,a),sub(c,a);h=cross(n,e2);den=dot(e1,h)
            off=tuple(self.scale*q-z for q,z in zip(x,a))
            if not den:
                if not dot(off,cross(e1,e2)):coplanar.append(i)
                continue
            b1=dot(off,h)/den;q=cross(off,e1);b2=dot(n,q)/den
            t=dot(e2,q)/(den*self.scale)
            if min(b1,b2,1-b1-b2)<0 or abs(t)>cap:continue
            X=(b1,b2)
            for kid,tri,area in self.children[i]:
                a1,a2=sub(tri[1],tri[0]),sub(tri[2],tri[0]);xx=sub(X,tri[0])
                c1=det(xx,a2)/area;c2=det(a1,xx)/area;weights=[1-c1-c2,c1,c2]
                if min(weights)<0:continue
                uv=tuple(sum(w*self.uv[j][k] for w,j in zip(weights,self.df[kid]))%1 for k in (0,1))
                hits.setdefault((t,uv),[i,kid])
        return work,hits,coplanar


def flatten(curve):
    pts=[curve[0]];n=len(curve)
    for j in range(n):
        ds=tuple((u-v+Q(1,2))%1-Q(1,2) for u,v in zip(curve[(j+1)%n],curve[j]))
        if max(map(abs,ds))==Q(1,2):raise ArithmeticError('Ambiguous shortest chart edge')
        pts.append(tuple(x+y for x,y in zip(pts[-1],ds)))
    wind=sub(pts[-1],pts[0])
    if any(x.denominator!=1 for x in wind):raise ArithmeticError('Invalid chart lift')
    return pts,[int(v) for v in wind]


def intersect(a,b,c,d):
    u=sub(b,a);v=sub(d,c)
    orient=[det(u,sub(c,a)),det(u,sub(d,a)),det(v,sub(a,c)),det(v,sub(b,c))]
    if orient[0]*orient[1]>0 or orient[2]*orient[3]>0:return False
    return all(max(min(a[k],b[k]),min(c[k],d[k]))<=min(max(a[k],b[k]),max(c[k],d[k])) for k in (0,1))


def topology(curves):
    lifts=[];winds=[]
    for v in curves:
        q,w=flatten(v);lifts.append(q);winds.append(w)
    segments=[(j,i,q[i],q[i+1]) for j,q in enumerate(lifts) for i in range(len(q)-1)]
    counted=0;examples=[]
    for idx,(j,i,a,b) in enumerate(segments):
        for k,l,c,d in segments[idx+1:]:
            span=[]
            for t in range(2):
                low=min(a[t],b[t])-max(c[t],d[t]);high=max(a[t],b[t])-min(c[t],d[t])
                span.append(range(-((-low.numerator)//low.denominator),high.numerator//high.denominator+1))
            for x in span[0]:
                for y in span[1]:
                    h=(c[0]+x,c[1]+y);z=(d[0]+x,d[1]+y)
                    if not intersect(a,b,h,z):continue
                    if j==k and (i-l)%len(curves[j]) in (1,len(curves[j])-1):
                        pts=set((a,b))&set((h,z))
                        if len(pts)==1:
                            origin=next(iter(pts));va=sub(b if a==origin else a,origin)
                            vb=sub(z if h==origin else h,origin)
                            if det(va,vb) or dot(va,vb)<0:continue
                    counted+=1
                    if len(examples)<6:examples.append([j,i,k,l,x,y])
    return dict(integer_windings=winds,zero_edges=sum(a==b for _,_,a,b in segments),
                polygon_contact_pairs=counted,sample_contact_addresses=examples,
                polygon_max_step=[float(max(max(abs(b[k]-a[k]) for k in (0,1)) for a,b in zip(q,q[1:]))) for q in lifts])


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in HASH:ap.add_argument('--'+k.replace('_','-'),dest=k,required=True)
    ap.add_argument('--output',required=True);ap.add_argument('--ray-cap',default='1/16')
    o=ap.parse_args();beg=time.perf_counter_ns();cap=Q(o.ray_cap)
    if not 0<cap<Q(1,4):raise ValueError('Unsupported two-sided line interval')
    if any(sha(getattr(o,k))!=v for k,v in HASH.items()):raise ValueError('Frozen parents differ')
    sh=json.loads(Path(o.shoulder_return).read_text())
    if sh['source_graft_sha256']!=HASH['graft']:raise ValueError('Physical shoulder belongs to a different analytic skin')
    rec,=[t for t in sh['rows'] if t['state_sha256']==HASH['shoulder']]
    gr=json.loads(Path(o.graft).read_text())
    if not any(q['genuine_C2_closed_torus_exactly_contains_marked_ribbon'] and
            float(Q(q['shoulder_width']))==rec['width'] for q in gr['exact_true_ribbon_replacement']):
        raise ValueError('Missing accepted graft width')
    degree=json.loads(Path(o.degree).read_text())
    par=degree['signature']['input']
    if (not degree['certified_complete_degree_one_normal_graph'] or degree['covered_faces']!=degree['total_faces'] or
            par['native']!=HASH['native'] or par['graft']!=HASH['graft'] or par['native_return']!=HASH['native_return'] or
            Q(degree['maximum_certified_fiber_radius'])>=cap):
        raise ValueError('The whole normal chart or a sufficient frozen ray window is missing')
    atlas=Pullback(o);errors=[];curves=[];records=[]
    for sign in (-1,1):
        pts=[]
        with np.load(o.shoulder,allow_pickle=False) as z:
            ids=np.flatnonzero(z['u']==sign*rec['width']);ids=ids[np.argsort(z['s'][ids])]
            if len(ids)!=rec['ns'] or any(z['cutoff_value'][ids]) or any(z['cutoff_du'][ids]):
                raise ValueError('Expected all outer physical shoulder rows on the unchanged analytic surface')
            for j in ids:
                xyz=tuple(map(dy,z['x'][j]));normal=tuple(map(dy,z['normal'][j]))
                tested,hits,amb=atlas.at(xyz,normal,cap)
                if len(hits)!=1 or amb:
                    errors.append([sign,int(j),len(hits),amb[:4]])
                    continue
                (t,uv),faces=next(iter(hits.items()));pts.append(uv)
                records.append(dict(side=sign,index=int(j),s=str(dy(z['s'][j])),ray_parameter=str(t),
                    uv=list(map(str,uv)),old_native_and_disk_face=faces,checked_boxes=len(tested)))
        curves.append(pts)
    out=Path(o.output);out.mkdir(parents=True,exist_ok=True)
    state=out/'frozen_shoulder_chart.json'
    state.write_text(json.dumps(dict(inputs=HASH,ray_cap=str(cap),records=records),separators=(',',':'))+'\n')
    result=dict(inputs=HASH,ray_cap=str(cap),frozen_input_anchors=2*rec['ns'],located=len(records),
        unresolved=errors,world_ray_parameter_max=float(max((abs(Q(x['ray_parameter'])) for x in records),default=0)),
        chart_state_sha256=sha(state),chart_topology=None if errors else topology(curves),
        science_ns=time.perf_counter_ns()-beg,
        scope='Exact for dyadic source positions, normals and split fractions. Geodesics, continuous rim error and a global intrinsic circle action require subsequent bounds on the smooth physical input.')
    (out/'return.json').write_text(json.dumps(result,sort_keys=True,separators=(',',':'))+'\n')
    print('ACTUAL_SHOULDER_OUTER_CHART_RETURN '+json.dumps(result,sort_keys=True),flush=True)


if __name__=='__main__':
    main()
