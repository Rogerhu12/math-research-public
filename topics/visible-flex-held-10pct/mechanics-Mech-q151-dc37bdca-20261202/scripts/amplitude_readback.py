"""Stream fixed Ritz shapes on original q151 spans; never reoptimize a state.

The same natural A metric, chart normals and Koiter material are used. Every
source shoulder knot is additionally searched with zero integration weight.
"""
import json,time
from pathlib import Path
import numpy as np
from q151_geometry import Q151Geometry
from amplitude_native_quadrature import NativeQuadrature
from koiter import forms,contraction,vector,eig_generalized,surface_fields

def _sha(path):
    import hashlib
    with Path(path).open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def _metrics(natural,current,weights,h):
    # Input order: [point,jet,Cartesian]. Fix chart orientation for all states.
    p0,u0,r0,s0,t0=natural[:,1:].transpose(1,0,2)
    cross0=np.cross(p0,u0);jac0=np.sqrt(np.einsum('ij,ij->i',cross0,cross0))
    n0=cross0/jac0[:,None]
    dot=lambda a,b:np.einsum('ij,ij->i',a,b)
    a0=np.array([dot(p0,p0),dot(u0,u0),dot(p0,u0)]).T
    b0=np.array([dot(n0,r0),dot(n0,t0),dot(n0,s0)]).T
    p,u,r,s,t=current[:,1:].transpose(1,0,2)
    cr=np.cross(p,u);jac=np.sqrt(dot(cr,cr));normal=cr/jac[:,None]
    aa=np.array([dot(p,p),dot(u,u),dot(p,u)]).T
    bb=np.array([dot(normal,r),dot(normal,t),dot(normal,s)]).T
    def matrix(v):
        x=np.empty((len(v),2,2))
        x[:,0,0]=v[:,0];x[:,1,1]=v[:,1];x[:,0,1]=x[:,1,0]=v[:,2]
        return x
    a0m=matrix(a0)
    strain=(aa-a0)/2;bend=bb-b0
    energies={};fy=None
    if weights is not None:
        k=contraction(a0m,.38);w=weights*jac0
        cm=1300*h/(2*(1-.38**2));cb=1300*h**3/(24*(1-.38**2))
        sm=cm*w[:,None]*np.einsum('nij,nj->ni',k,strain)
        sb=cb*w[:,None]*np.einsum('nij,nj->ni',k,bend)
        um=float(np.sum(sm*strain));ub=float(np.sum(sb*bend))
        sm*=2;sb*=2
        gn=sb[:,:1]*r+sb[:,1:2]*t+sb[:,2:]*s
        gc=(gn-dot(gn,normal)[:,None]*normal)/jac[:,None]
        fy=np.stack([sm[:,:1]*p+.5*sm[:,2:]*u+np.cross(u,gc),
                     sm[:,1:2]*u+.5*sm[:,2:]*p+np.cross(gc,p),
                     sb[:,:1]*normal,sb[:,2:]*normal,sb[:,1:2]*normal],axis=1)
        energies=dict(U_J=(um+ub)/1000,Um_J=um/1000,Ub_J=ub/1000)
    orient=np.where(dot(natural[:,0],n0)>=0,1.,-1.)
    eps=eig_generalized(matrix(strain),a0m)
    fields=[('mid',eps)]
    for label,sign in [('outer',-1.),('inner',1.)]:
        fields.append((label,eig_generalized(matrix(strain+sign*.5*h*orient[:,None]*bend),a0m)))
    record=dict(energies,min_area_ratio=float(np.min(jac/jac0)))
    for label,ep in fields:
        stress=1300/(1-.38**2)*(ep+.38*ep[:,::-1])
        vm=np.sqrt(stress[:,0]**2-stress[:,0]*stress[:,1]+stress[:,1]**2)
        record.update({label+'_min_pct':float(ep.min()*100),label+'_max_pct':float(ep.max()*100),
                       label+'_peak_pct':float(np.max(np.abs(ep))*100),label+'_vm_MPa':float(vm.max())})
    return record,fy

