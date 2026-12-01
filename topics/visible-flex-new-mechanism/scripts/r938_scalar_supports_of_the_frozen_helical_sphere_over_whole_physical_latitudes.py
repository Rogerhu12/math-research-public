"""Complete scalar supports of the frozen helical initial surface by its actual whole circular sections."""
import numpy as np
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box,total,up,down
from r938_outward_endpoint_images_and_moving_material_chords_of_the_complete_helical_time_field import (
    R,L,SIGMA,N0,Spine,helical,zero,hinge,packed)
from r938_whole_image_circumradii_from_oriented_integer_normal_triangles import bounded_image


def section_supports(normals,slices,anchor):
    n=np.asarray(normals,dtype=np.int64);spine=Spine(N0)
    end=float(up(up(L/2.+R)+SIGMA))
    nodes=np.unique(np.r_[np.linspace(-end,end,slices+1),spine.knots,-L/2.,L/2.])
    upper=np.full(len(n),-np.inf)
    for a in range(0,len(nodes)-1,32):
        u=Box(nodes[a:a+32],nodes[a+1:a+33]) if a+33<=len(nodes) else Box(nodes[a:-1],nodes[a+1:])
        z=zero(u)
        center,frame,_,_=helical([u,z,z],N0,(0.,0.),spine)
        rsq=Box(R).sq()-hinge(u.abs()-L/2.)
        # Empty extensions past either physical tip cause only extra upper terms.
        rad=Box(np.maximum(0.,down(np.sqrt(np.maximum(0.,rsq.lo)))),up(np.sqrt(np.maximum(0.,rsq.hi))))
        C=packed(center);E=packed(frame[1]);F=packed(frame[2])
        for j in range(0,len(n),48):
            normal=n[None,j:j+48,:]
            c=total(C[:,None,:]*normal,axis=-1)
            e=total(E[:,None,:]*normal,axis=-1);f=total(F[:,None,:]*normal,axis=-1)
            norm=up(np.sqrt((e.sq()+f.sq()).hi))
            val=(c+rad[:,None]*Box(norm)).hi.max(axis=0)
            upper[j:j+48]=np.maximum(upper[j:j+48],val)
    outer,record=bounded_image(n,upper,anchor)
    record.update(normals=n.tolist(),support_upper=upper.tolist(),radial_intervals=len(nodes)-1,
                  full_angle='analytic maximum of a*cos(phi)+b*sin(phi) with both dyadic-frame projections evaluated outward')
    return outer,record
