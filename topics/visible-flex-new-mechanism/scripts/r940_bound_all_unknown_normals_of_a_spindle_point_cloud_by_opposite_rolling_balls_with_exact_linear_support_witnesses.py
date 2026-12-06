"""Certified finite position tests using coherent normals and both sides of an embedded closed surface."""
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import json
import sys
import time

import numpy as np
from scipy.optimize import linprog

import r940_bound_the_complete_polar_of_the_four_spindle_point_sets_and_certify_which_upstream_graphs_vanish_on_their_coordinate_balls as exact


def row_vector(n, terms):
    a=[Q(0)]*(3*n)
    for i,v,scale in terms:
        for k in range(3):a[3*i+k]+=scale*v[k]
    return tuple(a)


def active_polytope(bands):
    """Exact maximum norm and farthest vertex of a symmetric three-dimensional polyhedron."""
    rows=[exact.integer_band(v,b) for v,b in bands]
    far=Q(-1);vertex=None
    for (u,a),(v,b),(w,c) in combinations(rows,3):
        x=exact.cross(v,w);y=exact.cross(w,u);z=exact.cross(u,v);det=exact.dot(u,x)
        if not det:continue
        for s,t in product((-1,1),repeat=2):
            p=tuple(a*x[i]+s*b*y[i]+t*c*z[i] for i in range(3))
            if any(abs(exact.dot(q,p))>h*abs(det) for q,h in rows):continue
            d2=Q(exact.dot(p,p),det*det)
            if d2>far:far=d2;vertex=tuple(Q(k,det) for k in p)
    if vertex is None:raise ArithmeticError('Bounded full-rank normal polyhedron expected')
    return far,vertex


