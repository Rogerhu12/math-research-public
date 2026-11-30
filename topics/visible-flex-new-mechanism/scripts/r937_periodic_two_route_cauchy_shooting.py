"""Full periodic Frenet and Gauss--Codazzi shooting on the actual fixed R937 metric.
All outputs are finite approximants. Degenerate circular Cauchy data are retained explicitly.
"""
from time import monotonic
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from scipy.integrate import solve_ivp
from r859_material_two_jets_with_variations import variable
from r932_released_two_hard_ports_and_whole_geometry import PORTS
from r937_two_open_hard_collars_and_exact_material_coordinates import START,SPAN,T,END,TRIM,WIDTH,TOP,meridian,cutoff,cuts
from r937_actual_fixed_target_and_whole_shell_principal_steps import read,metric,scalar_product
from r912_displaced_circular_meridian_and_folded_sheet import DRIFT

LEFT=START+SPAN*WIDTH
RIGHT=END-TRIM*WIDTH


def actual_target(t):
    t=np.asarray(t,float);theta=2*np.pi*np.arange(8)/8
    field,_=read(list(PORTS),np.zeros(3),np.zeros(3),t[:,None],theta[None,:])
    rows=metric(field).mean(axis=1)
    _,u,v,uu,uv,_=np.moveaxis(field,-2,0)
    ds=np.stack((2*scalar_product(u,uu),scalar_product(uu,v)+scalar_product(u,uv),
                 2*scalar_product(v,uv)),axis=-1).mean(axis=1)
    high=t>=END-3*WIDTH*TRIM
    if np.any(high):
        tt=variable(t[high],(1,0,0));rho,z,w=meridian(tt);h=TOP+cutoff((w-WIDTH)/WIDTH)*(z-TOP)
        u,du=rho.at(1,0,0),rho.at(2,0,0);v,dv=h.at(1,0,0),h.at(2,0,0)
        flat=np.column_stack((u*u+v*v,0*u,rho.value**2))
        dflat=np.column_stack((2*(u*du+v*dv),0*u,2*rho.value*u))
        mix=cutoff((w-2*WIDTH)/WIDTH);a=mix.value[:,None];da=mix.at(1,0,0)[:,None]
        ds[high]=dflat+a*(ds[high]-dflat)+da*(rows[high]-flat)
        rows[high]=flat+a*(rows[high]-flat)
    low=t<=LEFT;rows[low]=[1.,0.,.825**2];ds[low]=0.
    return rows,ds


def knots(sub):
    cuts0=np.unique(np.r_[LEFT,RIGHT,cuts(),T*.15,T*.8,
        [T*(.05+.95*a) for row in DRIFT for a in row[:2]]])
    cuts0=cuts0[(cuts0>=LEFT)&(cuts0<=RIGHT)]
    return np.unique(np.concatenate([np.linspace(a,b,sub+1) for a,b in zip(cuts0[:-1],cuts0[1:],strict=True)]))


