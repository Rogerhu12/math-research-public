"""Whole-shell tests with a pose-independent valid reach floor and both varying stationary cap placements."""
import numpy as np

from r935_actual_long_shoulder_cartesian_curvature_contacts_and_image import Report,geometry,gram,inner_ball_diameter,nearest_feature,dot
from r935_select_actual_whole_image_phases_by_rotating_support_and_complete_triangles import choose
from r935_fixed_laplacian_and_finite_gram_curvature_measure_rows import coefficients,window
from r935_common_material_witness_and_both_rolling_ball_center_sets import bounds,extent,score_at
from r935_release_all_arclength_waist_harmonics_on_the_same_metric import parameters,WAIST
from r935_continuous_yaw_and_both_orders_of_moving_stationary_ball_contacts import rotation,nearest_over_half_turn
from r935_two_stationary_cap_poses_and_the_complete_marked_spatial_shell import Mesh


def cross_ball_rows(cloud,D,dD,gradient,active_per_group=10):
    """The actual continuous phase minimizer for every moving–stationary sample pair, in both normal orders."""
    n=(2*cloud.nr-1)*cloud.np
    raw=np.arange(n);fixed=np.arange(n,len(cloud.Y));xa=cloud.Y[raw,0];xc=cloud.Y[fixed,0]
    na=cloud.normal[raw];nc=cloud.normal[fixed]
    ratio=.1;tau=ratio*D;rows=[];observations=[];span=float('inf')
    sep,other,ph,dd=nearest_over_half_turn(xa,xc)
    i=int(np.argmin(sep));closest=dict(phase=float(ph[i]),moving=cloud.labels(i),stationary=cloud.labels(int(fixed[other[i]])),
          distance=float(sep[i]),material_identity_not_checked=True,
          moving_label_rule='a phase-zero physical source at p0 has material label p0-beta at the reported phase')
    for active_source in (True,False):
        for sign in (-1,1):
            a=xa+sign*tau*na if active_source else xa
            b=xc if active_source else xc+sign*tau*nc
            ds,j,ph,delta=nearest_over_half_turn(a,b)
            loss=1.-(ds/tau)**2
            selected=np.argsort(-loss,kind='stable')[:active_per_group]
            first=selected[0];target=fixed[j[selected]];angle=ph[selected]
            margin=float(ds[first]**2-tau*tau);span=min(span,margin)
            observations.append(dict(moving_has_normal=active_source,sign=sign,worst=float(loss[first]),
                   squared_clearance=margin,beta=float(ph[first]),moving_raw=cloud.labels(int(first)),
                   static=cloud.labels(int(target[0])),tau=tau))
            if gradient:
                J=cloud.columns(selected);dxa=J[:,:,0]
                if active_source:
                    dn=cloud.normal_jac(selected,J)
                    dxa=dxa+sign*(tau*dn+ratio*dD[None,:,None]*na[selected,None])
                Jc=cloud.columns(target);diff=rotation(dxa,angle)-Jc[:,:,0]
                if not active_source:
                    dnc=cloud.normal_jac(target,Jc)
                    diff-=sign*(tau*dnc+ratio*dD[None,:,None]*cloud.normal[target,None,:])
                dsq=2*np.einsum('id,ikd->ik',delta[selected],diff)
                deriv=-dsq/tau**2+(2*ratio/tau**3)*(ds[selected]**2)[:,None]*dD[None]
                rows.extend(('ball',float(loss[k]),g) for k,g in zip(selected,deriv,strict=True))
    return dict(actual_phase_interval=[0.,np.pi],working_curvature_radius=tau,
                distinct_material_pairs=len(raw)*len(fixed),both_ordered_normal_signs=observations,
                smallest_cross_squared_ball_clearance=span,closest_cross_position=closest,
                spatial_parameter_cover_certified=False,roundoff_enclosed=False),rows


