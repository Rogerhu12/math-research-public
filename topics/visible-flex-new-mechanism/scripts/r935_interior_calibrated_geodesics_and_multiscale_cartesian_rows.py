"""Finite interior geodesic endpoint constraints on the same broad-shoulder material. Public numerical sampler."""
from functools import lru_cache
import numpy as np
from scipy import sparse as sp
from scipy.optimize import linprog
from numpy.polynomial.legendre import leggauss
from r935_actual_broad_shoulder_and_shared_closed_material import A,B
from r935_whole_core_sparse_cartesian_spline_differential import scaled,Differential

HELD_RADIUS=.03*(47/20)

@lru_cache(maxsize=None)
def rule(n):return leggauss(n)


def piece_bounds(material,low,high):
    """Use the analytic outer branches and all intersecting finite turn controls."""
    if not 0<=low<high<=1:raise ValueError('invalid material band')
    candidates=[]
    if low<A:
        candidates.append(material.reference(np.array([low,min(A,high)]))['material_radius'])
    if high>B:
        candidates.append(material.reference(np.array([max(B,low),high]))['material_radius'])
    if high>A and low<B:
        pi=material.turn
        a=(B-min(B,high))/(B-A);b=(B-max(A,low))/(B-A)
        mask=(pi.x[:-1]<=b)&(pi.x[1:]>=a)
        if not mask.any():raise ValueError('missing turn table cell')
        candidates.append(pi.c[:,mask,0].ravel())
    vals=np.concatenate(candidates)
    if not np.isfinite(vals).all() or vals.min()<=0:raise ArithmeticError('invalid material radius controls')
    return float(vals.min()),float(vals.max())


def arc(material,lo,hi,j,order):
    if lo==hi:return np.zeros(2)
    if not (0<=lo<hi<=1):raise ValueError('invalid increasing radial arc')
    bp=np.unique(np.r_[lo,hi,material.cuts,B-(B-A)*material.turn.x])
    bp=bp[(bp>=lo)&(bp<=hi)]
    mid=(bp[1:]+bp[:-1])/2;half=np.diff(bp)/2
    nodes,weights=rule(order);y=(mid[:,None]+half[:,None]*nodes).ravel()
    vals=material.reference(y);D=vals['material_radius'];m=vals['m']/D
    z=1.-(j/D)**2
    if z.min()<=0:raise ArithmeticError('geodesic reached the turning radius')
    w=(half[:,None]*weights).ravel()*m/np.sqrt(z)
    return np.array([w.sum(),np.sum(w*j/D**2)])


def rays(material,prescription):
    # All endpoint labels, the actual target and every quadrature order enter the cache key.
    def read():
        tracks=[];debit=[]
        for u in prescription['centers']:
            for width in prescription['halfwidths']:
                lo=max(.0,u-width);hi=min(1.,u+width)
                if hi-lo<=width:continue
                left=max(0.,lo-prescription['guard']*width);right=min(1.,hi+prescription['guard']*width)
                Dmin,Dmax=piece_bounds(material,left,right)
                for frac in prescription['momenta']:
                    if abs(frac)>=1:raise ValueError('angular momentum must be separated from the minimum radius')
                    j=frac*Dmin;res=[]
                    for n in prescription['orders']:
                        L,alpha=arc(material,lo,hi,j,n)
                        r0=arc(material,left,lo,0.,n)[0];r1=arc(material,hi,right,0.,n)[0]
                        radial=arc(material,lo,hi,0.,n)[0]
                        E=min(2*r0+radial,2*r1+radial)
                        res.append(np.array([L,alpha,E]))
                    L,alpha,E=res[-1];uncert=abs(res[0]-res[-1])
                    if abs(alpha)>=np.pi:continue
                    if not np.isfinite([*res[0],*res[-1]]).all():raise ArithmeticError('invalid material quadrature')
                    lower=L if j==0. else min(L,E)
                    debt=float(max(uncert[0],uncert[2])+Dmax*uncert[1])
                    tracks.append([lo,hi,float(alpha),float(lower),float(L),float(j),float(E),float(left),float(right)])
                    debit.append(debt)
        # A parallel need not be a geodesic. Its own arc supplies the upper bound.
        # The closed one-form Dmin*dphi and the cost of reaching a band boundary supply the lower one.
        for center in prescription['centers']:
            left=max(0.,center-prescription['parallel_guard']);right=min(1.,center+prescription['parallel_guard'])
            Dmin,_=piece_bounds(material,left,right)
            D0=float(material.reference(np.array([center]))['material_radius'][0])
            for a in prescription['parallel_angles']:
                if not 0<abs(a)<np.pi:raise ValueError('a short material longitude increment is required')
                escape=[2*min(arc(material,left,center,0.,n)[0],arc(material,center,right,0.,n)[0])
                        for n in prescription['orders']]
                ell=min(Dmin*abs(a),escape[-1]);L=D0*abs(a)
                tracks.append([center,center,float(a),float(ell),float(L),0.,float(escape[-1]),left,right])
                debit.append(float(abs(escape[-1]-escape[0])))
        return dict(tracks=tracks,order_discrepancy=debit,directed=False)
    return material.book.unit('actual oblique lengths and material endpoints in the prescribed broad shoulder',
            [material.tag(),prescription],read)


