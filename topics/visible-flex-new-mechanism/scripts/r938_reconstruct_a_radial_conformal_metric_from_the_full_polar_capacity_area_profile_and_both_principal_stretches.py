"""Select a radial conformal scale from the same spatial annulus's stretches and capacitary area distribution."""
from fractions import Fraction
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,eye,hstack,vstack

import r938_select_a_complete_rotational_lapse_and_squared_radius_from_the_schur_intervals_of_a_lower_polar_annulus as schur
import r938_enclose_the_gauss_budget_and_both_true_latitude_means_on_either_schur_fitted_polar_metric as rigorous
import r938_recover_the_multimode_dirichlet_form_and_its_spatial_derivative_on_both_complete_registered_polar_rims as forms


class ConformalClock:
    """Multiply both original metric coefficients by one positive function, keeping the capacity modulus."""
    def __init__(self,outer,knots,coefficients=None):
        self.old=outer
        self.L=outer.L
        self.xh=outer.xh
        if knots[0]<=self.xh or knots[-1]>=1:raise ValueError('Both hard open collars must be retained')
        self.carrier=schur.Metric(outer.old,knots)
        self.rk=np.unique(np.r_[self.carrier.rk,outer.rk])
        self.knots=self.carrier.knots
        self.coefficients=self.carrier.co[0]
        if coefficients is not None:self.coefficients[:]=coefficients

    def first(self,q):
        P,lap,dp,dl=self.old.first(q)
        c=1+self.carrier.basis(q)@self.coefficients
        if c.min()<=0:raise ValueError('Positive conformal scale required')
        j=.5*(self.carrier.basis(q,1)@self.coefficients)/c
        return P*np.sqrt(c),lap*np.sqrt(c),dp+j,dl+j

    def curvature(self,q,derivative=False):
        B,B1,B2=(self.carrier.basis(q,i) for i in (0,1,2))
        P,lam,dp,dl=self.old.first(q)
        K=self.old.fields(q)[-1]
        c=1+B@self.coefficients;z=B1@self.coefficients
        D=B2+(dp-dl)[:,None]*B1;d=D@self.coefficients
        v=K/c-(d/c**2-z**2/c**3)/(2*lam**2)
        if not derivative:return v
        J=(-K/c**2)[:,None]*B-(D/c[:,None]**2-(2*d/c**3)[:,None]*B
            -(2*z/c**3)[:,None]*B1+(3*z**2/c**4)[:,None]*B)/(2*lam[:,None]**2)
        return v,J

    def certificate(self,depth,cap_parameters=None):
        old=rigorous.Piece(self.old);scale=rigorous.Piece(self.carrier);a=rigorous.a
        edges=sorted(set(old.knots)|set(scale.knots)|{Fraction(0),Fraction(1)})
        lower=None;upper=None;cmin=None;lmin=None;pmin=None
        latitude_cells=[]
        for l,r in zip(edges,edges[1:]):
            for j in range(2**depth):
                x=l+(r-l)*j/2**depth;y=l+(r-l)*(j+1)/2**depth
                P,Px,K=old.evaluate(x,y)
                v,dv,_=old.jet(0,x,y);b,db,_=old.jet(1,x,y)
                c,d,dd=scale.jet(0,x,y)
                if not(c>0 and b>0 and v>0):raise ValueError('An interval lost positivity')
                lam=old.L/(v*b).sqrt();dl=-(dv/v+db/b)/2
                k=K/c-((dd+(Px/P-dl)*d)/c**2-d**2/c**3)/(2*lam**2)
                if x>=old.xh and cap_parameters is not None:
                    latitude_cells.append((x,y,P*c.sqrt(),c.sqrt()*(Px+P*d/(2*c)),k))
                lower=k.lower() if lower is None else min(lower,k.lower())
                upper=k.upper() if upper is None else max(upper,k.upper())
                for name,value in (('scale',c),('lapse',lam*c.sqrt()),('radius',P*c.sqrt())):
                    if name=='scale':cmin=value.lower() if cmin is None else min(cmin,value.lower())
                    elif name=='lapse':lmin=value.lower() if lmin is None else min(lmin,value.lower())
                    else:pmin=value.lower() if pmin is None else min(pmin,value.lower())
        out=dict(cells=(len(edges)-1)*2**depth,gauss=[str(lower),str(upper)],
                    scale_lower=str(cmin),lapse_lower=str(lmin),radius_lower=str(pmin),
                    below_radius_036=bool(lower>-a(Fraction(625,81)) and upper<a(Fraction(625,81))))
        if latitude_cells:
            out['latitude_shape']=latitude_window(latitude_cells,cap_parameters)
        return out

