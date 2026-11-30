"""Finite sufficient metric and curvature constraints for two actual material coordinates plus Cartesian shape."""
import numpy as np
from scipy import sparse as sp
from scipy.optimize import linprog
from scipy.sparse.linalg import lsmr
from r935_actual_broad_shoulder_and_shared_closed_material import A,CENTRAL,WAIST,Z0,step1
from r935_ordered_ball_and_reference_diameter_convex_cuts import Phase,diameter_pair
from r935_full_log_metric_and_ordered_contact_spline_derivatives import sample_row
from r935_closed_r937_core_and_two_true_wings import MIRROR
from r935_joint_material_bonds_and_finite_cartesian_curvature_cones import Sample,Supports,rows_at,tangent_cones
from r935_joint_positive_longitude_and_cartesian_metric_cones import RadialClock
from r935_two_material_coordinates_on_the_actual_broad_shoulder_height import Chart,factors,height,radial_rate_controls
from r935_whole_core_sparse_cartesian_spline_differential import scaled,component_columns
from r937_positive_angular_registration_on_the_actual_annulus import AngularMap
from r937_minimax_angular_registration_by_the_two_true_spectral_cones import canonical


def control_constraints(F,basis,radial,chart,omega,loss,max_py):
    hmin=float(F.height.derivative().c.min());shift=radial.basis;nphi=shift.count
    # If P_theta>=omega, H_y+a_y>=(1-loss)*hmin, and |P_y|<=max_py,
    # then this bound on |a_theta| leaves a strict determinant margin.
    cross=.88*omega*(1-loss)*hmin/max_py
    nr=radial.size;na=chart.q.size;nc=3*basis.size
    blocks=[];rhs=[]
    def add(mat,cap,offset):
        other=nr+na-offset-mat.shape[1]
        blocks.append(sp.hstack((sp.csr_matrix((mat.shape[0],nc+offset)),mat,
                      sp.csr_matrix((mat.shape[0],other+1))),format='csr'))
        rhs.append(np.full(mat.shape[0],cap))
    radial_rate=radial_rate_controls(shift.radial,np.eye(shift.radial_count))/A
    add(-sp.kron(radial_rate,sp.eye(nphi),format='csr'),loss*hmin,0)
    diff=(np.roll(np.eye(nphi),-1,axis=0)-np.eye(nphi))*nphi/(2*np.pi)
    az=sp.kron(sp.eye(shift.radial_count),diff,format='csr')
    add(az,cross,0);add(-az,cross,0)
    rates=radial_rate_controls(basis.radial,np.eye(basis.radial_count))
    n=chart.n
    for a in (-1.,1.):
        for b in (-np.pi,np.pi):
            form=sp.hstack((sp.csr_matrix(np.full((n,1),a)),b*sp.eye(n)),format='csr')
            add(sp.kron(rates,form,format='csr'),max_py,nr)
    mean=sp.kron(sp.eye(basis.radial_count),sp.csr_matrix(np.r_[0.,np.ones(n)][None,:]),format='csr')
    eql=sp.hstack((sp.csr_matrix((mean.shape[0],nc+nr)),mean,sp.csr_matrix((mean.shape[0],1))),format='csr')
    return blocks,rhs,eql,dict(m_hard_lower=hmin,angular_floor=omega,max_abs_dPdy=max_py,
         min_radial_derivative=-loss*hmin,max_angular_radial_derivative=cross,
         full_determinant_margin=(1.-loss)*hmin*omega-cross*max_py)


