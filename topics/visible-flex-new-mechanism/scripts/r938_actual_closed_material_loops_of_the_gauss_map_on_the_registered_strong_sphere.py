"""Curvature transport on closed material loops of the same deforming strong sphere."""
import numpy as np
from r938_registered_material_support_and_two_unlocked_polar_chords_of_the_strong_surface import RegisteredStrong
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import chart
from r938_true_spatial_directions_on_the_complete_rounded_strip import constant,prod,square,expjet

def disk_centers(donor,maximum=8):
    scored=[]
    for row in donor['selected']+donor['independent']:
        if row['time']==0.:continue
        kg=row['peak_gaussian_density_difference']
        scored.append((abs(float(kg[0])),tuple(kg[1])))
        scored.append((float(row['curvature'][0]),tuple(row['curvature'][1])))
    centers=[]
    for _,(axis,side,a,b) in sorted(scored,reverse=True):
        x=float(np.clip(a,-.82,.82));y=float(np.clip(b,-.82,.82));candidate=(axis,side,x,y)
        if any(v[:2]==candidate[:2] and np.hypot(v[2]-x,v[3]-y)<.22 for v in centers):continue
        centers.append(candidate)
        if len(centers)==maximum:break
    if not centers:raise ValueError('previous physical rows lack curvature extrema')
    return centers

def disk_columns(M,points):
    fields=[]
    for xyz in points:
        u,y,h=[(M[:,:,j]-constant(xyz[j]))/width for j,width in enumerate((.085,.058,.060))]
        bump=expjet(-.5*(square(u)+square(y)+square(h)))
        fields.extend([bump,prod(bump,u),prod(bump,y),prod(bump,h)])
    return np.stack(fields,axis=2)

def wrap(x):
    return 2.*np.arctan2(np.sin(x/2.),np.cos(x/2.))

def spherical_area(normal):
    """Area modulo 4 pi of the geodesic polygon of the given ordered unit normals."""
    a=normal;b=np.roll(a,-1,axis=0);edge=np.cross(a,b)
    edge_dot=np.einsum('ij,ij->i',a,b)
    mean=a.mean(axis=0)
    poles=np.vstack((np.eye(3),-np.eye(3)))
    if np.linalg.norm(mean)>0.:poles=np.vstack((poles,mean/np.linalg.norm(mean)))
    ar=poles@edge.T
    base=1.+edge_dot[None]+poles@(a+b).T
    scale=ar**2+base**2
    ip=int(np.argmax(scale.min(axis=1)))
    if scale[ip].min()<1.e-20:
        return None
    pole=poles[ip];num=ar[ip];den=base[ip];r=scale[ip]
    area=float(wrap(2.*np.arctan2(num,den).sum()))
    # The fan pole may be frozen in this differentiation: its neighboring fan triangles cancel.
    ca=2.*(den[:,None]*np.cross(b,pole)-num[:,None]*(pole+b))/r[:,None]
    cb=2.*(den[:,None]*np.cross(pole,a)-num[:,None]*(pole+a))/r[:,None]
    derivative=ca+np.roll(cb,1,axis=0)
    return area,derivative,float(edge_dot.min())

def normal_speeds(jets,vel):
    T=jets[:,1:3];n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    dual=np.linalg.solve(T@T.transpose(0,2,1),T)
    ii=np.einsum('njd,nd->nj',jets[:,[3,4,4,5]],n).reshape(len(jets),2,2)
    return np.linalg.norm(np.einsum('nr,nri,nid->nd',vel,ii,dual),axis=1)

def arc_diagnostic(reference,physical,vel):
    d=2*np.pi/len(vel)
    speeds=[normal_speeds(v,vel) for v in (reference,physical)]
    estimate=[.5*d*(s+np.roll(s,-1)) for s in speeds]
    maximum=max(float(v.max()) for v in estimate)
    gap=None if maximum>=np.pi else float(sum((-2.*np.log(np.cos(v/2.))).sum() for v in estimate))
    return dict(maximum_estimated_normal_image_edge_length=maximum,estimated_combined_area_allowance=gap,
        meaning='trapezoidal normal-speed estimates on each actual boundary, without interval remainder')