def spaces(T,basis,grid):
    rr=rays(T.base,grid);v=np.asarray(rr['tracks'])
    p=np.arange(grid['angles'])*(2*np.pi/grid['angles'])+grid['angular_offset']
    y0=np.repeat(v[:,0],len(p));y1=np.repeat(v[:,1],len(p))
    p0=np.tile(p,len(v));p1=p0+np.repeat(v[:,2],len(p))
    ell=np.repeat(v[:,3],len(p));L=np.repeat(v[:,4],len(p))
    r=HELD_RADIUS
    if np.any([ell.min()<=0,L.min()<=0]):raise ArithmeticError('degenerate material path')
    positions=[]
    for y,q in ((y0,p0),(y1,p1)):
        parts=[]
        for i in range(0,len(y),grid['batch']):
            parts.append(T.orbit(y[i:i+grid['batch']],q[i:i+grid['batch']],0.)['six'][:,0])
        positions.append(np.vstack(parts))
    chord=positions[1]-positions[0]
    H=basis.matrices(y1,p1)[0]-basis.matrices(y0,p0)[0]
    H.eliminate_zeros()
    form=np.column_stack((y0,p0,y1,p1))
    region=np.repeat(v[:,[5,7,8]],len(p),axis=0)
    def report(u):
        c=np.linalg.norm(u,axis=1)
        high=c*c/(L*L)-1
        d=2*r*np.arcsin(np.clip(c/(2*r),0.,1.))
        low=np.where(c<2*r,1-(d/ell)**2,-1.)
        im=int(high.argmax());jm=int(low.argmax())
        current_close=np.flatnonzero(c<=1e-12)
        return dict(upper=max(0.,float(high[im])),lower=max(0.,float(low[jm])),
                    upper_site=form[im].tolist(),lower_site=form[jm].tolist(),
                    upper_calibration=region[im].tolist(),lower_calibration=region[jm].tolist(),
                    upper_actual_chord=float(c[im]),lower_actual_chord=float(c[jm]),
                    prescribed_limits=[float(L[im]),float(ell[jm])],r=r,n=len(form),
                    quadrature_debit=float(max(rr['order_discrepancy'],default=0.)),directed=False,
                    coincident_labels=form[current_close[:8]].tolist(),coincident_count=len(current_close))
    return dict(raw=chord,H=H,ell=ell,L=L,labels=form,r=r,measure=report,initial=report(chord))


def assemble(H,w):
    return sp.hstack([scaled(H,w[:,k]) for k in range(3)],format='csr')


