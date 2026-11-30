"""Measure the actual H24 closed shell under the revised material-motion and noncongruence criteria."""
from copy import copy
import numpy as np

from r935_actual_long_shoulder_cartesian_curvature_contacts_and_image import Report,geometry,gram,inner_ball_diameter
from r935_actual_weak_rows_and_all_yaw_contacts_for_both_candidate_cap_placements import extend,cross_ball_rows
from r935_common_material_witness_and_both_rolling_ball_center_sets import extent
from r935_release_all_arclength_waist_harmonics_on_the_same_metric import parameters,WAIST
from r935_independent_spatial_wings_and_complete_ordered_contacts import Cloud
from r935_solve_the_cross_shoulder_splines_and_opposite_image import grid,merit
from r935_matched_material_motion_and_unlabelled_body_inertia_on_the_equatorial_shell import material_displacement,certificate_derivative,invariant,squared_binary_lower

GROUPS=('metric','curvature','ball','material_motion','diameter','laplace','tangent','weak','inner_diameter')


def observe(S,g,phases,screen,gradient):
    if phases[0]!=0 or phases[-1]!=np.pi:raise ValueError('both end phases must be measured')
    all_clouds=[Cloud(S,g,b) for b in phases];c0=all_clouds[0];cp=all_clouds[-1]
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
        slopes=np.zeros((len(ids),len(dD)))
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
    hard=[];fields=[];sides=[([0.]*3,[None]*3),([0.]*3,[None]*3)]
    for C in all_clouds:
        geometry(R,C,D,dD);inner_ball_diameter(R,C,D,dD,ends)
        hard.append(C.open_metric_error)
        for side,ids in enumerate((C.upper,C.lower)):
            rows=copy(C);rows.upper=ids
            gram(R,rows,M);extend(R,rows,S.base,D,screen['compact_tests'],screen['eta_for_weak_necessary_rows'],screen['common_radius_floor'])
            H=C.g[ids].reshape(len(g.y),len(g.p),2,2);e=M[:,0,0,None];h=M[:,1,1,None];peaks,sites=sides[side]
            for j,val in enumerate((H[:,:,0,0]/e-1,H[:,:,0,1]/np.sqrt(e*h),H[:,:,1,1]/h-1)):
                iy,ip=np.unravel_index(np.argmax(abs(val)),val.shape)
                if sites[j] is None or abs(val[iy,ip])>peaks[j]:
                    peaks[j]=float(abs(val[iy,ip]));sites[j]=[float(g.y[iy]),float(g.p[ip]),float(C.beta),float(val[iy,ip])]
        if screen.get('physical_each_phase',False):
            r=Report(1,False);geometry(r,C,D,dD)
            fields.append(dict(beta=C.beta,curvature_ratio=1+r.peak['curvature'][0],
                  squared_ball_margin=r.peak['ball'][1]['squared_clearance'],seam=C.seam,duplicates=C.duplicates))
    reg=screen['registered_motion'];selected=[]
    for C in all_clouds[1:]:
        if not np.array_equal(C.faces,c0.faces) or C.nr!=c0.nr or C.np!=c0.np:
            raise ValueError('material vertex correspondence changed across poses')
        q=S.book.unit('matched material labels over both orthogonal components at this actual phase',
             [S.tag(),g.id,float(C.beta),reg],lambda C=C:material_displacement(c0.Y[:,0],C.Y[:,0],reg))
        selected.append((C,q))
    Cm,qm=max(selected,key=lambda rec:rec[1]['lower'])
    qm=dict(qm)
    if screen.get('physical_each_phase',False):
        qm['outward_binary_sample_lower']=S.book.unit('exact dyadic matched-vertex displacement certificate over all Euclidean motions',
            [S.tag(),g.id,float(Cm.beta),reg],lambda:squared_binary_lower(c0.Y[:,0],Cm.Y[:,0],qm))
    amp=qm['lower']
    R.peak['material_motion']=(1-amp/(.3*D),dict(comparison_phase=float(Cm.beta),distance=amp,material_alignment=qm))
    if gradient:
        for comp in qm['components']:
            dL=certificate_derivative(c0,Cm,comp);val=comp['lower']
            R.rows.append(('material_motion',1-val/(.3*D),-dL/(.3*D)+val*dD/(.3*D*D)))
    bound=screen['diameter_upper']
    R.add('diameter',[D/bound-1],[0],lambda _:dD[None]/bound,lambda *_:dict(diameter=D,vertices=ends,soft_upper=bound))
    contact,gr=S.book.unit('both orders and both signs of real rotating versus stationary contacts',
          [S.tag(),g.id,gradient,screen['active_per_group']],lambda:cross_ball_rows(c0,D,dD,gradient,screen['active_per_group']))
    R.rows.extend(gr)
    inv=S.book.unit('unlabelled centered solid moment for the rotating physical body and its true shallow cap additions',
          [S.tag(),g.id,list(map(float,phases))],lambda:invariant(S,c0,phases))
    static_delta=max(float(np.max(abs(C.Y[(2*C.nr-1)*C.np:]-c0.Y[(2*c0.nr-1)*c0.np:]))) for C in all_clouds)
    comps=[];locs=[]
    for j in range(3):
        i=int(sides[1][0][j]>sides[0][0][j]);comps.append(sides[i][0][j]);locs.append(sides[i][1][j])
    return dict(peak=R.peak,D=D,phases=list(map(float,phases)),grid=g.id,max_open_waist_gram=max(hard),
        all_yaw_contacts=contact,stationary_cap_six_error=static_delta,seam=max(C.seam for C in all_clouds),
        duplicates=max(C.duplicates for C in all_clouds),topology=[C.full['chi'] for C in all_clouds],
        actual_hemisphere_components=[dict(side=1 if i==0 else -1,values=v,locations=l) for i,(v,l) in enumerate(sides)],
        components=comps,locations=locs,physical_each_phase=fields,whole_waist_curvature=waist,
        material_motion=dict(best_phase=float(Cm.beta),sampled_lower=amp,ratio_to_sampled_D=amp/D,
          phase_reports=[dict(phase=float(C.beta),lower=q['lower'],upper=q['upper_on_entire_finite_label_set']) for C,q in selected],
          chosen_labels_and_both_parities=qm),unlabelled_body_moment=inv,continuous_verified=False),R.rows


