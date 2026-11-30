"""Use one buffered radius in the spatial primitive, all six jets, and both complete shell observers."""
from contextlib import ExitStack,contextmanager
from fractions import Fraction as Q
from functools import lru_cache
from unittest.mock import patch
from math import comb
from decimal import Decimal
import numpy as np
from scipy.optimize import brentq
from r859_material_two_jets_with_variations import Jet,variable
from r851_native_paid_book import aid,save_json as native_json
from r938_common_descent_for_both_complete_registered_meshes import real_array
from r938_two_curvature_buffers_and_the_fixed_three_shoulder_metric import (
    ID,Bridge,Target,prepare,EXTENSION,RING_END,L1,L2,DEN,E)
import r938_registered_positive_axis_and_both_directed_hard_collar_frames as axis
import r938_balanced_three_moment_clock_and_cartesian_angular_primitive as primitive
import r938_balanced_angular_rings_on_the_whole_three_shoulder_geometry as port
import r938_radial_mixed_and_physical_rows_for_balanced_registered_rings as rows
import r938_complete_insertion_and_identical_physical_operands as observer
import r917_three_registered_shoulders_all_true_rows_and_variations as original_rows
import r938_three_global_angular_moments_and_two_grid_whole_shell_descent as driver

VERSION='R938-three-moment-periodic-physical-world-on-the-two-buffered-radii-v1'


@lru_cache(maxsize=1)
def first():
    return Bridge(1)


def profile(s):
    s=np.atleast_1d(s)
    if not np.isfinite(s).all() or min(s)<-1.e-12 or max(s)>float(L1)+1.e-12:
        raise ValueError('first-bridge physical label outside actual arclength domain')
    # A binary endpoint spelling of L1 can be a few ulps above its exact rational value.
    values=[first().jet(min(L1,max(Q(0),Q.from_float(float(x))))) for x in s]
    d,u,a=np.asarray([[(v.lo+v.hi)/(2*DEN) for v in triple] for triple in values]).T
    return d,u,a,-a/d


CENTERS=[(label,'center',j,axis_id) for label in ('first','middle')
         for j in range(3) for axis_id in range(3)]


class World(port.World):
    def material(self,t,p,a,shape=(),values=(),direction=(),da=0.,certification=None):
        n=len(CENTERS)
        if list(shape[-n:])!=CENTERS:raise ValueError('missing registered bridge-center basis')
        base=super().material(t,p,a,shape[:-n],values[:-n],direction[:-n],da,certification)
        z=np.asarray(values[-n:]).reshape(2,3,3)
        dz=np.asarray(direction[-n:]).reshape(2,3,3)
        arc=self.clock.at(variable(np.asarray(t)[:,None],(1,0,0)))
        for i,(start,l) in enumerate(((EXTENSION,L1),(RING_END,L2))):
            end=l-E if i==0 else l
            raw=(arc-float(start+E))/float(end-E)
            u=raw.where(raw.value>0.,0.).where(raw.value<1.,1.)
            window=64*u**3*(1-u)**3
            for j in range(3):
                h=window*comb(2,j)*u**j*(1-u)**(2-j)
                for channel,k in ((0,0),(1,1),(3,2)):
                    coef=np.broadcast_to(h.at(k,0),arc.value.shape)[:,:,None]
                    base['six'][channel]+=coef*z[i,j]
                    base['column'][channel]+=coef*dz[i,j]
        return base


