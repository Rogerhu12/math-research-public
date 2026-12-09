"""Fit every metric component in a boundary-normalized harmonic disk and load both rigid-motion signs."""
import hashlib
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import LinearConstraint, minimize
import r940_couple_true_rolling_geometry_to_the_material_independent_harmonic_disk_on_the_latest_double_lid as branch
import r940_test_true_harmonic_orbit_centroids_and_both_rigid_motion_signs_on_the_103rd_outward_movie as marks

disk, core, pair, free = branch.disk, branch.core, branch.pair, branch.free


def central_gradients(m):
    """Evaluate the inner harmonic extension and its orthonormal polar derivatives on the same quadrature."""
    radial = (np.polynomial.legendre.leggauss(16)[0]+1)/2
    k = np.arange(-24*m,24*m+1)
    j = (np.arange(2*m)[:,None]-2*np.arange(m)[None,:])%(2*m)
    tables = [[],[],[]]
    for u in radial:
        base = np.sinc(k/m)**2 * u**abs(k)
        for block, coeff in zip(tables,(base,base*abs(k)/(.02*u),base*(1j*k)/(.02*u))):
            sums = np.zeros(2*m,complex)
            np.add.at(sums,k%(2*m),coeff)
            block.append((2*np.fft.ifft(sums).real)[j])
    return tuple(np.concatenate(block) for block in tables)


def scatter_world(w,p,loads,cols):
    direction = [np.sum(col[:,cols]*loads) for col in w.columns(p)]
    soft = [np.sum(value[:,cols]*loads[ids,:,axis]) for ids,axis,value in w.soft]
    return np.r_[direction,soft]


def metric_load(F,inv,area_w,stress):
    tr = np.einsum('nij,nji->n',inv,stress)
    return 2*(area_w[:,None,None]*(.5*tr[:,None,None]*inv-inv@stress@inv))@F


def radial_fit(s,area,y,spans,curvature_ceiling):
    """Fit log density using Bernstein controls sufficient for a whole-interval Gaussian curvature bound."""
    knots = np.r_[[0.]*3,np.linspace(0.,1.,spans+1)**1.6,[1.]*3]
    basis = BSpline(knots,np.eye(len(knots)-4),3,extrapolate=False)
    x=np.clip(s,0.,1.)
    # The last cubic span has h=0 exactly.
    phi=basis(x)[:,:-4]
    rhs=phi.T@(area*y);ridge=1.e-12
    H=phi.T@(area[:,None]*phi)+ridge*np.eye(phi.shape[1])
    # On each span C(1+h) +/- 2(h'+s h'') are cubics; exp(h)>=1+h.
    u=np.arange(4)/3;v=1-u
    bern=np.stack((v**3,3*u*v**2,3*u*u*v,u**3),axis=1)
    edges=np.unique(knots)
    t=(edges[:-1,None]+np.diff(edges)[:,None]*u).ravel()
    A=basis(t)[:,:-4];K=2*(basis(t,1)[:,:-4]+t[:,None]*basis(t,2)[:,:-4])
    rows=np.concatenate([np.einsum('ij,sjk->sik',np.linalg.inv(bern),
              block.reshape(-1,4,phi.shape[1])).reshape(-1,phi.shape[1]) for block in
              (K-curvature_ceiling*A,-K-curvature_ceiling*A)])
    scale=np.maximum(1.,np.linalg.norm(rows,axis=1))
    bound=curvature_ceiling/scale;mat=rows/scale[:,None]
    factor=np.linalg.cholesky(H)
    z=np.linalg.solve(factor,rhs)
    # The feasible zero input is common to all physical states.
    C=np.linalg.solve(factor,mat.T).T
    row_norm=np.linalg.norm(C,axis=1);take=row_norm>1.e-12
    C=C[take]/row_norm[take,None];bound=bound[take]/row_norm[take]
    opt=minimize(lambda v:.5*np.dot(v-z,v-z),np.zeros(len(z)),
                 jac=lambda v:v-z,constraints=[LinearConstraint(C,-np.inf,bound)],
                 method='SLSQP',options={'ftol':5.e-13,'maxiter':600})
    vv=opt.x
    if not opt.success:
        import osqp
        from scipy.sparse import csc_matrix, eye
        solver=osqp.OSQP();solver.setup(P=eye(len(z),format='csc'),q=-z,A=csc_matrix(C),
            l=np.full(len(C),-np.inf),u=bound,eps_abs=2.e-10,eps_rel=2.e-10,
            polishing=True,verbose=False,max_iter=20000)
        ans=solver.solve()
        if ans.info.status_val not in (1,2):raise ArithmeticError('radial curvature constrained QP: '+ans.info.status)
        vv=ans.x
    c=np.linalg.solve(factor.T,vv)
    ratio=float(np.max(rows@c)/curvature_ceiling)
    if ratio>=1-2.e-10:c*=min(1.,(1-2.e-10)/ratio)
    co=np.r_[c,np.zeros(4)];ss=basis(x)@co
    ds=(basis(x,1)@co)*((s>=0)&(s<=1))
    test=np.linspace(0,1,4097)
    kval=-2*np.exp(-(basis(test)@co))*(basis(test,1)@co+test*(basis(test,2)@co))
    ratio_ref=1+test*(basis(test,1)@co)
    diagnostics=dict(target_curvature_sample=[float(kval.min()),float(kval.max())],
        rotating_reference_radial_speed_sample=[float(ratio_ref.min()),float(ratio_ref.max())],
        target_bernstein_slack=float(curvature_ceiling-np.max(rows@c)),target_qp_method=('SLSQP' if opt.success else 'OSQP'),
        target_log_density_controls=[float(co.min()),float(co.max())])
    return ss,ds,co,float(2*ridge*np.dot(c,c)),diagnostics


