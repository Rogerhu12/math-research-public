"""Use complete material-coordinate world directions with true six-jet focal and rolling tests."""
from pathlib import Path
import json
import numpy as np
from scipy import sparse
import clarabel
import r940_differentiate_the_full_log_tensor_of_physical_material_splines_in_the_proved_global_torus_chart_with_a_shared_free_metric as material
import r940_correct_all_49_true_torus_material_slices_with_both_rolling_feet_first_and_real_affine_local_world_and_registration_fields as base

import r940_use_six_signed_distance_values_to_register_every_material_of_a_reached_parallel_torus_by_one_global_C2_chart as target_math

R=base.TARGET_RADIUS
D=base.INITIAL_DIAMETER


def select_pair(w):
    x=w[:,0]
    area,n,*_=base.joint.data.geometry(w)
    best=(0,0,1)
    for k in range(0,len(x),96):
        d=x[None]-x[k:k+96,None]
        dd=np.einsum('ijd,ijd->ij',d,d)
        h=np.einsum('ijd,id->ij',d,n[k:k+96])
        rate=np.where(dd>.4**2,2*R*abs(h)/np.maximum(dd,1e-30),0)
        i,j=np.unravel_index(rate.argmax(),rate.shape)
        if rate[i,j]>best[0]:best=(float(rate[i,j]),k+i,j)
    return best


def procrustes(first,last,w):
    bx=w@first;by=w@last
    a=first-bx;b=last-by
    U,c,Vt=np.linalg.svd((a*w[:,None]).T@b)
    Q=U@Vt;res=b-a@Q
    val=np.sqrt(max(0.,float(w@(res*res).sum(axis=1))))
    return val,res,Q,c


def macro_witness(m):
    from scipy.optimize import minimize_scalar, minimize
    first=m.X[0,:,0];last=m.X[-1,:,0];n=len(first)
    w=np.zeros(n);w[:2]=.5
    def exact_score(w):return procrustes(first,last,w)[0]
    for _ in range(75):
        cur,res,_,_=procrustes(first,last,w)
        i=np.argmax((res*res).sum(axis=1))
        v=-w.copy();v[i]+=1
        step=minimize_scalar(lambda h:-exact_score(w+h*v),bounds=(0.,1.),method='bounded',
                             options={'xatol':2.e-8}).x
        nxt=w+step*v
        if exact_score(nxt)<cur+2.e-9:break
        w=nxt
    active=np.argsort(-w)[:12]
    start=w[active]/sum(w[active])
    def local(v):
        m0,res,_,_=procrustes(first[active],last[active],v)
        return -m0*m0,-(res*res).sum(axis=1)
    sol=minimize(local,start,jac=True,bounds=[(0.,1.)]*len(active),
                 constraints=[{'type':'eq','fun':lambda v:v.sum()-1,'jac':lambda v:np.ones(len(v))}],
                 method='SLSQP',options={'ftol':1.e-12,'maxiter':100})
    trial=np.maximum(0,sol.x) if sol.success else start
    trial=trial/trial.sum()
    if local(trial)[0]>local(start)[0]:trial=start
    denom=2**26;ideal=denom*trial;count=np.floor(ideal).astype(int)
    count[np.argsort(-(ideal-count))[:denom-count.sum()]]+=1
    weights=np.zeros(n);weights[active]=count/denom
    val,res,Q,c=procrustes(first,last,weights)
    pair=abs(np.linalg.norm(last[0]-last[1])-np.linalg.norm(first[0]-first[1]))/2
    m.macro_weights=weights;m.use_procrustes=bool(val>pair+1.e-5 and c[-1]>1.e-6*c[0])
    m.macro_load=(weights[:,None]*res/max(val,1e-16),Q)
    reflected=last@np.diag([-1.,1.,1.])+np.array([1.5,-.75,.125])
    if abs(procrustes(first,reflected,weights)[0]-val)>1.e-10:
        raise ArithmeticError('reflection branch or translation was not eliminated')
    fd=None
    if m.use_procrustes:
        rng=np.random.default_rng(63187);v0=rng.normal(size=first.shape);v1=rng.normal(size=last.shape)
        ds=3.e-5
        numerical=(procrustes(first+ds*v0,last+ds*v1,weights)[0]
                   -procrustes(first-ds*v0,last-ds*v1,weights)[0])/(2*ds)
        stated=np.sum(m.macro_load[0]*(v1-v0@Q));fd=float(abs(numerical-stated))
        if fd>2.e-6:raise ArithmeticError(('full current O3 physical row',fd))
    return dict(stations=[int(k) for k in active[count>0]],numerators=[int(k) for k in count[count>0]],
                denominator=denom,weighted_macro=val,pair_macro=pair,singular_values=c.tolist(),
                use_weighted_row=m.use_procrustes,world_gradient_central_error=fd)


