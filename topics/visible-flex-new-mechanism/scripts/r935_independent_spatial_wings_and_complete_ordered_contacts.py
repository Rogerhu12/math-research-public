"""Two independent spatial annuli with the same fixed metric, a shared waist and two stationary physical caps."""
from copy import copy
from types import SimpleNamespace
import numpy as np
from scipy.spatial import cKDTree

from r935_actual_joint_cap_and_three_coordinate_frame_steps import JointMesh,Directions
from r935_two_stationary_cap_poses_and_the_complete_marked_spatial_shell import apply
from r935_shallow_stationary_relief_for_reach_one_tenth import cartesian
from r935_actual_long_shoulder_cartesian_curvature_contacts_and_image import Report,gram
from r935_actual_weak_rows_and_all_yaw_contacts_for_both_candidate_cap_placements import evaluate,extend


def dimension(half):
    return half.basis.count+(len(half.fields) if isinstance(half,Directions) else 0)


class Pair:
    def __init__(self,upper,lower):
        self.sides=(upper,lower);self.base=upper.base;self.book=upper.book
        if lower.base is not upper.base or lower.book is not upper.book or not np.array_equal(upper.port,lower.port) or upper.modes!=lower.modes:
            raise ValueError('independent halves must share the fixed material and the whole waist')
        self.port=upper.port;self.modes=upper.modes;self.waist_coefficient_offset=None
        self.widths=tuple(dimension(s) for s in self.sides)
        self.basis=SimpleNamespace(count=sum(self.widths))
    def tag(self):
        return ['two independent material annuli with common waist and stationary grip patches',*[s.tag() for s in self.sides]]
    def trial(self,dx):
        a,b=np.split(np.asarray(dx,float),[self.widths[0]])
        return Pair(self.sides[0].trial(a),self.sides[1].trial(b))


class Cloud(JointMesh):
    def __init__(self,S,g,beta):
        top,bot=S.sides
        P=JointMesh(top,g,beta)
        Q=P if top is bot else JointMesh(bot,g,beta)
        self.__dict__.update(P.__dict__);self.surface=S;self.basis=S.basis;self.half_clouds=(P,Q)
        if P.nr!=Q.nr or P.np!=Q.np or not np.array_equal(P.faces,Q.faces):
            raise ValueError('material triangulations differ')
        n=(2*P.nr-1)*P.np;nt=len(P.full['caps'][0]['six'])
        self.bottom=np.zeros(len(P.Y),dtype=bool)
        self.bottom[P.nr*P.np:n]=True;self.bottom[n+nt:]=True
        self.Y=P.Y.copy();self.Y[self.bottom]=Q.Y[self.bottom]
        self.full=dict(P.full,V=self.Y,caps=[P.full['caps'][0],Q.full['caps'][1]],lower_raw_six=Q.Y[P.nr*P.np:n])
        self.upper=P.upper.copy();self.lower=self.upper+(P.nr-1)*P.np
        self.seam=max(P.seam,Q.seam,float(np.max(abs(P.Y[:P.nlow*P.np]-Q.Y[:P.nlow*P.np]))))
        self.open_metric_error=max(P.open_metric_error,Q.open_metric_error)
        self.angular_gram_debit=max(P.angular_gram_debit,Q.angular_gram_debit)
        self.duplicates=len(self.Y)-len(np.unique(self.Y[:,0],axis=0))
        self.faces=P.faces;self.g=P.g.copy();self.g[self.bottom]=Q.g[self.bottom]
        self.area=P.area.copy();self.area[self.bottom]=Q.area[self.bottom]
        self.normal=P.normal.copy();self.normal[self.bottom]=Q.normal[self.bottom];self.tree=cKDTree(self.Y[:,0])
        grip_points=[]
        for side,half in ((1,top),(-1,bot)):
            ang=np.array([half.angle_end,0.,0.]);z=np.array([half.lift_end,0.,0.])
            grip_points.append(apply(cartesian(np.asarray(0.),np.asarray(-.1),side)['six'],ang,z,side)[0])
        self.grip_span=float(np.linalg.norm(grip_points[0]-grip_points[1]))
    def labels(self,i):
        return dict(super().labels(i),physical_hemisphere=(-1 if self.bottom[i] else 1))
    def columns(self,ids):
        ids=np.asarray(ids,int);S=self.surface;out=np.zeros((len(ids),S.basis.count,6,3));off=0
        for sign,cloud,width in zip((False,True),self.half_clouds,S.widths,strict=True):
            take=self.bottom[ids]==sign
            if np.any(take):out[take,off:off+width]=cloud.columns(ids[take])
            off+=width
        return out


def observe(S,g,phases,screen,gradient):
    clouds=[]
    def factory(s,grid,beta):
        cloud=Cloud(s,grid,beta);clouds.append(cloud)
        return cloud
    result,rows=evaluate(S,g,phases,screen,gradient,mesh_type=factory)
    R=Report(screen['active_per_group'],gradient);M=S.base.reference(g.y)['M']
    lower_peaks=[0.,0.,0.];lower_sites=[None]*3
    for cloud in clouds:
        c=copy(cloud);c.upper=cloud.lower
        gram(R,c,M)
        extend(R,c,S.base,result['D'],screen['compact_tests'],screen['eta_for_weak_necessary_rows'],screen['common_radius_floor'])
        A=c.g[c.upper].reshape(len(g.y),len(g.p),2,2);e=M[:,0,0,None];h=M[:,1,1,None]
        for j,v in enumerate((A[:,:,0,0]/e-1,A[:,:,0,1]/np.sqrt(e*h),A[:,:,1,1]/h-1)):
            iy,ip=np.unravel_index(np.argmax(abs(v)),v.shape)
            if lower_sites[j] is None or abs(v[iy,ip])>lower_peaks[j]:
                lower_peaks[j]=float(abs(v[iy,ip]));lower_sites[j]=[float(g.y[iy]),float(g.p[ip]),c.beta,float(v[iy,ip])]
    result['actual_hemisphere_components']=[dict(side=1,values=result['components'][:],locations=result['locations'][:]),
                                               dict(side=-1,values=lower_peaks,locations=lower_sites)]
    for i,value in enumerate(lower_peaks):
        if value>result['components'][i]:result['components'][i]=value;result['locations'][i]=lower_sites[i]
    for key,v in R.peak.items():
        if key not in result['peak'] or v[0]>result['peak'][key][0]:result['peak'][key]=v
    rows.extend(R.rows)
    return result,rows
