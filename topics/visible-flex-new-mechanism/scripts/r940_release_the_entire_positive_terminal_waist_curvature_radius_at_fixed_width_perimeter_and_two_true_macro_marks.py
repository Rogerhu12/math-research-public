"""Replace a concentrated terminal turning radius by a positive trigonometric support with the same marked widths."""
import json
import sys
from functools import lru_cache
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.optimize import linprog,least_squares
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import leggauss
from r940_replace_the_obstructed_terminal_waist_by_a_positive_rotated_ellipse_support_while_keeping_the_actual_initial_sphere_and_macro_marks import Ellipses,common_center_and_normal,lower
from r940_build_a_complete_embedded_cartesian_macro_movie_from_the_attained_convex_waist_and_the_true_final_marked_waist import MarkedWaist
from r940_fit_the_two_horizontal_connection_components_and_integrate_the_free_latitude_centers_on_the_actual_closed_tangent_macro_cap import Initial,FromInitialWaist,Moving,TAU,R,DIM,assess
from r940_enclose_the_winning_off_axis_waist_pair_and_each_short_initial_world_chord_in_the_actual_fifth_cap import ar,hull,out

def degree(n):return n-1 if n>0 else -2*n-2

@lru_cache(maxsize=None)
def moment(n,k):
    if k>degree(n):return Fraction(0)
    if n>0:return Fraction(n-k,n)
    m=-n
    weights=[m-abs(j) for j in range(1-m,m)]
    return Fraction(sum(x*y for x,y in zip(weights,weights[k:])),sum(x*x for x in weights))

def dictionary(angles,orders):
    deg=max(degree(int(n)) for n in orders);k=np.arange(1,deg+1)
    return np.stack([2*np.array([float(moment(int(n),int(j))) for j in k])*np.cos(2*k*b) for n,b in zip(orders,angles)])

class NewRadius:
    def __init__(self,p,old,definition):
        self.old=old;self.definition=definition
        self.alpha=definition['alpha'];self.radius=definition['floor'];self.mu=p.waist.per/TAU
        c=np.array(definition['weights']);self.weights=c/c.sum()
        self.a=(1-self.radius)*(self.weights@dictionary(definition['angles'],definition['orders']))
        self.k=2*np.arange(1,len(self.a)+1);self.h=self.a/(1-self.k**2)
    def evaluate(self,th,only_arc=False):
        th=np.asarray(th);C=np.cos(th[:,None]*self.k);S=np.sin(th[:,None]*self.k);al=self.alpha
        sa=self.mu*(th+S@(self.a/self.k))
        if only_arc:return sa if al==1 else (1-al)*self.old.evaluate(th,True)+al*sa
        n=np.exp(1j*th);z=self.mu*n*(1+C@self.h-1j*(S@(self.k*self.h)));rad=self.mu*(1+C@self.a)
        if al==1:return sa,z,rad
        arc0,z0,r0=self.old.evaluate(th)
        return ((1-al)*arc0+al*sa,(1-al)*z0+al*z,(1-al)*r0+al*rad)
    def material(self,p,u):
        return Ellipses.material(self,p,u)

