"""Keep the full nonlinear two-update motion while freeing its terminal position and interior curvature region."""
from collections import OrderedDict
from fractions import Fraction as F
import numpy as np
from r938_time_local_affine_spatial_coordinates_and_independent_material_disks_of_the_nonlinear_helical_shell import SpatialPath,weights
from r938_joint_terminal_cartesian_tangents_curvature_and_ordered_contacts_of_the_nonlinear_helical_motion import columns,frames
from r938_outward_endpoint_images_and_moving_material_chords_of_the_complete_helical_time_field import (
    material_label,cartesian,dot,norm)


class ReleasedPath(SpatialPath):
    def add_terminal_and_curvature(self,two,labels,radius,windows):
        self.two=two;self.two_windows=self.temporal_supports.copy()
        self.two_local=self.local;self.two_short=self.local_short
        self.temporal_supports=np.array(windows,dtype=float)
        if np.any(weights(0.,self.temporal_supports)) or np.count_nonzero(weights(1.,self.temporal_supports))!=1:
            raise ValueError('expected a frozen initial position and one free terminal block')
        Fm=frames(labels)
        self.local=columns(self.mesh.material,Fm,radius)[:,:,1:]
        self.local_short=[base.reduce(columns(base.raw,Fm,radius)[:,:,1:]) for base,_ in self.short]
        self.width=3+self.local.shape[2];self.saved_fields=OrderedDict();self.saved_bytes=0

    def current(self,e,h):
        key=(int(e),float(h))
        if key in self.saved_fields:
            size,val=self.saved_fields.pop(key);self.saved_fields[key]=(size,val);return val
        t,phys,y,short=super().current(e,h)
        coeff=np.einsum('i,ijk->jk',weights(phys,self.two_windows),self.two)
        if np.any(coeff):
            a,b=coeff[:3],coeff[3:]
            y=y+y@a+self.two_local@b
            short=[v+v@a+B@b for v,B in zip(short,self.two_short,strict=True)]
        val=(t,phys,y,short);size=y.nbytes+sum(x.nbytes for x in short)
        self.saved_fields[key]=(size,val);self.saved_bytes+=size
        while self.saved_bytes>200*1024**2 and len(self.saved_fields)>1:
            _,(old,unused)=self.saved_fields.popitem(last=False);self.saved_bytes-=old
        return val


class ReleasedEnd:
    def __init__(self,base,old,labels,radius):
        self.base=base;self.old=old;self.fr=frames(labels);self.radius=radius
        self.labels={}

    def values(self,label,coeff):
        key=tuple(label)
        if key not in self.labels:
            material=material_label(key)
            f,g,b=self.base.values(material)
            end=[v+dot(b,self.old[:,i]) for i,v in enumerate(g)]
            self.labels[key]=f,end,cartesian(material,self.fr,self.radius)[1:]
        initial,end,columns=self.labels[key]
        return initial,[v+dot(end,coeff[:3,i])+dot(columns,coeff[3:,i]) for i,v in enumerate(end)]

    def pair(self,label,coeff):
        p=[self.values(x,coeff) for x in label]
        d=[norm([u-v for u,v in zip(p[0][i],p[1][i],strict=True)]) for i in (0,1)]
        return max(F(0),(F(float(d[0].lo))-F(float(d[1].hi)))/2,(F(float(d[1].lo))-F(float(d[0].hi)))/2)


def endpoint_material(model,coeff,pairs,D0):
    # The exponential enclosure precision at point labels is part of the numerical
    # representation of the same function; reuse its tighter intervals on every read.
    from r938_outward_binary_intervals_for_the_actual_registered_strip import negative_exponential
    negative_exponential.fine=True
    value,label=max(((model.pair(l,coeff),l) for l in sorted(pairs)),key=lambda x:x[0])
    return dict(registered_material_lower=str(value),material_pair=label,initial_upper=str(D0),
                material_proved=10*value>=3*D0)
