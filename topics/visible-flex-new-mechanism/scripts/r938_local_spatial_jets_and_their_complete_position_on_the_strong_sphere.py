"""Compact Cartesian two-jets on actual strong-sphere sites, with the same complete interval position."""
import numpy as np
from r938_actual_closed_material_loops_of_the_gauss_map_on_the_registered_strong_sphere import chart
from r938_independent_local_cartesian_jets_on_the_actual_helical_contact_disks import functions,jet_step
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box,stack,total,linear
from r938_true_labels_and_interval_positions_on_the_33_change_signed_disk_sphere import SignedDiskPosition
from r938_a_common_convex_step_preserving_whole_image_and_material_supports import Endpoint

def choose_jets(donor,count):
    rows=[r for r in donor['selected']+donor['independent'] if r['time']>0.]
    first=[max(rows,key=lambda r:r['curvature'][0]),max(rows,key=lambda r:r['balls'][0]),
           max(rows,key=lambda r:r['operator']),min(rows,key=lambda r:r['minimum'][1])]
    choose=[];points=[]
    for row in first+sorted(rows,key=lambda r:max(r['curvature'][0],r['balls'][0],r['operator']),reverse=True):
        for k in (row['curvature'][1],*row['balls'][1:3],row['minimum'][0],row['gram_peak'][0]):
            label=tuple(k);p=chart([label])[0,0]
            if all(np.linalg.norm(p-a)>.023 for a in points):
                choose.append(label);points.append(p)
                if len(choose)==count:return choose
    return choose

def frames(labels):
    result=[]
    for m in chart(labels):
        e=m[1]/np.linalg.norm(m[1]);f=m[2]-m[2].dot(e)*e;f/=np.linalg.norm(f)
        result.append((m[0],e,f))
    return result

def install_jets(mesh,labels,radius):
    frame=frames(labels)
    mesh.old_spatial_count=mesh.nvar-3
    mesh.fixed=np.concatenate((mesh.fixed,functions(mesh.material,frame,radius)),axis=2)
    mesh.paths.B=np.column_stack((mesh.paths.B,functions(mesh.paths.M,frame,radius)[:,1,:]))
    mesh.paths.blocks.clear();mesh.nvar=mesh.fixed.shape[2]+3;mesh.parent_n=mesh.nvar-3
    mesh.jet_centers=[v[0] for v in frame];mesh.jet_radius=radius
    mesh.phase=None;mesh.cache=None;mesh.area_cache=None
    mesh.long_key=None;mesh.pose_key=None;mesh.registered_key=None;mesh.loop_key=None

class PhysicalPosition(SignedDiskPosition):
    def __init__(self,q,labels,disks,frame,radius):
        count=6*len(frame)
        if not count:raise ValueError('missing new physical Cartesian neighborhood')
        self.jet=q[-3-count:-3];self.frame=frame;self.radius=radius
        super().__init__(np.concatenate((q[:-3-count],q[-3:])),labels,disks,{},'native')
    def evaluate(self,bounds,reference=False):
        value=super().evaluate(bounds,reference)
        if reference:return value
        m=Box(bounds[:,:,0],bounds[:,:,1])
        for i,(c,e,f) in enumerate(self.frame):
            d=m-Box(c);t=(1.-total(d.sq(),1)/Box(self.radius).sq()).clip(0.,1.)
            w=t.sq().sq();u=total(d*Box(e),1)/self.radius;v=total(d*Box(f),1)/self.radius
            weights=stack([w,w*u,w*v,w*u.sq()/2,w*u*v,w*v.sq()/2])
            value=value+linear(weights,self.jet[6*i:6*i+6])
        return value

class Complete(Endpoint):
    def __init__(self,cover,donor,labels,radius):
        super().__init__(cover,donor)
        self.frame=frames(labels);self.radius=radius
    def model(self,q):
        m=PhysicalPosition(q,self.registration,self.disks,self.frame,self.radius);m.cached=self.cache
        return m

def local_direction(meshes,x,t,tau,trust,reg,sweep):
    dummy=np.stack((np.zeros_like(x),x))
    dz,meta=jet_step(meshes,dummy,np.array([0.,t]),1,tau,trust,reg,sweep)
    return dz[1],meta
