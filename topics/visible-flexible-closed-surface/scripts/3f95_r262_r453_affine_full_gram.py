"""Directed Gram bounds for the R453 corotating affine family at its original metric."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from math import comb, factorial
from pathlib import Path

import numpy as np


def local(name):
    path = Path(__file__).with_name(name+'.py')
    spec = spec_from_file_location(name, path)
    value = module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


J = local('3f95_r262_fixed_waist_signed_gram')
A = local('3f95_r262_r453_affine_response')
G, I, rat = J.G, J.I, J.rat
N, T, S = G.N, G.T, G.S


def column(values):
    low = [float(rat(x).l) for x in values]
    high = [float(rat(x).h) for x in values]
    return I(np.array(low)[:,None,None], np.array(high)[:,None,None])


def world(v, az):
    c,s = az[:2]
    return [c*v[0]-s*v[1], s*v[0]+c*v[1], v[2]]


def bilinear(v, u, coefficients):
    ans = I(0)
    for s,(i,j) in zip(coefficients,A.PAIRS):
        ans = ans+s*(v[i]*u[j] if i==j else v[i]*u[j]+v[j]*u[i])
    return ans


class AffineGram(J.SignedGram):
    def __init__(self, exterior, arc, family, n, nt):
        super().__init__(exterior, arc, family.parent, n, nt)
        self.response = family
        self.z = A.max_radius(family.controls)
        self.self_rank = True
        self.angular_fourth = True
        self.direct_rayleigh = True
        self.literal_time_anchor = True
        # The base physical Gram still uses its actual 2d+1 time samples.
        # The higher order for the final interpolant covers the affine term
        # as well and leaves only the frozen initial material-angle shift.
        max_degree = 2*self.degree + len(family.controls)
        self.half_order = max(3,(max_degree+2)//2)
        m = self.half_order
        if nt<max(8,max_degree+1):
            raise ValueError('too few temporal intervals for this affine space')
        self.nodes = list(range(1-m,nt+m))
        self.shifts = np.remainder(np.arange(n)[None,:]+np.asarray(self.nodes)[:,None]*(n//(6*nt)),n)
        tau = [Q(k,nt) for k in self.nodes]
        self.rows = G.time_rows(m)
        weight = [G.lagrange(self.samples,t) for t in tau]
        self.blend = [column([w[i] for w in weight]) for i in range(len(self.samples))]
        product = Q(1)
        for i in range(m):
            product *= Q(2*i+1,2)**2
        self.time_remainder = (product*Q(5,4)*(Q(355,339)*self.reference_order/nt)**(2*m)
                               /factorial(2*m))
        self.leg = [column([G.pweights(self.degree,t)[i] for t in tau])
                    for i in range(self.degree+1)]
        c = np.vectorize(lambda x:Q(float(x)),otypes=[object])(family.controls)
        degree = len(c)
        self.material = [column([sum(c[i-1,k]*comb(degree,i)*t**i*(1-t)**(degree-i)
                                     for i in range(1,degree+1)) for t in tau]) for k in range(6)]

    def intervals(self, j, sub, derivative):
        original, e, g = super().intervals(j, sub, derivative)
        raw, qs, qp, qpp, _ = self.native.native(j, sub, self.az, self.cn, self.sn)
        if j in (6,7):
            v = S.rows([S.box(l,h) for l,h in sub])
            raw[1] = (rat(Q(1,50)),I(0),I(0))
            raw[2] = (I(0),1+v/50,I(0))
            raw[3] = (I(0),I(0),I(0))
            raw[4] = (I(0),rat(Q(1,50)),I(0))
        qp, qpp = N.expand(qp), N.expand(qpp)
        jets=[]
        for layer in self.layers:
            c = layer.temporal(0,0)
            parts = [layer.radial(q,c) for q in qs]
            x,dx,ddx = [T.stack(items) for items in zip(*parts)]
            jets.append(T.jets((x,dx*qp,ddx*qp.square()+dx*qpp),self.caz))
        def at(i):
            vec = [raw[i][k]+sum((z*y[i][k] for z,y in zip(self.leg,jets)),I(0))
                   for k in range(3)]
            return world(vec,self.az)
        v,u = at(1),at(2)
        p = self.material
        if derivative:
            a,mi = at(3),at(4)
            extra = [2*bilinear(a,v,p),bilinear(a,u,p)+bilinear(v,mi,p),2*bilinear(mi,u,p)]
        else:
            extra = [bilinear(v,v,p),bilinear(v,u,p),bilinear(u,u,p)]
        return [x+y for x,y in zip(original,extra)],e,g

    def batch(self,j,rows):
        upper,lower = super().batch(j,rows)
        if j in (6,7):
            # Correcting J^T S J on a genuine mark adds one more small
            # term beyond the common mark and time-shift terms already paid.
            eta = rat(Q(696,10**6))
            bare = 1+I(self.disk_delta_grid)/rat(self.norm)
            rank = rat(G.RANK*Q(999,1000)**2)
            upper = (I(upper)+rat(self.z)*(2*bare*eta+eta.square())/rank).h
        return upper,lower


def run(args):
    parent = N.D.load_field(args.factory,args.exterior,args.reference,args.discovery)
    if (parent.physical!=A.PARENT or parent.original.metric_id!=A.METRIC
            or N.D.rank.file_sha(args.discovery)!=G.ARCH):
        raise ValueError('the whole affine field requires the canonical R453 source')
    with np.load(args.affine,allow_pickle=False) as z:
        family=A.Family(parent,z['c'])
        if (str(z['parent'].item())!=A.PARENT or str(z['fixed_metric'].item())!=A.METRIC
                or str(z['physical'].item())!=family.physical):
            raise ValueError('affine archive differs from the complete field or metric')
    if not np.any(family.controls):
        return dict(stage='affine-zero-response',physical=family.physical,fixed_metric=A.METRIC,
                    unchanged_original_R453_upper='.0048320357126238')
    model=AffineGram(args.exterior,args.arc,family,args.angles,args.nt)
    model.threshold=Q(args.goal)
    point=G.direct_check(model,family)
    print(json.dumps(dict(stage='actual-affine-sixjet-and-interval-consistency',**point),
                     allow_nan=False),flush=True)
    ids=dict(physical=family.physical,fixed_metric=A.METRIC,original_physical=parent.physical,
             affine_archive=sha256(args.affine.read_bytes()).hexdigest(),affine_identity=family.identity,
             exact_affine_geometry=family.geometry)
    ans=G.cover(model,args.radial,args.levels,args.goal,ids)
    ans['affine_consumer_source']=N.D.rank.file_sha(__file__)
    ans['original_R453_lower']='.0039060547805734'
    ans['strictly_below_original_witness']=Q(ans['whole_operator_upper']) < Q(ans['original_R453_lower'])
    return ans


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('factory','exterior','reference','discovery','affine'):
        p.add_argument('--'+k,type=Path,required=True)
    for k,d in [('radial',256),('angles',576),('nt',48),('arc',16000),('levels',5)]:
        p.add_argument('--'+k,type=int,default=d)
    p.add_argument('--goal',default='.0039')
    print(json.dumps(run(p.parse_args()),allow_nan=False),flush=True)
