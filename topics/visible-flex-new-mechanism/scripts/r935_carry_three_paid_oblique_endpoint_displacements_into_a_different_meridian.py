"""Carry three paid noncircular endpoint displacement fields into a different central metric."""
from functools import lru_cache
from fractions import Fraction as Q
import numpy as np
from r935_oblique_threefold_cartesian_positions_and_directed_endpoint_coefficients import Body as PreviousBody,charts as previous
from r935_both_real_legs_and_directed_endpoints_of_a_new_sextic_material import Body as NewBody,charts
from r935_two_distinct_first_bendings_and_their_actual_cubic_quartic_and_quintic_positions import Jacobi
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import I,F,box
from r935_one_registered_quartic_time_path_and_its_finite_corrections import value


class Transfer:
    def __init__(self,source):
        def decode(d):
            return {int(k):[Jacobi(t['alpha'],t['co']) for t in v] for k,v in d.items()}
        self.model=source['descriptor']['profile']
        self.axis=np.asarray(source['descriptor']['axes'])
        self.modes=[tuple(m) for m in source['mode_labels']]
        self.first=[decode(f) for f in source['source_formal_fields']]
        self.oblique=[(decode(f['aligned']),decode(f['quarter']),Jacobi(0,f['swirl'])) for f in source['selected_oblique_fields']]
        self.bearing=Q(source['rational_tan_half_azimuth'])
        self.power=[[np.asarray(x,dtype=float) for x in p['power_controls']] for p in source['branches']]
        self.end=[value(p,1.) for p in self.power]
        self.bodies=[self.old_body(p) for p in self.power]
        self.zero=self.old_body([np.zeros_like(self.end[0])])
        self.n=len(self.bodies)
        self.maxk=max(b.maxk for b in self.bodies)

    def old_body(self,p):
        return PreviousBody(self.model,self.axis,self.modes,self.first,self.oblique,p,self.bearing)

    @lru_cache(maxsize=6)
    def displacements(self,grid):
        C,B,_=previous(self.model,self.axis,self.modes,self.first,self.oblique,grid,self.bearing)
        return tuple([q.six(p)-q.X for p in self.end] for q in (C,B))

    def charts(self,model,axis,modes,fields,grid):
        C,B,R=charts(model,axis,modes,fields,grid)
        for q,displacements in zip((C,B),self.displacements(tuple(grid))):
            q.P=np.concatenate([q.P,*displacements],axis=2)
            q.dim+=9*self.n
        return C,B,R

    @lru_cache(maxsize=1024)
    def radial(self,l,r):
        def grouped(body):
            out={}
            for i,k,t,x in body.radial(l,r):
                key=(i,k,t);out[key]=out.get(key,I(0))+x
            return out
        zero=grouped(self.zero);rows=[]
        for body in self.bodies:
            vals=grouped(body)
            rows.append({k:vals.get(k,I(0))-zero.get(k,I(0)) for k in vals.keys()|zero.keys()})
        return rows


class Body(NewBody):
    def __init__(self,model,axis,modes,fields,power,source):
        m=9*source.n
        super().__init__(model,axis,modes,fields,[q[:-m] for q in power])
        self.source=source;self.maxk=max(self.maxk,source.maxk)
        self.weights=[sum(F(q[i]) for q in power) for i in range(len(power[0])-m,len(power[0]))]

    def radial(self,l,r):
        out=super().radial(l,r);additional={}
        if not any(self.weights):return out
        for j,row in enumerate(self.source.radial(l,r)):
            for (i,k,t),interval in row.items():
                for axis in range(3):
                    scale=self.weights[9*j+3*i+axis]
                    if scale:
                        key=(axis,k,t)
                        additional[key]=additional.get(key,I(0))+scale*interval
        return out+[(i,k,t,box(v.a,v.b)) for (i,k,t),v in additional.items()]
