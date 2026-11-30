"""Both hard endpoint tangents and complete ruled segments of the spatial center curve."""
import numpy as np
from r938_nonplanar_spatial_center_curve_and_two_true_material_wings import line,inverse_value,W,RL,RR
from r938_ranges_for_the_spatial_middle_curve_and_its_ruling_angles import safe
from r938_register_the_nonradial_oval_against_the_two_different_hard_angles import along,matrix,norm,refine as change_frame
from r938_marked_half_disk_mesh_and_the_interior_ball_diameter import rotate
from r938_whole_ruling_caps_and_simultaneous_cone_and_wing_directions import hard_sources
from functools import lru_cache
from r938_full_closed_spherical_directrix_and_two_actual_wings import hardends
from r938_half_radius_disk_and_the_translated_wider_parallel_wall import radial_root,EDGE

def refine(c,x):
    n=len(c['oval_coeff'])
    out=change_frame(c,x[:n+3]);P=np.asarray(c['source'])+x[n+3:n+6]
    out['source']=P.tolist();out['target']=rotate(P,out['phase_radians']).tolist()
    return out

@lru_cache(maxsize=1)
def hard():
    return hard_sources()

def macro_hard(c,D):
    Q=np.asarray(c['target']);P=np.asarray(c['source']);n=np.asarray(c['source_normal'])
    inner=P-.1*D*n;outer=P+.1*D*n
    disk,wall=hard();points=np.vstack((disk[0],wall[0]));normals=np.vstack((disk[1],wall[1]))
    centers=points-.1*D*normals
    # The first two rows refer to the exterior target at phase zero. The other
    # two constrain the moving source and its own true hard pieces at phase zero.
    return np.array([.3*D-np.min(norm(points-Q)),.4*D-np.min(norm(centers-Q)),
                     np.max(norm(centers-inner))-.8*D,.2*D-np.min(norm(centers-outer))])

def full_rays(c,t):
    q=np.array(c['oval_coeff']);safe(q);m=line(t,q)
    X,p,T1,_,k1,_=along(m,RL);Y,z,T2,_,k2,_=along(m,RR)
    r=RL-(c['s0']-c['sl'])
    source=inverse_value(np.array([c['oval_roll']]),r,q)
    P,_,T,V,*_=along(line(source,q),r);origin=P[0]
    M=matrix(c,(origin,T[0],V[0]));off=np.array(c['source'])
    p=p+c['p0']-c['oval_roll'];z=z+c['p0']-c['oval_roll']
    A,B=hardends(p)[0],hardends(z)[1]
    rad=radial_root(EDGE);cs=np.cos(p);sn=np.sin(p)
    # These derivatives point in the positive material s direction at both openings.
    L=np.column_stack((cs-rad**2*np.cos(3*p),sn+rad**2*np.sin(3*p),2*rad*np.cos(2*p)))/(1+rad**2)
    R=np.column_stack((np.cos(z),np.sin(z),np.zeros_like(z)))
    return ((X-origin)@M+off,(Y-origin)@M+off,c['parity']*m['N']@M,A,B,np.maximum(abs(k1),abs(k2)),
            T1@M,T2@M,L,R,p,z)

def rays(c,t):return full_rays(c,t)[:6]

def turn_debt(chord,t0,t1,L,tau):
    length=norm(chord);e=chord/np.maximum(length,1.e-15)[:,None]
    # At a zero chord choose a specified comparison direction, which still gives a lower bound.
    e[length==0]=[1.,0.,0.]
    def debt(T):
        theta=np.arccos(np.clip(np.sum(T*e,axis=1),-1.,1.))
        cut=np.maximum(0.,theta-L/(2*tau))
        return tau*(theta-np.sin(theta)-cut+np.sin(cut))
    return length+debt(t0)+debt(t1)-L

def read(c,t,D):
    X,Y,n,A,B,k,T1,T2,L,R,p,z=full_rays(c,t);H=Y-X;W0=np.asarray(c['target'])
    def clearance(h):
        d=W0-X+h*n;s=np.clip(np.sum(d*H,axis=1)/np.sum(H*H,axis=1),0,1)
        return norm(d-s[:,None]*H)
    left=norm(X-A);right=norm(Y-B);m=clearance(0);inn=clearance(.1*D)
    tl,tr=turn_debt(X-A,L,T1,1.25,.1*D),turn_debt(B-Y,T2,R,1.,.1*D)
    hr=macro_hard(c,D)
    rows=np.stack((left/1.25-1,right-1,.3*D-m,.4*D-inn,.1*D*k-1,tl/1.25,tr,*(np.full_like(t,v) for v in hr)))
    return rows,dict(left_chord_max=float(max(left)),right_chord_max=float(max(right)),
        left_tangent_budget_excess=float(max(tl)),right_tangent_budget_excess=float(max(tr)),
        point_clearance_min=float(min(m)),inward_center_clearance_min=float(min(inn)),
        ruling_curvature_max=float(max(k)),translation_hard_rows=hr.tolist(),D_used=float(D))

def metrics(c,t):return read(c,t,c['diameter_hint'])