class _Registration:
    """Online material-area-weighted moments of B and delta=X-B (row vectors)."""

    def __init__(self):
        self.weight = 0.
        self.blocks = 0
        self.mean_b = np.zeros(3)
        self.mean_delta = np.zeros(3)
        self.bb = np.zeros((3,3))
        self.bd = np.zeros((3,3))
        self.dd = 0.

    def update(self, b, delta, weights):
        w = float(weights.sum())
        if w == 0:
            return
        bmean = weights@b / w
        dmean = weights@delta / w
        bc,dc = b-bmean, delta-dmean
        total = self.weight+w
        correction = self.weight*w/total
        db,dd = bmean-self.mean_b, dmean-self.mean_delta
        weighted_b = weights[:,None]*bc
        self.bb += weighted_b.T@bc + correction*np.outer(db,db)
        self.bd += weighted_b.T@dc + correction*np.outer(db,dd)
        self.dd += float(np.einsum('n,ni,ni->',weights,dc,dc)) + correction*float(dd@dd)
        self.mean_b += (w/total)*db
        self.mean_delta += (w/total)*dd
        self.weight = total
        self.blocks += 1

    def result(self):
        if self.weight <= 0:
            raise ValueError('registration has zero natural area')
        # C = B_centered.T W X_centered. B @ R + translation approximates X.
        left,_,right = np.linalg.svd(self.bb+self.bd)
        sign = 1. if np.linalg.det(left@right)>0 else -1.
        left[:,-1] *= sign
        rot = left@right
        dr = rot-np.eye(3)
        quadratic = float(np.sum(dr*(self.bb@dr)))
        mixed = 2*float(np.sum(dr*self.bd))
        error = self.dd+quadratic-mixed
        scale = self.dd+abs(quadratic)+abs(mixed)
        # The delta form avoids subtracting absolute coordinate energies when
        # X nearly equals B. Large rotations may still cause cancellation.
        roundoff = 128*max(1,self.blocks)*np.finfo(float).eps*scale
        if error < -roundoff:
            raise ArithmeticError('negative registered squared distance beyond roundoff')
        return dict(B_registered_rms_mm=float(np.sqrt(max(0.,error)/self.weight)),
                    B_rms_roundoff_scale_mm=float(np.sqrt(roundoff/self.weight)),
                    B_unregistered_rms_mm=float(np.sqrt(max(0.,self.dd/self.weight)+self.mean_delta@self.mean_delta)),
                    B_alignment_rotation_det=float(np.linalg.det(rot)),
                    B_registration_area_A_mm2=self.weight)


class _ReferenceSpaces:
    """Reuse the six-gauge reference factor and one orientation factor at a time."""

    def __init__(self,model):
        from amplitude_orientation import EqualitySystem
        self.model = model
        self.free = EqualitySystem(model,model.G)
        self.alpha_key = None
        self.ray = None
        self.compliance = None

    def orientation(self,alpha,direction,angular):
        from amplitude_orientation import EqualitySystem
        key = alpha % 180.
        if self.alpha_key!=key:
            self.ray = EqualitySystem(self.model,np.vstack((self.model.G,angular@self.model.A)))
            radial = self.ray.project(direction@self.model.A)
            self.compliance = float(radial@self.ray.tangent_solve(self.ray.reference,radial))
            if not np.isfinite(self.compliance) or self.compliance<=0.:
                raise ArithmeticError('singular reference compliance on the orientation ray')
            self.alpha_key = key
        return self.ray,self.compliance