class Grid:
    def __init__(self,S,d,rad,chart,D,cutoff):
        self.F=S.base;self.d=d;self.geom=Sample(d,D,cutoff);self.zero=Phase(S,d.grid,0.)
        F=self.F;self.basis=d.basis
        rows,cols=np.meshgrid(self.zero.y,self.zero.p,indexing='ij')
        self.vertex_fields=self.basis.matrices(rows.ravel(),cols.ravel())[0]
        g=d.grid;self.ly=g.L[:,0,0];self.lp=g.L[:,1,1]
        if np.any(g.L[:,0,1]) or np.any(g.L[:,1,0]):raise ValueError('a different target metric was passed')
        b=rad.matrices(g.y,g.p)
        self.value,self.uy,self.up=b[:3]
        self.sum=np.maximum(0.,np.asarray(self.value.sum(axis=1)).ravel())
        self.py,self.pp=chart.matrices(g.y,g.p);self.hy=height(F,g.y)[1]
        self.frozen_radius=np.sqrt(F.reference(g.y)['M'][:,1,1])

    def diameter_constraint(self,shape,cap,cuts):
        points=np.array(self.zero.base[:,0],copy=True)
        change=self.vertex_fields@shape
        points[self.zero.upper]+=change
        points[self.zero.lower]+=change*MIRROR
        D,(i,j)=diameter_pair(points)
        direction=((points[i]-points[j])/D)[None,:]
        def row(_):
            a=sample_row(self.zero,self.basis,[i],0,direction)
            b=sample_row(self.zero,self.basis,[j],0,direction)
            return (a-b)/cap
        cuts.check('phase-zero complete physical cloud diameter',np.array([D/cap-1.]),row,shape.T.ravel())
        return float(D)

    def set_radius_trust(self,e):
        self.al,self.ah,self.dl,self.dh=factors(self.F,self.d.grid.y,e*self.sum)
        if not np.isfinite(np.stack((self.al,self.ah,self.dl,self.dh))).all() or np.any(self.al<=0) or np.any(self.dl<=0):
            raise ArithmeticError('nonpositive target-speed envelope')
        if (np.any(self.al>self.ah) or np.any(self.dl>self.dh)):
            raise ArithmeticError('reversed coframe bounds')

    def fields(self,shape,radial,angular):
        B=self.d.grid.B+np.stack([m@shape for m in self.d.units],1)
        ux=self.hy+self.uy@radial.ravel();up=self.up@radial.ravel()
        px=self.py@angular.ravel();pp=1.+self.pp@angular.ravel()
        def frame(a,d):
            return np.stack((ux*a/self.ly,px*d/self.ly,up*a/self.lp,pp*d/self.lp),axis=1).reshape(len(ux),2,2)
        return B,frame(self.al,self.dl),frame(self.ah,self.dh)

    def separate(self,shape,rad,ang,anchor,eta,book):
        B,Tl,Th=self.fields(shape,rad,ang);Bs,Ls,Hs=anchor
        C=B@B.swapaxes(1,2);H=Th@Th.swapaxes(1,2)
        sa=Bs@B.swapaxes(1,2);ta=Ls@Tl.swapaxes(1,2)
        lower_B=sa+sa.swapaxes(1,2)-Bs@Bs.swapaxes(1,2)
        lower_L=ta+ta.swapaxes(1,2)-Ls@Ls.swapaxes(1,2)
        x=np.r_[shape.T.ravel(),rad.ravel(),ang.ravel()]
        for name,Cv,Bv,Tv,s,t,a,d in (
             ('upper',C-(1+eta)*lower_L,B,Ls,2.,-2*(1+eta),self.al,self.dl),
             ('lower',(1-eta)*H-lower_B,Bs,Th,-2.,2*(1-eta),self.ah,self.dh)):
            e,U=np.linalg.eigh((Cv+Cv.swapaxes(1,2))/2);v=U[:,:,1]
            av=s*np.einsum('ni,nij->nj',v,Bv)
            tv=t*np.einsum('ni,nij->nj',v,Tv)
            def row(ix):
                m=rows_at(self.d.units,av,v,ix);u=tv[ix,0]*a[ix];p=tv[ix,1]*d[ix]
                vy=v[ix,0]/self.ly[ix];vp=v[ix,1]/self.lp[ix]
                left=scaled(self.uy[ix],u*vy)+scaled(self.up[ix],u*vp)
                right=scaled(self.py[ix],p*vy)+scaled(self.pp[ix],p*vp)
                return sp.hstack((m,left,right),format='csr')
            book.check('two material coordinates '+name,e[:,1],row,x)


def affine_residual(grid):
    """Jacobian of T^-1 B B^T T^-T in the co-moving raw convention at the actual identity step."""
    g=grid;d=g.d;F=g.F;y=d.grid.y
    tt=np.clip((height(F,y)[0]-Z0)/F.dz,0.,1.);q=step1(tt);dq=60*tt*(1-tt)*(1-2*tt)
    k=CENTRAL/F.dz;a=np.sqrt(1+(k*q)**2)
    ah=k*k*q*dq/(F.dz*a);dh=(F.r1-WAIST)*q/F.dz
    x=scaled(g.uy,a/g.ly)+scaled(g.value,ah*g.hy/g.ly)
    z=scaled(g.up,a/g.lp);w=scaled(g.value,dh/g.lp)
    y1=scaled(g.py,g.frozen_radius/g.ly);p=g.pp
    G=d.grid.B@d.grid.B.swapaxes(1,2);E,Fxy,C=G[:,0,0],G[:,0,1],G[:,1,1]
    jr=sp.vstack((-2*scaled(x,E),-np.sqrt(2)*(scaled(x,Fxy)+scaled(z,E)+scaled(w,Fxy)),
                  -2*(scaled(z,Fxy)+scaled(w,C))),format='csr')
    ja=sp.vstack((-2*scaled(y1,Fxy),-np.sqrt(2)*(scaled(y1,C)+scaled(p,Fxy)),-2*scaled(p,C)),format='csr')
    R=np.r_[E-1,np.sqrt(2)*Fxy,C-1]
    peak=np.max(abs(np.linalg.eigvalsh(G)-1),axis=1)
    w=np.sqrt(.1+(peak/max(peak.max(),1e-12))**4)/np.sqrt(len(peak))
    J=sp.hstack((d.jac,jr,ja),format='csr')
    return scaled(J,np.tile(w,3)),R*np.tile(w,3)


