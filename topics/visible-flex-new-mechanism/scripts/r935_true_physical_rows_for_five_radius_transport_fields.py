"""Fixed-material differential of two tangents and signed secants of intrinsic normal curvature at fixed source profiles."""
import numpy as np
from scipy.optimize import linprog
from r935_radial_transport_of_normalized_physical_latitudes import RadiusTransport,source_profile,center_jet
from r935_project_the_actual_registered_latitudes_with_shared_two_jets import target
from r935_all_cartesian_derivatives_of_the_finite_ring_projection import geometry
from r935_ordered_ball_and_reference_diameter_convex_cuts import Phase,diameter_pair,closest_signed
from r935_bounded_signed_contact_rows_and_close_material_pairs import C,contact_model
from r935_actual_whole_image_witness_and_signed_restoration_columns import hold_model


def inverse_clock(W,t):
    lo=np.zeros_like(t);hi=np.ones_like(t);v=W.coefficients[:,0]
    for _ in range(52):
        y=(lo+hi)/2;d=y+W.basis.radial(y)@v
        lo=np.where(d<t,y,lo);hi=np.where(d<t,hi,y)
    y=(lo+hi)/2;y=np.where(t==0.,0.,np.where(t==1.,1.,y))
    debit=np.max(abs(y+W.basis.radial(y)@v-t),initial=0.)
    if not np.isfinite(debit) or debit>7e-12:raise ArithmeticError('source-coordinate inverse failed')
    return y


def moving_jet(W,t,profile):
    y=inverse_clock(W,t)
    h,hy,hyy=[W.basis.radial(y,nu=i)@W.coefficients for i in (0,1,2)]
    v=1/(1+hy[:,0]);a=-hyy[:,0]*v**3
    R,Ry,Ryy=target(W.base,y);Rx=Ry*v;Rxx=Ryy*v*v+Ry*a
    X,Xt,Xp,Xtt,Xtp,Xpp=profile.swapaxes(0,1)
    b=lambda x:x[:,None]
    O,Ot,Ott=center_jet(W.parent,t,W.origin,W.centered)
    return np.stack((O+h[:,1:4]+b(R)*X,Ot+hy[:,1:4]*b(v)+b(Rx)*X+b(R)*Xt,b(R)*Xp,
               Ott+hyy[:,1:4]*b(v*v)+hy[:,1:4]*b(a)+b(Rxx)*X+2*b(Rx)*Xt+b(R)*Xtt,
               b(Rx)*Xp+b(R)*Xtp,b(R)*Xpp),axis=1)


