"""Continue three physical components and two material labels on one complete, frozen-metric polar world."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
import r938_recover_the_multimode_dirichlet_form_and_its_spatial_derivative_on_both_complete_registered_polar_rims as forms
import r938_measure_joint_displacement_and_parallel_tangent_moments_on_the_whole_material_grid_of_a_polar_surface as net
import r938_control_the_entire_covariant_hessian_of_one_cartesian_material_map_while_varying_all_three_true_position_fields as cov
import r938_fit_three_global_cylindrical_displacements_and_both_material_maps_to_actual_bending_and_contact_of_the_lowered_polar_surface as ring
import r938_fit_two_material_coordinates_and_the_physical_height_support_to_one_rotational_metric_on_the_lowered_polar_surface as maps


import r938_reconstruct_a_radial_conformal_metric_from_the_full_polar_capacity_area_profile_and_both_principal_stretches as conformal
import r938_measure_the_mixed_physical_area_modes_of_the_capacity_potential_and_the_free_winding_angle_on_the_whole_polar_annulus as mixed


import r938_localize_the_true_spatial_normal_loads_of_annular_boundary_energies_and_build_compact_cartesian_bends as local


class Enriched:
    def __init__(self,global_position,patches,hard):
        self.base=global_position;self.patches=patches;self.hard=hard
        self.knots=global_position.knots;self.global_size=global_position.size
        self.size=self.global_size+len(patches.centers)

    def move(self,W,q,a,y,columns=False):
        out=self.base.move(W,q,a,y[:self.global_size],columns)
        if columns:out,D=out
        B=self.patches.columns(W,local.polar_gate(W,q,self.hard))
        out=out+np.einsum('kicj,j->kic',B,y[self.global_size:],optimize=True)
        return (out,np.concatenate((D,B),axis=-1)) if columns else out


import r938_follow_the_polarized_shape_derivatives_of_the_capacitary_flux_on_the_complete_registered_shoulder_rim as flux


def main():
    cfg,src,out=map(Path,sys.argv[1:4]);op=json.loads(cfg.read_text())['operator'];t0=time.perf_counter_ns();r=op['tube_radius']
    world,_,hard,*_=ring.previous.reconstruct(src,op);metric=world.selected
    pos=net.Position(op['material_position_knots'],op['actual_mode_count'])
    lab=maps.CoordinateBasis(op['new_label_knots'],op['new_label_modes'])
    if lab.knots[0]<=world.xh:raise ValueError('The original hard material collar is required')
    c=np.zeros(pos.size+lab.size);report=dict(batches=[],held=[])
    def emit(k,v):print('POLAR_HADAMARD_PHYSICAL_NORMAL_AND_REGISTERED_FIELDS',k,json.dumps(v,allow_nan=False),flush=True)
    def write(name,**kw):
        p=out/name;np.savez_compressed(p,**kw)
        with p.open('rb') as f:return dict(name=name,bytes=p.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())
    def save():
        report['inner_ns']=time.perf_counter_ns()-t0;p=out/'pending.json';p.write_text(json.dumps(report,allow_nan=False)+'\n');p.replace(out/'summary.json')
    def field(st,y,columns=False):
        Y0,q,a=st[0],st[1][0],st[2][0]
        W=pos.move(Y0,q,a,y[:pos.size],columns)
        Q,A=lab.evaluate(q,a,y[pos.size:])
        if columns:W,D=W
        Z,j=ring.shared.material_jets(W,Q,A)
        if columns:return W,Q,A,Z,j,D
        return W,Q,A,Z,j
    sites=[]
    for obj in op['last_surfaces']:
        p=src/obj['name']
        with p.open('rb') as f:
            if p.stat().st_size!=obj['bytes'] or hashlib.file_digest(f,'sha256').hexdigest()!=obj['sha256']:raise ValueError(p)
        with np.load(p) as z:sites.append([z['material_six'],z['material_x_jet'],z['material_u_jet'],z['working_x'],z['working_u']])
    frozen=op['continued_conformal_clock'];p=src/frozen['name']
    with p.open('rb') as f:
        if p.stat().st_size!=frozen['bytes'] or hashlib.file_digest(f,'sha256').hexdigest()!=frozen['sha256']:
            raise ValueError('The independently selected radial clock was not restored')
    with np.load(p) as z:
        if str(z['old_clock_sha256'])!=op['clock']['sha256']:raise ValueError('Different true hard reference')
        metric=conformal.ConformalClock(metric,z['knots'],z['coefficients'])
        Pchk,Lchk,*_=metric.first(z['q'])
        if max(abs(Pchk-z['P']).max(),abs(Lchk-z['lapse']).max())>1e-10:raise ValueError('The complete clock changed')
    change={'selected_definition':frozen};report['continued_conformal_clock']=frozen
    # Neither the current cap pose nor an arbitrary interior coordinate change is inserted into the physical form.
    # The material angles of both physical hard circles are the original saved angles in each form's lifts.
    fitting=[forms.BoundaryForms(st,41+4*i,73+8*i,9,8,4) for i,st in enumerate(sites)]
    checking=[forms.BoundaryForms(st,57+8*i,101+8*i,13,12,4) for i,st in enumerate(sites)]
    t,w=np.polynomial.legendre.leggauss(10)
    ends=np.unique(np.r_[np.linspace(0,1,1025),world.xh])
    h=.5*np.diff(ends);mid=(ends[1:]+ends[:-1])/2
    nodes=(mid[:,None]+h[:,None]*t).ravel();P,L,_,_=metric.first(nodes)
    target_T=float(np.sum(h*((L/P).reshape(-1,10)@w)))
    target_area=float(2*np.pi*np.sum(h*((L*P).reshape(-1,10)@w)))
    capacity_area=forms.CapacityArea(metric,ends,t,w)
    if max(abs(capacity_area.T-target_T),abs(capacity_area.area-target_area))>1e-8:raise ArithmeticError("Reference measure changed")
    chosen=[]
    def response(form,y,tf=None):
        blocks=[]
        for j in range(0,len(form.mass),194):
            ids=np.arange(j,min(j+194,len(form.mass)));st=ring.subset(form.st,ids)
            q,a=st[1:3];W=pos.move(st[0],q[0],a[0],y[:pos.size])
            blocks.append(np.stack([maps.compose(W[:,:,i],q,a) for i in range(3)],axis=2))
        sol=form.solve(np.concatenate(blocks,axis=1))
        obj=form.fit_phase_modulus(sol,target_T) if tf is None else form.report(sol,*tf)
        obj['fixed']=form.report(sol,target_T,0.)
        obj['finite_area']=float(sol['measure'].sum())
        obj['area_error']=abs(obj['finite_area']/target_area-1.)
        obj['capacity_area']=capacity_area.read(sol)
        obj['angular_area']=mixed.read(sol)
        obj['rim_fluxes']=flux.reports(sol)
        return obj,sol
    for i,form in enumerate(fitting):
        obj,sol=response(form,c)
        chosen.append((obj['modulus'],obj['relative_phase']))
    geometries=[];normals=[];densities=[];masses=[];free_sites=[];payload={}
    reflect=np.array([np.diag((x,y,1.)) for x in (-1.,1.) for y in (-1.,1.)])
    for i,(form,tf) in enumerate(zip(checking,chosen)):
        st=form.st;q,a=st[1:3]
        W=np.stack([maps.compose(st[0][:,:,j],q,a) for j in range(3)],axis=2)
        sol=form.solve(W);_,se=form.linear(sol,*tf);_,sc=capacity_area.rows(form,sol);_,sa=mixed.linear(form,sol)
        # Include the invariant ratio (last energy row), the two actual Dirichlet sides and the regional angular/radial area.
        _,sf=flux.linear(sol)
        # Prioritize the measured k=2 and whole-shoulder capacitary conflict on both independent forms.
        stresses=np.concatenate((sf,se,sc,sa),axis=0)
        free=(q[0]>world.xh+.002)&(q[0]<.994)&(W[0,:,2]>.508)
        intervals=np.linspace(0,1,13);bins=[(q[0]>=lo)&(q[0]<(hi if hi<1 else hi+1e-12)) for lo,hi in zip(intervals,intervals[1:])]
        N,density,info=local.normal_load(W,stresses,sol['measure'],free,bins)
        payload['indices_'+str(i)]=form.ids;payload['pressures_'+str(i)]=density
        payload['normals_'+str(i)]=N;payload['physical_area_'+str(i)]=sol['measure']
        payload['free_'+str(i)]=free
        geometries.append(W);normals.append(N);densities.append(density);masses.append(sol['measure']);free_sites.append(free)
        report.setdefault('load_distribution',[]).append(info)
    centers,direc,widths=local.choose_centers(np.concatenate(geometries,axis=1),np.concatenate(normals),
        np.concatenate(densities,axis=1),np.concatenate(masses),np.concatenate(free_sites),op.get('physical_load_centers',36),
        op.get('physical_load_widths',[.22,.32,.43]),reflect)
    if len(centers)==0:raise ValueError('No physical normal load available outside the hard collars')
    patch=local.PhysicalPatches(centers,direc,widths,reflect)
    pos=Enriched(pos,patch,world.xh);c=np.zeros(pos.size+lab.size)
    payload.update(centers=centers,normals=direc,widths=widths,reflections=reflect)
    report['load_archive']=write('registered-polar-physical-normal-loads-and-free-supports.npz',**payload)
    emit('physical_loads',dict(centers=len(centers),hard_end=world.xh,
          free_fractions=[v['free_fraction'] for v in report['load_distribution']],object=report['load_archive']))
    save()
    def response_rows(form,y,tf):
        obj,sol=response(form,y,tf);v,ss=form.linear(sol,*tf)
        area=sol['measure'].sum()/target_area
        astress=(sol['inverse']@sol['tangent'])*sol['measure'][:,None,None]/target_area
        moment,ms=capacity_area.rows(form,sol)
        angular_moments,angular_stresses=mixed.linear(form,sol)
        flux_values,flux_stresses=flux.linear(sol)
        covectors=np.concatenate((ss,astress[None],ms,angular_stresses,flux_stresses),axis=0)
        nresponse=len(ss)
        J=np.zeros((len(covectors),len(c)))
        for j in range(0,len(form.ids),64):
            sl=slice(j,min(j+64,len(form.ids)));q=form.Q[:,sl];a=form.A[:,sl]
            _,D=pos.move(form.st[0][:,sl],q[0],a[0],y[:pos.size],True)
            tang=np.stack([q[i,:,None,None]*D[1]+a[i,:,None,None]*D[2] for i in (1,2)],axis=1)
            J[:,:pos.size]+=np.einsum('knic,nicp->kp',covectors[:,sl],tang,optimize=True)
        return [(6,v,J[:nresponse]),(7,np.array([area-1,1-area]),np.array([J[nresponse],-J[nresponse]])),
                (8,np.r_[moment,-moment],np.concatenate((J[nresponse+1:nresponse+1+len(moment)],
                    -J[nresponse+1:nresponse+1+len(moment)]),axis=0)),
                (9,angular_moments,J[nresponse+1+len(moment):nresponse+1+len(moment)+len(angular_moments)]),
                (10,flux_values,J[nresponse+1+len(moment)+len(angular_moments):])],obj
    def complete(i,st,y,form=None):
        wk=full(st,y,True);form=fitting[i] if form is None else form
        obj,sol=response(form,y,chosen[i])
        wk[0]['response']=obj
        return wk
    report['boundary_parameters']=dict(fixed_modulus=target_T,fixed_area=target_area,relative_moduli_and_phases=chosen,
            input_layouts=[len(g.ids) for g in fitting],held_layouts=[len(g.ids) for g in checking],
            boundary_frequencies=[1,2,3,4],boundary_traces=17)
    emit('boundary_parameters',report['boundary_parameters']);save()
    def full(st,y,details=False):
        chunks=[]
        for j in range(0,len(st[3]),512):
            part=ring.subset(st,np.arange(j,min(j+512,len(st[3]))))
            W,Q,A,Z,jac=field(part,y);k,N=ring.physical.curvature(W)
            _,(_,e,_)=maps.metric_read(Z,metric,Q[0])
            hor=np.einsum('ni,ni->n',W[0,:,:2],N[:,:2])-r*np.sum(N[:,:2]**2,axis=1)
            chunks.append((W,Q,A,Z,jac,k,N,e,hor))
        W,Q,A,Z,jac,k,N,e,hor=[np.concatenate(q,axis=j) for q,j in zip(zip(*chunks),(1,1,1,1,0,0,0,0,0))]
        rad=np.linalg.norm(W[0],axis=1);pk=np.max(abs(k),axis=1)
        # The saved construction has horizontal half-turn and vertical-coordinate reflection.
        # The measured origin radius therefore supplies a realized diameter witness from its reflected point.
        hardmax=float(np.linalg.norm(hard[0],axis=1).max());rr=max(r,hardmax/5,float(rad.max())/5)
        hit=ring.contacts(W,N,hard,rr,78)
        hor=np.sum(W[0,:,:2]*N[:,:2],axis=1)-rr*np.sum(N[:,:2]**2,axis=1)
        for pair in hit:pair['tested_radius']=rr
        gm=np.max(abs(e-1),axis=1);ge=np.log(e);g=max(abs(ge.ravel()));normcurve=pk.argmax();gi=gm.argmax()
        dmove=np.linalg.norm(W[0]-st[0][0],axis=1)
        rec=dict(tube_radius=rr,radius_active_index=int(rad.argmax()),sampled_diameter=2*max(hardmax,float(rad.max())),
                 gram=float(gm.max()),log_error=float(g),eigen=[float(e.min()),float(e.max())],k=float(pk.max()),
                 gram_site=[Q[0,gi],A[0,gi]],k_site=[Q[0,normcurve],A[0,normcurve]],min_jac=float(jac.min()),
                 horizontal=float(min(hor)),radius=float(max(rad)),balls=[float(h['depth'][0]) for h in hit],
                 position_move=float(max(dmove)),radial_label_move=float(max(abs(Q[0]-st[1][0]))),
                 angular_label_move=float(max(abs(A[0]-st[2][0]))),points=len(st[3]))
        if details:return rec,(W,Q,A,Z,k,N,e,hor),hit,(abs(ge[:,0]),abs(ge[:,1]),pk,-hor,rad)
        return rec
    def choose(st,det,num):
        rec,fields,hits,values=det;ids=[]
        for v in values:ids+=list(ring.diverse(v,fields[0],num));ids+=list(np.argsort(v)[-30:])
        for h in hits:
            for nm in ('i','j'):
                v=h[nm]%h['base'];ids+=list(v[v<len(st[3])])
        return np.unique(ids).astype(int)
    def zero(J):
        return np.pad(J,((0,0),(0,lab.size)))
    def scale_gradient(st,det,y):
        read=det[0];rr=read["tube_radius"];dr=np.zeros(len(y))
        if rr>r and read["radius"]>=5*rr-2e-12:
            ii=np.array([read["radius_active_index"]]);sub=ring.subset(st,ii)
            W,D=pos.move(sub[0],sub[1][0],sub[2][0],y[:pos.size],True)
            dr[:pos.size]=(W[0,0]@D[0,0])/(5*np.linalg.norm(W[0,0]))
        return rr,dr
    def rows(st,y,geometry=None):
        rr,dr=(r,np.zeros(len(y))) if geometry is None else geometry
        W,Q,A,Z,j,D=field(st,y,True);q,a=st[1][0],st[2][0]
        # W and its shape columns are already differentiated in the old material (q,a) coordinates.
        # The base-coordinate Jacobian in gram_rows is consequently the identity.
        base_q=np.zeros_like(Q);base_a=np.zeros_like(A)
        base_q[0]=q;base_q[1]=1.;base_a[0]=a;base_a[2]=1.
        der=ring.physical.gram_rows(Z,metric,Q,A,base_q,base_a,D,lab.design(q,a,0),lab.design(q,a,1))
        k,N,dk,dn=ring.physical.curvature(W,D);res=[]
        for value,slopes in der:
            for sign in (-1,1):res.append((0,sign*value,sign*slopes))
        for i in (0,1):
            for sg in (-1,1):res.append((1,sg*rr*k[:,i]-1,zero(sg*rr*dk[:,i])+sg*k[:,i,None]*dr))
        sh=np.sum(W[0,:,:2]*N[:,:2],axis=1);hh=np.sum(N[:,:2]**2,axis=1);h=sh-rr*hh
        slope=np.einsum('ni,nij->nj',N[:,:2],D[0,:,:2])+np.einsum('ni,nij->nj',W[0,:,:2]-2*rr*N[:,:2],dn[:,:2])
        z=np.linalg.norm(W[0],axis=1)
        res.extend(((4,-h/rr,zero(-slope/rr)+(sh/rr**2)[:,None]*dr),
                    (5,z/.37-5,zero(np.einsum('ni,nij->nj',W[0],D[0])/z[:,None]/.37))))
        return res
    def contacts(st,y,det,geometry):
        rr,dr=geometry;allN=np.vstack((det[1][5],hard[1]));out=[]
        for hnum,hs in enumerate(det[2]):
            allids=np.unique(np.r_[hs['i']%hs['base'],hs['j']%hs['base']])
            ids=allids[allids<len(st[3])]
            if len(ids)==0:continue
            sub=ring.subset(st,ids);W,D=pos.move(sub[0],sub[1][0],sub[2][0],y[:pos.size],True);_,_,_,dn=ring.physical.curvature(W,D)
            h=dict(hs)
            for nm in ('i','j'):
                i=hs[nm]%hs['base'];loc=np.searchsorted(ids,i)
                h[nm]=np.where(i<len(st[3]),loc,len(ids))+(hs[nm]>=hs['base'])*(len(ids)+1)
            h['base']=len(ids)+1
            sourceN=allN[hs['i']%hs['base']]*np.where((hs['i']>=hs['base'])[:,None],np.array([1.,1.,-1.]),1.)
            radial=1.-hs['sign']*np.sum(sourceN*hs['ray'],axis=1)-h['depth']/rr
            out.append((2+hnum,h['depth']/rr,zero(ring.hit_columns(h,D,dn,rr)/rr)+(radial/rr)[:,None]*dr))
        return out
    def components(read):
        return np.maximum(0.,np.array([max(v['log_error'] for v in read),max(v['k']*v['tube_radius'] for v in read)-1,
            max(v['balls'][0]/v['tube_radius'] for v in read),max(v['balls'][1]/v['tube_radius'] for v in read),
            max(-v['horizontal']/v['tube_radius'] for v in read),max(v['radius'] for v in read)/.37-5]))
    base=[complete(i,st,c) for i,st in enumerate(sites)];initial=[v[0] for v in base]
    report['initial']=initial;emit('initial',initial);save()
    baseline_response=[initial[i]['response'] for i in range(2)]
    def all_components(read,extra=None):
        if extra is None:
            extra=[v.get('response',b) for v,b in zip(read,baseline_response)]
        return np.r_[components(read),max(0.,max(v['excess'] for v in extra)),max(v['area_error'] for v in extra),
                 max(v['capacity_area']['moment_max'] for v in extra),
                 max(v['angular_area']['largest_amplitude'] for v in extra),
                 max(max(abs(z[t]) for z in (v['rim_fluxes'][0], v['rim_fluxes'][-1]) for t in ('primal','dual')) for v in extra)]
    den=np.maximum(all_components(initial),[.12,.16,.045,.014,.04,.02,.015,.012,.004,.012,.014])
    rng=np.random.default_rng(197514)
    # Distinct geometric families share one dimensionless objective. The original true quantities
    # are also absolute acceptance guards, including physical geometry, labels and the metric.
    def grade(read):
        v=all_components(read)/den
        head=v.max();return float(head+np.log(np.sum(np.exp(4.5*(v-head))))/4.5+.055*v.sum())
    score=grade(initial)
    max0=np.zeros(pos.size);labscale=np.zeros(lab.size)
    for st,det in zip(sites,base):
        ids=np.unique(np.r_[choose(st,det,105),rng.choice(len(st[3]),2000,False)])
        for j in range(0,len(ids),110):
            ii=ids[j:j+110];q=st[1][0,ii];a=st[2][0,ii]
            _,D=pos.move(st[0][:,ii],q,a,c[:pos.size],True)
            H=cov.acceleration(D,metric,q);max0=np.maximum(max0,np.linalg.norm(H,axis=2).max(axis=(0,1)))
            rb,ab=lab.design(q,a,0),lab.design(q,a,1)
            labscale=np.maximum(labscale,np.r_[np.max(abs(rb[1:3]),axis=(0,1)),np.max(abs(ab[1:3]),axis=(0,1))])
    scale=np.r_[np.minimum(.003,.42/np.maximum(max0,1.)),np.minimum(.006,.024/np.maximum(labscale,1.))]
    scale[pos.global_size:pos.size]=np.minimum(.06,.65/np.maximum(max0[pos.global_size:],1.))
    # Derivative audit at active points uses a single nonzero variation in all five field groups.
    checks=ring.subset(sites[0],np.linspace(180,len(sites[0][3])-210,151,dtype=int))
    y=np.cos(np.arange(len(c))*.681+.27)*scale;eps=2e-5
    rw=rows(checks,c);wp,qp,ap,zp,_=field(checks,c+eps*y);wm,qm,am,zm,_=field(checks,c-eps*y)
    ep=maps.metric_read(zp,metric,qp[0])[1][1];em=maps.metric_read(zm,metric,qm[0])[1][1]
    fd=(np.log(ep)-np.log(em))/(2*eps)
    diag=dict(actual_log_eigen_change=float(abs(fd).max()),log_eigen_error=float(max(abs(fd[:,0]-rw[1][2]@y).max(),
         abs(fd[:,1]-rw[3][2]@y).max())),physical_position_change=float(abs((wp[0]-wm[0])/(2*eps)).max()),
         radial_label_change=float(abs((qp[0]-qm[0])/(2*eps)).max()),angular_label_change=float(abs((ap[0]-am[0])/(2*eps)).max()))
    report['derivative']=diag;emit('derivative',diag);save()
    # Audit the true spatial derivative of the entire matrix extremum and of area on one nonzero direction.
    base_rows,_=response_rows(fitting[0],c,chosen[0])
    plus,ps=response(fitting[0],c+eps*y,chosen[0]);minus,ms=response(fitting[0],c-eps*y,chosen[0])
    baseD=response(fitting[0],c,chosen[0])[1]
    low,vl,high,vh=fitting[0].extremes(baseD,*chosen[0])
    vectors=np.c_[vl[:,-4:],vh[:,:4]]
    dlow=(ps['low']-ms['low'])/(2*eps);dhigh=(ps['high']-ms['high'])/(2*eps)
    direct=np.r_[[a@dlow@a for a in vl[:,-4:].T],[-a@dhigh@a/e**2 for a,e in zip(vh[:,:4].T,high[:4])]]
    # The linear() routine stores the four greatest dual then the four least primal rays.
    ratio,angles,S,f=fitting[0].strongest_rotation(baseD)
    g=S@f
    direct=np.r_[direct,(f@dlow@f-ratio*(g@dhigh@g))/(2*np.sqrt(ratio))]
    audit=dict(response_error=float(abs(direct-base_rows[0][2]@y).max()),
          response_change=float(abs(direct).max()),area_derivative_error=float(abs((plus['finite_area']-minus['finite_area'])/(2*eps*target_area)-base_rows[1][2][0]@y)))
    moment_delta=(np.asarray(plus['capacity_area']['moment_residual'])-np.asarray(minus['capacity_area']['moment_residual']))/(2*eps)
    audit['capacitary_moment_derivative_error']=float(abs(moment_delta-base_rows[2][2][:len(moment_delta)]@y).max())
    audit['capacitary_moment_change']=float(abs(moment_delta).max())
    angular_delta=(np.asarray(plus['angular_area']['mixed_amplitudes']).ravel()-np.asarray(minus['angular_area']['mixed_amplitudes']).ravel())/(2*eps)
    audit['mixed_area_derivative_error']=float(abs(angular_delta-base_rows[3][2]@y).max())
    audit['mixed_area_direction_change']=float(abs(angular_delta).max())
    partners={v['pair']:v['partner'] for v in flux.reports(baseD)}
    fp=flux.reports(ps,partners);fm=flux.reports(ms,partners)
    vf=lambda x:np.array([abs(x[i][t]) for i in (0,-1) for t in ('primal','dual')])
    fdelta=(vf(fp)-vf(fm))/(2*eps)
    audit['fixed_partner_shoulder_flux_error']=float(abs(fdelta-base_rows[4][2]@y).max())
    audit['fixed_partner_shoulder_flux_change']=float(abs(fdelta).max())
    emit('response_derivative',audit);report['response_derivative']=audit;save()
    extra=[np.array([],int) for _ in sites];trust=.78;stale=0;seen=set()
    for step in range(op['continued_steps']):
        cells=[];work=[]
        for i,(st,v) in enumerate(zip(sites,base)):
            ix=np.unique(np.r_[choose(st,v,70),extra[i]])
            cells.append(ix);geometry=scale_gradient(st,v,c)
            for ix0 in np.array_split(ix,max(1,int(np.ceil(len(ix)/170)))):
                work.extend(rows(ring.subset(st,ix0),c,geometry))
            work.extend(contacts(st,c,v,geometry))
        group_reads=[]
        for form,tf in zip(fitting,chosen):
            rs,obj=response_rows(form,c,tf);work.extend(rs);group_reads.append(obj)
        measured=all_components([v[0] for v in base],group_reads);relative=measured/den
        prob=np.exp(4.5*(relative-relative.max()));weights=(prob/prob.sum()+.055)/den
        weights[4:6]=np.maximum(weights[4:6],[5.,9.])
        dx,ep=ring.physical.linear_step(work,trust*scale,weights,80)
        h=hashlib.sha256(c.tobytes()+dx.tobytes()).hexdigest()
        if h in seen:break
        seen.add(h)
        props=[]
        probe=[ring.subset(st,np.unique(np.r_[ids,rng.choice(len(st[3]),330,False)])) for st,ids in zip(sites,cells)]
        for amp in (1.,.5,.25,.10,.04,.016):
            y=c+amp*dx;bound=lab.global_bound(y[pos.size:])
            if bound>=.94:
                props.append(dict(amplitude=amp,gate='global coordinate derivative norm',value=bound));continue
            reps=[full(st,y) for st in probe];props.append(dict(amplitude=amp,probe=grade(reps),chart_bound=bound))
        valid=sorted([v for v in props if 'probe' in v],key=lambda v:v['probe'])[:2]
        oldscore=score;accept=None;trials=[];bad=[list() for _ in sites]
        for v in valid:
            amp=v['amplitude'];y=c+amp*dx;actual=[complete(i,st,y) for i,st in enumerate(sites)];R=[v[0] for v in actual]
            raw=all_components(R);cost=grade(R)
            # Each of the originally failed readings may move by at most 2.5 percent of its
            # previous absolute excess. Preserve the entire radius and horizontal margin gates.
            rejected=[]
            for i,key in enumerate(('metric','physical_curvature','inward_ball','outward_ball')):
                if raw[i]>den[i]*1.025:rejected.append(key)
            if raw[6]>den[6]*1.06:rejected.append('multimode_rim_energy')
            if raw[7]>den[7]*1.06:rejected.append('physical_area')
            if raw[8]>den[8]*1.06:rejected.append('physical_capacity_area_moments')
            if raw[9]>den[9]*1.06:rejected.append('angular_capacity_area_moments')
            if raw[10]>den[10]*1.04:rejected.append('lower_shoulder_capacity_flux')
            # Horizontal star support is a sufficient tube certificate and remains in the objective.
            # Every nonlinear position is charged with its own diameter-driven normal balls.
            if max(v['radius'] for v in R)>1.85:rejected.append('necessary_waist_diameter')
            if cost>=score-3e-7:rejected.append('joint_merit')
            trials.append(dict(amplitude=amp,read=R,score=cost,rejected_by=rejected))
            for j,(st,d) in enumerate(zip(sites,actual)):bad[j].extend(choose(st,d,53))
            if not rejected:
                c=y;base=actual;score=cost;accept=amp
                trust=min(2.5,trust*(1.26 if amp>=.5 else .85 if amp<=.1 else 1.))
                break
        for i in range(len(sites)):
            arr=np.unique(np.r_[extra[i],np.asarray(bad[i],int)]);extra[i]=arr if len(arr)<1140 else rng.choice(arr,1140,False)
        if accept is None:stale+=1;trust*=.51
        else:stale=0
        item=dict(index=step,id=h,old=oldscore,new=score,accepted=accept,trust=trust,epigraph=ep.tolist(),probe=props,full=trials)
        report['batches'].append(item)
        emit('batch',dict(index=step,accepted=accept,trust=trust,score=score,actual=[v[0] for v in base],
             rejected=[z['rejected_by'] for z in trials],physical_range=float(np.max(abs(c[:pos.size]))),
             material_range=float(np.max(abs(c[pos.size:])))))
        if accept is not None:
            report['checkpoint']=write('accepted-multimode-polar-physical-position-and-material-labels.npz',coef=c,step=step,objective=score)
        save()
        if stale>=4 or trust<.002:break
    report['definition']=write('complete-hadamard-polar-world-on-the-capacity-selected-metric.npz',coef=c,spatial_knots=pos.knots,
        label_knots=lab.knots,label_modes=op['new_label_modes'],spatial_modes=op['actual_mode_count'],
        parent_files=[v['name'] for v in op['last_surfaces']],parent_hashes=[v['sha256'] for v in op['last_surfaces']],
        old_clock_sha256=op['clock']['sha256'],clock_sha256=change['selected_definition']['sha256'],gate_height=[.5005,.516],
        global_position_count=pos.global_size,physical_centers=centers,physical_normals=direc,physical_widths=widths,reflections=reflect)
    for i,(st,det) in enumerate(zip(sites,base)):
        info,data,*_=det;W,Q,A,Z,ks,N,e,H=data
        outW=np.stack([maps.compose(W[:,:,j],st[1],st[2]) for j in range(3)],axis=2)
        fq=maps.compose(Q,st[1],st[2]);fa=maps.compose(A,st[1],st[2])
        info=dict(info)
        obj,sol=response(checking[i],c,chosen[i]);info['held_boundary_response']=obj
        info['held_phase_refit']=checking[i].fit_phase_modulus(sol,target_T)
        info['response_matrices']=write('mixed-physical-capacity-areas-and-two-rim-matrices-'+str(i)+'.npz',upper=sol['high'],lower=sol['low'],
            fixed_reference=checking[i].reference(target_T,0.),fitted_reference=checking[i].reference(*chosen[i]),
            actual_area=obj['finite_area'],target_area=target_area,terminal_angles=chosen[i],target_modulus=target_T,
            working_indices=checking[i].ids,physical_weights=sol['measure'],capacity_trial=sol['capacity_trial'],
            free_degree_one_angle=sol['angle'],free_angle_energy=sol['angle_energy'],actual_mixed_amplitudes=obj['angular_area']['mixed_amplitudes'],
            reference_levels=capacity_area.f,reference_weights=capacity_area.mass)
        newst=[Z,fq,fa,st[3],st[4]]
        # The material nodes moved. Recompute transport integrals from their new labels at both full mesh scales.
        g=net.Net(newst,metric,info['tube_radius'],(40,52)[i],(65,97)[i]);fr,tr,*_=g.metrics(g.work)
        info['frame_max']=float(fr.max());info['triple_max']=float(tr.max())
        info['object']=write('physical-hadamard-polar-annulus-and-both-registered-labels-'+str(i)+'.npz',material_six=Z,
            working_six=outW,working_x=st[3],working_u=st[4],material_x_jet=fq,material_u_jet=fa,actual_normal=N,
            principal_curvatures=ks,metric_eigenvalues=e,horizontal=H,definition=report['definition']['sha256'])
        report['held'].append(info);emit('held',info);save()
    emit('complete',dict(held=report['held'],definition=report['definition'],inner_ns=report['inner_ns']))

if __name__=='__main__':main()
