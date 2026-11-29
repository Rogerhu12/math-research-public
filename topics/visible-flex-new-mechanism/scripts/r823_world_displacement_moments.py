"""Full three-component closure at one genuine material angle (R823).

All radial labels, weights and velocities belong to one representative. Ball
bounds returned by this floating implementation are estimates. The analytic
theorem and a verified outward calculation are required for a continuous bound.
"""
import numpy as np


def response(velocity, weights, mask, y):
    speed=np.linalg.norm(velocity,axis=-1)
    if np.any(speed<=0) or not np.all(np.isfinite(speed)):
        raise ValueError('Every trial world meridian velocity must have positive finite speed.')
    tangent=velocity/speed[:,None]
    displacement=mask[:,None]*y
    a=np.sum(tangent*displacement,axis=-1)
    perpendicular=displacement-a[:,None]*tangent
    squared=np.einsum('ri,ri->r',perpendicular,perpendicular)
    parallel=1+a
    length=np.sqrt(parallel**2+squared)
    if np.any(parallel<=0) or np.any(length<=0):
        raise ValueError('Trial reached the opposite pole of the selected smooth rotation chart.')
    increment=(perpendicular-tangent*(squared/(length+parallel))[:,None])/length[:,None]
    unit=tangent+increment
    mass=weights*speed
    h=mass*mask/length
    tangent_matrix=np.sum(h)*np.eye(3)-np.einsum('r,ri,rj->ij',h,unit,unit)
    potential=np.sum(mass*np.divide(squared,mask*(length+parallel),out=np.zeros_like(mask),where=mask>0))
    return (mass@increment,tangent_matrix,potential,float(np.min(length)),float(np.min(1+np.sum(unit*tangent,axis=-1))))


def solve(velocity,weights,mask,base_jump,*,rho=.45,atol=1e-12,max_steps=96):
    """Convex solve; preserve original chart on failure and keep every real trial.

    The no-correction state, three spectral directions, final full Hessian and
    achieved residual are returned even when the strict ball gate is missed.
    """
    x=np.asarray(velocity,float);w=np.asarray(weights,float);k=np.asarray(mask,float);d=np.asarray(base_jump,float)
    if (x.ndim!=2 or x.shape[1]!=3 or w.shape!=x.shape[:1] or k.shape!=w.shape or d.shape!=(3,)
            or np.any(w<=0) or np.any(k<0) or not np.all(np.isfinite(np.r_[x.ravel(),w,k,d]))
            or not 0<rho<1 or not atol>0 or max_steps<1):
        raise ValueError('Invalid positive-weight world velocity, mask, jump or solve bounds.')
    l=np.linalg.norm(x,axis=-1)
    if np.any(l<=0):raise ValueError('Degenerate actual trial meridian velocity.')
    zero=np.zeros(3);t=x/l[:,None];mass=w*l
    total=float(mass@k);h3=float(mass@(k**3))
    if total<=0 or h3<=0:
        return dict(accepted=False,reason='empty physical correction support',y=zero,base_jump=d.copy(),records=[])
    support=k>0
    length=float(np.sum(mass[support]));required=w[support]@x[support]-d
    chord=length-np.linalg.norm(required)
    column=(mass*k*k)@t
    A=np.einsum('r,ri,rj->ij',mass*k,t,t)
    S=A-np.outer(column,column)/h3
    _,H,_,_,_=response(x,w,k,zero)
    ev=np.linalg.eigvalsh(H);cv=np.linalg.eigvalsh(np.trace(S)*np.eye(3)-S)
    n=max((ev[0]-rho*total)/(1+rho),cv[0]/(1+rho)**3)
    radius=rho/np.max(k)
    record=dict(base_jump=d.copy(),weighted_direction_spectrum=ev,covariance_spectrum=cv,
                directional_chord_margin=chord,lower_hessian_estimate=float(n),radius=float(radius),
                ball_margin=float(n*radius-np.linalg.norm(d)),records=[])
    if n<=0 or n*radius<=np.linalg.norm(d):
        return dict(**record,accepted=False,reason='original uneliminated chart retained; ball gate failed',
                    y=zero,H=H,residual=d.copy())
    y=zero.copy()
    def at(q):
        inc,H,p,m,den=response(x,w,k,q)
        return dict(y=q.copy(),diff=inc+d,H=H,objective=float(p+d@q),min_normalizer=m,
                    min_Rodrigues_denominator=den)
    state=at(y)
    def log(step,kind,v):
        record['records'].append(dict(step=step,trial=kind,y=v['y'].copy(),residual=v['diff'].copy(),
                 objective=v['objective'],min_normalizer=v['min_normalizer'],
                 min_Rodrigues_denominator=v['min_Rodrigues_denominator']))
    log(0,'source',state)
    for step in range(1,max_steps+1):
        residual=state['diff'];error=np.linalg.norm(residual)
        if error<=atol:break
        direction=-np.linalg.solve(state['H'],residual)
        next_state=None
        for exponent in range(12):
            q=state['y']+direction*2.**(-exponent)
            if np.linalg.norm(q)>radius:continue
            trial=at(q);log(step,'newton_'+str(exponent),trial)
            if (trial['objective']<=state['objective']+1.e-4*(residual@(q-state['y']))
                    or np.linalg.norm(trial['diff'])<.5*error):
                next_state=trial
                break
        if next_state is None:
            q=state['y']-(1-rho)/total*residual
            size=np.linalg.norm(q)
            if size>radius:q=q*(radius/size)
            next_state=at(q);log(step,'projected_gradient',next_state)
        state=next_state
    good=np.linalg.norm(state['diff'])<=atol
    return dict(**record,accepted=bool(good),reason='finite true-label tolerance' if good else 'iteration limit',
                y=state['y'],H=state['H'],residual=state['diff'],estimated_root_distance=np.linalg.norm(state['diff'])/n)