class Material:
    """Positive finite surrogate. Physical trials continue to read the original R937 tensor itself."""
    def __init__(self,sub):
        self.nodes=knots(sub)
        self.values,self.rates=actual_target(self.nodes)
        E,B,C=self.values.T;Et,Bt,Ct=self.rates.T
        c=B/C;m2=E-B*c
        if not np.isfinite(np.r_[m2,C]).all() or min(m2)<=0 or min(C)<=0:
            raise ValueError('the actual R937 tensor is nonpositive or nonfinite at an interpolation node')
        y=np.column_stack((np.log(m2)/2,c,np.log(C)/2))
        rates=np.column_stack(((Et-2*c*Bt+c*c*Ct)/(2*m2),(Bt-c*Ct)/C,Ct/(2*C)))
        limited=rates.copy()
        # Each Bernstein control of each cubic lies in the finite endpoint range plus these margins.
        # Clipping is on the surrogate's derivative alone. Keep the actual value and derivative arrays.
        pad=np.array([.04,.04,.04])
        for i,h in enumerate(np.diff(self.nodes)):
            low=np.minimum(y[i],y[i+1])-pad;high=np.maximum(y[i],y[i+1])+pad
            limited[i]=np.clip(limited[i],3*(low-y[i])/h,3*(high-y[i])/h)
            limited[i+1]=np.clip(limited[i+1],3*(y[i+1]-high)/h,3*(y[i+1]-low)/h)
        self.factored=CubicHermiteSpline(self.nodes,y,limited,axis=0)
        self.factor_values=y;self.actual_factor_slopes=rates;self.used_factor_slopes=limited
        self.interpolation='log(m),B/C,log(D), bounded cubic controls; raw physical replays use exact original eight-angle rule'
        mids=(self.nodes[1:]+self.nodes[:-1])/2
        values,dr=actual_target(mids)
        self.midpoint=np.column_stack((mids,np.max(abs(values-self.spline(mids)),axis=1),
                                      np.max(abs(dr-self.spline(mids,1)),axis=1)))
    def spline(self,t,order=0):
        f,c,g=np.moveaxis(self.factored(t),-1,0)
        M=np.exp(2*f);C=np.exp(2*g);B=c*C
        if order==0:return np.stack((M+c*B,B,C),axis=-1)
        ft,ct,gt=np.moveaxis(self.factored(t,1),-1,0);Mt=2*ft*M;Ct=2*gt*C;Bt=ct*C+c*Ct
        if order==1:return np.stack((Mt+2*c*ct*C+c*c*Ct,Bt,Ct),axis=-1)
        if order!=2:raise ValueError('unknown material derivative')
        ftt,ctt,gtt=np.moveaxis(self.factored(t,2),-1,0)
        Mtt=(2*ftt+4*ft*ft)*M;Ctt=(2*gtt+4*gt*gt)*C;Btt=ctt*C+2*ct*Ct+c*Ctt
        Ett=Mtt+2*(ct*ct+c*ctt)*C+4*c*ct*Ct+c*c*Ctt
        return np.stack((Ett,Btt,Ctt),axis=-1)
    def at(self,t):
        f,c,g=self.factored(t);ft,ct,gt=self.factored(t,1);gtt=self.factored(t,2)[2]
        m=np.exp(f);D=np.exp(g);U=D*gt/m;dd=D*(gtt+gt*gt-gt*ft)/(m*m)
        if not np.isfinite([c,m,D,U,dd]).all() or m<=0 or D<=0:
            raise ArithmeticError('nonfinite log-factor surrogate or its radial derivatives')
        return c,m,D,U,dd
    def integrals(self,a,b):
        if a==b:return 0.,0.
        edges=np.unique(np.r_[a,self.nodes[(self.nodes>a)&(self.nodes<b)],b])
        rate=lambda t:self.at(t)[:2]
        q,w=np.polynomial.legendre.leggauss(8);value=np.zeros(2)
        for l,r in zip(edges[:-1],edges[1:],strict=True):
            vals=np.asarray([rate((l+r)/2+(r-l)*x/2) for x in q])
            value+=(r-l)/2*(w@vals)
        return tuple(value)