class BoundedBands:
    """Convolve two endpoint intervals with an even, compact polynomial density."""
    def __init__(self,p,old,d):
        self.old=old;self.alpha=d['alpha'];self.r=d['floor'];self.a=d['low_width'];self.z=d['high_width']
        self.b=np.pi/2-self.z;self.eta=d['smoothing'];self.mu=p.waist.per/TAU
        if min(self.a,self.z,(self.b-self.a)/2)<=self.eta:raise ValueError('invalid two normal transition intervals')
        self.M=(np.pi/2)*(1-self.r)/(self.a+self.z)
        kern=Polynomial([1.,0.,-1.])**4;n=kern.integ()(1.)-kern.integ()(-1.)
        self.kernel=kern/n;self.cum=self.kernel.integ();self.first=(self.kernel*Polynomial([0.,1.])).integ()
        self.kn,self.kw=leggauss(12);self.lam=float(self.kw@(self.kernel(self.kn)*np.cos(self.eta*self.kn)))
        self.ax=self.r+self.M*(1-self.lam*np.cos(self.a)+self.lam*np.cos(self.b))
    def measure(self,t):
        q=np.clip(t/self.eta,-1.,1.);F=self.cum(q)-self.cum(-1.)
        J=t*F-self.eta*(self.first(q)-self.first(-1.))
        F=np.where(t>=self.eta,1.,np.where(t<=-self.eta,0.,F))
        J=np.where(t>=self.eta,t,np.where(t<=-self.eta,0.,J))
        V=np.where(t>=self.eta,self.lam,0.).astype(complex);ids=(abs(t)<self.eta)
        if ids.any():
            v=q[ids];x=(v[:,None]+1.)/2*(self.kn+1.)-1.
            V[ids]=(v+1.)/2*((self.kernel(x)*np.exp(1j*self.eta*x))@self.kw)
        return F,J,V
    def evaluate(self,theta,only_arc=False):
        theta=np.asarray(theta);q=np.floor(theta/(np.pi/2)).astype(int);t=theta-q*np.pi/2
        a=np.where(q%2==0,t,np.pi/2-t)
        Fa,Ja,La=self.measure(a-self.a);Fb,Jb,Lb=self.measure(a-self.b)
        rad=self.r+self.M*(1-Fa+Fb);arc=self.r*a+self.M*(a-Ja+Jb)
        arc=self.mu*(q*np.pi/2+np.where(q%2==0,arc,np.pi/2-arc));al=self.alpha
        if only_arc:return arc if al==1. else (1-al)*self.old.evaluate(theta,True)+al*arc
        x=self.ax+rad*np.exp(1j*a)-(self.r+self.M)+self.M*(np.exp(1j*self.a)*La-np.exp(1j*self.b)*Lb)
        sx=np.array([1.,-1.,-1.,1.])[q%4];sy=np.array([1.,1.,-1.,-1.])[q%4]
        x=self.mu*(sx*x.real+1j*sy*x.imag);rad=self.mu*rad
        if al==1:return arc,x,rad
        v,p,r=self.old.evaluate(theta)
        return (1-al)*v+al*arc,(1-al)*p+al*x,(1-al)*r+al*rad
    def material(self,p,u):return Ellipses.material(self,p,u)

def shape(p,old,d):return BoundedBands(p,old,d) if 'smoothing' in d else NewRadius(p,old,d)

class NewRim(FromInitialWaist):
    def __init__(self,W,term):
        self.terminal=term
        MarkedWaist.__init__(self,W)

def fits(p,old):
    _,axes,_=old.evaluate(np.array([0.,np.pi/2]))
    A,B=axes[0].real/(p.waist.per/TAU),axes[1].imag/(p.waist.per/TAU)
    values=[]
    for orders in ((12,26,40),(8,18,34,48),(-7,-12,-16,-24),(-10,-16,-26,-40),(10,-12,-20,-30)):
        angles=np.tile(np.linspace(0.,np.pi/2,33),len(orders))
        ords=np.repeat(orders,33);Q=dictionary(angles,ords);k=2*np.arange(1,Q.shape[1]+1)
        H=Q/(1-k**2);A0=1+H.sum(axis=1);B0=1+(H*np.cos(k*np.pi/2)).sum(axis=1)
        theta=np.linspace(0.,np.pi/2,257);rho=1+np.cos(theta[:,None]*k)@Q.T
        for floor in (.216,.225,.238,.25,.27):
            # All weights multiply nonnegative translated Fejer kernels. Their total is normalized when saved.
            E=np.array([np.ones(len(ords)),A0,B0]);ob=np.r_[np.zeros(len(ords)),1.]
            V=(1-floor)*rho
            lp=linprog(ob,A_ub=np.c_[V,-np.ones(len(theta))],b_ub=np.full(len(theta),-floor),
                       A_eq=np.c_[E,np.zeros(3)],b_eq=[1.,(A-floor)/(1-floor),(B-floor)/(1-floor)],
                       bounds=[(0,None)]*len(ords)+[(1.,None)],method='highs')
            if not lp.success:continue
            mask=lp.x[:-1]>1e-12;c=lp.x[:-1][mask]
            for alpha in (1.,.65,.35,.16,.065):
                values.append(dict(floor=floor,alpha=alpha,orders=ords[mask].astype(int).tolist(),
                    angles=angles[mask].tolist(),weights=c.tolist(),finite_radius_cap=float(lp.fun)))
    kn,kw=leggauss(18);dens=(1-kn*kn)**4;kw=kw*dens/(kw@dens)
    for eta in (.0006,.0025,.0055,.008):
        lam=kw@np.cos(eta*kn)
        for floor in (.216,.225,.238,.25):
            def residual(v):
                a,z=v;M=np.pi/2*(1-floor)/(a+z)
                return [floor+M*(1-lam*np.cos(a)+lam*np.sin(z))-A,floor+M*(1+lam*np.sin(a)-lam*np.cos(z))-B]
            sol=least_squares(residual,[max(eta+.001,.009),.095],bounds=(eta+1e-8,.55),ftol=1e-14,xtol=1e-14,gtol=1e-14)
            if np.max(abs(np.array(residual(sol.x))))>1e-7:continue
            a,z=sol.x
            for alpha in (1.,.65,.35,.16,.065):
                values.append(dict(floor=floor,alpha=alpha,low_width=float(a),high_width=float(z),smoothing=eta,
                    finite_radius_cap=float(floor+np.pi/2*(1-floor)/(a+z))))
    return values