def witness_nodes(inv,x,force):
    """Transpose interpolation of real and imaginary harmonic coordinates at arbitrary material marks."""
    m=inv.m
    out=np.zeros(inv.trace.size,complex)
    r=abs(x);t=np.angle(x)%(2*np.pi)
    outer=np.flatnonzero(r>=.02)
    if len(outer):
        k=np.clip(np.searchsorted(inv.rad,r[outer],side='right')-1,0,len(inv.rad)-2)
        u=(r[outer]-inv.rad[k])/(inv.rad[k+1]-inv.rad[k])
        d=t[outer]/inv.h;j=np.floor(d).astype(int)%m;y=d-np.floor(d)
        for index,b in ((k*m+j,(1-u)*(1-y)),(k*m+(j+1)%m,(1-u)*y),
                        ((k+1)*m+j,u*(1-y)),((k+1)*m+(j+1)%m,u*y)):
            np.add.at(out,index,b*force[outer])
    for i in np.flatnonzero(r<.02):
        k=inv.k
        coeff=np.sinc(k/m)**2*(r[i]/.02)**abs(k)*np.exp(1j*k*t[i])
        sums=np.zeros(m,complex);np.add.at(sums,k%m,coeff)
        out[:m]+=force[i]*np.fft.fft(sums).real/m
    return out