def curvature_frame(w):
    tang=w[:,1:3]; metric=tang@tang.swapaxes(-1,-2)
    normal=np.cross(tang[:,0],tang[:,1]); jac=np.linalg.norm(normal,axis=1)
    if np.min(jac)<=0:raise ArithmeticError('singular actual material frame')
    normal/=jac[:,None]
    inv=np.linalg.inv(np.linalg.cholesky(metric))
    b3=np.einsum('pi,pai->pa',normal,w[:,3:])
    b=b3[:,[0,1,1,2]].reshape(-1,2,2)
    k,u=np.linalg.eigh(inv@b@inv.swapaxes(-1,-2))
    axes=(inv.swapaxes(-1,-2)@u).swapaxes(-1,-2)
    return tang,normal,jac,inv,b,k,axes


def complete_focal_rows(w,directions,geo_index,nvar,check=False):
    tang,n,jac,L,b,k,_=curvature_frame(w)
    rows=[];rhs=[];errors=[]
    for sign in (-1,1):
        severity=(sign*k).min(axis=1)
        ids=np.argsort(severity)[:22]
        c=directions[ids];t=tang[ids];li=L[ids];ni=n[ids]
        dx=c[:,1:3].transpose(0,3,1,2)  # material, direction, tangent, xyz
        dg=dx@t[:,None].swapaxes(-1,-2)
        dg=dg+dg.swapaxes(-1,-2)
        darea=np.cross(dx[:,:,0],t[:,None,1])+np.cross(t[:,None,0],dx[:,:,1])
        dn=(darea-np.einsum('pvd,pd->pv',darea,ni)[:,:,None]*ni[:,None])/jac[ids,None,None]
        db3=np.einsum('pvd,pad->pva',dn,w[ids,3:])+np.einsum('pd,padv->pva',ni,c[:,3:])
        db=db3[:,:,[0,1,1,2]].reshape(len(ids),len(dx[0]),2,2)
        dP=li[:,None]@(dg+sign*R*db)@li[:,None].swapaxes(-1,-2)
        p=np.eye(2)+sign*R*(li@b[ids]@li.swapaxes(-1,-2))
        if check:
            for idx in (0,len(ids)//2):
                j=int(np.linalg.norm(dP[idx],axis=(1,2)).argmax())
                at=ids[idx];delta=directions[at,:,:,j]
                eps=2e-6/(1+np.linalg.norm(L[at]@delta[1:3]))
                def original(z):
                    T=z[1:3];n0=np.cross(T[0],T[1]);n0/=np.linalg.norm(n0)
                    b0=(z[3:]@n0)[[0,1,1,2]].reshape(2,2)
                    return L[at]@(T@T.T+sign*R*b0)@L[at].T
                central=(original(w[at]+eps*delta)-original(w[at]-eps*delta))/(2*eps)
                err=float(np.linalg.norm(central-dP[idx,j])/(1+np.linalg.norm(dP[idx,j])))
                errors.append(err)
                if err>3e-5:raise ArithmeticError(('finite full focal pencil at actual world',sign,int(at),j,err))
        for h in range(len(ids)):
            q=np.zeros((3,nvar));v=dP[h];q[0,:geo_index]=-(v[:,0,0]+v[:,1,1])/2
            q[1,:geo_index]=-(v[:,0,0]-v[:,1,1])/2;q[2,:geo_index]=-v[:,0,1];q[0,geo_index]=-1
            a=p[h];rhs.append([(a[0,0]+a[1,1])/2,(a[0,0]-a[1,1])/2,a[0,1]])
            rows.append(sparse.csc_matrix(q))
    return rows,rhs,errors


def signed_curvature_integral(w,eta=.008,loads=False):
    # This intrinsic objective uses all regular material-grid stations. The first
    # two extra points are the two registered markers and carry no area weight.
    t=w[:,1:3];n=np.cross(t[:,0],t[:,1]);A=np.linalg.norm(n,axis=1)
    n/=A[:,None];G=t@t.swapaxes(-1,-2)
    e,b,g=np.einsum('pd,pad->ap',n,w[:,3:])
    v=(b*b-e*g)/A;smooth=np.hypot(v,eta*A)
    val=(v+smooth)/2
    stats=dict(smooth=float(val[2:].mean()),raw=float(np.maximum(v[2:],0.).mean()),area=float(A[2:].mean()))
    if not loads:return stats
    f=(1+v/smooth)/2
    k=f[:,None]*np.column_stack((-g,2*b,-e))/A[:,None]
    dn=np.einsum('pa,pad->pd',k,w[:,3:])
    Gt=np.linalg.solve(G,t);gamma=np.einsum('pad,pd->pa',Gt,dn)
    out=np.zeros_like(w)
    out[:,3:]=k[:,:,None]*n[:,None,:]
    out[:,1:3]=-gamma[:,:,None]*n[:,None,:]+(-f*v+.5*(eta*A)**2/smooth)[:,None,None]*Gt
    out[:2]=0.;out/=len(w)-2
    return stats,out


def global_curvature_directions(m):
    from scipy.sparse.linalg import lsmr
    gradients=[];values=[];fd=[]
    for j,w in enumerate(m.X):
        stats,jet=signed_curvature_integral(w,loads=True);values.append(stats)
        if j in (0,24,48):
            rng=np.random.default_rng(471+j)
            v=rng.standard_normal(w.shape)*.04;h=2.e-5
            plus=signed_curvature_integral(w+h*v);minus=signed_curvature_integral(w-h*v)
            num=(plus['smooth']-minus['smooth'])/(2*h);lin=(jet*v).sum()
            err=float(abs(num-lin)/(1+abs(lin)))
            if err>5.e-5:raise ArithmeticError(('true smooth curvature mass load',j,err))
            fd.append(err)
        spatial=sum(m.B[i].T@jet[:,i] for i in range(1,6)).ravel()
        gradients.append(np.kron(m.W[j],spatial))
    G=np.array(gradients);v=np.array([x['smooth'] for x in values]);C=G-G.mean(axis=0)
    solve=lsmr(sparse.csr_matrix(C),-(v-v.mean()),damp=.12,atol=1.e-9,btol=1.e-9,maxiter=65)
    out=np.zeros(m.nvars);out[:m.nd]=solve[0]
    scores=dict(smooth_span=float(v.max()-v.min()),true_unregularized_span=float(np.ptp([x['raw'] for x in values])),
                first_and_last=[values[0],values[-1]],central_difference_errors=fd,
                all_49_predicted_residual=float(solve[3]),iterations=int(solve[2]),eta=.008)
    return out,scores


def tangency_rows(m):
    """Linear forms on all world controls at actual near-active curvature and ball contacts."""
    rows=[]
    def add(j,terms):
        accum=sparse.csr_matrix((1,3*m.n*m.m))
        for idx,slot,vec in terms:
            accum=accum+sparse.kron(m.B[slot][idx:idx+1],sparse.csr_matrix(vec.reshape(1,3)),format='csr')
        row=sparse.kron(sparse.csr_matrix(m.W[j:j+1]),accum,format='csr')
        width=np.linalg.norm(row.data)
        if width>1e-12:rows.append(row/width)
    for j,w in enumerate(m.X):
        t,n,_,_,_,k,axes=curvature_frame(w)
        for mode in range(2):
            for i in np.argsort(-abs(k[:,mode]))[:5]:
                if abs(k[i,mode])*R<.95:continue
                a=axes[i,mode];axis=a@t[i];zz=a[0]**2*w[i,3]+2*a[0]*a[1]*w[i,4]+a[1]**2*w[i,5]
                gamma=np.linalg.solve(t[i]@t[i].T,t[i]@zz)
                sign=-np.sign(k[i,mode])
                coeff=(a[0]**2,2*a[0]*a[1],a[1]**2)
                add(j,[(i,v+1,2*a[v]*axis-sign*R*gamma[v]*n[i]) for v in range(2)]
                     +[(i,v+3,sign*R*coeff[v]*n[i]) for v in range(3)])
        rate,i,b=select_pair(w)
        if rate>.92:
            d=w[b,0]-w[i,0];sg=np.sign(d@n[i]);c=2*(d-sg*R*n[i])
            coef=np.linalg.solve(t[i]@t[i].T,t[i]@d)
            add(j,[(b,0,c),(i,0,-c),(i,1,2*sg*R*coef[0]*n[i]),(i,2,2*sg*R*coef[1]*n[i])])
    return sparse.vstack(rows,format='csr') if rows else sparse.csr_matrix((0,m.nd))


def normal_modes(m):
    modes=[];labels=[]
    for k,j in enumerate(range(0,len(m.W),4)):
        w=m.X[j];_,n,_,_,_,kappa,v=curvature_frame(w)
        i,q=np.unravel_index(abs(kappa).argmax(),kappa.shape)
        modes.append(m.geometry_direction(k,'curvature',[i],v[i,q],-np.sign(kappa[i,q])*n[i]))
        labels.append(f'curvature {j} {i} {q}')
        _,i,b=select_pair(w);d=w[i,0]-w[b,0]
        modes.append(m.geometry_direction(k,'rolling',[i,b],None,d/np.linalg.norm(d)))
        labels.append(f'rolling {j} {i} {b}')
    return modes,labels


def price(m,x,s):
    world,A=m.finite(x,s)
    if A is None:return None
    val=np.linalg.eigvalsh(A);g=np.array([base.joint.sample_geometry(w) for w in world])
    weighted=procrustes(world[0,:,0],world[-1,:,0],m.macro_weights)[0]
    pair_macro=float(abs(g[-1,3]-g[0,3])/2)
    macro=max(weighted,pair_macro)
    geo=max(0.,R/g[:,:2].min()-1,g[0,2]/D-1,1-macro/(.3*D))
    co,hh=m.parts(x);safe=1+np.minimum(hh[:,0],hh[:,2])*s-abs(hh[:,1])*s/np.sqrt(2)
    out=dict(alpha=s,log=float(abs(val).max()),rms=float(np.mean(val**2)**.5),
             radius=float(g[:,:2].min()),diameter=float(g[0,2]),macro=float(macro),pair_macro=pair_macro,
             weighted_all_O3=weighted,geo=float(geo),global_shared_correction_lower=float(safe.min()),
             active_log=list(map(int,np.unravel_index(abs(val).argmax(),val.shape))))
    h=target_math.metric_correction(m.Htwo,m.labels,(s*hh).reshape(9,6,3),normalized_cross=True)
    cur,area=target_math.intrinsic_curvature(h)
    out['actual_target_curvature_range']=[float(cur.min()),float(cur.max())]
    out['actual_target_area_mesh']=float(area[2:].mean())
    out['maximum_world_position_displacement']=float(np.linalg.norm(world[:,:,0]-m.X[:,:,0],axis=-1).max())
    # Cardinal B-spline and time hat weights are nonnegative and sum to one,
    # which bounds the true world displacement at every surface material.
    out['endpoint_world_control_norms']=[float(np.max(np.linalg.norm(s*co[i],axis=-1))) for i in (0,-1)]
    masses=[signed_curvature_integral(ww) for ww in world]
    out['physical_smooth_mass_span']=float(np.ptp([v['smooth'] for v in masses]))
    out['physical_raw_negative_mass_span']=float(np.ptp([v['raw'] for v in masses]))
    return out,world


def solve_cones(m,dirs,logdirs,A,b,basepeak,basegeo,clips,focal_rows,focal_rhs):
    # Unknowns are physical directions, the relative geometric slack, and the log radius.
    nv=len(dirs);geo=nv;tau=nv+1;N=nv+2
    geom=np.column_stack((A,-np.ones(len(b)),np.zeros(len(b))))
    linear=[geom];rhs=[b]
    for i in range(nv):
        for sign in (1.,-1.):
            row=np.zeros(N);row[i]=sign;linear.append(row[None]);rhs.append([1.])
    rows=np.zeros((2,N));rows[0,geo]=rows[1,tau]=-1;linear.append(rows);rhs.append([0.,0.])
    coef=np.stack(dirs,axis=1)
    for sg in (-1,1):
        linear.append(np.column_stack((sg*coef,np.zeros((len(coef),2)))))
        rhs.append(clips)
    lp=np.vstack(linear);bound=np.concatenate(rhs)
    allA=[sparse.csc_matrix(lp)];allb=[bound];cones=[clarabel.NonnegativeConeT(len(bound))]
    peaks=abs(m.logs).max(axis=-1)
    active=set(map(int,np.argsort(-peaks.ravel())[:220]))
    for j in range(peaks.shape[0]):
        active.update(j*peaks.shape[1]+int(i) for i in np.argsort(-peaks[j])[:7])
    active.update(map(int,np.linspace(0,len(peaks.ravel())-1,95)))
    for ind in sorted(active):
        j,i=divmod(ind,peaks.shape[1]);g=m.R[j,i];J=logdirs[:,j,i]
        for sg in [-1,1]:
            q=np.zeros((3,N));q[0,:nv]=sg*.5*(J[:,0,0]+J[:,1,1]);q[0,tau]=-1
            q[1,:nv]=-.5*(J[:,0,0]-J[:,1,1]);q[2,:nv]=-J[:,0,1]
            vals=[-sg*.5*(g[0,0]+g[1,1]),.5*(g[0,0]-g[1,1]),g[0,1]]
            allA.append(sparse.csc_matrix(q));allb.append(vals);cones.append(clarabel.SecondOrderConeT(3))
    log_cones=len(cones)-1
    allA.extend(focal_rows);allb.extend(focal_rhs);cones.extend([clarabel.SecondOrderConeT(3) for _ in focal_rows])
    orig=sparse.vstack(allA,format='csc');b0=np.concatenate(allb)
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=180
    P=sparse.diags(np.r_[np.full(nv,1.e-7),0.,0.],format='csc')
    def run(idx,limit_i,limit_v):
        q=np.zeros(N);q[idx]=1
        l=np.zeros((1,N));l[0,limit_i]=1
        C=sparse.vstack((orig,sparse.csc_matrix(l)),format='csc')
        ans=clarabel.DefaultSolver(P,q,C,np.r_[b0,limit_v],cones+[clarabel.NonnegativeConeT(1)],settings).solve()
        if str(ans.status) not in ('Solved','AlmostSolved'):
            raise ArithmeticError(('full material cone',str(ans.status)))
        return np.array(ans.x)
    stepI=run(geo,tau,basepeak+.055)
    sol=run(tau,geo,min(basegeo+2e-6,max(stepI[geo],0)+1e-6))
    return sol,dict(geometry_phase_I=float(stepI[geo]),log_epigraph=float(sol[tau]),
                    full_log_soc_count=log_cones,linear_focal_soc_count=len(focal_rows),geometry_rows=len(b))


def main():
    data=np.load(next(Path('.').rglob('genuine-global-centered-distance-torus-with-complete-material-tangent-fields.npz')))
    x=data['registered_six'];g=data['common_target'];z=data['material'];t=data['phase']
    if len(t)!=49:raise ValueError(('missing physical time',len(t)))
    m=material.JetTensor(x,g,z,t)
    m.Htwo=data['common_target_two_jets'];m.labels=z
    fd=material.check(m);markers=macro_witness(m)
    checkpoint=Path("material-coordinate-progress.json")
    checkpoint.write_text(json.dumps(dict(start_rows=len(t)*len(z),finite_difference=fd),indent=2))
    active_forms=tangency_rows(m);dirs=[];names=[];ls=[];projection=[]
    for power in (1,4,10):
        d,rec=m.least_squares(power,iters=52,reg=.12);ls.append(rec)
        world=d.copy();world[m.nd:]=0
        hh=d.copy();hh[:m.nd]=0
        dirs.extend((world,hh));names.extend((f'world normal equations p={power}',f'metric normal equations p={power}'))
        if active_forms.shape[0]:
            from scipy.sparse.linalg import lsmr
            src=world[:m.nd];dual=lsmr(active_forms.T,src,atol=1e-7,btol=1e-7,maxiter=140)
            proj=world.copy();proj[:m.nd]-=active_forms.T@dual[0]
            projection.append(dict(power=power,rows=active_forms.shape[0],
                                   pre=float(np.linalg.norm(active_forms@src)),post=float(np.linalg.norm(active_forms@proj[:m.nd]))))
            dirs.append(proj);names.append(f'world direction tangent to measured contacts p={power}')
        checkpoint.write_text(json.dumps(dict(start_rows=len(t)*len(z),finite_difference=fd,normal_equations=ls),indent=2))
        print('MATERIAL LSMR',power,rec,flush=True)
    np.savez_compressed('complete-log-normal-equation-proposals.npz',controls=np.stack(dirs),phase=t,material=z)
    intrinsic,curvature_response=global_curvature_directions(m)
    dirs.append(intrinsic);names.append('physical all-time smoothed negative-curvature integral response')
    extra,labels=normal_modes(m);dirs.extend(extra);names.extend(labels)
    kept=[];tags=[]
    for d,name in zip(dirs,names):
        co,h=m.parts(d)
        norm=max(abs(co).max()/.065,abs(h).max()/.07)
        if norm>1e-9:
            kept.append(d/norm);tags.append(name)
    dirs=kept;names=tags
    full=[];logdirs=[]
    for v in dirs:
        co,h=m.parts(v);full.append(m.spatial(co));logdirs.append(m.jvp(v))
    full=np.stack(full,axis=-1);logdirs=np.array(logdirs)
    A=[];B=[];dmark=[];prices=[];focal_rows=[];focal_rhs=[];focal_checks=[]
    for j,w in enumerate(x):
        C=full[j];_,_,cur,dk=base.joint.data.linear(w,C);prices.append(base.joint.sample_geometry(w))
        bands,limits,errs=complete_focal_rows(w,C,len(dirs),len(dirs)+2,j%6==0)
        focal_rows.extend(bands);focal_rhs.extend(limits);focal_checks.extend(errs)
        for s in (-1,1):
            a=(s*cur).ravel();ix=np.argsort(-a)[:125]
            A.append(s*R*dk.reshape(-1,len(dirs))[ix]);B.append(1-R*a[ix])
        Cij,b,marks=base.old.points(w,C,j==0,lim=130)
        scale=np.concatenate([np.full(len(i),1/D if name=='diameter' else 1.) for name,i,_ in marks])
        A.append(Cij*scale[:,None]);B.append(b*scale)
        if j in (0,48):
            v=w[0,0]-w[1,0];dmark.append(v@(C[0,0]-C[1,0])/np.linalg.norm(v))
    original=np.array(prices);ch=original[-1,3]-original[0,3]
    if m.use_procrustes:
        load,Q=m.macro_load
        der=np.einsum('pd,pdv->v',load,full[-1,:,0])-np.einsum('pd,pdv->v',load@Q.T,full[0,:,0])
        A.append((-der/(.3*D))[None]);B.append([markers['weighted_macro']/(.3*D)-1])
    else:
        A.append((np.sign(ch)*(dmark[0]-dmark[1])/(.6*D))[None]);B.append([abs(ch)/(.6*D)-1])
    p0=price(m,np.zeros(m.nvars),0)[0]
    clips=np.r_[np.full(m.nd,.08),np.full(m.nvars-m.nd,.09)]
    sol,stats=solve_cones(m,dirs,logdirs,np.vstack(A),np.concatenate(B),p0['log'],p0['geo'],clips,focal_rows,focal_rhs)
    v=np.stack(dirs,axis=1)@sol[:len(dirs)]
    trials=[];best=None;payload={}
    for s in (1.,.75,.5,.375,.25,.125,.0625,.03125):
        pair=price(m,v,s)
        if pair is None:continue
        rec,Y=pair;trials.append(rec)
        feasible=(rec['geo']<=1e-8 and rec['log']<p0['log']) if p0['geo']<=1e-6 else (rec['geo']<p0['geo']-1e-7 and rec['log']<=p0['log']+.055)
        score=(rec['log'],rec['geo']) if p0['geo']<=1e-6 else (rec['geo'],rec['log'])
        if not feasible or rec['global_shared_correction_lower']<=0:continue
        if best is None or score<bestscore:
            best=rec;bestscore=score;co,hh=m.parts(s*v)
            payload=dict(accepted_world_six=Y,physical_material_coefficients=co,shared_metric_coefficients=hh)
    out=dict(baseline=p0,weighted_markers=markers,accepted=best,trials=trials,fd=fd,cone=stats,normal_equations=ls,contact_projection=projection,curvature_response=curvature_response,shape=m.shape,
             focal_fd_max=max(focal_checks),focal_fd_checks=len(focal_checks),
             common_metric_shape=m.hshape,directions=names,active_controls=int(m.nvars),world_controls=int(m.nd))
    np.savez_compressed('true-c4-material-coordinate-world-motion-and-common-tensor-controls.npz',
                        **payload,proposed=v,phase=t,material=z,normal_equation_reduced_solution=sol,real_macro_weights=m.macro_weights)
    Path('full-matrix-normal-equation-material-coordinate-torus-step.json').write_text(json.dumps(out,indent=2))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)


if __name__=='__main__':
    main()