def _read_control(model, x, g, multipliers, fixed_residual, control, tolerance, spaces=None):
    spaces = _ReferenceSpaces(model) if spaces is None else spaces
    free_dual = spaces.free.residual(g)[0]
    values = dict(gauge_only_dual_residual=float(free_dual),
                  gauge_only_stationary_at_tolerance=bool(free_dual<=tolerance),
                  gauge_only_stationarity_tolerance=tolerance)
    if control is None:
        return values
    alpha = float(control['alpha_deg'])
    theta = np.deg2rad(2*alpha)
    direction = np.array([np.cos(theta),np.sin(theta)])
    angular = np.array([-direction[1],direction[0]])
    moment = model.q0+model.A@x
    c = float(direction@moment)
    s = float(angular@moment)
    force = float(direction@multipliers[-2:])
    values.update(control_kind=control['kind'],control_alpha_deg=alpha,
                  control_C_mm=c,control_S_mm=s,radial_force_N=force,
                  torque_Nmm=float(2*c*(angular@multipliers[-2:])))
    if control['kind']=='fixed':
        return values
    if control['kind']!='orientation' or not isinstance(control.get('active_zero'),(bool,np.bool_)):
        raise ValueError('orientation controls require a boolean active_zero flag')
    # At the endpoint use the fixed section plus the one-sided radial force.
    ray,compliance = spaces.orientation(alpha,direction,angular)
    force_tol = tolerance/np.sqrt(compliance)
    active = bool(control['active_zero'])
    if active:
        dual = float(fixed_residual)
        angular_reaction = float(angular@multipliers[-2:])
    else:
        dual, free_step = ray.residual(g)
        # Border equations use row-normalized constraints. Remove H0*z before
        # reading the one physical angular reaction on the seven-row ray.
        reaction = g - model.reference_hessian@free_step
        normalized_multipliers = ray.corrector.T@reaction
        angular_reaction = float(normalized_multipliers[-1]/ray.norms[-1])
    values.update(angular_reaction_N=angular_reaction,
                  torque_Nmm=float(2*c*angular_reaction),
                  torque_scope=('fixed zero-amplitude endpoint' if active else 'orientation ray KKT'))
    # The boundary tolerance is the activation distance in OrientationShell.
    feasible = abs(s)<=1.e-10 and (abs(c)<=1.e-10 if active else c>=-1.e-10)
    complementarity_ok = force>=-force_tol if active else True
    violation = max(0.,-force)*np.sqrt(compliance) if active else 0.
    values.update(active_zero=active, orientation_dual_residual=dual,
                  orientation_kkt_dual_residual=float(np.hypot(dual,violation)),
                  radial_compliance_mm_per_N=compliance,radial_force_tolerance_N=float(force_tol),
                  complementarity_pass=bool(complementarity_ok),ray_feasible=bool(feasible),
                  orientation_kkt_pass=bool(dual<=tolerance and feasible and complementarity_ok))
    return values


