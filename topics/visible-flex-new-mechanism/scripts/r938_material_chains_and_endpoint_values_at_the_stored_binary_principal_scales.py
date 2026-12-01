"""Material path upper bounds and movable endpoint supports for the translating sphere.

The label graph only proposes a chain. Every chosen link uses the complete analytic
initial surface, its proven reach .066 and a directed chord-to-intrinsic-distance
bound. The endpoint supports use the actual Cartesian column intervals.
"""
from fractions import Fraction as Q
from math import ceil,isqrt
import heapq
import numpy as np
from scipy.spatial import cKDTree
from r938_outward_rolling_shape_values_at_the_attained_two_endpoint_pairs import (
    I,iv,Primitive,binary,dec,rational,material,all_columns,norm,diff,dot)

def upward(x,den=10**8):
    n=ceil(float(x.b)*den)+1
    if not rational(Q(n,den))>=x.b:raise ArithmeticError('inward upper endpoint')
    return n

def downward(x,den=10**8):
    n=int(np.floor(float(x.a)*den))-1
    if not rational(Q(n,den))<=x.a:raise ArithmeticError('inward lower endpoint')
    return n

def unit_dyadic(d):
    coarse=np.array([(float(v.a)+float(v.b))/2 for v in d])
    if not np.any(coarse):raise ArithmeticError('no nonzero spatial support')
    numerator=np.rint(coarse/max(abs(coarse))*(1<<27)).astype(np.int64).tolist()
    n=sum(y*y for y in numerator);scale=isqrt(n)
    den=scale if scale*scale==n else scale+1
    return [Q(y,den) for y in numerator]

def native_graph(points):
    edges=[[] for _ in points];T=.066
    pairs=cKDTree(points).query_pairs(.095,output_type='ndarray')
    if len(pairs):
        dist=np.linalg.norm(points[pairs[:,0]]-points[pairs[:,1]],axis=1)
        lengths=2*T*np.arcsin(np.clip(dist/(2*T),0.,1.))
        for (i,j),val in zip(pairs,lengths,strict=True):
            edges[i].append((int(j),float(val)));edges[j].append((int(i),float(val)))
    return edges

def path(edges,start,stop):
    if start==stop:return [start]
    q=[(0.,start)];distance={start:0.};previous={}
    while q:
        d,p=heapq.heappop(q)
        if d!=distance.get(p):continue
        if p==stop:
            result=[p]
            while p!=start:
                p=previous[p];result.append(p)
            return result[::-1]
        for j,w in edges[p]:
            v=d+w
            if v>=distance.get(j,np.inf):continue
            distance[j]=v;previous[j]=p;heapq.heappush(q,(v,j))
    return []