def latitude_window(cells,cap_parameters):
    from flint import arb
    a=rigorous.a;B=a(Fraction(25,9)).upper()
    right=rigorous.cap_angular_mean(*(a(float(z)) for z in cap_parameters[:3]))
    spread=a(Fraction(8,1000))*B
    left=(1-spread).lower().union((1+spread).upper())
    far=max(v[2].upper() for v in cells)*B
    values=[(-far).lower().union(far.upper()) for i in range(len(cells)+1)]
    values[0]=left;values[-1]=right
    out=dict(curvature_bound=str(B),left=str(left),right=str(right),excluded=False)
    for repeat in range(8):
        for reverse in (False,True):
            order=range(len(cells)-1,-1,-1) if reverse else range(len(cells))
            for i in order:
                l,r,P,Px,K=cells[i];dt=a(r-l);reach=(dt*abs(Px)*B).upper()
                both=rigorous.intersect(values[i]+(-reach).union(reach),values[i+1]+(-reach).union(reach))
                nv=None
                if both is not None:
                    ell=both/P
                    h=(B+K.upper()/B).upper();d=(B-K.lower()/B).upper()
                    if h>=0 and d>=0:
                        nv=rigorous.intersect((-B).union(B),(-h).union(h)-ell)
                    if nv is not None:nv=rigorous.intersect(nv,ell+(-d).union(d))
                    if nv is not None and K>0:
                        if ell>0:nv=rigorous.intersect(nv,(K.lower()/ell.upper()).lower().union(B))
                        if ell<0:nv=rigorous.intersect(nv,(-B).union((K.lower()/ell.lower()).upper()))
                if nv is not None:
                    delta=dt*Px*nv
                    v=rigorous.intersect(values[i] if reverse else values[i+1],
                            values[i+1]-delta if reverse else values[i]+delta)
                    if v is not None:
                        values[i if reverse else i+1]=v
                        continue
                out.update(excluded=True,cell=i,radial=[str(l),str(r)],pass_number=repeat,reverse=reverse)
                return out
    return out



