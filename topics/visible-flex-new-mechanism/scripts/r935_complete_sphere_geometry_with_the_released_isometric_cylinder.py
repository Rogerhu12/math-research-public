"""Full matched mesh and physical derivatives when the noncircular open waist changes shape."""
import numpy as np
from scipy.spatial import cKDTree

from r935_actual_long_shoulder_cartesian_curvature_contacts_and_image import (
    Mesh as OriginalMesh,Report,geometry,gram,inner_ball_diameter,nearest_feature)
from r935_select_actual_whole_image_phases_by_rotating_support_and_complete_triangles import choose
from r935_fixed_laplacian_and_finite_gram_curvature_measure_rows import extend
from r935_closed_r937_core_and_two_true_wings import rim_jets
from r935_common_material_witness_and_both_rolling_ball_center_sets import bounds,extent,score_at
from r930_complete_marked_whole_sphere_and_contacts import attach
from r935_release_all_arclength_waist_harmonics_on_the_same_metric import parameters,WAIST


class Mesh(OriginalMesh):
    """Apply the same physical support curve on the full waist, including its old exterior strips."""
    def __init__(self,S,g,beta):
        super().__init__(S,g,beta)
        self.surface=S;self.full=dict(self.full);known=dict(self.full['known'])
        port=S.circle(self.grid.p,beta,False)
        known['low']=known['low']+port[None];self.full['known']=known
        core=self.full['core']['six']
        rings=np.concatenate((known['low'],core,known['high']))
        V,faces,chi=attach(rings,*self.full['caps'])
        self.full.update(V=V,faces=faces,chi=chi);self.Y=V;self.faces=faces
        seam=rim_jets(S,g.p,beta,core);seam[0]-=port
        self.seam=float(np.max(np.abs(seam)));self.duplicates=len(V)-len(np.unique(V[:,0],axis=0))
        T=V[:,1:3];w=np.cross(T[:,0],T[:,1]);self.area=np.linalg.norm(w,axis=1)
        if not np.isfinite(V).all() or not np.all(self.area>0):raise ValueError('new complete waist is not an immersion')
        self.normal=w/self.area[:,None];self.g=T@T.swapaxes(1,2);self.tree=cKDTree(V[:,0])
        W=known['low'];G=W[...,1:3,:]@W[...,1:3,:].swapaxes(-2,-1)
        target=np.diag([1.,.825**2]);self.open_metric_error=float(np.max(abs(G-target)))
    def columns(self,ids):
        ids=np.asarray(ids,int);v=super().columns(ids);use=self.waist[ids];i=ids[use]
        if len(i):
            J=self.surface.circle(self.grid.p[self.ip[i]],self.beta,True).copy()
            J[...,2]*=self.reflect[i,None,None]
            v[use,self.surface.bulk.count:]=J
        return v