def certify(root,p,d,old,old_params):
    from flint import arb,ctx
    ctx.prec=160;f,=root.rglob('true-015-material-waist-angular-brackets.npz');a=np.load(f)
    P=hull(ar(a['P'][0]),ar(a['P'][1]));mu=hull(ar(p.scale[0]),2*arb.pi()/P)*P/(2*arb.pi())
    r=ar(d['floor']);al=ar(d['alpha'])
    if 'smoothing' in d:
        a=ar(d['low_width']);z=ar(d['high_width']);eta=ar(d['smoothing']);b=arb.pi()/2-z
        if not (a>eta and z>eta and b-a>2*eta):raise ValueError('directed compact support intervals')
        M=(arb.pi()/2)*(1-r)/(a+z);lam=hull(eta.cos(),arb(1))
        A=mu*(r+M*(1-lam*a.cos()+lam*b.cos()));B=mu*(r+M*(1+lam*a.sin()-lam*b.sin()));sup=r+M
    else:
        N=max(degree(n) for n in d['orders'])
        w=[ar(v) for v in d['weights']];total=sum(w)
        if not total>0 or any(not z>0 for z in w):raise ArithmeticError('nonpositive kernel weights')
        coef=[]
        for k in range(1,N+1):
            c=sum(2*z*ar(moment(n,k))*(2*k*ar(v)).cos() for z,n,v in zip(w,d['orders'],d['angles']) if k<=degree(n))
            coef.append((1-r)*c/total)
        A=mu*(1+sum(c/(1-4*k*k) for k,c in enumerate(coef,1)))
        B=mu*(1+sum((-1)**k*c/(1-4*k*k) for k,c in enumerate(coef,1)))
    def oldval(k):return hull(ar(old[k][0]),ar(old[k][1]))
    A=al*A+(1-al)*oldval('long_semiaxis');B=al*B+(1-al)*oldval('short_semiaxis')
    nr=al*mu*r+(1-al)*oldval('positive_radius')
    D=oldval('reference_diameter_upper');mat=arb(19885446)/10**7/2-B;de=A-D/2
    if not (mat>3*D/10 and de>0 and nr>arb(206213)/10**6):raise ArithmeticError('strict macro or radius bound failed')
    # Report the full positive Fejer component separately from the blended ellipse contribution.
    if 'smoothing' not in d:
        grid=512;sup=arb(0)
        for j in range(grid+1):
            th=arb.pi()*j/(2*grid)
            z=1+sum(c*(2*k*th).cos() for k,c in enumerate(coef,1))
            if z.upper()>sup.upper():sup=z.upper()
        sup+=((arb.pi()/(2*grid))**2/8)*sum(4*k*k*abs(c) for k,c in enumerate(coef,1))
    if isinstance(old_params,dict):
        r0,ed=ar(old_params['radius']),ar(old_params['delta'])
    else:r0,ed=[ar(v) for v in old_params[:2]]
    scale=hull(ar(p.scale[0]),2*arb.pi()/P)
    rem=P-2*arb.pi()*r0;total_m=hull(rem/(4*(1+ed)),rem/4)
    if isinstance(old_params,dict):
        uu=[ar(v) for v in old_params['fractions']]
        wh=total_m*sum(z for z,ax in zip(uu,old_params['axes']) if float(ax)==0.)/sum(uu)
    else:
        tilt=ar(old_params[2]);short=ar(old_params[3])
        fact=(tilt.cos()**2+ed**2*tilt.sin()**2).sqrt()
        wh=(total_m*fact+r0-short/scale)/(fact-ed)
    old_upper=scale*(r0+total_m/ed);old_lower=scale*(r0+wh/ed)
    new_upper=(1-al)*old_upper+al*mu*sup
    return dict(maximum_radius_of_old_curve_lower=out(old_lower),maximum_radius_of_changed_curve_upper=out(new_upper),
                strictly_reduced_maximum_radius=bool(new_upper<old_lower),long_axis=out(A),short_axis=out(B),all_normal_radius_lower=out(nr),macroscopic=out(mat),
                unlabelled=out(de),pure_kernel_all_normal_radius_upper=out(mu*sup))

