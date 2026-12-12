"""Compose a new curved triplet on the true accepted eighth step and evaluate its own endpoints."""
import numpy as np
from flint import arb
import completed_curved_response_space as method

class ActualCurvedWorld:
    RUN=48956843881
    HASH='b37ca86500013d6118a5906b2d4fc6aab4e8bda42d45215b55fb8ed2e6d8d36b'
    def __init__(self,d,base,mix,gain,frame):
        self.base=base;self.mix=mix
        rec=d.read('accepted_first_curved_world.json');self.chosen=rec['selected']
        if not rec['finished'] or self.chosen!=8 or rec['reference']!=d.view['reference_sha'] or not rec['trials'][8]['all_geometry'] or not rec['trials'][8]['endpoint']['valid']:raise ValueError('no attained curved parent')
        self.held_sides=np.asarray(rec['trials'][8]['sides'])
        with np.load(d.previous/'accepted_first_curved_world_coefficients.npz',allow_pickle=False) as z:
            self.controls=z['weights'].copy();self.knots=z['knots'].copy();self.den=int(z['denominator'])
            if int(z['parent_gain'])!=gain or int(z['parent_frame'])!=frame or str(z['target'].item())!=d.view['reference_sha'] or self.den!=method.DEN or int(z['partial_run'])!=method.RUN:raise ValueError('different physical parent and registration')
            self.frames=[(a.copy(),int(v)) for a,v in zip(z['axes'],z['axis_denominators'])];self.axes=[a/v for a,v in self.frames]
        if not np.array_equal(self.knots,rec['knots']) or [[a.tolist(),v] for a,v in self.frames]!=rec['checked_axes']:raise ValueError('wrong physical field axes')
    def coefficients(self,t):
        return self.mix(t,self.controls,self.knots)/self.den
    def tangents(self,t,X,T):
        return method.three.move(*self.base.tangents(t,X,T),self.axes,self.coefficients(t))
    def jets(self,t,F):
        return method.three.jets(self.base.jets(t,F),self.axes,self.coefficients(t))
    def endpoints(self,cap,marks,ends):
        cap,marks,ends=self.base.endpoints(cap,marks,ends)
        for field in self.controls[0]:
            ran=max(0,int(field.max()))-min(0,int(field.min()))
            m=max(abs(int(field.max())),abs(int(field.min())))
            cap+=(arb(ran)+arb(m))/self.den
        def apply(q,index):
            for frame,c in zip(self.frames,self.controls[index]):q=method.three.directed_point(q,c,self.den,frame)
            return q
        return cap.upper(),[[apply(q,i) for q in marks[i]] for i in (0,-1)],[apply(q,-1) for q in ends]

if __name__=='__main__':
    method.OUT='another_complete_curved_physical_world_after_the_retained_eighth_shear_triplet.json'
    method.PAR='second_actual_curved_spatial_shear_triplet_and_full_marked_parent_identity.npz'
    method.three._GEOMETRY_CHECKS=2;method.host.three=method.three
    method.host.one.ID,method.host.one.ZIP=method.continuation.ID,method.continuation.ZIP
    method.host.one.main(joint=lambda d:method.solve(d,outer_stage=ActualCurvedWorld),only_inputs=True)
