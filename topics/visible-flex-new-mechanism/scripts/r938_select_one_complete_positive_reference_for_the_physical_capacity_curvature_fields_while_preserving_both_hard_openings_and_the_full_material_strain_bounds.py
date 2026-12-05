"""Select one positive radial metric on whole physical annuli using a common capacity-curvature objective.

The reference changes by exp(2 * sigma(q)) only in the designated free region.
Every bound reported here uses finite source and validation arrays unless the caller
separately supplies a validated full-domain enclosure.
"""
import numpy as np
from scipy.interpolate import BSpline,PchipInterpolator
from scipy.optimize import LinearConstraint,minimize


class Metric:
    def __init__(self,original,cut_left,cut_right,intervals=19):
        self.original=original
        if not 0<cut_left<cut_right<1 or intervals<4:raise ValueError('The free radial interval must be interior')
        # Dropping the four outer controls at each end makes the zero continuation C³.
        t=np.r_[[cut_left]*5,np.linspace(cut_left,cut_right,intervals+1),[cut_right]*5]
        n=len(t)-6
        self.basis=BSpline(t,np.eye(n)[:,4:-4],5,extrapolate=False)
        self.c=np.zeros(n-8)

    def B(self,q,order=0):
        return np.nan_to_num(self.basis(q,nu=order))

    def first(self,q):
        P,lam,pl,ll=self.original.first(q)
        mult=np.exp(self.B(q)@self.c);der=self.B(q,1)@self.c
        return P*mult,lam*mult,pl+der,ll+der

    def curvature_basis(self,q):
        P,lam,pl,ll=self.original.first(q)
        return (self.B(q,2)+(pl-ll)[:,None]*self.B(q,1))/lam[:,None]**2

    def curvature(self,q):
        return np.exp(-2*(self.B(q)@self.c))*(self.original.curvature(q)-self.curvature_basis(q)@self.c)


def select(clock,q_to_modulus,reference,capacities,material,free_interval,curvature_limit,coefficient_limit=.09):
    """capacities is a list of (physical measure, data from one.measure for this reference).
    material is a list of (registered q, both true relative metric eigenvalues).
    Distinct layouts of one surface count as quadratures of a single physical world.
    """
    if not capacities or not material:raise ValueError('Both actual capacity and material fields are required')
    Tstar=reference[0]
    qgrid=np.asarray(q_to_modulus['source_radius'])
    vgrid=np.asarray(q_to_modulus['normalized_conformal_radius'])
    inverse=PchipInterpolator(vgrid,qgrid)
    new=Metric(clock,*free_interval);n=len(new.c)
    A=np.zeros((n,n));b=np.zeros(n);constant=0.;objective_data=[]
    for mass,data in capacities:
        v=data['v'];q=inverse(np.clip(v,0.,1.))
        P=clock.first(q)[0]
        design=(Tstar*P[:,None])**2*new.curvature_basis(q)
        # All basis elements vanish near the two hard rims, including any trial values beyond them.
        w=mass*data['b']/data['T']**2/len(capacities);d=data['delta']
        A+=design.T@(w[:,None]*design);b+=design.T@(w*d);constant+=float(w@(d*d))
        objective_data.append((w,d,design))
    scale=max(constant,1e-12)
    lower=np.full(n,-coefficient_limit);upper=np.full(n,coefficient_limit)
    mats=[];sides=[];counts=[]
    def constrain(M,rhs):
        # Zero rows either are already satisfied or expose a frozen incompatible point.
        if np.min(rhs)<-2e-7:raise ValueError('The original reference is outside the specified measured budget')
        ok=np.linalg.norm(M,axis=1)>1e-12
        mats.append(M[ok]);sides.append(np.maximum(0.,rhs[ok]));counts.append(int(np.sum(ok)))
    for q,e in material:
        H=new.B(q)
        # Keep that particular layout's two extremal eigenvalues within its existing relative Gram error.
        gram=float(abs(e-1).max())
        if gram>=1:raise ValueError('The inherited lower stretch bound is nonpositive')
        constrain(-2*H,np.log1p(gram)-np.log(e[:,1])+2e-9)
        constrain(2*H,np.log(e[:,0])-np.log1p(-gram)+2e-9)
    check=np.unique(np.r_[qgrid,(qgrid[1:]+qgrid[:-1])/2,np.linspace(0,1,2001)])
    K=clock.curvature(check);H=new.B(check);D=new.curvature_basis(check)
    # exp(2 sigma) >= 1+2 sigma, giving a sufficient convex restriction for the sampled nonlinear bounds.
    for sign in (-1,1):
        constrain(-sign*D-2*curvature_limit*H,curvature_limit-sign*K+2e-11)
    active=[set() for _ in mats];history=[];best=np.zeros(n);value=constant
    for it in range(15):
        if it==0:
            for M,y,ids in zip(mats,sides,active):
                if len(y):ids.update(np.argsort(y)[:min(5,len(y))].tolist())
        rows=[M[sorted(ids)] for M,ids in zip(mats,active) if ids]
        rhs=[y[sorted(ids)] for y,ids in zip(sides,active) if ids]
        constraint=([LinearConstraint(np.concatenate(rows),-np.inf,np.concatenate(rhs))] if rows else [])
        def fun(c):return (b@c+.5*c@A@c)/scale+5e-11*(c@c)
        def jac(c):return (b+A@c)/scale+1e-10*c
        opt=minimize(fun,best,jac=jac,method='SLSQP',bounds=list(zip(lower,upper)),constraints=constraint,
                     options=dict(ftol=2e-12,maxiter=180))
        proposed=opt.x
        if not np.isfinite(proposed).all():break
        alpha=1.;violation=0.;add=0
        for M,y,ids in zip(mats,sides,active):
            lhs=M@proposed;w=lhs-y
            if len(w):violation=max(violation,float(w.max()))
            positive=lhs>1e-14
            if np.any(positive):alpha=min(alpha,float(np.min(y[positive]/lhs[positive])))
            for i in np.argsort(w)[-8:]:
                if w[i]>1e-10 and int(i) not in ids:ids.add(int(i));add+=1
        feasible=proposed*min(1.,max(0.,alpha))
        newvalue=sum(float(w@(d+D@feasible)**2) for w,d,D in objective_data)
        if newvalue<value:best=feasible;value=newvalue
        history.append(dict(success=bool(opt.success),maximum_violation=violation,actual_feasible_step=alpha,
                            squared_obj=float(value),new_cuts=add))
        if add==0:break
    new.c[:]=best
    held=[]
    for q,e in material:
        z=new.B(q)@best
        new_e=e*np.exp(-2*z)[:,None]
        held.append(dict(old_gram=float(abs(e-1).max()),new_gram=float(abs(new_e-1).max()),
                         new_eigen_extrema=[float(new_e.min()),float(new_e.max())]))
    before=[];after=[]
    for mass,data in capacities:
        q=inverse(np.clip(data['v'],0.,1.));P=clock.first(q)[0]
        dy=(Tstar*P)**2*(new.curvature_basis(q)@best)
        w=mass*data['b']/data['T']**2
        before.append(float(w@data['delta']**2))
        after.append(float(w@(data['delta']+dy)**2))
    k=new.curvature(check);p,l,*_=new.first(check);p0,l0,*_=clock.first(check)
    report=dict(initial_squared_residuals=before,selected_squared_residuals=after,
                selected_gram_and_eigenvalues=held,measured_curvature=[float(k.min()),float(k.max())],
                maximum_absolute_coefficient=float(abs(best).max()),sampled_constraints=counts,history=history,
                old_area=float(2*np.pi*np.trapezoid(p0*l0,check)),new_area=float(2*np.pi*np.trapezoid(p*l,check)),
                area_quadrature='trapezoid at selected radial knots and held midpoints',
                conformal_modulus_change_by_definition=0.,physical_surface_changed=False)
    return new,report