def main(root,aux,dest):
    W=Initial(root);f,=aux.rglob('changed-true-terminal-waist-on-the-same-114-initial-sphere.json')
    old=json.loads(f.read_text())['selected'];term=Ellipses(W.p,old['params']);active=term.weights>0;term.weights=term.weights[active];term.angles=term.angles[active]
    bank,=aux.rglob('actual-initial-upper-paths-for-every-new-terminal-waist.npz');a=np.load(bank)
    tab=a['upper'];dist=a['mark_to_nodes'];m=len(tab);u=TAU*np.arange(m)/m;i,j=np.triu_indices(m,k=1)
    U=tab[i,j];family=fits(W.p,term);tables=[sorted((d for d in family if d['alpha']==v),key=lambda d:d['finite_radius_cap']) for v in (1.,.65,.35,.16,.065)]
    cache=[r[i] for i in range(max((len(r) for r in tables),default=0)) for r in tables if i<len(r)]
    oldf,=aux.rglob('closed-physical-angular-tangents-and-free-height-on-the-actual-changed-macro-waist.json');p=np.asarray(json.loads(oldf.read_text())['actual_parameters'])
    connection=list(aux.rglob('two-component-metric-connection-and-integrated-center-on-the-selected-actual-closed-tangent-world.json'))
    x=np.array(json.loads(connection[0].read_text())['actual_controls']) if connection else np.zeros(DIM)
    dest.mkdir(exist_ok=True);name=dest/'actual-positive-fejer-terminal-support-and-the-whole-registered-cap.json'
    rec=dict(trials=[],objects=[]);save=lambda:name.write_text(json.dumps(rec))
    # Price the new complete boundary before any interior tests. Keep the returned actual mother as a fallback.
    for d in cache:
        b=shape(W.p,term,d);X,N,rho=b.material(W.p,u)
        X=np.c_[X.real,X.imag,np.zeros(m)];N=np.c_[N.real,N.imag,np.zeros(m)]
        L,ang=lower(X,N,i,j);loss=float((L-U).max());row=dict(shape=d,all_pair_necessary_excess=loss,minimum_sampled_radius=float(rho.min()*W.p.scale[0]))
        rec['trials'].append(row)
        if loss>0:continue
        row['center_excess']=max(min(common_center_and_normal(dist[:,r*m+c],X,N)) for r in (3,8,17,33,64,75) for c in (0,m//16,m//8,m//4))
        if row['center_excess']>0:continue
        try:
            row['directed']=certify(root,W.p,d,old['directed_axes_macro_and_cylinder'],old['params'])
        except (ArithmeticError,ValueError) as err:
            row['certificate_failure']=str(err)
            save()
            continue
        save()
        if len(rec['objects'])>=8:break
        rim=NewRim(W,b);yy=np.unique(np.r_[0.,.012,.055,.89,.965,.982,.9999998,(np.arange(24)+.623)/24])
        try:
            F=Moving(W,rim,yy,129);cost,rows=assess(F,p,np.linspace(0.,1.,7),x,True)
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
            row['cap_failure']=str(err)
            save()
            continue
        obj=dict(shape=d,score=cost,rows=rows,directed=row['directed'])
        rec['objects'].append(obj);save()
        print('NEW PHYSICAL TERMINAL TURNING RADIUS ON THE COMPLETE CAP',d['alpha'],cost,rows[-1],row['directed'],flush=True)
    rec['objects'].sort(key=lambda v:v['score'])
    if not rec['objects']:save();return
    yy=np.unique(np.r_[0.,.012,.055,.89,.965,.982,.9999998,(np.arange(41)+.517)/41])
    ts=np.linspace(0,1,17);orig=Moving(W,NewRim(W,term),yy,257);old_score,orig_rows=assess(orig,p,ts,x,True)
    rec.update(parent_price=old_score,parent_rows=orig_rows,held_candidates=[],actual_height_parameters=p.tolist(),actual_connection_parameters=x.tolist())
    sc=old_score;choice=None
    for cand in rec['objects'][:3]:
        d=cand['shape']
        try:
            H=Moving(W,NewRim(W,shape(W.p,term,d)),yy,257);cost,rows=assess(H,p,ts,x,True)
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as err:
            cand['held_failure']=str(err)
            save()
            continue
        rec['held_candidates'].append(dict(shape=d,score=cost,rows=rows));save()
        if cost<sc-1e-7:sc=cost;choice=d
    rec['selected']=choice;rec['independent_price']=sc;save()
    print('INDEPENDENT WHOLE CAP ON THE SELECTED POSITIVE TERMINAL SUPPORT',old_score,sc,choice,len(rec['held_candidates']),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
