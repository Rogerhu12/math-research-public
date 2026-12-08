"""Continue a returned smooth physical torus against its single frozen metric."""
import json,time
from functools import lru_cache
import numpy as np
from scipy.spatial.distance import pdist
import r940_move_the_returned_physical_torus_and_its_material_registration_with_actual_free_fiber_tensor_loads_and_full_rolling_constraints as base
import r940_contract_the_full_registered_torus_gram_to_one_frozen_smooth_metric_at_moving_material_contacts as lift
import r940_realize_a_prescribed_finite_metric_contraction_at_torus_points_with_an_explicit_degree_one_material_diffeomorphism as material_contact
import r940_form_a_degree_one_material_registration_from_all_time_and_space_components_of_the_frozen_torus_metric_stress as flux
import r940_evaluate_the_complete_spacetime_torus_wave_in_a_measured_negative_normal_stress_direction as wave
import r940_form_physical_spacetime_gaussian_jet_representers_from_the_whole_torus_common_tensor_stresses as represent

mat,joint,post,chart,phys=base.mat,base.joint,base.post,base.chart,base.phys
KNOTS=base.KNOTS
HS=np.linspace(0.,.7,97)
HS[::3]=KNOTS
ZERO=np.zeros((mat.NT,mat.NX,mat.NY,2))

def reconstruct():
    raw,older,saved,old_err=base.restore()
    current=phys.read('registered-world-and-analytic-free-fiber-metric-on-the-whole-torus.npz')
    extra=joint.NewShape(older,current['sites'],current['widths'])
    extra.coeff=current['world']
    scene=joint.Registered(extra,current)
    x=chart.grid(96,32);pick=np.arange(3,len(x),103)
    err=[]
    for i in (0,13,28,41,56):
        q=scene.six(float(current['phase'][i]),x[pick])
        err.append(np.max(abs(q-current['six'][i].reshape(-1,6,3)[pick]),axis=(0,2)).tolist())
    if np.max(err)>3e-7:raise ArithmeticError('free tensor parent shape replay '+str(err))
    return scene,current,err