class Candidate(port.Candidate):
    def __init__(self,*args):
        super().__init__(*args)
        if type(self.world.law) is not Target:raise ValueError('the actual buffered fixed target is missing')
        old=self.world;self.world=World.__new__(World);self.world.__dict__.update(vars(old))
        self.names=self.names+CENTERS;self.endpoint_column=338+len(self.names)
        self.port_id=[VERSION,self.world.law.law.input,self.port_id,CENTERS]

    def exact_known_pairs(self,q,insertion):
        report=super().exact_known_pairs(q,insertion)
        report['registered_center_controls']=aid(self.split(q)[-1][-len(CENTERS):])
        report['complete_continuous_shell']=False
        return report

    def cuts(self):
        old=super().cuts()
        def make():
            clock=self.clock
            marks=[]
            for origin,bridge in zip((EXTENSION,RING_END),self.world.law.law.bridges,strict=True):
                for node in bridge.knots[1:-1]:
                    true_s=origin+node
                    t=brentq(lambda x:float(clock.at(Jet(x)).value)-float(true_s),0.,1.,xtol=5.e-15)
                    marks.append((float(t),str(true_s)))
            return marks
        additions=self.world.book.unit('R938_new_true_buffered_acceleration_and_pulse_edges',
                                       [self.port_id,self.clock.record],make)
        self.cut_provenance=dict(self.cut_provenance,new_buffer_edges=additions)
        return sorted(set(old)|{t for t,s in additions})


def json_value(x):
    if isinstance(x,np.ndarray):return json_value(x.tolist())
    if isinstance(x,Q):return {'numerator':x.numerator,'denominator':x.denominator}
    if isinstance(x,Decimal):return {'decimal':str(x)}
    if isinstance(x,np.generic):return json_value(x.item())
    if isinstance(x,dict):return {k:json_value(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [json_value(v) for v in x]
    return x


def save(path,data):
    native_json(path,json_value(data))


@contextmanager
def actual_material(out):
    old_gram=original_rows.material_gram;old_qual=original_rows.local_gram_qualifier;old_rows=original_rows.rows
    kinds=set();numeric_examples=[]
    def phys(z,rank,tag):
        a=np.asarray(z)
        if a.dtype.kind=='O' and tag not in kinds:
            v=real_array(z,rank,tag,numeric_examples)
            kinds.add(tag);save(out/'physical-types-before-linear-algebra.json',numeric_examples)
            return v
        return real_array(z,rank,tag)
    def gram(b,j,m,d):
        return old_gram(phys(b,4,'six before Gram'),phys(j,5,'directions before Gram'),
                        phys(m,1,'radial speed'),phys(d,1,'angular radius'))
    def qual(b,m,d):
        return old_qual(phys(b,4,'six before Gram spectrum'),phys(m,2,'radial enclosure'),
                        phys(d,2,'angular enclosure'))
    def typed_rows(*args,**kwargs):
        v=old_rows(*args,**kwargs)
        # Original partial-insertion bodies can contain genuine Real or Fraction scalars.
        # Normalize their persisted output too, for geometry and later signed variations.
        for name,rank in [('body',4),('direction',5),('source',3),('rows',v['rows'].ndim),
                          ('columns',v['columns'].ndim)]:
            v[name]=phys(v[name],rank,'material output '+name)
        return v
    def initial_nets(which):
        ss,pp=original_nets(which)
        return np.unique(np.r_[ss,[float(s) for s in first().knots]]),pp
    original_nets=driver.nets
    with ExitStack() as stack:
        def bind(mod,name,value):stack.enter_context(patch.object(mod,name,value))
        # base() builds the physical r-jet anew from the new D, U, A, before moment integration.
        # The actual old axis and its hard-directed reference frames remain the source of gamma,G.
        for mod in (axis,primitive,port,rows,driver):bind(mod,'gram_radius',profile)
        for mod in (primitive,port,driver):bind(mod,'VERSION',VERSION)
        bind(observer,'ID',ID);bind(observer,'FixedMetric',Target)
        bind(observer,'CONFIG',VERSION+'/identical-observers')
        for mod in (observer,original_rows):
            bind(mod,'local_gram_qualifier',qual);bind(mod,'material_gram',gram)
        bind(original_rows,'rows',typed_rows)
        bind(driver,'ID',ID);bind(driver,'prepare',prepare);bind(driver,'Candidate',Candidate)
        bind(driver,'save_json',save);bind(driver,'OUT',out);bind(driver,'nets',initial_nets)
        for f in (axis.base,primitive.bank,primitive.inverse,primitive.cached):f.cache_clear()
        try:yield
        finally:
            for f in (axis.base,primitive.bank,primitive.inverse,primitive.cached):f.cache_clear()