def full_marks(mesh,N,m,v,ref,p,co,base,cfg,need_grad,frozen):
    inverse=marks.Inverse(mesh,N,m,v)
    counts=48
    rings=np.r_[np.geomspace(.0005,.10,7),np.linspace(.15,.965,12)]
    ang=2*np.pi*np.arange(counts)/counts
    z=(rings[:,None]*np.exp(1j*ang)).ravel()
    if cfg.get("robust_mark_inverse"):
        from r940_vary_the_true_single_moving_cap_over_its_stationary_shell_at_the_fixed_thick_high_excess_metric import inverse_marks
        x,error=inverse_marks(inverse,z)
    else:x,error=inverse(z)
    w=branch.state(ref,cfg,base,np.maximum(abs(x),1.e-13),np.angle(x))
    jets=w.evaluate(p,co)
    pos=jets[:,0]
    first,second=20,28
    roll=np.arange(len(x)).reshape(-1,counts)
    i1=np.roll(roll,-first,axis=1).ravel();i2=np.roll(roll,-second,axis=1).ravel()
    phase1=2*np.pi*first/counts;phase2=2*np.pi*second/counts
    terminal1=marks.compensate(pos[i1],phase1)
    terminal2=marks.mirror(marks.compensate(pos[i2],phase2))
    # The equatorial shell is a stationary part of this assembled surface.
    _,_,A=pair.fixedside(48)
    a=2*np.pi*np.arange(24)/24
    anchors=np.stack((A*np.cos(a),np.full(len(a),-.405),A*np.sin(a)),axis=1)
    X=np.vstack((pos,marks.mirror(pos),anchors))
    Y=np.vstack((terminal1,terminal2,anchors))
    seeds=np.r_[np.arange(0,len(x),43),len(x)+np.arange(0,len(x),43),2*len(x)+np.arange(0,len(a),3)]
    choices=[];responses=[]
    for k,sign in enumerate((1,-1)):
        if frozen is None:
            _,ids,weight=marks.lower(X,Y,sign,seeds)
        else:
            ids,weight=frozen[k]
        tau=cfg.get('signed_quaternion_smoothing',0.)
        if tau:
            from r940_smooth_both_signed_rigid_motion_lower_bounds_by_quaternion_log_trace_exp import signed_lower
            d,gx,gy,_=signed_lower(X,Y,ids,weight,sign,tau,need_grad)
        else:
            val,R,b=marks.align(X,Y,ids,weight,sign);d=np.sqrt(val)
            if need_grad:
                err=X[ids]@R+b-Y[ids]
                f=weight[:,None]*err/d
                gx=np.zeros_like(X);gy=np.zeros_like(Y)
                gx[ids]=f@R.T;gy[ids]=-f
        choices.append((ids,weight))
        if not need_grad:
            responses.append((float(d),None,None));continue
        refl=np.array([1.,-1.,1.])
        n=len(x);load=gx[:n]+gx[n:2*n]*refl
        np.add.at(load,i1,marks.compensate(gy[:n],-phase1))
        np.add.at(load,i2,marks.compensate(gy[n:2*n]*refl,-phase2))
        direct=scatter_world(w,p,load[:,None,:],slice(0,1))
        # Moving source coordinates at fixed harmonic targets.
        _,ux,uy=inverse.at(x)
        cs=np.cos(np.angle(x));sn=np.sin(np.angle(x))
        ur=cs*ux+sn*uy;ut=abs(x)*(-sn*ux+cs*uy)
        det=(ur.conj()*ut).imag
        if np.any(det<=1.e-12):raise ArithmeticError('nonpositive harmonic inverse at loaded marks')
        fr=(jets[:,1]*load).sum(axis=1);ft=(jets[:,2]*load).sum(axis=1)
        forc=(-ut.imag*fr+ur.imag*ft+1j*(ut.real*fr-ur.real*ft))/det
        responses.append((float(d),direct,witness_nodes(inverse,x,forc)))
    return responses,choices,float(error)