# Bivariate Taylor coefficients: r degree one, material angle degree two.
def product(a,b,op):
    terms=[[sum((op(a[k,l],b[i-k,j-l]) for k in range(i+1) for l in range(j+1)))
            for j in range(3)] for i in range(2)]
    return np.asarray(terms)


def scalar(a,b):
    return product(a,b,np.multiply)


def dot(a,b):
    return product(a,b,lambda v,w:np.sum(v*w,axis=-1,keepdims=True))


def cross(a,b):
    return product(a,b,np.cross)


def one(a):
    out=np.zeros_like(a);out[0,0]=1
    return out


def power(a,p):
    base=a[0,0]
    if np.any(base<=0):raise ValueError('Nonpositive normalization or rotation denominator in a genuine mixed jet.')
    rest=a/base-one(a);term=one(a);total=term.copy();c=1.
    for k in range(1,4):
        c*=((p-k+1)/k)
        term=scalar(term,rest)
        total+=c*term
    return total*base**p


def as_taylor(a):
    a=np.array(a,dtype=float,copy=True);a[:,2]*=.5
    return a


def as_derivatives(a):
    a=a.copy();a[:,2]*=2.
    return a


def rotation_increment(world_X,mask,Y):
    """Mixed Taylor velocity increment and one function applying the same SO(3) to any Y-field."""
    speed=power(dot(world_X,world_X),.5);t=scalar(world_X,power(speed,-1))
    g=scalar(mask,Y);a=dot(t,g);perp=g-scalar(a,t)
    parallel=one(a)+a
    if np.any(parallel[0,0]<=0):raise ValueError('Selected chart crossed its forward hemisphere.')
    sq=dot(perp,perp);norm=power(scalar(parallel,parallel)+sq,.5)
    du=scalar(perp-scalar(t,scalar(sq,power(norm+parallel,-1))),power(norm,-1))
    c=cross(t,du);den=one(a)+dot(t,t+du)
    def apply(v):
        first=cross(c,v)
        return first+scalar(cross(c,first),power(den,-1))
    return scalar(speed,du),apply


def closed_jets(X,Y,mask,weights,base_jump,**options):
    """Unscaled derivatives [r=0,1; phi=0,1,2; node; xyz] at ONE true material phi.

    base_jump gives its three true angular derivatives, including both installed
    cap traces and all terms of the donor Hermite primitive. mask is one fixed
    radial profile (value,r derivative). The output contains the residual angle
    jets of the actual closure; a failed solver leaves all old rows available.
    """
    X=np.asarray(X,float);Y=np.asarray(Y,float);w=np.asarray(weights,float)
    m=np.asarray(mask,float);b=np.asarray(base_jump,float)
    if (X.shape!=(2,3,len(w),3) or Y.shape!=X.shape or m.shape!=(2,len(w)) or b.shape!=(3,3)
            or not np.all(np.isfinite(np.r_[X.ravel(),Y.ravel(),m.ravel(),b.ravel()]))):
        raise ValueError('All actual mixed velocity jets, masks and three angular jump derivatives are required.')
    if np.any(m[:,[0,-1]]!=0):raise ValueError('The correction must preserve both complete true cap traces.')
    receipt=solve(X[0,0],w,m[0],b[0],**options)
    biases=np.zeros((2,3,1,3));mk=np.zeros((2,3,len(w),1));mk[:,0,:,0]=m
    x,y=as_taylor(X),as_taylor(Y);biases[0,0,0]=receipt['y'] if receipt['accepted'] else 0.
    if receipt['accepted']:
        for order in (1,2):
            tentative,_=rotation_increment(x,mk,biases)
            missing=b[order]/(2 if order==2 else 1)+w@tentative[0,order]
            biases[0,order,0]=-np.linalg.solve(receipt['H'],missing)
    dx,apply=rotation_increment(x,mk,biases)
    dx=as_derivatives(dx);dy=as_derivatives(apply(y))
    div=b+np.einsum('r,krc->kc',w,dx[0])
    return dict(kind='one_angle_approximation_to_the_implicit_root',solve=receipt,actual_bias=as_derivatives(biases)[0,:,0],
                delta_X=dx,delta_Y=dy,adjusted_X=X+dx,adjusted_Y=Y+dy,
                actual_residual_material_angle_jets=div)