def propose(models,basis,cfg,physical=None):
    """Convex inner bound for the lower chord and exact ball for the upper chord; all amplitudes are finite."""
    M=sp.vstack([v['H'] for v in models],format='csr')
    z=np.vstack([v['raw'] for v in models]);d=np.linalg.norm(z,axis=1)
    L=np.concatenate([v['L'] for v in models]);ell=np.concatenate([v['ell'] for v in models]);r=HELD_RADIUS
    if d.min()<=1e-12:
        return [],dict(status='distinct labels have an unresolved short or coincident chord',
                       indices=np.flatnonzero(d<=1e-12)[:20].tolist())
    base=max(max(v['initial']['upper'],v['initial']['lower']) for v in models)
    if not np.isfinite(base) or base<=cfg['tolerance']:
        return [],dict(status='no finite separated chord violation',tolerance=cfg['tolerance'],initial=base)
    direction=z/d[:,None];domain=3*basis.size;zero=np.zeros(domain)
    limits=[(-cfg['amplitude'],cfg['amplitude'])]*domain+[(0.,None)]
    low=0.;high=min(1.,base);choices=[];history=[]
    for b in range(cfg['bisections']):
        eta=(low+high)/2;u=np.sqrt(1+eta)*L;lb=2*r*np.sin(.5*np.minimum(np.sqrt(1-eta)*ell/r,np.pi))
        x=zero.copy();mat=[];rhs=[];best=None;saved=[]
        if physical is not None:
            P,allowed=physical
            if P.shape[1]!=domain or len(allowed)!=P.shape[0]:raise ValueError('misaligned closed physical rows')
            if P.shape[0]:
                mat.append(sp.hstack([P,sp.csr_matrix((len(allowed),1))],format='csr'));rhs.append(allowed)
        for k in range(cfg['cuts']+1):
            V=z+M@x.reshape(3,-1).T;norm=np.linalg.norm(V,axis=1)
            up=(norm-u)/L;down=(lb-np.sum(direction*V,axis=1))/ell
            m=float(max(up.max(),down.max()))
            if m<=cfg['tolerance']:
                best=x.copy();saved.append(dict(actual_upper_oriented_lower=m));break
            if k==cfg['cuts']:break
            for sign,err in ((1,up),(-1,down)):
                ix=np.flatnonzero(err>cfg['tolerance'])
                if not len(ix):continue
                ix=ix[np.argsort(err[ix])[-cfg['rows_per_sign']:]]
                w=V[ix]/norm[ix,None] if sign>0 else -direction[ix]
                val=u[ix] if sign>0 else -lb[ix];scale=L[ix] if sign>0 else ell[ix]
                A=assemble(M[ix],w/scale[:,None]);target=(val-np.sum(w*z[ix],axis=1))/scale
                mat.append(sp.hstack((A,sp.csr_matrix(-np.ones((len(ix),1)))),format='csr'));rhs.append(target)
            solver=linprog(np.r_[zero,1.],A_ub=sp.vstack(mat,format='csr'),b_ub=np.concatenate(rhs),
                    bounds=limits,method='highs')
            if not solver.success:
                saved.append(dict(status=int(solver.status),message=solver.message));break
            x=solver.x[:-1];saved.append(dict(support_slack=float(solver.x[-1]),actual_before=m))
            if solver.x[-1]>cfg['tolerance']:break
        history.append(dict(eta=eta,accepted=best is not None,cuts=saved))
        if best is None:low=eta
        else:
            high=eta;co=best.reshape(3,-1).T
            checks=[v['measure'](v['raw']+v['H']@co) for v in models]
            choices.append((co,dict(method='finite calibrated geodesic endpoint solve',mode='closed physical tangents' if physical is not None else 'spatial chord bounds',
                              eta=eta,peak=max(max(c['upper'],c['lower']) for c in checks),before=base)))
    return choices,dict(initial=base,steps=history,active_spaces=[m['initial'] for m in models])