def readback_many(model,states,cache,order=4,n_angle=256,checkpoint=None,controls=None,tolerance=2e-5,return_gradients=False,
                  quadrature_config=None,peak_search=True):
    start=time.time();geo=Q151Geometry.from_cache(Path(cache))
    plan=NativeQuadrature(geo,order,n_angle,quadrature_config)
    grid_meta=plan.metadata()
    records=[dict(U_J=0.,Um_J=0.,Ub_J=0.,min_area_ratio=float('inf')) for _ in states]
    gradients=[np.zeros(model.n) for _ in states]
    controls = [None]*len(states) if controls is None else list(controls)
    if len(controls)!=len(states):
        raise ValueError('supply exactly one control description per readback state')
    if not np.isfinite(tolerance) or tolerance<=0:
        raise ValueError('stationarity tolerance must be positive')
    reference_b = model.seed(0.,0.)
    registration = [_Registration() for _ in states]
    def merge(dest, fields):
        for key,val in fields.items():
            if key in ('U_J','Um_J','Ub_J'):
                dest[key]+=val
            elif key=='min_area_ratio' or key.endswith('_min_pct'):
                dest[key]=min(dest.get(key,float('inf')),val)
            else:
                dest[key]=max(dest.get(key,-float('inf')),val)

    for side in (1,-1):
        for chart in ('shoulder','cap'):
            qs,ws,u,wu=plan.integration(chart,side)
            legacy=quadrature_config is None
            if legacy and peak_search:
                # Reproduce legacy mixed positive/zero rows and chunk order.
                expanded,_=plan.peak_search(chart,side)
                ws=np.r_[ws,np.zeros(len(expanded)-len(qs))]
                qs=expanded
            passes=[('integration',qs,ws,u)]
            if peak_search and not legacy:
                qpeak,upeak=plan.peak_search(chart,side)
                passes.append(('extrema',qpeak,None,upeak))
            for kind,samples,radial_weights,angles in passes:
                batch=24 if legacy else max(1,min(24,4096//len(angles)))
                for begin in range(0,len(samples),batch):
                    q=samples[begin:begin+batch]
                    natural,mats=model.evaluation_design(chart,side,q,angles)
                    natural=natural.reshape(-1,6,3)
                    weights=None
                    if kind=='integration':
                        w=radial_weights[begin:begin+batch]
                        weights=(np.repeat(w,len(angles))*2*np.pi/len(angles)
                                 if legacy else np.multiply.outer(w,wu).ravel())
                        area_a=weights*np.linalg.norm(np.cross(natural[:,1],natural[:,2]),axis=1)
                        bpos=natural[:,0]+(mats[0]@reference_b).reshape(-1,3)
                    for index,x in enumerate(states):
                        current=natural+np.stack([(mat@x).reshape(-1,3) for mat in mats],axis=1)
                        fields,fy=_metrics(natural,current,weights,model.h_mm)
                        merge(records[index],fields)
                        if kind=='integration':
                            registration[index].update(bpos,current[:,0]-bpos,area_a)
                            for k in range(5):
                                gradients[index]+=mats[k+1].T@fy[:,k].ravel()
                    if begin%(20*batch)==0:
                        print(json.dumps(dict(event='native_readback',pass_kind=kind,side=side,chart=chart,
                                              completed=begin,total=len(samples),states=len(states),
                                              elapsed_s=time.time()-start)),flush=True)
            if checkpoint:
                Path(checkpoint).write_text(json.dumps(dict(status='incomplete',completed_side=side,
                    completed_chart=chart,states=len(states),elapsed_s=time.time()-start))+'\n')
    spaces = _ReferenceSpaces(model)
    # Group common angles for the two traversals; retain original record order.
    indices = sorted(range(len(records)),key=lambda i: float((controls[i] or {}).get('alpha_deg',0.))%180.)
    for i in indices:
        r,g,x,reg,ctrl = records[i],gradients[i],states[i],registration[i],controls[i]
        residual,multipliers=model._residual(g)
        r.update(reg.result())
        r.update(_read_control(model,x,g,multipliers,residual,ctrl,tolerance,spaces))
        r.update(face_peak_pct=max(r['outer_peak_pct'],r['inner_peak_pct']),
            face_vm_MPa=max(r['outer_vm_MPa'],r['inner_vm_MPa']),
            projected_gradient_dual_norm=float(residual),
            dU_dqx_N=float(multipliers[-2]),dU_dqy_N=float(multipliers[-1]),
            native_gauss_order=order,n_angle=len(plan.u),
            native_quadrature_identity=grid_meta['integration_sha256'],
            native_peak_grid_identity=grid_meta['peak_rule_sha256'] if peak_search else None,
            native_peak_search_performed=bool(peak_search),native_quadrature=grid_meta,
            max_strain_scope=('integration points and independent extrema grid' if peak_search
                              else 'positive quadrature points only; no separate extrema search'),
            status='completed_independent_readback',
            source_script_sha256=_sha(__file__))
    if checkpoint:
        Path(checkpoint).write_text(json.dumps(dict(status='complete',states=len(states),
            native_gauss_order=order,n_angle=len(plan.u),native_quadrature_identity=grid_meta['integration_sha256'],
            native_peak_search_performed=bool(peak_search),elapsed_s=time.time()-start))+'\n')
    return (records,gradients) if return_gradients else records