def mixed_direction(X,Y,X_direction,Y_direction,mask,weights,base_jump_direction,closed,*,bias_direction=None):
    """One original parameter column, including both angular derivatives and the mixed radial jets.

    The radial coordinate, positive weights and correction mask are fixed for
    this column. All dependence of the actual endpoint jump is supplied in b.
    The Hessian factor and nonlinear bias are those of the same accepted solve.
    """
    x,y,dx,dy=map(as_taylor,(X,Y,X_direction,Y_direction))
    w=np.asarray(weights,float);m=np.asarray(mask,float);b=np.asarray(base_jump_direction,float)
    if any(a.shape!=(2,3,len(w),3) for a in (x,y,dx,dy)) or m.shape!=(2,len(w)) or b.shape!=(3,3):
        raise ValueError('The source and direction must use the same complete material nodes.')
    z=np.zeros((2,3,1,3));z[0,:,0]=closed['actual_bias'];z[:,2]*=.5
    mk=np.zeros((2,3,len(w),1));mk[:,0,:,0]=m
    dz=np.zeros_like(z);q=closed['solve'];hessian=q.get('H')
    l=power(dot(x,x),.5);t=scalar(x,power(l,-1))
    dl=dot(t,dx);dt=scalar(dx-scalar(dl,t),power(l,-1))
    f=t+scalar(mk,z);lenf=power(dot(f,f),.5);u=scalar(f,power(lenf,-1))
    inc,_=rotation_increment(x,mk,z)
    ut=scalar(inc,power(l,-1))
    def build(variation):
        df=dt+scalar(mk,variation)
        du=scalar(df-scalar(dot(u,df),u),power(lenf,-1))
        delta_inc=scalar(dl,ut)+scalar(l,du-dt)
        # c=t x (u-t); differentiating the same proper rotation retains its
        # extent, axis, and denominator dependence for the angular column.
        c=cross(t,ut);dc=cross(dt,ut)+cross(t,du-dt)
        k=one(dot(t,u))+dot(t,u);inv=power(k,-1);dk=dot(dt,u)+dot(t,du)
        first=cross(c,y);dfirst=cross(dc,y)+cross(c,dy);second=cross(c,first)
        dsecond=cross(dc,first)+cross(c,dfirst)
        rot_inc=dfirst+scalar(inv,dsecond)-scalar(scalar(scalar(inv,inv),dk),second)
        return delta_inc,rot_inc
    if bias_direction is not None:
        values=np.asarray(bias_direction,float)
        if values.shape!=(3,3):raise ValueError('Need all three angular jets of the one world bias direction.')
        dz[0,:,0]=values;dz[0,2,0]*=.5
        d_inc,d_rot=build(dz)
    elif q['accepted']:
        for order in (0,1,2):
            v,_=build(dz)
            rhs=b[order]/(2 if order==2 else 1)+w@v[0,order]
            dz[0,order,0]=-np.linalg.solve(hessian,rhs)
        d_inc,d_rot=build(dz)
    elif np.any(z):
        # The whole-period Fourier bias and its angular jets are fixed in this column.
        # A changing X still changes its unit tangent, the rotated tangent, and the proper rotation.
        d_inc,d_rot=build(dz)
    else:
        # At a literal zero bias with both angular jets zero the map is the identity.
        d_inc=np.zeros_like(x);d_rot=np.zeros_like(y)
    d_inc=as_derivatives(d_inc);d_rot=as_derivatives(d_rot)
    return dict(bias_direction=as_derivatives(dz)[0,:,0],delta_X_direction=d_inc,delta_Y_direction=d_rot,
                adjusted_X_direction=np.asarray(X_direction)+d_inc,adjusted_Y_direction=np.asarray(Y_direction)+d_rot,
                actual_jump_direction=b+np.einsum('r,krc->kc',w,d_inc[0]))