def least_squares_seeds(data,basis,rad,chart,physical,rules):
    J,R=zip(*(affine_residual(d) for d in data),strict=True)
    P,bound=physical;ns=3*basis.size;nr=rad.size;na=chart.q.size
    P=sp.hstack((P,sp.csr_matrix((len(bound),nr+na))),format='csr')
    rownorm=np.sqrt(np.asarray(P.multiply(P).sum(axis=1)).ravel())
    P=scaled(P,1/np.maximum(rownorm,1.))
    for geometry_weight,damping,xyz_cap,height_cap,angle_cap in rules['least_squares']:
        mat=sp.vstack((*J,P*(geometry_weight/np.sqrt(max(1,len(bound))))),format='csr')
        rhs=np.concatenate([*[-v for v in R],np.zeros(len(bound))])
        norm=np.sqrt(np.asarray(mat.multiply(mat).sum(axis=0)).ravel())
        useful=norm[norm>1e-12]
        if not len(useful):continue
        pre=1/np.maximum(norm,max(1.e-9,.03*np.median(useful)))
        solve=lsmr(mat@sp.diags(pre),rhs,damp=damping,atol=1.e-8,btol=1.e-8,maxiter=230)
        x=pre*solve[0]
        shape=x[:ns].reshape(3,-1).T;r=x[ns:ns+nr].reshape(rad.shape);q=canonical(x[ns+nr:].reshape(chart.q.shape))
        factor=min(1.,xyz_cap/max(1e-24,np.max(np.linalg.norm(shape,axis=1))),
                    height_cap/max(1.e-24,np.max(abs(r))),angle_cap/max(1.e-24,np.max(abs(q))))
        for _ in range(32):
            try:
                chart_bound=Chart(data[0].F,basis,rad,chart.n,factor*r,factor*q).degrees
                break
            except ValueError:
                factor*=.5
        else:
            raise ArithmeticError("positive chart not obtained along the least-squares proposal")
        shape,r,q=factor*shape,factor*r,factor*q
        info=dict(chart_bounds=chart_bound,method='true raw-relative three-Gram derivative with two material fields and Cartesian shape',
            sufficient_cone_feasibility_claimed=False,control_margins=dict(physical_cap=xyz_cap,height_cap=height_cap,angular_cap=angle_cap),
            iterations=[dict(lsmr_stop=int(solve[1]),iterations=int(solve[2]),preconditioned_residual=float(solve[3]),
                             multiplier=factor,geometry_weight=geometry_weight,damping=damping)])
        yield (shape,r,q),info