def compact(v):
    return dict(eta=v['peak']['metric'][0],curvature_ratio=1+v['peak']['curvature'][0],
        squared_ball_margin=-v['peak']['ball'][0]*(.1*v['D'])**2,D=v['D'],seam=v['seam'],collisions=v['duplicates'],
        components=v['components'],locations=v['locations'],all_yaw_squared_margin=v['all_yaw_contacts']['smallest_cross_squared_ball_clearance'],
        material_motion_lower=v['material_motion']['sampled_lower'],material_motion_over_sampled_D=v['material_motion']['ratio_to_sampled_D'],
        best_material_phase=v['material_motion']['best_phase'],unlabelled_moment_change=v['unlabelled_body_moment']['maximum_absolute_invariant_change'],
        continuous_delta_E_verified=False)


def loss(Z,values,hist,weights):
    result=[]
    for v in values:
        peaks=dict(v['peak'])
        for k in ('metric','curvature','ball'):
            for old in hist:
                val=old['followed'][k]['row']
                if val>peaks[k][0]:peaks[k]=(val,None)
        tau=.1*v['D'];cross=-v['all_yaw_contacts']['smallest_cross_squared_ball_clearance']/tau**2
        if cross>peaks['ball'][0]:peaks['ball']=(cross,None)
        result.append(merit(dict(peak=peaks),weights,GROUPS))
    return result