class Frame:
    def __init__(self,parent,x):
        self.x=np.asarray(x)
        self.w=base.field(parent,self.x,ZERO,HS)
        self.H,self.info=base.fit(base.gram(self.w[::3]).swapaxes(0,1))
        self.inv=np.linalg.inv(np.linalg.cholesky(self.H))
        self.parent=parent
    def measure(self,w):
        g=base.gram(w).swapaxes(0,1)
        ev=np.linalg.eigvalsh(self.inv[:,None]@g@self.inv[:,None].swapaxes(-1,-2))
        mx=np.max(abs(np.log(ev)),axis=(1,2))
        who=np.argmax(abs(np.log(ev)).reshape(len(ev),-1),axis=1)
        return dict(peak=float(max(mx)),relative=float(np.max(abs(ev-1))),
            eigenvalues=[float(ev.min()),float(ev.max())],rms=float(np.sqrt(np.mean(np.log(ev)**2)))),mx,HS[who//2]

class Move:
    def __init__(self,parent,contact_sites,targets,strength,radius,normal_waves=(),gaussian=None,schedule=None):
        self.parent=parent;self.x=np.array(contact_sites);self.target=targets
        self.alpha=strength;self.radius=radius;self.waves=tuple(normal_waves)
        self.gaussian=gaussian;self.schedule=schedule
    @lru_cache(380)
    def at(self,h):
        W=self.parent.six(h,self.x)
        return lift.moving_map(W,self.target,self.alpha,self.radius)
    def apply(self,h,x,W):
        out=self.at(float(h)).apply(W) if np.any(self.alpha) else W.copy()
        if self.gaussian is not None:
            rf,sites,scale=self.gaussian
            ar=self.parent.six(float(h),sites)[:,0]
            r=lift.contact.radii(ar)
            m=1/(1+np.sum(1/r))
            out+=represent.apply_guarded(rf,h,W,ar,r,scale*m,True)
        if self.schedule is not None:
            out+=self.schedule[0].apply(h,W,self.schedule[1])
        for nw,a in self.waves:
            out+=a*nw.six(x,[h])[0][0]
        return out
    def six(self,h,x):return self.apply(h,x,self.parent.six(float(h),x))
    def table(self,hs,x,W):
        return np.asarray([self.apply(float(h),x,v) for h,v in zip(hs,W)])

def active_sites(surf,frame,risk,extra_labels,max_sites=12):
    x=frame.x
    pool=np.vstack((extra_labels,x[np.argsort(-risk)[:720]]))
    w=base.field(surf,pool,ZERO,KNOTS)[:,:,0]
    chosen=[]
    for sep in (1.85,1.15,.78):
        for i in range(len(pool)):
            if i not in chosen and (not chosen or np.min(np.linalg.norm(w[:,chosen]-w[:,i,None],axis=2))>sep):
                chosen.append(i)
            if len(chosen)>=max_sites:break
        if len(chosen)>=max_sites:break
    x=pool[chosen]
    return x,base.fit(base.gram(base.field(frame.parent,x,ZERO,KNOTS)).swapaxes(0,1))[0]

def spatial_representer(data):
    keys={'riesz_time','riesz_world_stress','riesz_points','riesz_world_force','riesz_anchored_material'}
    if not keys.issubset(data.files):return None,dict(available=False)
    time_=data['riesz_time'];M=data['riesz_world_stress'];F=data['riesz_world_force']
    score=np.linalg.norm(M,ord=2,axis=(1,2))/1.3**2+np.linalg.norm(F,axis=1)/1.3
    pos=np.argsort(-score)[:min(48,len(score))]
    wf=represent.WorldStressField(time_[pos],data['riesz_points'][pos],M[pos],1.3,.13,F[pos])
    en=wf.envelope()
    alpha=1/max(1.,en['spatial_lipschitz']+2.391*en['displacement'])
    return (wf,data['riesz_anchored_material'],alpha),dict(available=True,src_rows=pos.tolist(),
        total_original_rows=len(score),lipschitz_normalization=alpha,physical_envelope=en)

def normal_waves(parent,labels,H):
    h=HS
    W=base.field(parent,labels,ZERO,h);G=base.gram(W).swapaxes(0,1)
    L=np.linalg.inv(np.linalg.cholesky(H))
    eig,R=np.linalg.eigh(L[:,None]@G@L[:,None].swapaxes(-1,-2))
    logs=80*np.log(eig);shift=np.max(abs(logs),axis=(1,2))
    up=np.exp(logs-shift[:,None,None]);down=np.exp(-logs-shift[:,None,None])
    weights=(up-down)/np.sum(up+down,axis=(1,2))[:,None,None]
    rays=L[:,None].swapaxes(-1,-2)@R
    metric_load=(rays*(weights/eig)[:,:,None,:])@rays.swapaxes(-1,-2)
    B=np.linalg.cholesky(G);pressure=B.swapaxes(-1,-2)@metric_load@B
    val,U=np.linalg.eigh(pressure);phase=val[...,0].argmin(axis=1);ii=np.arange(len(phase))
    xi=(B[ii,phase]@U[ii,phase,:,0,None])[...,0]
    selected=[];waves=[];checks=[]
    for i in np.argsort(val[ii,phase,0]):
        v=phase[i];s=W[v,i]
        if val[i,v,0]>=-1e-9:continue
        if any(abs(h[v]-h[z])<.135 and np.linalg.norm(W[v,i,0]-W[v,j,0])<2.2 for j,z in selected):continue
        n=np.cross(s[2],s[1]);n/=np.linalg.norm(n)
        ww=wave.NormalWave(labels[i],h[v],G[i,v],xi[i],n,2.2,1.25,.105)
        dv=ww.six(labels[i:i+1],[h[v]])[0][0,0];g2=np.outer(xi[i],xi[i])
        test=[]
        for a in (-.17,.17):
            T=(s+a*dv)[1:3]
            test.append(float(np.max(abs(T@T.T-G[i,v]-a*a*g2))))
        checks.append(dict(label=labels[i].tolist(),phase=float(h[v]),true_minimum=float(val[i,v,0]),
            rank_one_gram_errors=test,fixed_target_pressure_beta=80.,**ww.data()))
        waves.append(ww);selected.append((i,v))
        if len(waves)>=6:break
    return waves,checks

def geometry(W):return joint.act.geo(list(W))

def density(W,n,m,hs,old_shift):
    measure=object.__new__(post.Measures);measure.hs=hs
    measure.P=[post.adj.Periods(w[:,1:3].reshape(n,m,2,3)) for w in W]
    inv=[]
    for pp in measure.P:
        h=pp.H;root=np.sqrt(np.linalg.det(h))
        inv.append([np.log(h[0,0]/root),h[0,1]/root,np.log(pp.density.mean())])
    out=measure.price(mat.TIME,old_shift,12,40)
    return out,np.ptp(inv,axis=0),measure

def mark(world):
    x=chart.grid(16,4)
    d=[pdist(world.six(h,x)[:,0]) for h in (0.,.7)]
    a=abs(d[0]-d[1])/2;j=int(a.argmax())
    return float(a[j]),j

def log_config(sites,targets,alpha,radius,waves,a,riesz,b):
    return dict(sites=sites.tolist(),targets=targets.tolist(),contact_power=np.asarray(alpha).tolist(),contact_max_radius=radius,
        wave_controls=[dict(amplitude=a,**w.data()) for w in waves] if a else [],
        gaussian_amplitude=b,gaussian_source=riesz if b else None)
class RegisteredContact:
    """Move material labels by globally invertible compact charts."""
    def __init__(self,parent,sites,targets,power,marks):
        self.parent=parent;self.sites=sites;self.targets=targets;self.power=power;self.marks=marks
    @lru_cache(260)
    def at(self,h):
        w=self.parent.six(h,self.sites)
        return material_contact.MetricChart(self.sites,base.gram(w),self.targets,self.power,self.marks)
    def apply(self,h,x,W):
        y,J,S,active=self.at(float(h)).mapped(x)
        out=W.copy()
        if active.any():
            out[active]=material_contact.compose_six(self.parent.six(float(h),y[active]),J[active],S[active])
        return out
    def table(self,hs,x,W):
        return np.asarray([self.apply(float(h),x,w) for h,w in zip(hs,W)])
    def six(self,h,x):
        y,J,S,_=self.at(float(h)).mapped(x)
        return material_contact.compose_six(self.parent.six(float(h),y),J,S)
    def audit(self):
        errors=[];atlas=[];rmin=1.e9
        for h in HS[::4]:
            w=self.parent.six(float(h),self.sites);m=self.at(float(h));J=m.tested(base.gram(w),self.targets)
            a=np.asarray(J['initial']);b=np.asarray(J['actual'])
            errors.append(max(abs(b-(1-self.power)*a)))
            y,_,_,_=m.mapped(self.marks);atlas.append(np.max(abs((y-self.marks+.5)%1-.5)))
            rmin=min(rmin,min(m.r))
        diff=self.at(float(HS[len(HS)//2])).verify_spatial_derivatives()
        if max(diff[-1])>2e-6:raise ArithmeticError('true material shell derivative mismatch '+str(diff))
        return dict(material_directional_FD=diff,max_log_contraction_discrepancy=float(max(errors)),protected_mark_position_error=float(max(atlas)),
            min_material_ellipse_radius=float(rmin),relative_jacobian_lower_factor=.1808)

class StressRegistration:
    def __init__(self,parent,spectral_field,power):
        self.parent=parent;self.spectral_field=spectral_field;self.power=float(power)
        if abs(power)*spectral_field.full_bounds()['L']>=.95:raise ValueError('degree-one chart requires a strict spatial bound')
    def six(self,h,x):
        y,J,S=self.spectral_field.mapped(h,x,self.power)
        return material_contact.compose_six(self.parent.six(float(h),y),J,S)
    def table(self,hs,x,W):
        # The Fourier modes and all their material derivatives are
        # independent of time. Reuse them on each actual material layout.
        out=np.empty_like(W);sf=self.spectral_field
        y=np.empty((len(hs),len(x),2));JJ=np.empty((len(hs),len(x),2,2));SS=np.empty((len(hs),len(x),3,2))
        temporal=np.einsum('tm,mjc->tjc',np.cos(np.asarray(hs)[:,None]*sf.time),sf.control)
        for j in range(0,len(x),768):
            sl=slice(j,j+768);xx=x[sl]
            f,g,hh=sf.factors(xx)
            def apply(q):return np.einsum('pj,tjc->tpc',q,temporal,optimize=True)
            shift=self.power*apply(f)
            y[:,sl]=(xx[None]+shift)%1.
            JJ[:,sl]=np.eye(2)+self.power*np.stack([apply(a) for a in g],axis=2)
            SS[:,sl]=self.power*np.stack([apply(a) for a in hh],axis=2)
        for i,h in enumerate(hs):
            z=self.parent.six(float(h),y[i])
            out[i]=material_contact.compose_six(z,JJ[i],SS[i])
        return out
    def audit(self):
        q=self.spectral_field
        err=max(float(np.max(abs(q.evaluate(h,q.marks)[0]))) for h in HS[::4])
        return dict(marks=q.marks.tolist(),coefficient_matrix=q.control.tolist(),
            material_modes=q.k.tolist(),time_modes=q.time.tolist(),signed_scale=self.power,
            all_time_added_lipschitz=abs(self.power)*q.full_bounds()['L'],fixed_mark_error=err)

def flux_audit(parent,frame,W,hs,marks):
    sf=flux.PeriodicField(marks)
    # Every finite space-time atom used by the analytic gradient participates
    # in the independent centered difference of the actual fixed-H scalar.
    _,risk,_=frame.measure(W)
    ids=np.unique(np.r_[np.arange(0,len(frame.x),7),np.argsort(-risk)[:119]])
    x=frame.x[ids];H=frame.H[ids];w=W[:,ids]
    out=sf.source(x,hs,w,H)
    inv=np.linalg.inv(np.linalg.cholesky(H))
    def work(z):
        g=base.gram(z)
        eig=np.linalg.eigvalsh(inv[None]@g@inv[None].swapaxes(-1,-2))
        v=out['beta']*np.log(eig);top=np.max(abs(v))
        return float((top+np.log(np.sum(np.exp(v-top))+np.sum(np.exp(-v-top))))/out['beta'])
    checks=[]
    for delta in (.0007,.00025,.00009):
        a=work(StressRegistration(parent,sf,delta).table(hs,x,w))
        b=work(StressRegistration(parent,sf,-delta).table(hs,x,w))
        fd=(a-b)/(2*delta);checks.append([delta,fd,abs(fd-out['signed_first_work'])])
    out['actual_degree_one_variation_fd']=checks
    if checks[-1][2]>max(3e-6,abs(out['signed_first_work'])*.001):out['verified']=False
    else:out['verified']=True
    return sf,out

class TimeCover:
    """Contact sets from different actual time neighborhoods, with a partition of unity."""
    def __init__(self,parent,frozen,frame,W,nodes=9):
        self.parent=parent;self.frozen=frozen
        self.knot=np.linspace(0.,.7,nodes)
        self.width=1.4*(self.knot[1]-self.knot[0])
        idx=np.rint(self.knot*(len(HS)-1)/.7).astype(int)
        self.sites=[];self.targets=[]
        G=base.gram(W);L=frame.inv
        for t in idx:
            indices=np.arange(max(0,t-4),min(len(HS),t+5))
            ev=np.linalg.eigvalsh(L[None]@G[indices]@L[None].swapaxes(-1,-2))
            error=np.max(abs(np.log(ev)),axis=(0,2))
            order=np.argsort(-error);chosen=[]
            for j in order:
                if not chosen or np.min(np.linalg.norm(W[t,chosen,0]-W[t,j,0],axis=1))>1.32:chosen.append(j)
                if len(chosen)>=7:break
            self.sites.append(frame.x[chosen]);self.targets.append(frame.H[chosen])

    def clock(self,h):
        a=np.maximum(1-((float(h)-self.knot)/self.width)**2,0.)**5
        return a/a.sum()

    @lru_cache(2500)
    def at(self,h,j,a):
        return lift.moving_map(self.parent.six(h,self.sites[j]),self.targets[j],a,2.32)

    def apply(self,h,W,values):
        out=np.zeros_like(W);clock=self.clock(h)
        for j in np.flatnonzero(clock*(np.asarray(values)!=0)):
            out+=clock[j]*(self.at(float(h),int(j),float(values[j])).apply(W)-W)
        return out

    def describe(self,power):
        return dict(knots=self.knot.tolist(),width=float(self.width),powers=np.asarray(power).tolist(),
                    material_groups=[s.tolist() for s in self.sites],frozen_targets=[q.tolist() for q in self.targets],
                    physical_max_radius=2.32)

def frozen_peak_refinement(initial,current,locations,clock,expected,grid,nt):
    order=np.argsort(-expected);keep=[]
    for j in order:
        if not keep or min(np.sum((((locations[j]-locations[k]+.5)%1-.5)*np.asarray(grid)/3)**2)
                           +((clock[j]-clock[k])*(nt-1)/2.1)**2 for k in keep)>1:keep.append(j)
        if len(keep)>=8:break
    sites=locations[keep];ts=clock[keep];vals=expected[keep];levels=[]
    s,u=np.meshgrid([-1.,0.,1.],[-1.,0.,1.],indexing='ij')
    shifts=np.column_stack((s.ravel()/grid[0],u.ravel()/grid[1]))
    for frac in (.5,.25,.125,.0625):
        x=(sites[:,None,:]+frac*shifts[None])%1.
        xx=x.reshape(-1,2);H,_=base.fit(base.gram(base.field(initial,xx,ZERO,KNOTS)).swapaxes(0,1))
        h=np.clip(ts[:,None]+frac*.7*np.array([-1.,0.,1.])[None]/(nt-1),0.,.7)
        hh=np.broadcast_to(h[:,None,:],(len(ts),9,3)).ravel()
        mx=np.empty(len(hh));ix=np.repeat(np.arange(len(xx)),3)
        for t in np.unique(hh):
            use=np.flatnonzero(hh==t);sel=ix[use]
            G=base.gram(current.six(float(t),xx[sel]))
            mx[use]=base.errors(G[:,None],H[sel])[0]
        mx=mx.reshape(len(ts),-1);k=mx.argmax(axis=1);i=np.arange(len(k))
        sites=x[i,k//3];ts=h[i,k%3];vals=mx[i,k];levels.append(float(max(vals)))
    return np.column_stack((ts,sites)),vals,levels

def combined_direction(parent,x,W,H,sites,target,radius,waves,schedule,gauss,rwork):
    from scipy.optimize import linprog
    # All columns are actual fields with all six jets. The mask of a
    # moving contact belongs to at most one row at each fixed station.
    T=W[:,:,1:3];G=T@T.swapaxes(-1,-2)
    L=np.linalg.inv(np.linalg.cholesky(H))
    val,V=np.linalg.eigh(L[None]@G@L[None].swapaxes(-1,-2))
    rays=L.swapaxes(-1,-2)[None]@V
    cost=abs(np.log(val)); cur=float(cost.max())
    idx=np.argwhere(cost>=max(cur-.04,.32*cur))
    if len(idx)>2600:
        idx=idx[np.argsort(-cost[tuple(idx.T)])[:2600]]
    tt,pp,ee=idx.T
    rr=rays[tt,pp,:,ee];sg=np.sign(np.log(val[tt,pp,ee]));lam=val[tt,pp,ee]
    n=np.cross(T[:,:,1],T[:,:,0]);n/=np.linalg.norm(n,axis=2)[:,:,None]
    II=np.einsum('tpij,tpj->tpi',W[:,:,3:],n)[:,:,[0,1,1,2]].reshape(G.shape)
    gn=np.linalg.inv(np.linalg.cholesky(G))
    k,U=np.linalg.eigh(gn@II@gn.swapaxes(-1,-2));pr=gn.swapaxes(-1,-2)@U
    ix=np.argwhere(abs(k)>1/.948-.047)
    if len(ix)>1800:ix=ix[np.argsort(-abs(k[tuple(ix.T)]))[:1800]]
    tc,pc,ec=ix.T
    ak=pr[tc,pc,:,ec];kk=k[tc,pc,ec]
    small=.00002;all_z=[];owners=[]
    for t,h in enumerate(HS):
        sw=parent.six(float(h),sites);M=lift.moving_map(sw,target,small,radius)
        m2=lift.moving_map(sw,target,-small,radius)
        z=(M.apply(W[t])-m2.apply(W[t]))/(2*small)
        yr=W[t,:,0,None,:]-sw[None,:,0,:]
        rel=np.sum(yr**2,axis=2)/M.radius[None]**2
        own=np.argmin(rel,axis=1);own[np.min(rel,axis=1)>=1]=-1
        all_z.append(z);owners.append(own)
    all_z=np.asarray(all_z);owners=np.asarray(owners)
    def column(Z):
        dT=Z[:,:,1:3];dg=dT@T.swapaxes(-1,-2);dg+=dg.swapaxes(-1,-2).copy()
        metric=sg*np.einsum('pi,pij,pj->p',rr,dg[tt,pp],rr)/lam
        if len(ix):
            dz=Z[tc,pc];N=n[tc,pc];tan=T[tc,pc];normgrad=np.einsum('pij,pj->pi',dz[:,1:3],N)
            dn=-np.einsum('pij,pi->pj',tan,np.linalg.solve(G[tc,pc],normgrad[:,:,None])[:,:,0])
            di=(np.einsum('pij,pj->pi',dz[:,3:],N)+np.einsum('pij,pj->pi',W[tc,pc,3:],dn))[:,[0,1,1,2]].reshape(-1,2,2)
            c=np.sign(kk)*np.einsum('pi,pij,pj->p',ak,di-kk[:,None,None]*dg[tc,pc],ak)
        else:c=np.empty(0)
        return metric,c
    metric,curvature=column(all_z)
    J=[metric*(owners[tt,pp]==i) for i in range(len(sites))]
    K=[curvature*(owners[tc,pc]==i) for i in range(len(sites))]
    for ww in waves:
        a,b=column(ww.six(x,HS)[0]);J.append(a);K.append(b)
    for group in range(len(schedule.knot)):
        z=np.zeros_like(W)
        for ti,h in enumerate(HS):
            weight=schedule.clock(h)[group]
            if weight:
                one=schedule.at(float(h),group,small).apply(W[ti])
                two=schedule.at(float(h),group,-small).apply(W[ti])
                z[ti]=weight*(one-two)/(2*small)
        a,b=column(z);J.append(a);K.append(b)
    if gauss:
        z=[]
        rf,guard,normalization=gauss
        for t,h in enumerate(HS):
            ar=parent.six(float(h),guard)[:,0];r=lift.contact.radii(ar)
            z.append(represent.apply_guarded(rf,h,W[t],ar,r,normalization/(1+np.sum(1/r)),True))
        a,b=column(np.asarray(z));J.append(a);K.append(b)
    J=np.array(J).T;K=np.array(K).T
    D=np.vstack((np.column_stack((J,-np.ones(len(J)))),
                 np.column_stack((K,np.zeros(len(K))))))
    rhs=np.r_[cur-cost[tt,pp,ee],np.maximum((1/rwork)-abs(kk),0.)]
    bounds=[(-.15,.7)]*len(sites)+[(-.16,.16)]*len(waves)+[(-.12,.62)]*len(schedule.knot)
    if gauss:bounds.append((-.24,.24))
    bounds.append((-.055,.02))
    sol=linprog(np.r_[np.zeros(D.shape[1]-1),1.],A_ub=D,b_ub=rhs,bounds=bounds,method='highs')
    if not sol.success:return None,dict(status=str(sol.message))
    return sol.x[:-1],dict(predicted_log_change=float(sol.x[-1]),spectral_rows=len(J),focal_rows=len(K),
        maximum_violation=float(np.max(D@sol.x-rhs)),minimum_control=float(np.min(sol.x[:-1])),
        maximum_control=float(np.max(sol.x[:-1])))
def independent_offphase_center_test(parent,x):
    """Test moving common targets at phases excluded from their definition."""
    x=np.asarray(x)[:5]
    idx=np.array([7,14,25,40,73])[:len(x)];query=HS[idx]
    if np.any(idx%3==0):raise ArithmeticError('held validation phase occurs in the fit')
    def direction(h):
        a=np.sin(2.1*h+.43);b=np.cos(4.3*h-.18)
        B=np.array([[.025*a,-.014,.031*b],[.017*b,-.027*a,.012],[-.015,a*.022,.011*b]])
        return B,np.array([.011*a,-.023*b])
    def data(h,eps=None):
        B,v=direction(h)
        if eps is not None:
            T=parent.six(float(h),(x+eps*v)%1)[:,1:3]@(np.eye(3)+eps*B).T
            return T@T.swapaxes(1,2)
        w=parent.six(float(h),x);T=w[:,1:3]
        second=w[:,[3,4,4,5]].reshape(len(x),2,2,3)
        dt=T@B.T+np.einsum('pijd,j->pid',second,v)
        z=dt@T.swapaxes(1,2)
        return T@T.swapaxes(1,2),z+z.swapaxes(1,2)
    pairs=[data(h) for h in KNOTS];fitG=np.stack([v[0] for v in pairs],axis=1)
    dG=np.stack([v[1] for v in pairs],axis=1);H,info=base.fit(fitG,True)
    held=[data(h) for h in query];ii=np.arange(len(x))
    gg=np.stack([v[0][i] for i,v in enumerate(held)]);dg=np.stack([v[1][i] for i,v in enumerate(held)])
    L=np.linalg.inv(np.linalg.cholesky(H));lam,V=np.linalg.eigh(L@gg@L.swapaxes(1,2))
    pick=abs(np.log(lam)).argmax(axis=1);val=lam[ii,pick];sg=np.sign(np.log(val))
    u=np.einsum('pij,pi->pj',L,V[ii,:,pick]);uu=u[:,:,None]*u[:,None,:]
    loads=base.center.target_pullback(fitG,info['hyperbolic_center'],-sg[:,None,None]*uu,*base.FINE[-1])
    expected=np.sum(loads*dG,axis=(1,2,3))+sg*np.sum(uu*dg,axis=(1,2))/val
    checks=[]
    for e in (.002,.0007,.00025,.00009):
        r=[]
        for d in (-e,e):
            f=np.stack([data(h,d) for h in KNOTS],axis=1);hh,_=base.fit(f)
            s=np.stack([data(h,d)[i] for i,h in enumerate(query)])
            q=np.einsum('pi,pij,pj->p',u,s,u)/np.einsum('pi,pij,pj->p',u,hh,u)
            r.append(sg*np.log(q))
        checks.append([e,float(np.max(abs((r[1]-r[0])/(2*e)-expected)))])
    return dict(held_phase_indices=idx.tolist(),held_physical_phases=query.tolist(),actual_end_to_end_world_material_slopes=expected.tolist(),
        errors=checks,passed=bool(checks[-1][1]<max(3e-5,np.max(abs(expected))*.001)))
def main():
    start=time.monotonic()
    parent,saved,replay=reconstruct()
    initial=parent
    offphase=independent_offphase_center_test(parent,saved['shape_load_labels'])
    print('OFF-FIT DERIVATIVES',offphase,flush=True)
    gs=chart.grid(145,51)
    gx=(chart.grid(117,53)+[.287/117,.394/53])%1
    times=np.linspace(0.,.7,65)
    # All references in this job come from the analytic rule on the
    # original returned surface. No later iterate redefines that metric.
    pool=np.vstack((saved['finite_time_material_maxima'][:,1:],saved['shape_load_labels'],
        saved['metric_sites'][np.argsort(-saved['held_log_upper'])[:180]]))%1.
    xf=(chart.grid(113,47)+[.387/113,.191/47])%1
    xx=np.unique(np.vstack((pool,(chart.grid(53,23)+[.223/53,.289/23])%1)),axis=0)
    fine=Frame(parent,xf)
    active=Frame(parent,xx)
    rawf,err,pt=fine.measure(fine.w);rawa,ae,at=active.measure(active.w)
    ww=fine.w;aw=active.w
    gw=base.field(parent,gs,ZERO,times)
    dw=base.field(parent,gx,ZERO,times)
    gd=geometry(gw);shift=saved['density_shifts'].copy()
    den,span,meas=density(dw,117,53,times,shift)
    geom=gd;intr=den;macro,pair=mark(parent)
    ij=np.triu_indices(64,1);protected=chart.grid(16,4)[[ij[0][pair],ij[1][pair]]]
    gbaseline=gd;span0=span.copy();dbaseline=den
    gaussian,rmeta=spatial_representer(saved)
    baseline=rawf.copy();output=json.dumps([rawf,rawa,gd,span.tolist(),den],separators=(',',':'))
    print('INITIAL '+output,flush=True)
    maxima=saved['finite_time_material_maxima'][:,1:]
    history=[];trials=[];tests=[];layout_six=[]
    for j in range(3):
        if time.monotonic()-start>5700:break
        _,pair_now=mark(parent);protected=chart.grid(16,4)[[ij[0][pair_now],ij[1][pair_now]]]
        a0=np.argsort(-ae)[:35];f0=np.argsort(-err)[:96]
        cand=np.vstack((active.x[a0],maxima,fine.x[f0]))
        sites,H=active_sites(parent,fine,err,cand)
        wav,press=normal_waves(parent,sites,H)
        radius=2.45+.2*j
        schedule=TimeCover(parent,initial,fine,ww)
        cx=np.unique(np.vstack((sites,active.x[np.argsort(-ae)[:122]],fine.x[f0],chart.grid(22,11))),axis=0)
        cr=Frame(initial,cx)
        cw=base.field(parent,cx,ZERO,HS)
        rwork=max(.1*gd['diameters'][0],.948)
        z,cone=combined_direction(parent,cx,cw,cr.H,sites,H,radius,wav,schedule,gaussian,rwork)
        cnt=len(sites);nw=len(wav);nc=len(schedule.knot);n=cnt+nw+nc+int(gaussian is not None)
        flux_field,fluxmeta=flux_audit(parent,fine,ww,HS,protected)
        fixed=[]
        if fluxmeta['verified']:
            for f in (.74,.36,.15,.058):
                q=np.zeros(n);q[0]=f;fixed.append(('global stress registration',q))
        if z is not None:
            for t in (1.,.50,.24,.11,.045,.016):fixed.append(('combined',t*z))
        for c in (.30,.12,.042):
            fixed.append(('exact contact',np.r_[np.full(cnt,c),np.zeros(n-cnt)]))
        for t in (.36,.16,.065):
            fixed.append(('time-local contact contraction',np.r_[np.zeros(cnt+nw),np.full(nc,t),np.zeros(n-cnt-nw-nc)]))
        for a in (.75,.34,.14,.055):
            fixed.append(('invertible material contact',np.r_[np.full(cnt,a),np.zeros(n-cnt)]))
        if nw:
            for t in (.12,-.12,.055,-.055):
                fixed.append(('normal waves',np.r_[np.zeros(cnt),np.full(nw,t),np.zeros(n-cnt-nw)]))
        if gaussian is not None:
            for t in (.18,-.18,.068,-.068):
                fixed.append(('Gaussian world field',np.r_[np.zeros(n-1),t]))
        # Retain the true entire response for each rejected branch.
        report=dict(iteration=j+1,cone=cone,negative_normal_pressure=press,global_material_stress=fluxmeta,attempts=[],accepted=None)
        trials.append(report)
        check=[]
        for h in np.linspace(0.,.7,17):
            check.append(lift.check_anchor(parent.six(float(h),sites),H,.35,radius))
        tests.append({k:max(q[k] for q in check) for k in check[0]})
        active_cur=rawa['peak'];fine_cur=rawf['peak']
        best=None
        for kind,v in fixed:
            if time.monotonic()-start>7100:break
            wa=[(w,float(a)) for w,a in zip(wav,v[cnt:cnt+nw]) if a]
            gb=v[-1] if gaussian is not None else 0.
            rf=(gaussian[0],gaussian[1],gaussian[2]*gb) if gb else None
            powers=v[cnt+nw:cnt+nw+nc]
            registration=kind in ('invertible material contact','global stress registration')
            if kind=='global stress registration':
                move=StressRegistration(parent,flux_field,v[0])
            elif registration:
                move=RegisteredContact(parent,sites,H,v[:cnt],protected)
            else:
                move=Move(parent,sites,H,v[:cnt],radius,wa,rf,(schedule,powers) if np.any(powers) else None)
            newaw=move.table(HS,active.x,aw)
            sa,ea,ta=active.measure(newaw)
            rec=dict(kind=kind,powers=v.tolist(),active=sa)
            report['attempts'].append(rec)
            if sa['peak']>active_cur+1e-5 or sa['rms']>rawa['rms']+.00015:
                rec['gate']='active material tensors';continue
            neww=move.table(HS,fine.x,ww)
            sf,ef,tf=fine.measure(neww);rec['fine97']=sf
            merit=max(sf['peak'],sa['peak'])
            if merit>=max(fine_cur,active_cur)-2e-6 or sf['peak']>fine_cur+2e-5:
                rec['gate']='whole material tensors';continue
            if best is not None and merit>=best[0]:
                rec['gate']='larger full tensor peak';continue
            newgw=move.table(times,gs,gw);ng=geometry(newgw);mg,mp=mark(move)
            rec['geometry']=ng;rec['marked_half_chord']=mg
            margin=joint.gap(ng);old=joint.gap(gd)
            if margin<(min(0.,old) if registration else min(.0007,old-.00002)) or mg<=.3*ng['diameters'][0] or ng['diameters'][1]<=ng['diameters'][0]:
                rec['gate']='true focal, two-foot, diameter or marked chord';continue
            ndw=move.table(times,gx,dw);d,span,model=density(ndw,117,53,times,shift)
            tbl=base.peak.TranslationTable(model,mat.TIME)
            origin,d,opt=tbl.feasible(shift,shift,den,3)
            rec['intrinsic_spans']=span.tolist();rec['density']=d
            if not registration and (np.any(span>span0+5e-5) or d['value']>den['value']+4e-6 or d['peak_true_mesh_log_range']>den['peak_true_mesh_log_range']+.00012):
                rec['gate']='positive density or periods';continue
            info=dict(sites=sites.tolist(),targets=H.tolist(),strength=v[:cnt].tolist(),radius=radius,
                waves=[dict(amplitude=a,**w.data()) for w,a in wa],riesz_multiplier=float(gb),
                riesz_source=rmeta if gb else None,selected_type=kind,temporal_contact_cover=schedule.describe(powers) if np.any(powers) else None)
            if registration:
                info['fixed_material_marks']=protected.tolist();info['diffeomorphism']=move.audit()
                rec['material_chart_audit']={k:v for k,v in info['diffeomorphism'].items() if k not in ('material_modes','coefficient_matrix')}
                rec['physical_image_unchanged']=True
            best=(merit,move,newaw,sa,ea,ta,neww,sf,ef,tf,newgw,ng,ndw,origin,d,info)
            rec['gate']='all measured constraints'
        if best is None:
            print('NO PHYSICAL STEP',j+1,[a['gate'] for a in report['attempts']],flush=True);break
        _,parent,aw,rawa,ae,at,ww,rawf,err,pt,gw,gd,dw,shift,den,info=best
        report['accepted']={k:v for k,v in info.items() if k!='diffeomorphism'}
        if 'diffeomorphism' in info:report['accepted']['diffeomorphism']={k:v for k,v in info['diffeomorphism'].items() if k not in ('material_modes','coefficient_matrix')}
        history.append(info)
        maxima=fine.x[np.argsort(-err)[:9]]
        print('STEP',j+1,rawf,gd,den,flush=True)
    # Recompute angular spectra at independent sites and finer times against
    # precisely the same frozen smooth tensor field on all material space.
    held=(chart.grid(131,55)+[.193/131,.437/55])%1
    h129=np.linspace(0.,.7,129)
    overall=0.;rpeak=0.;balanced_peak=0.;low=np.inf;upper=0.;maxinfo=None
    lower_free=0.;gapS=0.;new_best=0.;held_risks=[];held_times=[]
    for lo in range(0,len(held),192):
        x=held[lo:lo+192]
        defG=base.gram(base.field(initial,x,ZERO,KNOTS)).swapaxes(0,1)
        H,ii=base.fit(defG)
        W=base.field(parent,x,ZERO,h129);G=base.gram(W).swapaxes(0,1)
        L=np.linalg.inv(np.linalg.cholesky(H));ev=np.linalg.eigvalsh(L[:,None]@G@L[:,None].swapaxes(-1,-2))
        score=abs(np.log(ev));ix=np.unravel_index(score.argmax(),score.shape)
        held_risks.extend(np.max(score,axis=(1,2)))
        held_times.extend(h129[np.max(score,axis=2).argmax(axis=1)])
        if float(score[ix])>overall:
            overall=float(score[ix]);maxinfo=[float(h129[ix[1]]),*x[ix[0]].tolist()]
        rpeak=max(rpeak,float(np.max(abs(ev-1))))
        balanced_peak=max(balanced_peak,float(np.max(abs(ev/np.cosh(ii['soft_value'])[:,None,None]-1))))
        low=min(low,float(ev.min()));upper=max(upper,float(ev.max()))
        newH,di=base.fit(G[:,::4])
        lower_free=max(lower_free,float(max(di['unrestricted_log_lower'])))
        new_best=max(new_best,float(max(base.errors(G,newH)[0])))
        gapS=max(gapS,float(np.max(di['log_upper']-di['unrestricted_log_lower'])))
    peaks,values,levels=frozen_peak_refinement(initial,parent,held,np.array(held_times),np.array(held_risks),(131,55),129)
    gc=chart.grid(169,57)
    wg=base.field(parent,gc,ZERO,times)
    finalgeo=geometry(wg);mk,mp=mark(parent)
    dd,inv,model=density(dw,117,53,times,shift)
    prices=[model.price(mat.TIME,shift,k,s) for k,s in ((6,24),(12,40),(20,48),(28,64))]
    xout=chart.grid(96,32);hs=np.linspace(0.,.7,57)
    out=base.field(parent,xout,ZERO,hs).reshape(57,96,32,6,3)
    res=dict(reconstruction=replay,independent_offphase_center_derivative=offphase,accepted=len(history),initial_frozen97=baseline,final_frozen97=rawf,
        initial_geometry=gbaseline,initial_density=dbaseline,initial_intrinsic_spans=span0.tolist(),
        physical_contacts=tests,gaussian_data=rmeta,initial_mark=macro,final_mark=mk,final_pair=mp,
        held129_frozen=dict(maximum_log=overall,maximum_gram_error=rpeak,separate_fixed_balanced_relative_error=balanced_peak,eigenvalues=[low,upper],worst=maxinfo,refined_log_levels=levels),
        separate_refit33_on_the_updated_surface=dict(lower_any_spd=lower_free,held129_log=new_best,fitted_gap=gapS),
        held65_geometry=finalgeo,held65_margin=joint.gap(finalgeo),held65_invariants=inv.tolist(),held65_density=prices)
    np.savez_compressed('complete-physical-torus-after-finite-contact-transport-and-measured-normal-corrections.npz',
        six=out,phase=hs,controls_json=json.dumps(history),density_shifts=shift,frozen_common_metric_sites=fine.x,
        frozen_common_metric=fine.H,geometry_centers=gs,refined_frozen_extrema=peaks,refined_frozen_values=values,final_frozen97_per_site=err,final_frozen97_arg_time=pt)
    with open('true-whole-torus-frozen-tensor-and-contact-pulse-updates.json','w') as f:
        json.dump(dict(summary=res,history=history,trials=trials),f)
    print('RESULT '+json.dumps(res,separators=(',',':')),flush=True)
if __name__=='__main__':main()