def proposals(S,diffs,diameters,basis,rad,nangle,physical,rules):
    F=S.base
    chart=AngularMap(RadialClock(basis),nangle)
    data=[Grid(S,d,rad,chart,D,rules['curvature_on']) for d,D in zip(diffs,diameters,strict=True)]
    ns=3*basis.size;nr=rad.size;na=chart.q.size;n=ns+nr+na
    zero=np.zeros((basis.size,3));r0=np.zeros(rad.shape);p0=chart.q
    old_eta=max(float(np.max(abs(np.linalg.eigvalsh(d.grid.B@d.grid.B.swapaxes(1,2))-1))) for d in diffs)
    P,b=physical
    yield from least_squares_seeds(data,basis,rad,chart,physical,rules)
    for ratio,rho,physical_budget,radial_budget,omega,loss,max_py in rules['domains']:
        # The coarse trust regions have no fixed accuracy floor at 1e-6.
        # All material brackets narrow with the actual residual as it decreases.
        shrink=min(1.,old_eta/.15)
        physical_budget*=shrink
        radial_budget*=shrink
        rho=1.-(1.-rho)*shrink
        eta=min(.9999,max(128*np.finfo(float).eps,ratio*old_eta))
        tolerance=min(rules['tol'],max(64*np.finfo(float).eps,eta*.015))
        cap=physical_budget/np.sqrt(3)
        bounds=[(-cap,cap)]*ns+[(-radial_budget,radial_budget)]*nr
        bounds.extend([(-1.,1.) if j%(nangle+1)==0 else (omega-1.,4.) for j in range(na)])
        bounds.append((0.,None))
        mats,rhs,E,cert=control_constraints(F,basis,rad,chart,omega,loss,max_py)
        mats.append(sp.hstack((P,sp.csr_matrix((len(b),nr+na+1))),format='csr'));rhs.append(b)
        anchors=[]
        for d in data:
            d.set_radius_trust(radial_budget);anchors.append(d.fields(zero,r0,p0))
        shape=zero.copy();rq=r0.copy();aq=p0.copy();best=None;history=[]
        def measure(shape,rq,aq,flag):
            con=Supports(tolerance,rules['rows_per_sign'],flag)
            geom=Supports(tolerance,rules['rows_per_sign'],flag)
            diameter_readings=[]
            for d,anc in zip(data,anchors,strict=True):
                d.separate(shape,rq,aq,anc,eta,con);g=d.geom
                # Bound the complete physical cloud's diameter directly by convex separation.
                # The angular and central radial changes preserve these raw shapes as sets.
                capD=g.D+min(.002,physical_budget*.16)
                diameter_readings.append([d.diameter_constraint(shape,capD,geom),capD])
                if not len(g.ids):continue
                invK=.03*capD
                high=np.max(abs(d.d.curv[g.ids]),axis=1)
                rho_by_site=np.maximum(rho,np.sqrt(np.minimum(1.,invK*high)))
                tangent_cones(g.old,g.dm,g.old,shape,geom,'principal frame',rho_by_site)
                for j,(v,H) in enumerate(g.hess):
                    h=(v+H@shape)*invK;w=np.linalg.norm(h,axis=1)
                    direction=invK*h/np.maximum(w[:,None],1e-30)
                    geom.check('principal curvature corner '+str(j),w-rho_by_site**2,
                             lambda ix:component_columns((H[ix],),(direction[ix],)),shape.T.ravel())
            return con,geom,diameter_readings
        fallback=None
        for k in range(rules['cuts']+1):
            flag=k<rules['cuts'];con,geom,diameter_readings=measure(shape,rq,aq,flag)
            peaks={**con.peaks,**geom.peaks};err=max(peaks.values());row=dict(iteration=k,errors=peaks,peak=err,full_phase_zero_diameters_and_caps=diameter_readings)
            history.append(row)
            if k and err<history[0]['peak'] and (best is None or err<best[0]):
                best=(err,shape.copy(),rq.copy(),aq.copy())
            if err<=tolerance or not flag:break
            for h,c in zip(geom.matrices,geom.rhs,strict=True):
                con.matrices.append(sp.hstack((h,sp.csr_matrix((h.shape[0],nr+na))),format='csr'));con.rhs.append(c)
            if not con.matrices:break
            cut=sp.vstack(con.matrices,format='csr')
            mats.append(sp.hstack((cut,sp.csr_matrix(-np.ones((cut.shape[0],1)))),format='csr'));rhs.append(np.concatenate(con.rhs))
            opt=linprog(np.r_[np.zeros(n),1.],A_ub=sp.vstack(mats,format='csr'),b_ub=np.concatenate(rhs),
                A_eq=E,b_eq=np.zeros(E.shape[0]),bounds=bounds,method='highs',
                options={name:max(1e-10,min(1e-7,tolerance/4)) for name in
                         ('primal_feasibility_tolerance','dual_feasibility_tolerance')})
            row['lp_status']=int(opt.status)
            if not opt.success:break
            shape=opt.x[:ns].reshape(3,-1).T;rq=opt.x[ns:ns+nr].reshape(rad.shape)
            aq=canonical(opt.x[ns+nr:-1].reshape(p0.shape));row['support_slack']=float(opt.x[-1])
            anchor=(zero,r0,p0) if best is None else best[1:]
            line=[]
            for fraction in (.015625,.0625,.25,.5,1.):
                zs,zr,za=(a+fraction*(b-a) for a,b in zip(anchor,(shape,rq,aq),strict=True))
                lc,lg,_=measure(zs,zr,za,False)
                value=max(*lc.peaks.values(),*lg.peaks.values())
                line.append([fraction,value])
                if not any(np.any(v!=0) for v in (zs,zr,za)):continue
                if fallback is None or value<fallback[0]:fallback=(value,zs.copy(),zr.copy(),za.copy())
                if value<history[0]['peak'] and (best is None or value<best[0]):best=(value,zs.copy(),zr.copy(),za.copy())
            row['direct_evaluation_on_finite_segment']=line
        chosen=best if best is not None else fallback
        info=dict(method='finite height and longitude coordinate coframes with Cartesian shape',domains=[ratio,rho,physical_budget,
                radial_budget,omega,loss,max_py],eta=eta,support_tolerance=tolerance,control_margins=cert,iterations=history,
                selected_domain_residual=None if chosen is None else chosen[0],
                sufficient_constraints_met_at_model_precision=chosen is not None and chosen[0]<=tolerance)
        yield (None if chosen is None else chosen[1:]),info