def physical_rows(S,grids,geom,basis,cfg):
    from r935_ordered_ball_and_reference_diameter_convex_cuts import Phase,diameter_pair
    from r935_full_log_metric_and_ordered_contact_spline_derivatives import sample_row
    from r935_bounded_signed_contact_rows_and_close_material_pairs import contact_model
    from r935_actual_whole_image_witness_and_signed_restoration_columns import hold_model
    C,_,co=contact_model(S,grids,basis,cfg['contacts'],-.18)
    H,_,ho=hold_model(S,grids,basis,geom)
    matrices=[C,H]
    allow=[np.array([max(0.,-v)+cfg['physics_allow'] for e in co for v in e['signed_normalized']]),
           np.array([max(0.,e['distance']-.3*e['diameter'])+cfg['physics_allow'] for e in ho])]
    direct=[];diameters=[]
    for g in grids:
        J=Differential(g,S.orbit(g.y,g.p,0.)['six'],basis)
        direct.append(J)
        zero=Phase(S,g,0.);D,(a,b)=diameter_pair(zero.base[:,0]);v=(zero.base[a,0]-zero.base[b,0])/D
        diameters.append(float(D))
        dD=sample_row(zero,basis,[a],0,v[None])-sample_row(zero,basis,[b],0,v[None])
        for k in range(2):
            cur=J.curv[:,k];ix=abs(.03*D*cur)>cfg['curvature_on']
            if not ix.any():continue
            grad=.03*D*J.curv_row(k)[ix]+sp.csr_matrix((.03*cur[ix])[:,None])@dD
            matrices.append(scaled(grad,np.sign(cur[ix])))
            allow.append(np.maximum(0.,1.-abs(.03*D*cur[ix]))+cfg['physics_allow'])
        eig,V=np.linalg.eigh(g.B@g.B.swapaxes(1,2));peak=np.max(abs(eig-1.))
        n=len(g.y);a,b,c=[J.jac[j*n:(j+1)*n] for j in range(3)]
        for k,sign in ((0,-1.),(1,1.)):
            err=sign*(eig[:,k]-1.)
            ix=np.flatnonzero(err>peak*cfg['gram_on'])
            if not len(ix):continue
            x,y=V[ix,:,k].T
            matrices.append(sign*(scaled(a[ix],x*x)+scaled(b[ix],np.sqrt(2)*x*y)+scaled(c[ix],y*y)))
            allow.append(peak-err[ix]+cfg['gram_allow'])
    return (sp.vstack(matrices,format='csr'),np.concatenate(allow)),direct,diameters


def least_squares(models,direct,physical,basis,rules):
    from scipy.sparse.linalg import lsmr
    A,r=[],[]
    for e in models:
        z=e['raw'];d=np.linalg.norm(z,axis=1)
        if np.min(d)<=1e-12:continue
        hi=e['L'];lo=2*HELD_RADIUS*np.sin(.5*np.minimum(e['ell']/HELD_RADIUS,np.pi))
        # Only the actual excess relative to the zero-eta admissible interval is used.
        target=np.clip(d,lo,hi);take=abs(target-d)>1e-12
        if not take.any():continue
        sz=hi[take];N=z[take]/(d[take]*sz)[:,None]
        A.append(assemble(e['H'][take],N));r.append((d[take]-target[take])/sz)
    if not A:return []
    P,h=physical;AA=sp.vstack(A,format='csr');rr=np.concatenate(r)
    G=sp.vstack([e.jac for e in direct],format='csr');gr=np.concatenate([e.rows(e.grid.B@e.grid.B.swapaxes(1,2)) for e in direct])
    bend=[e.physical_bending() for e in direct];B=sp.block_diag((sp.vstack(bend,format='csr'),)*3,format='csr')
    active=h<rules['physics_allow']*3
    out=[]
    for wgram,wphys,wbend in rules['ls_weights']:
        mats=[AA/np.sqrt(len(rr)),wgram*G/np.sqrt(len(gr)),
              wphys*P[active]/np.sqrt(max(1,active.sum())),wbend*B/np.sqrt(max(1,B.shape[0]))]
        rhs=np.r_[-rr/np.sqrt(len(rr)),-wgram*gr/np.sqrt(len(gr)),np.zeros(active.sum()+B.shape[0])]
        J=sp.vstack(mats,format='csr')
        norm=1/np.maximum(np.sqrt(J.multiply(J).sum(axis=0).A1),1e-6)
        sol=lsmr(J.multiply(norm).tocsr(),rhs,damp=rules['ridge'],atol=1e-7,btol=1e-7,maxiter=rules['ls_iters'])
        co=(norm*sol[0]).reshape(3,-1).T
        co*=min(1.,rules['amplitude']/max(np.max(abs(co)),1e-14))
        out.append((co,dict(method='full physical finite secants and tangent metric',weights=[wgram,wphys,wbend],
                             iterations=int(sol[2]),rows=J.shape[0],residual=float(sol[3]))))
    return out