def evaluate(S,g,phases,screen,gradient,*,mesh_type=Mesh):
    if phases[0]!=0 or phases[-1]!=np.pi:raise ValueError('both end phases must be measured')
    all_clouds=[mesh_type(S,g,b) for b in phases];c0=all_clouds[0];cp=all_clouds[-1]
    ref=extent(c0,gradient);D,ends,dD=ref
    # Unused by the spatial pole subroutines when there is no Jacobian request.
    if dD is None:dD=np.zeros(S.basis.count)
    R=Report(screen['active_per_group'],gradient);M=S.base.reference(g.y)['M']
    def waist_rows():
        j,a,b=parameters(S.modes);u=(1-j*j)*a+S.port[1::2];v=(1-j*j)*b+S.port[2::2]
        angles=np.linspace(0.,2*np.pi,256,endpoint=False);cs=np.cos(angles[:,None]*j);sn=np.sin(angles[:,None]*j)
        radii=WAIST+cs@u+sn@v
        if np.min(radii)<=0:raise ArithmeticError('nonpositive whole waist curvature radius')
        values=.1*D/radii-1.
        ids=np.argsort(values)[-max(1,screen['active_per_group']):][::-1]
        slopes=np.zeros((len(ids),S.basis.count))
        if gradient:
            slopes+=.1*dD[None]/radii[ids,None]
            offset=.1*D/radii[ids,None]**2
            start=getattr(S,'waist_coefficient_offset',None)
            if start is not None:
                slopes[:,start+1::2]-=offset*cs[ids]
                slopes[:,start+2::2]-=offset*sn[ids]
        low=float(np.min(radii)-np.pi/len(angles)*(j@np.hypot(u,v)))
        result=dict(reference_radius=.1*D,min_sampled_radius=float(np.min(radii)),lower_by_angular_lipschitz=low,
                    normal_angles=angles[ids].tolist(),max_curvature_ratio=1.+float(values[ids[0]]),
                    roundoff_certified=False)
        return result,[('curvature',float(values[i]),s) for i,s in zip(ids,slopes,strict=True)] if gradient else []
    waist,extra=S.book.unit('normal-angle global waist support curvature and actual diameter shape columns',
             [S.tag(),g.id,float(D),ends,gradient,screen['active_per_group']],waist_rows)
    R.rows.extend(extra)
    components=[0.]*3;locations=[None]*3;fields=[];hard=[]
    def extra_phase(beta):
        cloud=mesh_type(S,g,beta);all_clouds.append(cloud);return cloud
    (wcase,measure),sweep=choose(S,c0,all_clouds,extra_phase,old_required=.3*D)
    for C in all_clouds:
        gram(R,C,M);geometry(R,C,D,dD);inner_ball_diameter(R,C,D,dD,ends)
        extend(R,C,S.base,D,screen['compact_tests'],screen['eta_for_weak_necessary_rows'])
        hard.append(C.open_metric_error)
        A=C.g[C.upper].reshape(len(g.y),len(g.p),2,2);e=M[:,0,0,None];h=M[:,1,1,None]
        for j,v in enumerate((A[:,:,0,0]/e-1,A[:,:,0,1]/np.sqrt(e*h),A[:,:,1,1]/h-1)):
            iy,ip=np.unravel_index(np.argmax(abs(v)),v.shape)
            if abs(v[iy,ip])>components[j]:
                components[j]=float(abs(v[iy,ip]));locations[j]=[float(g.y[iy]),float(g.p[ip]),C.beta,float(v[iy,ip])]
        if screen.get('physical_each_phase',False):
            read=Report(1,False);geometry(read,C,D,dD)
            q=1+read.peak['curvature'][0];s=read.peak['ball'][1]
            fields.append(dict(beta=C.beta,curvature_ratio=q,squared_ball_margin=s['squared_clearance'],
                               open_waist_gram=C.open_metric_error,seam=C.seam,duplicates=C.duplicates))
    w=measure['witness']
    if w is None:raise ValueError('no finite whole-image witness')
    A,B=(c0,wcase) if w['direction']==0 else (wcase,c0);i=int(w['index'])
    f,b,ds=nearest_feature(A.Y[i,0],B.Y[B.faces,0]);k=B.faces[f];delta=A.Y[i,0]-b@B.Y[k,0]
    if ds<=0 or abs(ds-measure['lower'])>2e-9:raise ArithmeticError('inconsistent closest whole triangle')
    def grad(_):
        J=A.columns([i])[0,:,0]-np.einsum('n,nka->ka',b,B.columns(k)[:,:,0])
        return (-J@(delta/ds)/(.3*D)+ds*dD/(.3*D*D))[None]
    R.add('macro',[1.-ds/(.3*D)],[i],grad,lambda *_:dict(A.labels(i),direction=w['direction'],target_face=int(f),
          barycentric=b.tolist(),distance=ds,required=.3*D,comparison_phase=float(wcase.beta)))
    limit=screen['diameter_upper']
    R.add('diameter',[D/limit-1],[0],lambda _:dD[None]/limit,lambda *_:dict(diameter=D,vertices=ends,soft_upper=limit))
    other_extent=ref if B is c0 else extent(B,gradient)
    bound=bounds(A,B,D,other_extent[0])
    try:pair=score_at(A,B,bound,i,ref,other_extent,gradient)
    except ArithmeticError:
        pair=score_at(A,B,bound,i,ref,other_extent,False)
        pair[2]['derivative_unavailable']='fixed physical witness at a zero norm'
    pair[2].update(comparison_phase=float(wcase.beta),direction=w['direction'],same_triangle_source=i)
    R.peak['witness']=[pair[0],pair[2]]
    if gradient and pair[1] is not None:R.rows.append(('witness',pair[0],pair[1]))
    return dict(peak=R.peak,D=D,seam=max(C.seam for C in all_clouds),duplicates=max(C.duplicates for C in all_clouds),
        topology=[C.full['chi'] for C in all_clouds],grid=g.id,phases=[float(C.beta) for C in all_clouds],max_open_waist_gram=max(hard),
        complete_rotating_phase_comparison=sweep,
        components=components,locations=locations,physical_each_phase=fields,whole_waist_curvature=waist),R.rows


def mesh_arrays(S,g,beta):
    C=Mesh(S,g,beta)
    return C.Y[:,0],C.faces
