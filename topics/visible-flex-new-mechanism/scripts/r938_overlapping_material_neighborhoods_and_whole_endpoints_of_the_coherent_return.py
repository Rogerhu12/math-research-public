"""Actual new material neighborhoods on a transferred coherent sphere and their complete endpoint image."""
import numpy as np
from r938_local_spatial_jets_and_their_complete_position_on_the_strong_sphere import frames,install_jets
from r938_actual_closed_material_loops_of_the_gauss_map_on_the_registered_strong_sphere import chart
from r938_actual_compact_initial_positions_and_whole_quadratic_material_modes import CompactInitial
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box,stack,total,linear

def choose(donor, previous, maximum=7):
    active=[r for r in donor['selected']+donor['independent'] if r['solver_geometric_time']>0.]
    if not active:raise ValueError('no moving physical observations in the coherent return')
    source=[]
    tests=((lambda r:r['curvature'][0],lambda r:[r['curvature'][1]]),
           (lambda r:r['balls'][0],lambda r:r['balls'][1:3]),
           (lambda r:r['operator'],lambda r:[r['gram_peak'][0],r['minimum'][0]]),
           (lambda r:-r['minimum'][1],lambda r:[r['minimum'][0]]))
    # The compact physical endpoint can have a different bad site from the
    # interior time with largest curvature. Both supply fresh material directions.
    for subset in ([r for r in active if r['physical_time']==0.],active):
        if not subset:continue
        for score,labels in tests:
            row=max(subset,key=score)
            source.extend((tuple(k),row['physical_time']) for k in labels(row))
    for score,labels in tests:
        for row in sorted(active,key=score,reverse=True):
            source.extend((tuple(k),row['physical_time']) for k in labels(row))
    old=[chart([label])[0,0] for label in previous];points=[];result=[]
    for k,t in source:
        p=chart([k])[0,0]
        # A second, wider physical patch can overlap an old narrow one. It
        # should represent a different center unless no other candidate exists.
        if any(np.linalg.norm(p-v)<.017 for v in points+old):continue
        points.append(p);result.append(k)
        if len(result)==maximum:break
    if not result:raise ValueError('coherent return has no additional distinct physical neighborhood')
    return result

class PatchedPosition:
    def __init__(self,base,coeff,frames_,radius):
        self.base=base;self.coeff=coeff;self.frames=frames_;self.radius=radius
    def evaluate(self,bounds,reference=False):
        value=self.base.evaluate(bounds,reference)
        if reference or not np.any(self.coeff):return value
        m=Box(bounds[:,:,0],bounds[:,:,1])
        for i,(c,e,f) in enumerate(self.frames):
            J=self.coeff[6*i:6*i+6]
            if not np.any(J):continue
            d=m-Box(c);t=(1.-total(d.sq(),1)/Box(self.radius).sq()).clip(0.,1.)
            w=t.sq().sq();u=total(d*Box(e),1)/self.radius;v=total(d*Box(f),1)/self.radius
            value=value+linear(stack([w,w*u,w*v,w*u.sq()/2,w*u*v,w*v.sq()/2]),J)
        return value

class TimeEndpoint(CompactInitial):
    def append_patches(self,labels,radius):
        self.return_frames=frames(labels);self.return_radius=radius
    def model(self,q):
        n=6*len(self.return_frames)
        orig=np.concatenate((q[:-3-n],q[-3:]))
        return PatchedPosition(super().model(orig),q[-3-n:-3],self.return_frames,self.return_radius)

def extend(mesh,labels,radius):
    old_width=mesh.nvar
    install_jets(mesh,labels,radius)
    return dict(previous_components=3*old_width,new_components=3*mesh.nvar,
        appended_neighborhoods=[list(k) for k in labels],radius=float(radius))