class Supports:
    def __init__(self,donor,mesh,records,panels=4096):
        self.donor=donor;self.mesh=mesh;self.records=records;self.primitive=Primitive(panels)
        self.labels=[tuple(v) for v in mesh.labels]
        self.index={k:j for j,k in enumerate(self.labels)}
        self.graph=native_graph(mesh.f[:,0])
        self.initial={};self.terminal={};self.chains={};self.candidate_pairs=[]

    def include_prior(self,report):
        if not report['verified_material_vs_complete_initial_diameter'] or not report['verified_image_separation']:
            raise ValueError('original 30-state amplitudes incomplete')
        if report['complete_initial_diameter_strict_upper']!='3/5':raise ValueError('different initial reference')
        for row in report['records']:
            l,r=map(tuple,row['labels']);self.add_pair(l,r)
            for lab,position in zip((l,r),row['positions_1e7'],strict=True):
                self.initial[lab]=[I([rational(Q(v[0],10**7)).a,rational(Q(v[1],10**7)).b]) for v in position[0]]
    def add_pair(self,left,right):
        v=tuple(left),tuple(right)
        if self.index.get(v[0]) is None or self.index.get(v[1]) is None:return
        if v not in self.candidate_pairs and v[::-1] not in self.candidate_pairs:self.candidate_pairs.append(v)
    def outcome(self,coeff,measured_rows=()):
        for row in measured_rows:
            if row['time']!=1.:continue
            for pair in (row['diameter'],row['current_strongest_chord_change']['labels']):
                self.add_pair(*pair)
        results=[];unresolved=[]
        for pair in self.candidate_pairs:
            try:results.append(self.field(*pair,coeff))
            except (ArithmeticError,ValueError) as err:unresolved.append(dict(labels=pair,error=str(err)))
        if not results:return dict(material_lower_1e8=0,image_lower_1e8=0,complete_initial_strict_diameter='3/5',
            both_continuous_amplitudes=False,maximum_chord_excess_lower_1e8=None,supports=[],unresolved=unresolved)
        has_mat=max(r['material_lower_1e8'] for r in results)
        has_image=max(r['image_lower_1e8'] for r in results)
        return dict(material_lower_1e8=has_mat,image_lower_1e8=has_image,complete_initial_strict_diameter='3/5',
            both_continuous_amplitudes=bool(has_mat>=18000000 and has_image>0),
            maximum_chord_excess_lower_1e8=max((r['terminal_lower_1e8']-r['permitted_chord_upper_1e8'] for r in results if r['permitted_chord_upper_1e8'] is not None),default=None),
            supports=results,unresolved=unresolved,scope='Exact integral initial and terminal companion; finite native geometry has independent measurements.')
    def initial_position(self,key):
        key=tuple(key)
        if key not in self.initial:
            P=material(key)[0]
            self.initial[key]=self.primitive.position(P,I(0),I(0))[0]
        return self.initial[key]

    def initial_material(self,key):return material(tuple(key))[0]

    def terminal_field(self,key):
        key=tuple(key)
        if key not in self.terminal:
            cols,base=all_columns(self.donor,key,self.primitive)
            P=self.initial_material(key)
            for r in self.records:
                d=diff(P,[binary(x) for x in r['center']])
                u=dot(d,[binary(x) for x in r['covector']])
                for eps,radius in ((binary(.0007),binary(.058)),(binary(.0022),binary(.102))):
                    v=u**2/(iv.sqrt(1+(u/eps)**2)+1)
                    sq=sum((z**2 for z in d),I(0))/radius**2
                    w=I([max(I(0),1-sq.b),max(I(0),1-sq.a)])
                    cols.append(2000*v*w**3)
            self.terminal[key]=(cols,base)
        return self.terminal[key]

    def chain(self,left,right):
        key=(tuple(left),tuple(right))
        if key in self.chains:return self.chains[key]
        if any(k not in self.index for k in key):
            return dict(available=False,reason='the material label is absent from the current graph')
        A,B=[self.index[k] for k in key]
        result=path(self.graph,A,B)
        if not result:return dict(available=False,reason='no chain in this sampled proposal graph')
        total=I(0);links=[];tau=dec('.066');failed=None
        for i,j in zip(result,result[1:]):
            d=norm(diff(self.initial_position(self.labels[i]),self.initial_position(self.labels[j])))
            if not d.b<(2*tau).a:
                failed=dict(left=self.labels[i],right=self.labels[j],chord_upper_1e8=upward(d));break
            # The exact fixed surface has reach at least tau. Positivity makes
            # atan2(d,sqrt(4*tau^2-d^2)) the needed principal arcsine.
            arc=2*tau*iv.atan2(d,iv.sqrt(4*tau*tau-d**2))
            total+=arc
            links.append(dict(left=self.labels[i],right=self.labels[j],chord_upper_1e8=upward(d),arc_upper_1e8=upward(arc)))
        out=dict(available=failed is None,links=links,failed_link=failed,
            source_reach_lower='33/500',fixed_material_path_upper_1e8=upward(total) if failed is None else None)
        self.chains[key]=out;return out

    def field(self,left,right,coeff):
        l,r=tuple(left),tuple(right)
        bl,xl=self.terminal_field(l);br,xr=self.terminal_field(r)
        if len(bl)!=len(coeff) or len(br)!=len(coeff):raise ValueError('wrong complete Cartesian columns')
        B=[b-a for a,b in zip(bl,br,strict=True)];base=diff(xr,xl)
        c=[[binary(x) for x in y] for y in coeff]
        d=[base[j]+sum((z*v[j] for z,v in zip(B,c,strict=True)),I(0)) for j in range(3)]
        old=norm(diff(self.initial_position(r),self.initial_position(l)))
        current=norm(d)
        direction=unit_dyadic(d)
        n=[rational(z) for z in direction]
        projected=dot(d,n)
        # Both increases and decreases of a labelled chord can certify the
        # registered displacement. The chosen affine lower cut is used only
        # for an increasing pair or for the terminal-image diameter.
        mat=abs(current-old)/2
        apparent_image=(current-dec('.600'))/2
        chain=self.chain(l,r)
        return dict(labels=[l,r],initial_upper_1e8=upward(old),initial_lower_1e8=downward(old),
            terminal_upper_1e8=upward(current),terminal_lower_1e8=downward(current),
            material_lower_1e8=downward(mat),image_lower_1e8=downward(apparent_image),
            supporting_direction=list(map(str,direction)),projection_lower_1e8=downward(projected),
            fixed_path=chain,near_metric_assumption='h <= (1+2e-6)g as quadratic forms',
            permitted_chord_upper_1e8=(upward(iv.sqrt(1+dec('.000002'))*rational(Q(chain['fixed_material_path_upper_1e8'],10**8))) if chain['available'] else None))

    def point_change(self,left,right,dc):
        bl,_=self.terminal_field(left);br,_=self.terminal_field(right)
        cols=[y-x for x,y in zip(bl,br,strict=True)]
        return [sum((b*binary(c[j]) for b,c in zip(cols,dc,strict=True)),I(0)) for j in range(3)]