class AreaScaleFit:
    def __init__(self,clock,sites,archives):
        self.clock=clock
        self.layout=[]
        for st,z in zip(sites,archives):
            w=st[0];q=st[1][0];P,L,_,_=clock.old.first(q)
            T=w[1]/L[:,None];U=w[2]/P[:,None]
            E=np.einsum('ni,ni->n',T,T);G=np.einsum('ni,ni->n',U,U);F=np.einsum('ni,ni->n',T,U)
            mid=(E+G)/2;gap=np.hypot((E-G)/2,F)
            self.layout.append(dict(q=q,B=clock.carrier.basis(q),low=mid-gap,high=mid+gap))
        t,gw=np.polynomial.legendre.leggauss(10)
        ends=np.unique(np.r_[np.linspace(0,1,1025),clock.xh])
        nodes=((ends[1:,None]+ends[:-1,None])/2+np.diff(ends)[:,None]*t/2).ravel()
        self.q=nodes;self.B=clock.carrier.basis(nodes);self.profile=[]
        for box in archives:
            f,ma=box['reference_levels'],box['reference_weights']
            w,m=box['capacity_trial'],box['physical_weights']
            if len(f)!=len(nodes) or len(w)!=len(m):raise ValueError('Inconsistent capacitary grids')
            area=ma.sum()
            target=ma@self.B/area
            self.profile.append((target,float(m.sum()/area-1),'area'))
            ph,dph=forms.capacity_tests(f);wh,_=forms.capacity_tests(w)
            for i in range(ph.shape[1]):
                self.profile.append(((ma*ph[:,i])@self.B/area,
                    float((m@wh[:,i]-ma@ph[:,i])/area),'moment'))
            self.profile_data=getattr(self,'profile_data',[])
            self.profile_data.append((f,ma,w,m))
        self.Kgrid=np.unique(np.r_[np.linspace(0,1,1401),clock.rk,clock.knots])
        self.root=1/.36**2

    def read(self,coefficients):
        c=self.clock;c.coefficients[:]=coefficients
        errors=[]
        for lay in self.layout:
            b=1+lay['B']@coefficients;lo=lay['low']/b;hi=lay['high']/b
            errors.append(dict(lo=float(lo.min()),hi=float(hi.max()),gram=float(max((hi-1).max(),(1-lo).max()))))
        kv=c.curvature(self.Kgrid);prof=[]
        for f,ma,w,m in self.profile_data:
            mass=ma*(1+self.B@coefficients);n=mass.sum()
            dist=forms.balanced_distribution_error(w,m,f,mass)
            p,_=forms.capacity_tests(f);z,_=forms.capacity_tests(w)
            prof.append(dict(area=float(m.sum()/n-1),centered_distribution=float(dist/n),
                   moments=((m@z-mass@p)/n).tolist()))
        return dict(layouts=errors,gauss=[float(kv.min()),float(kv.max())],profiles=prof,
                    maximum_coefficient=float(abs(coefficients).max()))

    def step(self,weights,rad=.085):
        c=self.clock;n=len(c.coefficients);old=c.coefficients.copy()
        V,J=c.curvature(self.Kgrid,True);groups=[];bounds=[];slack=[]
        def add(mat,target,group):
            groups.append(csr_matrix(mat));bounds.extend(np.atleast_1d(target))
            sc=np.zeros((len(np.atleast_1d(target)),3))
            if group is not None:sc[:,group]=-1.
            slack.append(csr_matrix(sc))
        cap=self.root*.997
        add(J,cap-V+J@old,None);add(-J,cap+V-J@old,None)
        for a,tar,kind in self.profile:
            k=1 if kind=='area' else 2
            add(a[None],tar,k);add(-a[None],-tar,k)
        # Separate both ends of the true eigenvalue interval on every saved point after each solve.
        # These rows minimize max |mu-c|, the actual relative eigenvalue error mu/c is re-read.
        ids=[set() for l in self.layout];y=old.copy()
        for it in range(45):
            count=0
            for si,l in enumerate(self.layout):
                b=l['B'];v=1+b@y
                for sign,vi in ((-1,l['high']-v),(1,v-l['low'])):
                    bins=np.minimum((128*l['q']).astype(int),127)
                    order=np.argsort(-vi);loc=order[np.unique(bins[order],return_index=True)[1]]
                    for i in loc:
                        if it and vi[i]<ep+2e-9:continue
                        key=(sign,int(i))
                        if key in ids[si]:continue
                        ids[si].add(key);count+=1
                        a=sign*b[i];h=(1-l['high'][i]) if sign<0 else (l['low'][i]-1)
                        add(a[None],h,0)
            if not count and it:break
            A=hstack((vstack(groups),vstack(slack)),format='csr')
            lin=linprog(np.r_[np.zeros(n),weights],A_ub=A,b_ub=bounds,
                bounds=[(max(-.18,z-rad),min(.18,z+rad)) for z in old]+[(0,None)]*3,method='highs')
            if not lin.success:return None,dict(status=lin.message,exchange=it)
            y=lin.x[:n];ep=lin.x[n]
        return y,dict(exchange=it+1,rows=sum(len(s) for s in ids),epigraph=lin.x[n:].tolist())