def angular_registration_invariants(g,six=None):
    """Use physical samples already measured on this grid, with no new evaluation of the surface."""
    y,p=g.shape;w=np.array(g.angular_weights,float);w/=w.sum()
    C=(g.B@g.B.swapaxes(1,2)).reshape(y,p,2,2)
    speed=np.sqrt(C[:,:,1,1]);det=np.linalg.det(C)
    if not np.isfinite(C).all() or np.min(speed)<=0 or np.min(det)<=0:raise ArithmeticError('nonregular measured ring')
    schur=det/(speed**2);area=np.sqrt(det)@w;length=speed@w
    mn=schur.min(axis=1);mx=schur.max(axis=1)
    any_reference=(mx-mn)/(mx+mn);b=int(np.argmax(any_reference))
    ii=np.unravel_index(np.argmax(abs(schur-1.)),schur.shape)
    ys,ps=g.y.reshape(g.shape)[:,0],g.p.reshape(g.shape)[0]
    report=dict(fixed_current_squared_radius_length_floor=float(max(abs(length**2-1))),
                fixed_current_per_latitude_area_floor=float(max(abs(area-1))),
                fixed_current_schur_spectral_floor=float(np.max(abs(schur-1.))),
                fixed_current_schur_at=[float(ys[ii[0]]),float(ps[ii[1]]),float(schur[ii])],
                any_axisymmetric_schur_and_longitude_registration_sample_floor=float(any_reference[b]),
                angular_spread_witness=dict(y=float(ys[b]),min=float(mn[b]),max=float(mx[b]),
                       p_min=float(ps[schur[b].argmin()]),p_max=float(ps[schur[b].argmax()])),
                profiles=dict(y=ys.tolist(),actual_circumference_over_target=length.tolist(),
                   actual_band_area_over_target=area.tolist(),min_schur=mn.tolist(),max_schur=mx.tolist()),
                directed=False)

    if six is not None:
        n,m=g.shape;T,B,Hyp,Hpp=[six[:,j].reshape(n,m,3) for j in (1,2,4,5)]
        l=np.linalg.norm(B,axis=2);unit=B/l[:,:,None]
        normal_t=T-unit*np.sum(T*unit,axis=2)[:,:,None]
        q=-np.sum(Hpp*normal_t,axis=2)/(l*l)
        true_weight=w[None,:]*l;true_weight/=true_weight.sum(axis=1)[:,None]
        mean=np.sum(true_weight*q,axis=1)
        derivative=(np.sum(Hyp*unit,axis=2)@w)/(l@w)
        m0=g.L.reshape(n,m,2,2)[:,0,0,0]
        span=(q.max(axis=1)-q.min(axis=1))/m0
        i=int(np.argmax(span))
        report['normal_growth_of_latitude']=dict(max_observed_range_per_target_arclength=float(span[i]),
                   peak_y=float(ys[i]),min_phi=float(ps[np.argmin(q[i])]),max_phi=float(ps[np.argmax(q[i])]),
                   values_per_original_y=[float(q[i].min()),float(q[i].max())],
                   integral_by_parts_quadrature_discrepancy=float(np.max(abs(mean-derivative))),
                   no_finite_metric_lower_bound_from_growth_derivatives=True)
        report['profiles']['normal_growth_mean_per_original_y']=mean.tolist()
        report['profiles']['normal_growth_range_per_target_arclength']=span.tolist()
    return report