def extend(R,C,F,D,tests,eta,rstar):
    y=C.grid.y;p=C.grid.p;ids=C.upper;Y=C.Y[ids]
    YY,PP=np.meshgrid(y,p,indexing='ij')
    c1,c2,c3,K,r,m=np.repeat(coefficients(F,y),len(p),axis=0).T
    scale=1/rstar+rstar*K
    if np.any(scale<=0):raise ValueError('nonpositive required mean-curvature radius on the sampled fixed material')
    L=c1[:,None]*Y[:,3]+c2[:,None]*Y[:,1]+c3[:,None]*Y[:,5]
    norm=np.linalg.norm(L,axis=1);U=L/np.maximum(norm[:,None],np.finfo(float).tiny)
    dL=None
    if R.gradient:
        J=C.columns(ids)
        dL=c1[:,None,None]*J[:,:,3]+c2[:,None,None]*J[:,:,1]+c3[:,None,None]*J[:,:,5]
    def location(vertex,i):
        return dict(C.labels(vertex),K_g=float(K[i]),mean_vector=L[i].tolist(),norm=float(norm[i]),
                    fixed_radius=rstar,bound=float(scale[i]),bound_at_sampled_radius=float(10/D+.1*D*K[i]))
    probe_axis=getattr(R,'probe_axis',None)
    if probe_axis is None:
        tested=norm;direction=U
    else:
        tested=L@probe_axis;direction=np.broadcast_to(probe_axis,L.shape)
    R.add('laplace',tested/scale-1,ids,lambda i:dot(dL[i],direction[i,None])/scale[i,None],location)
    # Actual derivative of both the projection and the Laplacian at the fixed registration.
    for col in (1,2):
        T=Y[:,col];length=np.linalg.norm(T,axis=1);t=T/length[:,None]
        signed=dot(L,t);unit=np.maximum(scale,1.)
        def tg(i):
            dt=J[i,:,col]-t[i,None]*dot(J[i,:,col],t[i,None])[...,None]
            grad=(dot(t[i,None],dL[i])+dot(L[i,None],dt)/length[i,None])/unit[i,None]
            return grad if probe_axis is not None else np.sign(signed[i,None])*grad
        R.add('tangent',(signed if probe_axis is not None else abs(signed))/unit,ids,tg,
              lambda vertex,i:dict(location(vertex,i),tangent=col,component=float(signed[i])))
    # Nonconstant, nonnegative compact tests in the original material coordinates.
    h=np.diff(y);wy=np.r_[h[0],h[:-1]+h[1:],h[-1]]/2
    weight=(2*np.pi/len(p))*np.repeat(wy,len(p))
    Yy,Yp=Y[:,1],Y[:,2];W=np.cross(Yy,Yp);area=np.linalg.norm(W,axis=1)
    H=dot(Y[:,3:],W[:,None]);det=H[:,0]*H[:,2]-H[:,1]**2
    density=det/area**3
    if R.gradient:
        dW=np.cross(J[:,:,1],Yp[:,None])+np.cross(Yy[:,None],J[:,:,2])
        wdw=dot(W[:,None],dW);darea=wdw/area[:,None]
        dH=dot(dW[:,:,None],Y[:,None,3:])+dot(W[:,None,None],J[:,:,3:])
        ddet=(H[:,2,None]*dH[:,:,0]-2*H[:,1,None]*dH[:,:,1]+H[:,0,None]*dH[:,:,2])
        ddensity=ddet/area[:,None]**3-3*det[:,None]*wdw/area[:,None]**5
    # Stable expression for sqrt((1+eta)/(1-eta))-1 at small positive eta.
    kh=np.sqrt((1+eta)/(1-eta));error_factor=(2*eta/(1-eta))/(1+kh)*np.sqrt(1+eta)
    for test in tests:
        yc,width,ang,aw=test
        if not (0<yc-width<yc+width<1 and 0<aw<np.pi):raise ValueError('test touches a hard boundary or angular branch cut')
        f,df=window((YY.ravel()-yc)/width)
        a,da=window(((PP.ravel()-ang+np.pi)%(2*np.pi)-np.pi)/aw)
        psi=f*a;dy=df*a/width;dp=f*da/aw
        l=weight*(r/m)*dy;e=weight*(m/r)*dp;g=weight*psi
        v=l@Yy+e@Yp;length=float(np.linalg.norm(v))
        physical=float(g@(area/rstar+rstar*density))
        tolerance=float(error_factor*(weight*m*r)@np.sqrt((dy/m)**2+(dp/r)**2))
        unit=float(g@(m*r))/rstar
        if unit<=0:continue
        value=((float(v@probe_axis) if probe_axis is not None else length)-physical-tolerance)/unit
        def weak(_):
            dv=np.einsum('n,nka->ka',l,J[:,:,1])+np.einsum('n,nka->ka',e,J[:,:,2])
            av=probe_axis if probe_axis is not None else (np.zeros(3) if length==0 else v/length)
            return ((dv@av-g@(darea/rstar+rstar*ddensity))/unit)[None]
        R.add('weak',[value],[0],weak,lambda *_:dict(grid=C.grid.id,phase=C.beta,test=test,
              dirichlet=length,curvature_and_area=physical,finite_metric_allowance=tolerance,normalization=unit,
              actual_gauss_density_integral=float(g@density),positive_weighted_area=float(g@area)))



def evaluate(S,g,phases,screen,gradient):
    mesh_type=Mesh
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
        extend(R,C,S.base,D,screen['compact_tests'],screen['eta_for_weak_necessary_rows'],screen['common_radius_floor'])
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
    contact,gr=S.book.unit('all yaw, both candidate-dependent marked grips and four true ball branches',
                 [S.tag(),g.id,gradient,screen['active_per_group']],lambda:cross_ball_rows(c0,D,dD,gradient,screen['active_per_group']))
    R.rows.extend(gr)
    static_delta=max(float(np.max(abs(C.Y[(2*C.nr-1)*C.np:]-c0.Y[(2*c0.nr-1)*c0.np:]))) for C in all_clouds)
    return dict(peak=R.peak,D=D,all_yaw_contacts=contact,grip_span=c0.grip_span,stationary_cap_six_error=static_delta,
        grip_over_D=c0.grip_span/D,angular_gram_same_labels=max(C.angular_gram_debit for C in all_clouds),common_radius_floor=screen['common_radius_floor'],seam=max(C.seam for C in all_clouds),duplicates=max(C.duplicates for C in all_clouds),
        topology=[C.full['chi'] for C in all_clouds],grid=g.id,phases=[float(C.beta) for C in all_clouds],max_open_waist_gram=max(hard),
        complete_rotating_phase_comparison=sweep,
        components=components,locations=locations,physical_each_phase=fields,whole_waist_curvature=waist),R.rows