def enclose_selected_polar_reference(new,cap_parameters,depth):
    """Outward bounds for the entire particular radial chain, its physical area and both Codazzi means."""
    from fractions import Fraction
    from types import SimpleNamespace
    from flint import arb
    import r938_correct_a_whole_polar_material_foliation_and_certify_the_gauss_curvature_of_its_reciprocal_radius as fol
    proof=fol.original.rigorous;old_clock=new.original
    base=proof.Piece(old_clock.old.old);conf=proof.Piece(old_clock.old.carrier)
    rec=proof.Piece(old_clock.carrier)
    knots=np.unique(new.basis.t)
    # Piece adds one to its scalar and pads three zero controls at each end.
    # The extra zero in the supplied coefficient row makes the four exact outer zero controls here.
    proto=old_clock.carrier
    definition=SimpleNamespace(B=new.basis,knots=knots,co=[np.r_[0.,new.c,0.]],old=proto.old,
        rk=np.unique(np.r_[proto.rk,knots]),L=proto.L)
    corr=proof.Piece(definition)
    edges=sorted({Fraction(0),Fraction(1)}|set(base.knots)|set(conf.knots)|set(rec.knots)|set(corr.knots))
    area=arb(0);lower=upper=None;latitude=[]
    for left,right in zip(edges,edges[1:]):
        for j in range(2**depth):
            x=left+(right-left)*j/2**depth;y=left+(right-left)*(j+1)/2**depth
            P,Px,K=base.evaluate(x,y)
            a,ax,_=base.jet(0,x,y);b,bx,_=base.jet(1,x,y)
            c,cx,cxx=conf.jet(0,x,y);d,dx,dxx=rec.jet(0,x,y)
            if not(a>0 and b>0 and c>0 and d>0 and P>0):raise ValueError('A preceding metric is not enclosed positive')
            l0=base.L/(a*b).sqrt();dl0=-(ax/a+bx/b)/2
            Kc=K/c-((cxx+(Px/P-dl0)*cx)/c**2-cx**2/c**3)/(2*l0**2)
            lam=l0*c.sqrt();dp=Px/P+cx/(2*c);dl=dl0+cx/(2*c)
            Kr=Kc+((dxx+(2*dp-dl)*dx)/d-2*(dx/d)**2)/lam**2
            logpr=dp-dx/d
            one,zp,zpp=corr.jet(0,x,y);z=one-1;ez=z.exp()
            Pnew=P*c.sqrt()/d*ez
            Knew=(Kr-(zpp+(logpr-dl)*zp)/lam**2)/ez**2
            area+=2*arb.pi()*Pnew*lam*ez*proof.a(y-x)
            lower=Knew.lower() if lower is None else min(lower,Knew.lower())
            upper=Knew.upper() if upper is None else max(upper,Knew.upper())
            if x>=base.xh:latitude.append((x,y,Pnew,Pnew*(logpr+zp),Knew))
    B2=proof.a(Fraction(625,81))
    return dict(radial_cells=(len(edges)-1)*2**depth,curvature_interval=[str(lower),str(upper)],
                inside_curvature=bool(lower>-B2 and upper<B2),physical_annulus_area=str(area),
                latitude=fol.original.latitude_window(latitude,cap_parameters),conformal_modulus_change=0)