def evaluate(mesh,N,m,inner,w,central,p,co,cfg,gradient,weights=None,marker_price=None,fixed_density=None,solution_capture=None,orbit_price=None):
    r,theta,quad,vid,B,DB=mesh
    F=w.evaluate(p,co)[:,1:3]
    def reduced(area,inv,factor,v,U,grad):
        if solution_capture is not None:solution_capture['v']=v.copy()
        aw=area*quad
        C0,Cr,Ct=central
        _,_,uc0,wi=inner
        e=uc0/abs(uc0)
        u=np.r_[U,uc0+C0@v[:m]]
        gu=np.vstack((grad,np.stack((e+Cr@v[:m],1j*e+Ct@v[:m]),axis=1)))
        transformed=cfg.get('_fixed_commuting_registration')
        original_jac=(gu[:,0].conj()*gu[:,1]).imag
        if transformed is not None:
            u,gu,chart_adjoint=transformed.apply(u,gu)
        C=(gu[:,:,None]*gu[:,None,:].conj()).real
        A=np.concatenate((inv,np.broadcast_to(np.eye(2),(len(wi),2,2))))
        weights_area=np.r_[aw,wi];total=weights_area.sum();wn=weights_area/total
        AC=A@C
        t=AC.trace(axis1=1,axis2=2)
        det=np.linalg.det(AC)
        disc=np.sqrt(np.maximum(0.,t*t-4*det));hi=(t+disc)/2;lo=det/hi
        sign,jac=np.sign((gu[:,0].conj()*gu[:,1]).imag),((gu[:,0].conj()*gu[:,1]).imag)
        if np.min(lo)<=1.e-12:raise ArithmeticError('singular harmonic Gram')
        hi_log=np.log(hi);lo_log=np.log(lo)
        if fixed_density is None:
            h,dr,coeff,reg,diag=radial_fit(abs(u)**2,wn,-.5*(hi_log+lo_log),
                                           cfg['radial_metric_spans'],cfg['curvature_ceiling'])
        else:
            h,dr=fixed_density.value(abs(u)**2);coeff=np.array([h.min(),h.max()]);reg=0.
            diag={'analytic_rotating_center_density':fixed_density.center}
        val=(h+hi_log)**2+(h+lo_log)**2;norm2=float(wn@val)
        large=np.exp(h)*hi;small=np.exp(h)*lo
        if sign.min()<=0:raise ArithmeticError('folded harmonic quadrature')
        rep=dict(merit=norm2+reg,rms=np.sqrt(max(0.,norm2)),
                 common_retained_density_bounds=np.exp([coeff.min(),coeff.max()]).tolist(),**diag,
                 actual_world_over_target_sup=float(max((1/small-1).max(),(1-1/large).max())),
                 target_over_world_sup=float(max((large-1).max(),(1-small).max())),
                 area=float(total),quadrature=len(wn),least_harmonic_jac_coordinate=float(original_jac.min()))
        if transformed is not None:
            rep['least_composed_jacobian']=float(jac.min())
            rep['global_radial_map_derivative_lower']=float(transformed.minimum)
            rep['fixed_material_map_sha256']=transformed.sha256
        mk,choices,inverse_error=(marker_price or full_marks)(mesh,N,m,v,w.ref,p,co,w.stored_base,cfg,gradient,weights)
        rep['true_signed_mark_witness']=[a[0] for a in mk];rep['inverse_error']=inverse_error
        polar=None
        if cfg.get('flat_polar_trace_weight',0.):
            if fixed_density is None:raise ValueError('fixed reference center density required')
            from r940_enforce_the_entire_true_flat_polar_component_in_the_normalized_harmonic_clock import polar_trace
            polar=polar_trace(v,m,fixed_density.center,cfg,gradient)
            rep['flat_polar_component']=polar[1]
            rep['merit']+=polar[0]
        orbit=None
        if orbit_price is not None:
            orbit=orbit_price(mesh,N,m,v,w.ref,p,co,w.stored_base,cfg,gradient)
            rep['registered_orbit']=orbit[1]
            rep['merit']+=cfg['orbit_weight']*orbit[0]**2
        if not gradient:return rep,choices,coeff
        slope=np.divide(hi_log-lo_log,disc,out=2/t.copy(),where=disc>1.e-10*t)
        identity=np.eye(2)[None,:,:]
        log=(h+.5*(hi_log+lo_log))[:,None,None]*identity+slope[:,None,None]*(AC-.5*t[:,None,None]*identity)
        gmat=2*log@np.linalg.inv(C)
        gu_force=wn[:,None]*2*(gmat@gu[:,:,None])[:,:,0]
        u_force=wn*2*u*dr*(2*(2*h+hi_log+lo_log))
        if transformed is not None:
            u_force,gu_force=chart_adjoint(u_force,gu_force)
        n=len(r)
        nodal=disk.scatter(vid,u_force[:n,None]*B+np.einsum('nka,na->nk',DB,gu_force[:n]),N)
        nodal[:m]+=C0.T@u_force[n:]+Cr.T@gu_force[n:,0]+Ct.T@gu_force[n:,1]
        if polar is not None:nodal[:m]+=polar[2]
        # Variation of A=sqrt(det G) G^-1 in the Dirichlet equation for U.
        def adj_force(src):
            zz=np.r_[disk.solve_complex(factor,src[:-m]),np.zeros(m)]
            zg=np.einsum('nka,nk->na',DB,zz[vid])
            prod=(grad[:,:,None]*zg[:,None,:].conj()).real
            return metric_load(F,inv,aw,-(prod+prod.transpose(0,2,1))/2)
        load=(2*wn[:n,None,None]*(-2*log[:n]@inv+.5*(val[:n]-norm2)[:,None,None]*inv))@F
        deriv=scatter_world(w,p,load+adj_force(nodal),slice(1,3))
        if orbit is not None:
            deriv+=2*cfg['orbit_weight']*orbit[0]*(orbit[2]+scatter_world(w,p,adj_force(orbit[3]),slice(1,3)))
        signed=[(d,direct+scatter_world(w,p,adj_force(src),slice(1,3))) for d,direct,src in mk]
        return rep,choices,coeff,deriv,signed
    return disk.functional(mesh,N,m,inner,F,False,solved_callback=reduced)