def deriv(A,order=1):
    n=len(A);k=np.fft.fftfreq(n)*n
    if n%2==0 and order%2:k[n//2]=0.
    return np.fft.ifft(((1j*k)**order).reshape((n,)+(1,)*(A.ndim-1))*np.fft.fft(A,axis=0),axis=0).real


def norm(A):return np.linalg.norm(A,axis=-1)


def frm(Y):
    tangent=deriv(Y);second=deriv(Y,2);v=norm(tangent)
    if min(v)<=1.e-8:raise ValueError('unresolved closed-curve speed')
    T0=tangent/v[:,None]
    nv=second-scalar_product(second,T0)[:,None]*T0;kn=norm(nv)
    if min(kn)<=1.e-8:raise ValueError('unresolved Frenet normal')
    N=nv/kn[:,None];return v,kn/v**2,T0,N,np.cross(T0,N)


def hard(t,p,material,at_end):
    field,_=read(list(PORTS),np.zeros(3),np.zeros(3),np.full_like(p,t),p)
    x,u,v,uu,uv,vv=np.moveaxis(field,-2,0)
    if at_end:
        rho=meridian(variable(t,(1,0,0)))[0];m=-float(rho.at(1,0,0));mt=-float(rho.at(2,0,0))
    else:m=1.;mt=0.
    # B,C and their appropriate derivatives make c=c_t=0 at both exact collar edges.
    return np.stack((x,u/m,v,(uu-mt*u/m)/(m*m),uv/m,vv),axis=1)


def closest_completion(t,X,Xs,Yend,L,*,radius=.0705):
    # Every exact continuation of this same latitude must satisfy these two per-label bounds.
    # On the radial geodesic, |dT/ds| <= 1/r by the required reach.
    point=norm(X-Yend[:,0]);cos=scalar_product(Xs,Yend[:,1])
    ang=np.arccos(np.clip(cos/np.maximum(1.e-15,norm(Xs)*norm(Yend[:,1])), -1,1))
    return dict(largest_required_chord=float(max(point)),remaining_interpolated_length=float(L),
       finite_chord_excess=float(max(point)-L),
       finite_turn_excess=float(max(ang)-L/radius),terminal_phase='same fixed orthogonal angles')


def shot(m,n,route,rule):
    start,finish=getattr(m,'shot_limits',(LEFT,RIGHT));source=getattr(m,'port_jets',None)
    p=2*np.pi*np.arange(n)/n
    initial=source(start,p) if source is not None else hard(start,p,m,False)
    ang,total=m.integrals(start,finish)
    end=source(finish,p-ang) if source is not None else hard(finish,p-ang,m,True)
    D0=m.at(start)[2] if source is not None else .825
    target_end=finish
    Y,T0,P,Yss,Ysa,Yaa=np.moveaxis(initial,1,0)
    Z=np.cross(T0,P/D0);l=scalar_product(Yaa,Z);mix=scalar_product(Ysa,Z)
    if min(l)<=0:raise ValueError('incorrect real initial curvature orientation')
    if route=='Frenet':y0=Y.ravel()
    else:y0=np.concatenate([l,mix,Y.ravel(),T0.ravel(),(P/D0).ravel(),Z.ravel()])
    def decode(vec):
        l,mix=np.split(vec[:2*n],2)
        Y,T0,P0,N=np.split(vec[2*n:].reshape(-1,3),4)
        return l,mix,Y,T0,P0,N
    def diagnostics(t,vec):
        c,rate,D,U,dss=m.at(t)
        if route=='Frenet':
            Y=vec.reshape(-1,3);v,k,Tg,Ng,B=m.frenet_frame(t,p,Y) if hasattr(m,'frenet_frame') else frm(Y)
            denom=v*k if source is not None else D*k
            a=-U/denom;dis=1-a*a
            V=a[:,None]*Ng+np.sqrt(np.maximum(0.,dis))[:,None]*B
            return Y,V,float(dis.min()),float(np.max(abs(v/D-1))),None
        l,mix,Y,V,P,N=decode(vec)
        K=np.stack((V,P,N),axis=-1)
        defect=np.max(abs(np.swapaxes(K,-1,-2)@K-np.eye(3)))
        closure=(deriv(Y)-D*P,deriv(V)-U*P-mix[:,None]*N,
                 deriv(P)+U*V-(l/D)[:,None]*N,deriv(N)+mix[:,None]*V+(l/D)[:,None]*P)
        return Y,V,float(l.min()),float(max(np.max(norm(z)) for z in closure)),float(defect)
    calls=0;lowest_probed=float('inf');deadline=monotonic()+rule['seconds_per_shot']
    def exact_rhs(t,vec):
        nonlocal calls,lowest_probed
        calls+=1
        if calls>rule['rhs_limit'] or monotonic()>deadline:raise TimeoutError('finite shooting work limit')
        c,rate,D,U,dss=m.at(t)
        if route=='Frenet':
            Y,V,g,__,___=diagnostics(t,vec)
            lowest_probed=min(lowest_probed,g)
            return (rate*V).ravel()
        l,mix,Y,V,P,N=decode(vec)
        lowest_probed=min(lowest_probed,float(np.min(l)))
        if np.min(l)<=0:raise FloatingPointError('Gauss-Codazzi chart l crossed zero')
        b=(mix*mix-D*dss)/l
        lt=deriv(mix)+(U/D)*l+D*U*b;mt=deriv(b)-(U/D)*mix
        return rate*np.concatenate([lt,mt,V.ravel(),(b[:,None]*N).ravel(),((mix/D)[:,None]*N).ravel(),
            (-b[:,None]*V-(mix/D)[:,None]*P).ravel()])
    def stop(t,vec):return diagnostics(t,vec)[2]-rule['chart_floor']
    stop.terminal=True;stop.direction=-1
    state=y0;times=[start];positions=[Y.copy()];velocities=[T0.copy()];guards=[];last=start;reason='full_target_reached'
    saved=None
    for start,finish in zip(m.nodes[:-1],m.nodes[1:],strict=True):
        try:
            ans=solve_ivp(exact_rhs,(start,finish),state,method='DOP853',rtol=rule['rtol'],atol=rule['atol'],
                          max_step=min(rule['max_step'],finish-start),events=stop)
        except (ValueError,FloatingPointError,OverflowError,TimeoutError) as exc:
            reason=type(exc).__name__+': '+str(exc);break
        if not ans.success:reason=ans.message
        trial=ans.y[:,-1];last_trial=float(ans.t[-1]);v,vel,margin,e,ff=diagnostics(last_trial,trial)
        if not np.isfinite(trial).all() or not np.isfinite([margin,e,0. if ff is None else ff]).all() or margin<=0:
            reason='candidate station failed finite positive chart guard';break
        if last_trial<=last:
            reason='no new radial station retained';break
        state=trial;last=last_trial
        times.append(last);positions.append(v.copy());velocities.append(vel.copy())
        guards.append([last,margin,e,0. if ff is None else ff])
        if len(ans.t_events[0]):reason='signed positive Cauchy chart reached its numerical floor';break
        if not ans.success:break
        if e>rule['chart_residual'] or (ff is not None and ff>rule['chart_residual']):
            reason='finite spatial compatibility threshold exceeded';break
    reached=last==target_end
    admissible_endpoint=reached and reason=='full_target_reached'
    x,vel,margin,e,ff=diagnostics(last,state);_,remaining=m.integrals(last,target_end)
    front=closest_completion(last,x,vel,end,remaining,radius=getattr(m,'required_radius',.0705))
    if reached:
        if route=='Gauss-Codazzi':
            l,mix,Y,V,P,N=decode(state);_,_,D,U,dss=m.at(last);b=(mix*mix-D*dss)/l
            computed=np.stack((Y,V,D*P,b[:,None]*N,U*P+mix[:,None]*N,-D*U*V+l[:,None]*N),axis=1)
        else:
            # Independent one-sided material-arclength difference of the entire saved actual circle.
            if len(times)<3:raise ValueError('second radial trace unresolved')
            h=np.asarray([m.integrals(tt,target_end)[1] for tt in times[-3:]])
            weights=np.linalg.solve(np.stack((h**0,-h,h*h)),[0,1,0])
            dd=np.tensordot(weights,np.asarray(velocities[-3:]),axes=1)
            computed=np.stack((x,vel,deriv(x),dd,deriv(vel),deriv(x,2)),axis=1)
        saved=computed;front['six_peak']=[float(max(norm(computed[:,j]-end[:,j]))) for j in range(6)]
    return (dict(route=route,n=n,reason=reason,full_marked_endpoint_reached=reached,last_parameter=last,
        retained_endpoint_passed_chart_tests=admissible_endpoint,
        rhs_evaluations=calls,lowest_rhs_stage_guard=lowest_probed if np.isfinite(lowest_probed) else None,
        frenet_negative_rk_trial_extension='clipped only inside trial RHS during chart event localization',
        residual=e,frame_residual=ff,guard=margin,end=front,twist=ang,length=total,
        numerical_diagnostic=True,qualifies_as_exact_continuation=False),
        dict(alpha=p,t=np.array(times),position=np.array(positions),unit_radial=np.array(velocities),checks=np.array(guards),
             true_left_six=initial,true_right_six=end,last_full_state=state,
             computed_right_six=np.array([]) if saved is None else saved))


def compare(left,right):
    # Interpolate on the shared, actually visited material domain only.
    limit=min(left['t'][-1],right['t'][-1]);t=np.unique(np.r_[left['t'][left['t']<=limit],limit])
    a=left['alpha'];b=right['alpha']
    def sample(row):
        # Exact trigonometric interpolation of the retained finite circles, then piecewise-linear in t.
        c=np.fft.fft(row['position'],axis=1)/len(row['alpha']);k=np.fft.fftfreq(len(row['alpha']))*len(row['alpha'])
        r=np.einsum('pk,tkc->tpc',np.exp(1j*np.outer(a,k)),c).real
        return np.stack([np.interp(t,row['t'],x) for x in r.reshape(len(r),-1).T],axis=1).reshape(-1,len(a),3)
    return dict(upper_t=float(limit),maximum_position_difference=float(np.max(norm(sample(left)-sample(right)))),
                number_of_compared_complete_circles=len(t))