def select_and_save(metric,sites,operator,src,out):
    import hashlib
    from pathlib import Path
    def load_archive(record):
        path=Path(src)/record['name']
        with path.open('rb') as f:
            if path.stat().st_size!=record['bytes'] or hashlib.file_digest(f,'sha256').hexdigest()!=record['sha256']:
                raise ValueError('Unverified capacity-area input '+record['name'])
        with np.load(path) as a:
            return {k:a[k] for k in ('reference_levels','reference_weights','capacity_trial','physical_weights')}
    data=[load_archive(rec) for rec in operator['physical_capacity_profiles']]
    knots=np.unique(np.r_[metric.xh+.0012,.131,.158,.198,.257,.331,.418,.516,.621,.721,.814,.895,.952,.99])
    clock=ConformalClock(metric,knots);fit=AreaScaleFit(clock,sites,data)
    zero=clock.coefficients.copy();old=fit.read(zero)
    with np.load(Path(src)/operator['parent_world']['name']) as a:
        cap_parameters=np.array(a['parameters'][:3])
    def values(q):
        return np.array([max(z['gram'] for z in q['layouts']),max(abs(z['area']) for z in q['profiles']),
                 max(max(abs(np.array(z['moments']))) for z in q['profiles']),
                 max(z['centered_distribution'] for z in q['profiles'])])
    den=np.maximum([.08,.003,.001,.001],values(old));default_weights=np.array([1.,.25,.30,.20])
    def score(q):
        return float(np.sum(default_weights*values(q)/den))
    accepted=zero.copy();current=old;tickets=[]
    for j in range(6):
        clock.coefficients[:]=accepted
        weights=(default_weights/den)[:3]
        step,rec=fit.step(weights,rad=.07/(1+.22*j))
        items=[];best=None
        if step is not None:
            for amp in (1.,.65,.35,.18,.075,.025):
                x=accepted+amp*(step-accepted)
                rr=fit.read(x);crit=score(rr);v=values(rr)
                guard=(abs(np.array(rr['gauss'])).max()<=fit.root+1e-9
                     and v[0]<=max(den[0]*1.002,values(current)[0]) and v[3]<=den[3]*1.025)
                items.append(dict(amplitude=amp,grade=crit,sampled_guard=bool(guard),read=rr))
                if guard and crit<score(current)-1e-6 and (best is None or crit<best[0]):
                    best=(crit,x.copy(),rr)
        tickets.append(dict(pass_number=j,direction=rec,trials=items))
        if best is None:break
        _,accepted,current=best
    # Any rigorously excluded candidate is removed before it can supply the next reference.
    # A weaker scale is rechecked on the same physical data and the same hard end windows.
    certificate=None;real=None
    if abs(accepted).max()>1e-12:
        for amp in (1.,.6,.3,.12):
            coeff=amp*accepted;rr=fit.read(coeff)
            if score(rr)>=score(old)-1e-6:continue
            certificate=clock.certificate(operator.get('conformal_proof_depth',3),cap_parameters)
            tickets.append(dict(certificate_scale=amp,certificate=certificate))
            if certificate['below_radius_036'] and not certificate['latitude_shape']['excluded']:
                real=coeff.copy();break
    if real is None:real=zero
    held=fit.read(real)
    clock.coefficients[:]=real
    q=np.unique(np.r_[np.linspace(0,1,4097),clock.rk]);P,L,dp,dl=clock.first(q)
    oldP,oldL,_,_=metric.first(q)
    K,Jac=clock.curvature(q,True);direction=np.sin(.48+2.13*np.arange(len(real)))
    eps=2e-7;clock.coefficients[:]=real+eps*direction;plus=clock.curvature(q)
    clock.coefficients[:]=real-eps*direction;minus=clock.curvature(q);clock.coefficients[:]=real
    open_sites=(q<=knots[0])|(q>=knots[-1])
    path=Path(out)/'complete-polar-capacity-area-conformal-clock.npz'
    np.savez_compressed(path,knots=knots,coefficients=real,old_clock_sha256=operator['clock']['sha256'],
       q=q,P=P,lapse=L,log_radius_slope=dp,log_lapse_slope=dl,gauss=K,
       previous_surface_hashes=[z['sha256'] for z in operator['last_surfaces']],
       capacity_profile_hashes=[z['sha256'] for z in operator['physical_capacity_profiles']])
    with path.open('rb') as f:obj=dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.file_digest(f,'sha256').hexdigest())
    report=dict(initial=old,selected=held,changes=tickets,changed=bool(abs(real).max()>1e-12),
           hard_open_P_error=float(abs(P[open_sites]-oldP[open_sites]).max()),
           hard_open_lapse_error=float(abs(L[open_sites]-oldL[open_sites]).max()),
           conformal_rate_error=float(abs(L/P-oldL/oldP).max()),
           gauss_direction_error=float(abs((plus-minus)/(2*eps)-Jac@direction).max()),
           actual_gauss_direction=float(abs(Jac@direction).max()),selected_definition=obj)
    return clock,report