class CoupledNormals:
    def __init__(self,points,radius,delta):
        self.p=points;self.n=len(points);self.r=radius;self.delta=delta
        self.rows=[];self.sided=[];self.pairs=[];self.bands=[]
        origin=[];orig_b=[]
        for i,j in combinations(range(self.n),2):
            d=exact.sub(points[j],points[i]);length=exact.sqrt_up(exact.dot(d,d));L=length+2*delta
            self.pairs.append((i,j,d,L))
            b=L*L/(2*radius)+2*delta
            for idx in (i,j):
                v=row_vector(self.n,[(idx,d,1)])
                self.symmetric(v,b)
            if i==0:
                self.bands.append((d,b));origin.append(d);orig_b.append(b-delta)
            self.tangent(i,j,d,L,(Q(0),)*3)
        for i,j in combinations(range(len(origin)),2):
            self.bands.append((exact.sub(origin[i],origin[j]),orig_b[i]+orig_b[j]))
        for k in range(3):
            e=tuple(Q(i==k) for i in range(3));self.bands.append((e,Q(1)))

    def symmetric(self,row,b):
        self.rows.extend([(row,b),(tuple(-x for x in row),b)])

    def tangent(self,i,j,d,L,w):
        # r^2 |n_i-n_j|^2 is bounded below by its affine tangent at w.
        r=self.r;delta=self.delta
        b=L*L+8*r*delta+r*r*exact.dot(w,w)
        for sign in (-1,1):
            v=row_vector(self.n,[(i,w,2*r*r),(j,w,-2*r*r),(i,d,2*r*sign),(j,d,2*r*sign)])
            self.rows.append((v,b))

    def separate(self,a):
        # The numerical primal chooses additional valid rational tangents. All final
        # support inequalities are certified separately by a rational dual witness.
        objective=np.zeros(3*self.n);objective[:3]=[float(x) for x in a]
        for loop in range(9):
            A=np.asarray([[float(x) for x in v] for v,b in self.rows]);b=np.asarray([float(b) for v,b in self.rows])
            scale=np.maximum(np.linalg.norm(A,axis=1),1e-20)
            lp=linprog(-objective,A_ub=A/scale[:,None],b_ub=b/scale,bounds=[(-1,1)]*len(objective),method='highs')
            if not lp.success:raise ArithmeticError(lp.message)
            u=lp.x.reshape(self.n,3);added=0
            if loop<8:
                for i,j,d,L in self.pairs:
                    w=u[i]-u[j];dot=float(np.dot(u[i]+u[j],np.asarray(d,float)))
                    res=float(self.r)**2*(w@w)+2*float(self.r)*abs(dot)-float(L*L+8*self.r*self.delta)
                    if res>2e-9:
                        self.tangent(i,j,d,L,tuple(Q(round(float(x)*(1<<24)),1<<24) for x in w));added+=1
            if not added:break
        dual=np.maximum(-lp.ineqlin.marginals/scale,0.)
        v_target=list(row_vector(self.n,[(0,a,1)]));bound=Q(0);terms=[]
        for k in np.flatnonzero(dual>1e-13):
            y=Q(round(float(dual[k])*(1<<32)),1<<32)
            if y<=0:continue
            row,rhs=self.rows[k];bound+=y*rhs
            v_target=[x-y*z for x,z in zip(v_target,row,strict=True)]
            terms.append(dict(k=int(k),multiplier=str(y)))
        # Each true normal has Euclidean norm one, including target normals
        # whose length was relaxed in the search. This covers every dual residual.
        err=sum(exact.sqrt_up(exact.dot(v_target[i:i+3],v_target[i:i+3])) for i in range(0,len(v_target),3))
        return bound+err,dict(direction=list(map(str,a)),bound=str(bound+err),rounding_residual=str(err),terms=terms)

    def certify(self,limit):
        cuts=[]
        for _ in range(limit+1):
            m,v=active_polytope(self.bands)
            if m<1 or len(cuts)==limit:break
            # Scale only the proposing direction; no normalization is needed for a support plane.
            q=max(abs(k) for k in v)
            a=tuple(Q(round(k/q*(1<<17)),1<<17) for k in v)
            b,rec=self.separate(a)
            if exact.dot(a,v)<=b:break
            self.bands.append((a,b));cuts.append(rec)
        return dict(excluded=m<1,maximum_squared=str(m),approximate_maximum_squared=float(m),
                    extra_supports=cuts,bands=[([str(x) for x in u],str(b)) for u,b in self.bands],
                    rows_for_multipliers=[([str(x) for x in u],str(b)) for u,b in self.rows])


def main(config,source,out):
    tic=time.perf_counter();summary=[]
    for j in config['anchors']:
        data=json.loads((source/f'exact-normal-polars-and-rigorous-suffix-support-identities-{j}.json').read_text())
        for c in data:
            p=[tuple(Q(float.fromhex(x)) for x in q['position']) for q in c['source_and_targets']]
            r=Q(1779,5000);delta=Q(c['shared_source']['certified'])
            tested=[]
            for factor in map(Q,config['factors']):
                allowance=factor*delta
                solver=CoupledNormals(p,r,allowance);cert=solver.certify(config['maximum_planes'])
                tested.append(dict(factor=str(factor),error=str(allowance),excluded=cert['excluded'],
                                   squared=cert['approximate_maximum_squared'],planes=len(cert['extra_supports'])))
                if cert['excluded']:
                    file=out/f'coupled-exact-normal-witness-{j}-{c["source"]}-{factor.numerator}-{factor.denominator}.json'
                    file.write_text(json.dumps(dict(index=j,source=c['source'],point_coordinates=[[str(x) for x in q] for q in p],
                     radius=str(r),delta=str(allowance),certificate=cert),separators=(',',':')))
                else:break
            row=dict(index=j,source=c['source'],points=len(p),tests=tested)
            summary.append(row)
            print('REGISTERED_COUPLED_NORMALS',json.dumps(row),flush=True)
            (out/'summary.json').write_text(json.dumps(dict(results=summary,elapsed=time.perf_counter()-tic)))
if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