def main():
    cp,rp,src,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
    cfg=json.loads(cp.read_text());digest=hashlib.sha256(src.read_bytes()).hexdigest()
    if digest!=cfg['world_sha']:raise ValueError('physical predecessor')
    raw=np.load(src);p=raw['pose'].copy();co=raw['coefficients'].copy();base=raw['base_coefficients']
    ref=disk.FastProfile(rp,cfg['reference_parameters'])
    side=pair.fixedside(240);dirs=pair.directions(cfg['cube'])
    def geometry(grids):
        parts=[ref.bank(*spec) for spec in grids]
        parts.append((np.array([182/256,23/64,39/64,39/64]),np.pi*np.array([1.,1.,6/32,54/32])))
        r,t=(np.concatenate(z) for z in zip(*parts))
        return branch.state(ref,cfg,base,r,t)
    def tensor(grid):
        n,m=grid
        mesh,N=disk.polar_mesh(ref,n,m)
        return mesh,N,m,disk.inner_disk(m),branch.state(ref,cfg,base,*mesh[:2]),central_gradients(m)
    bank=geometry(cfg['geometry_banks']);hf=tensor(cfg['training_mesh'])
    keep=[set(range(len(bank.r)-4,len(bank.r))) for _ in range(4)]
    truth=bank.evaluate(p,co)
    met,g=branch.geom(bank,truth,p,dirs,side,cfg)
    trust=cfg['physical_trust'];hist=[];tic=time.monotonic()
    def ratios(h,g):
        return np.array(h['true_signed_mark_witness'])/g['diameter']
    def value(h,g):
        return cfg['geometry_weight']*g['defect']+np.sqrt(h['merit'])+cfg['harmonic_macro_weight']*max(0.,cfg['harmonic_macro_target']-ratios(h,g).min())
    def save(h,c,active,independent=False):
        np.savez_compressed(out/'actual-complete-harmonic-gram-and-both-motions.npz',
            pose=p,coefficients=co,base_coefficients=base,radial_log_density=c,radial_knots=np.r_[[0.]*3,np.linspace(0.,1.,cfg['radial_metric_spans']+1)**1.6,[1.]*3],
            selected_plus=active[0][0],weights_plus=active[0][1],selected_minus=active[1][0],weights_minus=active[1][1],
            predecessor=digest,history=json.dumps(hist),geometry=json.dumps(g),harmonic=json.dumps(h),
            independent=independent)
    for step in range(cfg['max_steps']):
        if time.monotonic()-tic>cfg['direction_seconds']:break
        try:
            h,chosen,c,dh,marks_grad=evaluate(*hf,p,co,cfg,True)
        except ArithmeticError as err:
            if step or cfg['training_mesh']==cfg['independent_mesh']:raise
            print('REFINE_HARMONIC_PARENT_GRID',str(err),cfg['independent_mesh'],flush=True)
            del hf
            hf=tensor(cfg['independent_mesh'])
            h,chosen,c,dh,marks_grad=evaluate(*hf,p,co,cfg,True)
        price=value(h,g)
        if step==0:
            print('ACTUAL_PARENT_COMPLETE_HARMONIC_GRAM',digest,json.dumps(g),json.dumps(h),'ratios',ratios(h,g),flush=True)
            # A single signed finite difference tests all three physical responses on exactly these weights.
            d=dh/max(np.max(abs(dh)),1.e-12)
            sample=[]
            for a in (-3.e-7,3.e-7):
                v=evaluate(*hf,p+a*d[:5],co+a*d[5:],cfg,False,chosen)[0]
                sample.append(np.r_[v['merit'],v['true_signed_mark_witness']])
            pred=np.r_[dh@d,[grad@d for _,grad in marks_grad]]
            print('THREE_PHYSICAL_RESPONSES',pred,'fixed_weight_difference',(sample[1]-sample[0])/6.e-7,flush=True)
            save(h,c,chosen)
        dx,msg=branch.proposal(bank,truth,p,co,met,g,h,dh,side,dirs,cfg,keep,trust,None,mark_supports=marks_grad)
        if dx is None:
            print('FULL_TENSOR_DIRECTION_STATUS',msg,flush=True);break
        accepted=False
        for it in range(13):
            a=.63**it;pp=p+a*dx[:5];cc=co+a*dx[5:]
            if min(pp[:2])<.1:continue
            j=bank.evaluate(pp,cc);gm,gg=branch.geom(bank,j,pp,dirs,side,cfg)
            vv=core.calc_values(gm,gg['radius'])
            for k in (2,3):keep[k].update(map(int,np.argpartition(vv[:,k],-32)[-32:]))
            if gg['rank']<.04 or gg['height_floor']<=-.40 or cfg['geometry_weight']*gg['defect']>=price:continue
            try:hh,ch,metric=evaluate(*hf,pp,cc,cfg,False,chosen)
            except ArithmeticError:continue
            if ratios(hh,gg).min()+2.e-7<min(.3001,ratios(h,g).min()):continue
            if hh['actual_world_over_target_sup']>1.02*h['actual_world_over_target_sup']+.002:continue
            if value(hh,gg)>=price-4.e-8:continue
            p,co,g,met,truth=pp,cc,gg,gm,j
            hist.append(dict(factor=a,geometry=g,chart=hh,ratios=ratios(hh,g).tolist(),trust=trust))
            print('REAL_COMPLETE_TENSOR_AND_MARK_STEP',len(hist),json.dumps(hist[-1]),flush=True)
            save(hh,metric,ch);trust=min(cfg['physical_trust'],trust*(1.16 if a>.3 else .8))
            accepted=True;break
        if not accepted:
            trust*=.43
            if trust<.00012:break
    del bank,met,truth,hf
    fine=geometry(cfg['independent_banks']);j=fine.evaluate(p,co)
    _,g=branch.geom(fine,j,p,dirs,pair.fixedside(320),cfg)
    del fine,j
    hi=tensor(cfg['independent_mesh'])
    h,chosen,c=evaluate(*hi,p,co,cfg,False)
    print('INDEPENDENT_COMPLETE_TENSOR_AND_MARKS',len(hist),json.dumps(g),json.dumps(h),'ratios',ratios(h,g),flush=True)
    save(h,c,chosen,True)

if __name__=='__main__':
    main()