def measured(surface,prior,gradient,*,mesh_type=Cloud):
    kindset=('metric','curvature','ball')
    records={k:prior[k][1] for k in kindset}
    initial=records['metric']['grid'];g=grid(surface.base,initial[1:],initial[0])
    clouds={}
    def cloud(beta):
        beta=float(beta)
        if beta not in clouds:clouds[beta]=mesh_type(surface,g,beta)
        return clouds[beta]
    def vertex(C,rec):
        if rec['grid']!=initial:raise ValueError('historical points occupy different grids')
        i=int(rec['vertex']);now=C.labels(i)
        if any(rec[k]!=now[k] for k in ('phase','vertex','core','side','y','phi')):
            raise ValueError('original physical material labels changed')
        return i
    D,pair,dD=extent(cloud(0.),gradient);tau=.1*D
    rows=[];out={}
    for name,loc in records.items():
        C=cloud(loc['phase']);i=vertex(C,loc);y=C.Y[i];T=y[1:3]
        if gradient:J=C.columns([i])[0]
        if name=='metric':
            L=np.linalg.cholesky(np.asarray(loc['fixed_M']));Li=np.linalg.inv(L)
            new=surface.base.reference(np.array([loc['y']]))['M'][0]
            if not np.allclose(new,loc['fixed_M'],rtol=1e-13,atol=1e-13):raise ValueError('different historical fixed metric')
            ev,U=np.linalg.eigh(Li@(T@T.T)@Li.T)
            j=np.argmax(abs(ev-1));v=Li.T@U[:,j];val=abs(ev[j]-1)
            if gradient:dx=2*np.sign(ev[j]-1)*np.einsum('kna,n,a->k',J[:,1:3],v,v@T)
            out[name]=dict(source=loc,spectrum=ev.tolist(),actual_gram=(T@T.T).tolist(),row=float(val))
        elif name=='curvature':
            n=C.normal[i];H=(y[3:]@n)[[0,1,1,2]].reshape(2,2);L=np.linalg.cholesky(T@T.T);Li=np.linalg.inv(L)
            k,E=np.linalg.eigh(Li@H@Li.T);j=np.argmax(abs(k));v=Li.T@E[:,j];s,t=v
            w=np.array([s*s,2*s*t,t*t]);val=tau*abs(k[j])-1.
            if gradient:
                dn=C.normal_jac(np.array([i]),J[None])[0]
                dk=np.einsum('n,kna,a->k',w,J[:,3:],n)+dn@(w@y[3:])-2*k[j]*np.einsum('n,kna,a->k',v,J[:,1:3],v@T)
                dx=tau*np.sign(k[j])*dk+.1*abs(k[j])*dD
            out[name]=dict(source=loc,principal=k.tolist(),row=float(val))
        elif name=='ball':
            j=vertex(C,loc['target']);d=C.Y[j,0]-y[0];n=C.normal[i];sign=loc['sign']
            nd=float(n@d);dd=float(d@d);val=2*sign*nd/tau-dd/tau**2
            if gradient:
                dv=C.columns([j])[0,:,0]-J[:,0];dn=C.normal_jac(np.array([i]),J[None])[0]
                dx=2*sign*(dn@d+dv@n)/tau-2*(dv@d)/tau**2+.1*dD*(-2*sign*nd/tau**2+2*dd/tau**3)
            out[name]=dict(source=loc,difference=d.tolist(),squared_clearance=float(-val*tau**2),row=float(val))
        if gradient:rows.append((name,float(val),dx))
    return dict(grid=initial,phase0_D=D,phase0_diameter_pair=pair,followed=out),rows


def augment_unchanged_hold(S,g,phases,screen,previous):
    if previous['grid']!=g.id or not all(any(abs(float(t)-b)<1.e-14 for b in previous['phases']) for t in phases):
        raise ValueError('incompatible existing independent spatial samples')
    all_clouds=[Cloud(S,g,b) for b in phases];c0=all_clouds[0];D=previous['D']
    reg=screen['registered_motion'];selected=[]
    for C in all_clouds[1:]:
        if not np.array_equal(C.faces,c0.faces) or C.nr!=c0.nr or C.np!=c0.np:
            raise ValueError('material vertex correspondence changed across poses')
        q=S.book.unit('matched material labels over both orthogonal components at this actual phase',
             [S.tag(),g.id,float(C.beta),reg],lambda C=C:material_displacement(c0.Y[:,0],C.Y[:,0],reg))
        selected.append((C,q))
    Cm,qm=max(selected,key=lambda rec:rec[1]['lower'])
    qm=dict(qm)
    if screen.get('physical_each_phase',False):
        qm['outward_binary_sample_lower']=S.book.unit('exact dyadic matched-vertex displacement certificate over all Euclidean motions',
            [S.tag(),g.id,float(Cm.beta),reg],lambda:squared_binary_lower(c0.Y[:,0],Cm.Y[:,0],qm))
    amp=qm['lower']
    inv=S.book.unit('unlabelled centered solid moment for the rotating physical body and its true shallow cap additions',
          [S.tag(),g.id,list(map(float,phases))],lambda:invariant(S,c0,phases))
    v={k:a for k,a in previous.items() if k not in ('complete_rotating_phase_comparison','grip_span','grip_over_D','peak')}
    v['peak']={k:a for k,a in previous['peak'].items() if k not in ('macro','witness')}
    v['peak']['material_motion']=(1.-amp/(.3*D),dict(comparison_phase=float(Cm.beta),distance=amp,material_alignment=qm))
    v.update(material_motion=dict(best_phase=float(Cm.beta),sampled_lower=amp,ratio_to_sampled_D=amp/D,
         phase_reports=[dict(phase=float(C.beta),lower=q['lower'],upper=q['upper_on_entire_finite_label_set']) for C,q in selected],
         chosen_labels_and_both_parities=qm),unlabelled_body_moment=inv,continuous_verified=False,
         previous_geometry_used_without_remeasuring=True,material_motion_phases=list(map(float,phases)))
    return v