class NormalLoops(RegisteredStrong):
    def __init__(self,size,hot,oldcenters,centers,independent=False):
        angles=(np.arange(32 if independent else 24)+(.41 if independent else 0.))*2*np.pi/(32 if independent else 24)
        loops=[]
        for i,(axis,sign,x,y) in enumerate(centers):
            rad=.165 if i%2==0 else .105
            loop=[(axis,sign,float(x+rad*np.cos(v)),float(y+rad*np.sin(v))) for v in angles]
            loops.append(loop)
        extra={v for ll in loops for v in ll}
        super().__init__(size,set(hot)|extra|set(centers),oldcenters,independent)
        xyz=chart(centers)[:,0]
        self.transfer_width=self.fixed.shape[2]
        self.fixed=np.concatenate((self.fixed,disk_columns(self.material,xyz)),axis=2)
        self.nvar=self.fixed.shape[2]+3
        self.paths.B=np.column_stack((self.paths.B,disk_columns(self.paths.M,xyz)[:,1,:]))
        self.loops=[np.array([self.lookup[v] for v in ll],dtype=int) for ll in loops]
        n0=np.cross(self.f[:,1],self.f[:,2]);n0/=np.linalg.norm(n0,axis=1)[:,None]
        self.reference_loops=[(spherical_area(n0[ii]),spherical_area(n0[ii[::2]])) for ii in self.loops]
        self.loop_key=None
        self.loop_velocities=[np.stack((-rad*np.sin(angles),rad*np.cos(angles)),axis=1) for rad in (.165 if i%2==0 else .105 for i in range(len(centers)))]
        self.loop_centers=centers
    def sample(self,q,dummy,tau):
        row,packet=super().sample(q,dummy,tau)
        key=(self.phase,q[0].tobytes())
        if key==self.loop_key:return self.loop_result
        Y,normal,gram=packet[:3]
        result=[];self.loop_derivatives=[]
        for i,ids in enumerate(self.loops):
            ref,small=self.reference_loops[i]
            current=spherical_area(normal[ids]);coarse=spherical_area(normal[ids[::2]])
            if ref is None or current is None or small is None or coarse is None:
                result.append(dict(center=list(self.loop_centers[i]),boundary_first=self.label(int(ids[0])),unresolved_antipodal_edge=True))
                continue
            target=ref[0];area,grad,edge=current
            delta=float(wrap(area-target));coarse_delta=float(wrap(coarse[0]-small[0]))
            dual=np.linalg.solve(gram[ids],Y[ids,1:3])
            co=-np.einsum('nd,nrd->nr',grad,dual)
            jac=np.einsum('nr,nrj,nd->jd',co,self.b[ids,1:3],normal[ids],optimize=True)
            self.loop_derivatives.append((delta,jac))
            result.append(dict(center=list(self.loop_centers[i]),boundary_first=self.label(int(ids[0])),boundary_count=len(ids),
                reference_area=target,physical_area=area,normal_arc_quadrature=arc_diagnostic(self.f[ids],Y[ids],self.loop_velocities[i]),signed_difference=delta,coarse_signed_difference=coarse_delta,
                subdivision_difference=float(wrap(delta-coarse_delta)),minimum_adjacent_dot=edge))
        row=dict(row);row['labelled_gauss_polygons']=result
        active=np.array([abs(d) for d,_ in self.loop_derivatives])
        row['unresolved_normal_polygons']=len(self.loops)-len(active)
        row['merit']+=2.*row['unresolved_normal_polygons']
        if len(active):row['merit']+=.52*np.log1p(active.max())+.30*np.mean(np.log1p(active))
        self.loop_key=key;self.loop_result=(row,packet)
        return self.loop_result