def rayleigh(six,vs):
    t=six[:,1:3];n=np.cross(t[:,0],t[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    ra,rb=vs.T;w=np.column_stack((ra**2,2*ra*rb,rb**2))
    num=np.einsum('ni,nic,nc->n',w,six[:,3:],n)
    v=np.einsum('ni,nic->nc',vs,t)
    return num/np.einsum('nc,nc->n',v,v)


def real_rows(W,grids,geometry_rows,rules):
    dim=W.coefficients.size;matrix=[];res=[];pencils=[];constraints=[];slack=[];samples=[]
    def frame(g,indices,phase,category):
        k=np.asarray(indices,int);mask=phase.iy[k]>=0
        H=np.zeros((len(k),3,3,dim))
        if np.any(mask):
            m=k[mask];y=phase.y[phase.iy[m]];theta=phase.p[phase.ip[m]]+phase.beta
            V=W.columns(y,theta);co,si=np.cos(phase.beta),np.sin(phase.beta)
            # The original moving sheet is first rotated by -beta, then reflected for its lower component.
            H[mask,:,0]=co*V[:,:,0]+si*V[:,:,1]
            H[mask,:,1]=-si*V[:,:,0]+co*V[:,:,1]
            H[mask,:,2]=phase.sign[m,None,None]*V[:,:,2]
        return H
    domains=[];raw_meta=[];contact_meta=[];hold_meta=[]
    for i,g in enumerate(grids):
        bare=g.B;clock=g.L
        phases={b:Phase(W,g,b) for b in g.phases};zero=phases[0.]
        D,pair=diameter_pair(zero.base[:,0]);a,b=pair
        edge=(zero.base[a,0]-zero.base[b,0])/D
        dP=frame(g,[a,b],zero,'diameter')[:,0];dD=edge@(dP[0]-dP[1]);tau=.03*D
        V=W.columns(g.y,g.p)
        normal_units=np.einsum('nab,nbck->nack',np.linalg.inv(clock),V[:,1:3])
        sym=np.einsum('nic,njck->nijk',bare,normal_units);sym+=sym.swapaxes(1,2).copy()
        F=bare@bare.swapaxes(1,2)-np.eye(2)
        scale=np.sqrt((g.radial_weights[:,None]*g.angular_weights[None,:]).ravel())
        scale*=np.sqrt(.12+(np.max(abs(np.linalg.eigvalsh(F)),axis=1)/max(.001,np.max(abs(np.linalg.eigvalsh(F)))))**3)
        J=np.stack((sym[:,0,0],np.sqrt(2.)*sym[:,0,1],sym[:,1,1]),axis=1)
        rr=np.stack((F[:,0,0],np.sqrt(2.)*F[:,0,1],F[:,1,1]),axis=1)
        matrix.append((scale[:,None,None]*J).reshape(-1,dim));res.append((scale[:,None]*rr).ravel())
        pencils.append((bare@bare.swapaxes(1,2),J));domains.append((phases,D,dD))
        _,_,(t,p,_,_),_,_=W.state(g.y,g.p)
        prof=source_profile(W.parent,t,p,W.origin,W.centered)
        un=moving_jet(W,t,prof);lam,axes,_,_=geometry(un);ids,spec=np.nonzero(abs(lam)*tau>rules['curvature_on'])
        if len(ids):
            pick=np.argsort(-abs(lam[ids,spec]))[:rules['curvature_sites']];ids=ids[pick];spec=spec[pick]
            v=axes[ids,spec];r=lam[ids,spec]
            K=np.zeros((len(ids),dim));steps=np.asarray(rules['curvature_steps'])
            for j in range(dim):
                kind=j%5
                if kind==4:
                    # Angular shifts only reparametrize each source circle.
                    continue
                ds=steps[kind]
                for sign in (1,-1):
                    delta=np.zeros_like(W.coefficients);delta.flat[j]=sign*ds
                    A=RadiusTransport(W.parent,W.basis,W.coefficients+delta,W.origin,W.centered)
                    K[:,j]+=sign*rayleigh(moving_jet(A,t[ids],prof[ids]),v)/(2*ds)
            signed=tau*K+.03*r[:,None]*dD
            constraints.append(np.sign(r)[:,None]*signed);slack.append(1.-abs(tau*r))
            raw_meta.append(dict(grid=i,t=t[ids],theta=p[ids],profile=prof[ids],v=v,D=D,pair=pair,
                                base=r,prediction=signed))
        samples.append(dict(grid=i,diameter=D,vertices=list(map(int,pair)),curvature_rows=len(ids)))
    # Actual ordered contact and whole-image witnesses already select distinct material and phase labels.
    _,_,contact=contact_model(W,grids,W.basis,rules['pairs_per_sign'],rules['contact_band'])
    for e in contact:
        if not e['sources']:continue
        i=next(n for n,g in enumerate(grids) if g.observer.id==e['grid'])
        ph,D,dD=domains[i];P=ph[e['beta']];sg=e['sign'];tau=.03*D
        a=np.asarray(e['sources']);b=np.asarray(e['targets']);d=P.base[b,0]-P.base[a,0];t=P.base[a,1:3]
        dd=np.einsum('ni,ni->n',d,d);den=dd+C*tau*tau
        n=np.cross(t[:,0],t[:,1]);n/=np.linalg.norm(n,axis=1)[:,None];nd=np.einsum('ni,ni->n',n,d)
        v=(2*sg*tau*nd-dd)/den
        hc=2*(sg*tau*n-(1+v[:,None])*d)/den[:,None]
        z=frame(grids[i],a,P,'contact');zq=frame(grids[i],b,P,'contact')
        gradient=np.einsum('ni,nik->nk',hc,zq[:,0]-z[:,0])
        cov=np.linalg.solve(t@t.swapaxes(1,2),np.einsum('nic,nc->ni',t,d)[...,None])[...,0]
        gradient-=((2*sg*tau/den)[:,None]*np.einsum('ni,nc,nick->nk',cov,n,z[:,1:3]))
        gradient+=((.06*(sg*nd-v*C*tau)/den)[:,None]*dD)
        constraints.append(gradient);slack.append(-v-rules['ball_buffer']*dd/den)
        contact_meta.append(dict(grid=i,beta=e['beta'],sign=sg,sources=a,targets=b))
    _,_,hold=hold_model(W,grids,W.basis,geometry_rows)
    for e in hold:
        i=next(n for n,g in enumerate(grids) if g.observer.id==e['grid'])
        ph,D,dD=domains[i];P=ph[e['source_phase']];T=ph[e['target_phase']]
        ids=e['face'];wt=np.asarray(e['weights']);ix=e['source']
        unit=(P.base[ix,0]-wt@T.base[ids,0])/e['distance']
        z=frame(grids[i],[ix],P,'hold')[0,0];zq=frame(grids[i],ids,T,'hold')[:,0]
        grad=.3*dD-unit@(z-np.einsum('i,ick->ck',wt,zq))
        constraints.append(grad[None,:]);slack.append(np.array([e['distance']-.3*D]))
        hold_meta.append(dict(grid=i,phases=[e['source_phase'],e['target_phase']],a=ix,ids=ids,wt=wt))
    return (np.vstack(matrix),np.concatenate(res),pencils,np.vstack(constraints) if constraints else np.zeros((0,dim)),
            np.concatenate(slack) if slack else np.empty(0),samples,dict(curvature=raw_meta,contact=contact_meta,hold=hold_meta))

def evaluate_selected(W,grids, samples, selected):
    phases={}
    def ph(i,b):
        if (i,b) not in phases:phases[i,b]=Phase(W,grids[i],b)
        return phases[i,b].base
    measured=[];D=[]
    for i,(g,sample) in enumerate(zip(grids,samples,strict=True)):
        six=W.orbit(g.y,g.p,0.)['six'];T=np.linalg.solve(g.L,six[:,1:3]);G=T@T.swapaxes(1,2)
        a,b=sample['vertices'];X=ph(i,0.)[:,0];D.append(np.linalg.norm(X[a]-X[b]))
        measured.append(np.stack((G[:,0,0],np.sqrt(2.)*G[:,0,1],G[:,1,1]),axis=1))
    physics=[]
    for e in selected['curvature']:
        six=moving_jet(W,e['t'],e['profile'])
        physics.extend(.03*D[e['grid']]*np.sign(e['base'])*rayleigh(six,e['v']))
    for e in selected['contact']:
        i=e['grid'];P=ph(i,e['beta']);a=e['sources'];b=e['targets'];tau=.03*D[i]
        z=P[b,0]-P[a,0];t=P[a,1:3];dd=np.einsum('ni,ni->n',z,z)
        N=np.cross(t[:,0],t[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
        physics.extend((2*e['sign']*tau*np.einsum('ni,ni->n',N,z)-dd)/(dd+C*tau*tau))
    for e in selected['hold']:
        i=e['grid'];p0,p1=e['phases'];z=ph(i,p0)[e['a'],0]-e['wt']@ph(i,p1)[e['ids'],0]
        physics.append(.30*D[i]-np.linalg.norm(z))
    return measured,np.asarray(physics)


def full_check(W,grids,model,seed,step):
    J,r,pencils,physical,allow,samples,data=model
    rng=np.random.default_rng(seed);v=rng.normal(size=W.coefficients.shape);v/=np.linalg.norm(v)
    pair=[]
    for sign in (1.,-1.):
        T=RadiusTransport(W.parent,W.basis,W.coefficients+sign*step*v,W.origin,W.centered)
        pair.append(evaluate_selected(T,grids,samples,data))
    reports=[]
    def compare(kind,a,b):
        d=a-b;reports.append(dict(block=kind,rows=len(a),maximum=float(np.max(abs(d),initial=0.)),
            relative=float(np.linalg.norm(d)/max(1.,np.linalg.norm(a)))))
    for i,(_,m) in enumerate(pencils):
        actual=(pair[0][0][i]-pair[1][0][i])/(2*step)
        compare('full material Gram '+str(i),actual.ravel(),(m@v.ravel()).ravel())
    actual=(pair[0][1]-pair[1][1])/(2*step)
    counts=[sum(len(e['base']) for e in data['curvature']),sum(len(e['sources']) for e in data['contact']),len(data['hold'])]
    off=0
    for n,name in zip(counts,('source-label signed normal curvature','both ordered normal balls','registered image support'),strict=True):
        compare(name,actual[off:off+n],physical[off:off+n]@v.ravel());off+=n
    if off!=len(actual):raise ValueError('incorrect physical check layout')
    return reports


def directions(W,model,rules):
    J,r,pencils,phys,allow,_,_=model;dim=W.coefficients.size;ans=[]
    width=np.broadcast_to(np.asarray(rules['component_trust'])[None,:],W.coefficients.shape).ravel()
    spl=W.basis.radial;rc=spl.c;k=spl.k;dt=spl.t[k+1:len(rc)+k]-spl.t[1:len(rc)]
    derivative=k*np.diff(rc,axis=0)/dt[:,None]
    clock=np.zeros((len(dt),dim));clock[:,::5]=-derivative
    clock_rhs=1.-rules['clock_floor']+derivative@W.coefficients[:,0]
    for weight in rules['least_squares_weights']:
        bad=allow<rules['close_to_active']
        M=np.vstack((J/np.sqrt(len(J)),weight*phys[bad]/np.sqrt(max(1,sum(bad)))))
        residual=np.r_[r/np.sqrt(len(r)),-weight*np.minimum(allow[bad],0.)/np.sqrt(max(1,sum(bad)))]
        x=np.linalg.lstsq(np.vstack((M*width,np.eye(dim)*rules['ridge'])),
                           np.r_[-residual,np.zeros(dim)],rcond=rules['rcond'])[0]
        q=width*x/max(1.,float(np.max(abs(x))))
        ans.append((q.reshape(W.coefficients.shape),dict(method='weighted five-field solve',weight=weight)))
    # At a fixed label this is the three-component affine Gram update. Its actual finite value is remeasured.
    for physical_cost in rules['spectral_physical_weights']:
        A=[np.column_stack((clock,np.zeros((len(clock),2)))),
           np.column_stack((phys,np.zeros(len(phys)),-np.ones(len(phys))))]
        rhs=[clock_rhs,allow];x=np.zeros(dim);best=None;peak=np.inf;history=[]
        for it in range(rules['separations']+1):
            current=0.
            for A0,gradient in pencils:
                B=(gradient@x)[:,[0,1,1,2]].reshape(-1,2,2)
                B[:,0,1]/=np.sqrt(2.);B[:,1,0]/=np.sqrt(2.)
                C=A0+B;e,V=np.linalg.eigh(C);current=max(current,float(np.max(abs(e-1.))))
                for spec,sign in ((0,-1.),(1,1.)):
                    value=sign*(e[:,spec]-1.);ix=np.argsort(-value)[:rules['cuts_per_sign']]
                    u=V[ix,:,spec];w=sign*np.column_stack((u[:,0]**2,np.sqrt(2.)*u[:,0]*u[:,1],u[:,1]**2))
                    H=np.einsum('ni,nij->nj',w,gradient[ix])
                    A.append(np.column_stack((H,-np.ones(len(ix)),np.zeros(len(ix)))));rhs.append(H@x-value[ix])
            history.append(dict(actual_affine_maximum=current,epigraph=None if not np.isfinite(peak) else peak))
            if it==rules['separations'] or current<=peak+rules['linear_tolerance'] and best is not None:break
            sol=linprog(np.r_[np.zeros(dim),1.,physical_cost],A_ub=np.vstack(A),b_ub=np.concatenate(rhs),
                        bounds=[(-w,w) for w in width]+[(0.,None),(0.,None)],method='highs')
            if not sol.success:
                history.append(dict(status=sol.status,message=sol.message));break
            x=sol.x[:dim];peak=float(sol.x[-2]);best=x.copy()
        if best is not None:ans.append((best.reshape(W.coefficients.shape),dict(method='coupled five-field spectral solve',
                            physical_cost=physical_cost,separation=history)))
    return ans

def scan_actual_short_pairs(shell,grids,limit):
    """Inspect the true intervening path of an ordered negative ball pair on one moving sheet."""
    rows=[]
    for gi,g in enumerate(grids):
        zero=Phase(shell,g,0.);D,pair=diameter_pair(zero.base[:,0]);tau=.03*D
        for beta in g.phases:
            H=zero if beta==0 else Phase(shell,g,beta)
            for sign,targets,vio in closest_signed(H.base,D):
                bad=np.flatnonzero(vio>1e-13)
                if len(bad)>limit:bad=bad[np.argsort(-vio[bad])[:limit]]
                for a in bad:
                    b=targets[a]
                    if min(H.iy[a],H.iy[b])<0 or H.sign[a]!=H.sign[b]:continue
                    y0,y1=H.y[H.iy[[a,b]]];p0,p1=H.p[H.ip[[a,b]]]+beta
                    dp=(p1-p0+np.pi)%(2*np.pi)-np.pi
                    d=H.base[b,0]-H.base[a,0];N=np.cross(H.base[a,1],H.base[a,2]);N/=np.linalg.norm(N)
                    rows.append((float(vio[a]),gi,D,int(a),int(b),int(sign),float(beta),float(y0),float(p0),
                                 float(y1-y0),float(dp),float(abs(N@d)),float(d@d)))
    chosen=[];seen=set();reports=[]
    for event in sorted(rows,reverse=True):
        violation,gi,D,a,b,sign,beta,y0,p0,dy,dp,normal_disp,dd=event
        key=(round(y0,9),round((p0%(2*np.pi)),5),round(dy,9),round(dp,5))
        if key in seen or dd<=1e-24:continue
        seen.add(key);tau=.03*D
        ts=np.linspace(0.,1.,21)
        y=y0+dy*ts;p=p0+dp*ts
        f=shell.orbit(y,p,0.)['six'];ks=geometry(f)[0]
        peak=np.unravel_index(np.argmax(abs(ks)),ks.shape);i,j=peak
        lengths=[]
        for order in (8,16):
            u,w=np.polynomial.legendre.leggauss(order);v=(u+1)/2
            X=shell.orbit(y0+v*dy,p0+v*dp,0.)['six']
            lengths.append(float(w@np.linalg.norm(dy*X[:,1]+dp*X[:,2],axis=1)/2))
        L=lengths[-1]
        projected_bound=None if L>np.pi*tau/2 else 2*tau*np.sin(L/(2*tau))**2
        info=dict(grid=gi,beta=beta,source=a,target=b,sign=sign,squared_violation=violation,
                  original_source=[y0,p0],original_target=[y0+dy,p0+dp],squared_chord=dd,
                  source_normal_projection=normal_disp,observed_arc_lengths=lengths,
                  comparison_from_quadrature=projected_bound,directed_arc_upper=False,
                  peak_location=[float(y[i]),float(np.remainder(p[i],2*np.pi))],
                  measured_curvature=float(ks[i,j]),measured_radius_product=float(abs(ks[i,j])*tau))
        reports.append(info);chosen.append(info['peak_location'])
        if len(chosen)>=limit:break
    return reports,chosen


def latitude_modes(g,profile=False):
    """Consume already evaluated material tangents. No new surface or geometry evaluation."""
    ny,np_=g.shape
    C=(g.B@g.B.swapaxes(1,2)).reshape(ny,np_,2,2)
    wy=g.radial_weights*g.mass;wy=wy/np.sum(wy)
    wp=np.array(g.angular_weights,float);wp=wp/np.sum(wp)
    D=np.eye(2);R=C-D
    avg=np.einsum('p,ypij->yij',wp,R);osc=R-avg[:,None]
    total=np.einsum('y,p,ypij,ypij->',wy,wp,R,R)
    bias=np.einsum('y,yij,yij->',wy,avg,avg)
    wave=np.einsum('y,p,ypij,ypij->',wy,wp,osc,osc)
    e,U=np.linalg.eigh(R);i,j,k=np.unravel_index(np.argmax(abs(e)),e.shape)
    v=U[i,j,:,k];mean_at=float(v@avg[i]@v);angular_at=float(v@osc[i,j]@v)
    def radius(z):return np.max(abs(np.linalg.eigvalsh(z)),axis=-1)
    def mean_reference(n):
        l=np.linalg.inv(np.linalg.cholesky(n));a=l[:,None]@C@l[:,None].swapaxes(2,3)
        return np.max(radius(a-D),axis=1)
    M=avg+D;diag=M.copy();diag[:,0,1]=diag[:,1,0]=0.
    mu=mean_reference(M);du=mean_reference(diag)
    ylabels=g.y.reshape(g.shape)[:,0];plabels=g.p.reshape(g.shape)[0]
    # Directional range witnesses give a lower bound even after changing all three axisymmetric entries.
    nvec=32;a=np.arange(nvec)*np.pi/nvec
    units=np.column_stack((np.cos(a),np.sin(a)))
    lower=np.zeros(ny);witness=None
    for n in units:
        q=np.einsum('i,ypij,j->yp',n,C,n)
        if q.min()<=0:raise ArithmeticError('singular actual angular comparison')
        lo=q.min(axis=1);hi=q.max(axis=1);val=(hi-lo)/(hi+lo);yy=int(val.argmax())
        if witness is None or val[yy]>witness['eta_lower']:
            ia=int(np.argmin(q[yy]));ib=int(np.argmax(q[yy]))
            witness=dict(eta_lower=float(val[yy]),y=float(ylabels[yy]),p_min=float(plabels[ia]),
                         p_max=float(plabels[ib]),quadratic_values=[float(lo[yy]),float(hi[yy])],
                         unit_in_frozen_frame=n.tolist())
        lower=np.maximum(lower,val)
    component_bias=np.einsum('y,yij,yij->ij',wy,avg,avg)
    component_wave=np.einsum('y,p,ypij,ypij->ij',wy,wp,osc,osc)
    fx=lambda h:[float(h[0,0]),float(2*h[0,1]),float(h[1,1])]
    peak_osc=radius(osc);ow=tuple(map(int,np.unravel_index(np.argmax(peak_osc),peak_osc.shape)))
    summary=dict(peak_eigenvalue_residual=float(e[i,j,k]),peak_location=[float(ylabels[i]),float(plabels[j])],
         same_peak_signed_contributions=[mean_at,angular_at],mean_peak=float(radius(avg).max()),
         angular_peak=float(peak_osc[ow]),angular_peak_location=[float(ylabels[ow[0]]),float(plabels[ow[1]])],
         squared_frobenius=[float(total),float(bias),float(wave)],pythagoras_debit=float(abs(total-bias-wave)),
         weighted_l2_mean_fraction=float(bias/total) if total>0 else None,
         component_squared_mean=fx(component_bias),component_squared_angular=fx(component_wave),
         fixed_current_nonzero_mode_floor=witness,formal_mean_metric_peak=float(mu.max()),
         formal_diagonal_mean_metric_peak=float(du.max()))
    if profile:
        scale=g.L.reshape(ny,np_,2,2)[:,0];world=scale@M@scale.swapaxes(1,2)
        summary['radii']=dict(y=ylabels.tolist(),mean_of_actual_three_Gram=world[:,[0,0,1],[0,1,1]].tolist(),
                          current_mean_residual=avg[:,[0,0,1],[0,1,1]].tolist(),
                          angular_spectral_floor=lower.tolist(),formal_mean_eta=mu.tolist(),formal_diagonal_eta=du.tolist())
    return summary
