"""Attach the complete periodic Darboux bridge to the two actual other shoulders, hard surfaces and marked static shell."""
from collections import OrderedDict
import numpy as np
from r851_native_paid_book import aid
from r859_material_two_jets_with_variations import variable
from r917_two_Enneper_fields_and_three_registered_shoulders import CompleteShoulders
from r917_tilted_annulus_and_exact_three_connector_material import EXTENSION,RING_START
from r931_registered_alternating_bridge_and_two_remaining_shoulders import Candidate as Earlier
from r938_periodic_darboux_whole_first_bridge_and_physical_six import Atlas,initial,L,EPS

VERSION='R938-Darboux-full-period-true-both-hard-collars-36-fields-and-complete-R924-shell-v1'
LABELS=[('periodic_darboux',f,j,k) for f in ('principal','axis') for j in range(6) for k in range(3)]


class World(CompleteShoulders):
    def cached(self,q):
        key=np.asarray(q,dtype='<f8').tobytes()
        if key in self.cache:
            self.cache.move_to_end(key);return self.cache[key]
        value=Atlas(q)
        self.cache[key]=value
        if len(self.cache)>40:self.cache.popitem(last=False)
        return value

    def material(self,t,phi,amplitude,shape=(),values=(),direction=(),da=0.,certification=None):
        if list(shape[:36])!=LABELS or len(shape)!=len(values) or len(shape)!=len(direction):
            raise ValueError('different full-period Darboux controls')
        t=np.asarray(t);p=np.asarray(phi)
        sj=self.clock.at(variable(t[:,None],(1,0,0)));s=np.asarray(sj.value).reshape(-1)
        inside=(s>=float(EXTENSION))&(s<=float(RING_START))
        size=(6,len(t),len(p),3);body=np.empty(size);col=np.zeros(size)
        meta=dict(shoulder_records={},shared_ring_normalization=[],native_inverse_residual=None,
                  minimum_native_C=None,minimum_native_H=None,original_target_must_be_read_separately=True)
        if np.any(~inside):
            outside=super().material(t[~inside],p,amplitude,shape[36:],values[36:],direction[36:],da,certification)
            body[:,~inside]=outside.pop('six');col[:,~inside]=outside.pop('column');meta=outside
        if np.any(inside):
            ss=s[inside]-float(EXTENSION)
            m=np.broadcast_to(sj.at(1,0),sj.value.shape).reshape(-1)[inside,None,None]
            mt=np.broadcast_to(sj.at(2,0),sj.value.shape).reshape(-1)[inside,None,None]
            q=np.asarray(values[:36],float);v=np.asarray(direction[:36],float)
            if not np.isfinite(q).all() or np.max(abs(q))>9.01:raise ValueError('invalid registered coefficient')
            def converted(a):
                y,ys,yp,yss,ysp,ypp=a.six(ss,p)
                return np.stack((y,ys*m,yp,yss*m*m+ys*mt,ysp*m,ypp))
            at=self.cached(q);body[:,inside]=converted(at)
            if np.any(v):
                delta=1.e-5/max(1.,np.linalg.norm(v))
                col[:,inside]=(converted(self.cached(q+delta*v))-converted(self.cached(q-delta*v)))/(2*delta)
            meta['shoulder_records']['periodic_darboux']=dict(control=aid(q),finite_pose=at.info,
                           first_bridge_registered_only=True)
        return dict(six=body,column=col,**meta)


class Candidate(Earlier):
    def __init__(self,host,data,method,sign,nr,na,length_nodes,widths,tau,off):
        super().__init__(host,data,method,sign,nr,na,length_nodes,widths,tau,off)
        old=self.world;world=World.__new__(World);world.__dict__.update(vars(old));world.cache=OrderedDict()
        self.world=world
        if len(self.names[:36])!=36 or any(v[0]=='middle' or v[0]=='outer' for v in self.names[:36]):
            raise ValueError('unexpected original first-shoulder basis')
        self.names=LABELS+self.names[36:]
        self.port_id=[VERSION,self.port_id,self.names,36,40]
    def pack(self,q,old_a,old_b):
        x=super().pack(q,old_a,old_b);x[338:374]=initial();return x
    def limits(self):
        low,high=super().limits();low[338:374]=-9.;high[338:374]=9.;return low,high
    def exact_known_pairs(self,q,insertion):
        values=self.split(q)[-1][:36]
        return dict(family=VERSION,insertion=float(insertion),meridian=aid(values),raw_frame=self.world.cached(values).info,
                    formal_endpoint_germs='analytical on both open collars',finite_surface_complete_hard_to_hard=True,
                    curvature_requires_actual_registered_surface=True,complete_continuous_shell=False)