class PeriodicBias:
    """One finite real Fourier vector on the whole material circle.

    The independent finite parameters are the three real nodal coordinates
    of this vector. Their interpolation is independent of the local Newton
    algorithm used to propose new values. Nodal root corrections are physical
    iterates; they are never silently differentiated as an exact implicit root.
    """
    def __init__(self,values,origin=0.):
        a=np.asarray(values,float)
        if a.ndim!=2 or a.shape[1]!=3 or len(a)<3 or len(a)%2!=1 or not np.isfinite(a).all():
            raise ValueError('Need a full odd angular grid of finite three-component bias coordinates.')
        self.values=a.copy();self.origin=float(origin)
        self.harmonic=np.fft.fftfreq(len(a),1/len(a))
        self.coeff=np.fft.fft(a,axis=0)/len(a)

    def upper(self):
        return float(np.sum(np.linalg.norm(self.coeff,axis=-1)))

    def at(self,phi):
        a=np.atleast_1d(np.asarray(phi,float))
        modes=np.exp(1j*(a[:,None]-self.origin)*self.harmonic)
        return np.stack([((modes*(1j*self.harmonic)**k)@self.coeff).real for k in range(3)])

    def original_labels(self):
        return self.origin+np.arange(len(self.values))*2*np.pi/len(self.values)


def propose_circle(velocities,weights,masks,jumps,*,mask_upper,origin=0.,**options):
    """Propose a single whole-circle chart. Every actual original row is kept.

    The uniform original true angles are origin+2*pi*k/N. mask_upper is a
    declared bound for the entire analytic radial mask on the physical field.
    The triangle bound is a floating estimate pending any directed certificate.
    """
    v=np.asarray(velocities,float);m=np.asarray(masks,float);d=np.asarray(jumps,float)
    if (v.ndim!=3 or v.shape[2]!=3 or m.shape!=v.shape[:2] or d.shape!=(len(v),3)
              or mask_upper<=0 or np.any(m>mask_upper)):
        raise ValueError('Need all original material angles and one actual global mask bound.')
    receipts=[solve(a,weights,b,z,**options) for a,b,z in zip(v,m,d,strict=True)]
    proposed=np.stack([row['y'] for row in receipts])
    circle=PeriodicBias(proposed,origin)
    bound=circle.upper()*mask_upper
    good=all(row['accepted'] for row in receipts) and bound<1.
    if not good:circle=PeriodicBias(np.zeros_like(proposed),origin)
    actual=circle.at(circle.original_labels())[0];residuals=[];hessians=[]
    for x,k,b,y in zip(v,m,d,actual,strict=True):
        change,H,_,_,_=response(x,weights,k,y)
        residuals.append(change+b);hessians.append(H)
    return dict(chart=circle,active=bool(good),node_solve_receipts=receipts,
                proposed_full_chart_bound=bound,required_mask_upper=mask_upper,
                true_angular_nodes=circle.original_labels(),actual_nodal_bias=actual,
                maximum_nodal_coefficient_reconstruction_error=float(np.max(np.abs(actual-circle.values))),
                actual_nodal_residuals=np.stack(residuals),actual_nodal_H=np.stack(hessians))


def represented_jets(X,Y,mask,weights,base_jump,bias_jets):
    """Physical jets of a SINGLE frozen periodic bias, including its true angular derivatives."""
    x,y=as_taylor(X),as_taylor(Y);w=np.asarray(weights,float);b=np.asarray(base_jump,float)
    m=np.asarray(mask,float);v=np.asarray(bias_jets,float)
    if x.shape!=(2,3,len(w),3) or y.shape!=x.shape or m.shape!=(2,len(w)) or v.shape!=(3,3) or b.shape!=(3,3):
        raise ValueError('Same actual physical angle, radial nodes and one periodic bias are required.')
    if np.any(m[:,[0,-1]]!=0):raise ValueError('Bias and first radial derivative must preserve both physical caps.')
    mk=np.zeros((2,3,len(w),1));mk[:,0,:,0]=m
    z=np.zeros((2,3,1,3));z[0,:,0]=v;z[0,2,0]*=.5
    dx,apply=rotation_increment(x,mk,z);dx=as_derivatives(dx);dy=as_derivatives(apply(y))
    return dict(kind='one_actual_periodic_world_bias',actual_bias=v.copy(),
                solve={'accepted':False},delta_X=dx,delta_Y=dy,
                adjusted_X=np.asarray(X)+dx,adjusted_Y=np.asarray(Y)+dy,
                actual_residual_material_angle_jets=b+np.einsum('r,krc->kc',w,dx[0]))
