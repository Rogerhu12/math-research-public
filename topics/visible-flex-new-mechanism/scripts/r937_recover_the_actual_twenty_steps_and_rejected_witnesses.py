"""Recover the three actual local Cartesian repairs and every truly rejected source pair from the public 17-step test."""
from fractions import Fraction as Q
import hashlib,io,json
import numpy as np
from r937_restore_the_seventeen_actual_cartesian_updates import actual
from r937_validate_and_repair_actual_moving_curvature_after_seventeen_steps import Seventeen
from r937_transfer_the_swept_geometric_margins_to_seven_accepted_steps import checked,member
from r937_tangent_and_second_form_correction_on_the_six_accepted_shape import Local
from r937_seek_and_certify_curvature_and_ordered_pairs_of_the_six_step_shape import ORDERS,interval
from r894_certified_mass_energy_on_registered_tangent_boxes import PI,hull
from r937_terminal_strip_as_six_physical_boundary_values import LEFT,HIGH

OFFICIAL='83edddb6086371c3f2ce4dbbe6c61ef53cdfdf873c5c46fbef78e0e5aa8b43b0'
STEPS=[[5.,.0078125,'all_metric_and_geometry'],[5.,.015625,'all_metric_and_geometry'],[5.,.0078125,'all_metric_and_geometry']]


def read_local(path,emit=True):
    with checked(path,OFFICIAL) as f:
        b=member(f,'directed-witnesses.json');seventeen=json.loads(b)
        info=json.loads(member(f,'local-steps.json'))
        if (not seventeen['complete'] or seventeen['source_steps']!=17 or not seventeen['seventeen_step_state_reach_rejected']
                or not info['complete'] or [s['selected_trial'] for s in info['steps']]!=STEPS):raise ValueError('different actual local steps')
        bad=[x for x in seventeen['ball'] if x['reject']]
        cbad=[x for x in seventeen['curvature'] if x['reject']]
        if not bad and not cbad:raise ValueError('missing certified source obstacle')
        if emit:print(json.dumps(dict(actual17_ball_rejections=bad,actual17_curvature_rejections=cbad,
            native_witness_sha256=hashlib.sha256(b).hexdigest()),separators=(',',':')),flush=True)
        arr=[]
        for i,s in enumerate(info['steps']):
            raw=member(f,'actual-local-step-'+str(i)+'.npz')
            with np.load(io.BytesIO(raw),allow_pickle=False) as v:
                q=v['q'].copy();cc=v['centres'].copy()
                if (str(v['anchor'])!='seventeen accepted controls at run 46337777503' or
                    not np.array_equal(cc,np.array(s['centers'])) or q.shape!=(6*len(cc),3) or
                    not np.isfinite(q).all() or not np.any(q)):raise ValueError('incorrect local shape state')
                arr.append((cc,q,hashlib.sha256(raw).hexdigest()))
    return arr,bad,cbad


def current(a,cap):
    f,receipt=actual(a,cap);arr,bad,cbad=read_local(a.twenty)
    for centres,q,sha in arr:
        f=Local(f,list(map(tuple,centres))).with_q(q);f.w=cap.w
        receipt.append(dict(source=46339739008,member_sha256=sha,centres=len(centres)))
    return f,receipt,bad,cbad


def exact(v):return Q.from_float(float(v))


def scalar_basis(x,o,d):
    # Polynomial x^o(1-x²)^3; only the first two derivatives enter the physical six-jet.
    coeff=([Q(0)]*o)+[Q(1),Q(0),Q(-3),Q(0),Q(3),Q(0),Q(-1)]
    for _ in range(d):coeff=[i*v for i,v in enumerate(coeff) if i]
    z=interval(0)
    for c in reversed(coeff):z=z*x+c
    return z


class LocalPoint:
    def __init__(self,centres,q):
        self.centres=[tuple(map(exact,v)) for v in centres]
        self.q=[[list(map(exact,v)) for v in block] for block in q.reshape(-1,6,3)]

    def add(self,Y,t,p):
        for (c,a,h,b),w in zip(self.centres,self.q,strict=True):
            x=(t-c)/h
            if abs(x)>=1:continue
            pieces=[]
            for k in (-2,-1,0,1,2):
                v=(2*PI*(p-k)-a)/b
                if v.lo<1 and v.hi>-1:pieces.append(v)
            if not pieces:continue
            if len(pieces)>1:raise ArithmeticError('local angular support lift ambiguous')
            j=pieces[0];cut=hull(max(-1,j.lo),min(1,j.hi));boundary=j.lo<=-1 or j.hi>=1
            for m,(dt,dp) in enumerate(ORDERS):
                for (i,jj,coef),weight in zip(((0,0,1),(1,0,1),(0,1,1),(2,0,Q(1,2)),
                                                (1,1,1),(0,2,Q(1,2))),w,strict=True):
                    v=coef*scalar_basis(interval(x),i,dt)*scalar_basis(cut,jj,dp)/(h**dt*b**dp)
                    if boundary:v=hull(min(0,v.lo),max(0,v.hi))
                    for k in range(3):Y[m][k]+=v*weight[k]


class Twenty:
    def __init__(self,a):
        self.parent=Seventeen(a);old=self.parent.registered;self.end=self.parent.end
        arr,self.bad,self.cbad=read_local(a.twenty)
        self.extra=[];self.direct=[];self.receipt=list(self.parent.receipt)
        for cc,q,sha in arr:
            old=Local(old,list(map(tuple,cc))).with_q(q)
            old.w=self.end.w
            self.extra.append(old);self.direct.append(LocalPoint(cc,q))
            self.receipt.append(dict(original_artifact=15342010767,member_sha256=sha,centres=len(cc)))
        self.registered=old
    def directed(self,t,p):
        Y=[list(row) for row in self.parent.directed(t,p)]
        for z in self.direct:z.add(Y,t,p)
        return Y
    def survey(self,order,n):
        labels,Y,t,p,err=self.parent.survey(order,n)
        for f in self.extra:Y=f.add(t,p,Y)
        ids=np.unique(np.linspace(0,len(t)-1,7,dtype=int))
        gap=float(np.max(abs(Y[ids]-self.registered.field(t[ids],p[ids]))/(1+abs(Y[ids]))))
        if gap>2.e-7 or not np.isfinite(gap):raise ArithmeticError('reconstructed three local six-jets disagree')
        return labels,Y,t,p,max(err,gap)
