"""Resolve the first full negative-curvature collar, both rigid-seat characteristics and a returning cone."""
import ast
import json
from pathlib import Path
import sys
import numpy as np
from scipy.fft import rfft, irfft
from scipy.integrate import solve_ivp, quad
from scipy.spatial import cKDTree

config = json.loads(Path(sys.argv[1]).read_text())
out = Path(sys.argv[2])
out.mkdir(parents=True,exist_ok=True)
# Reconstruct only the new material profile; the previous whole sphere and its proof are not rerun.
text = Path(config['profile_constructor']).read_text()
bootstrap = text[text.index('seat_source ='):text.index("period = float(g['P'])")]
environment = dict(Path=Path,config=config,ast=ast,np=np,solve_ivp=solve_ivp)
exec(compile(bootstrap,config['profile_constructor'],'exec'),environment)
g = environment['g']; period = g['P']; sigma = 2*np.pi/period
width = float(config['negative_width']); slope = float(config['negative_slope'])
transition = float(config['drop_width']); last = width+transition
hard = float(config['hard_half_height'])

def d(v):
    if v <= width:return slope*v
    return slope*width*max(0.,1-(v-width)/transition)

def radial(v,z):
    return [z[1],d(v)**2*z[0]]

one = solve_ivp(radial,(0,width),[1.,0.],rtol=2.3e-14,atol=3.e-16,
                method='DOP853',max_step=.004,dense_output=True)
two = solve_ivp(radial,(width,last),one.y[:,-1],rtol=2.3e-14,atol=3e-16,
                method='DOP853',max_step=.001,dense_output=True)
def jj(v):
    if v<=width:return one.sol(v)
    return two.sol(v)
J0,j=jj(last)
def unit(v):return v/np.linalg.norm(v,axis=-1,keepdims=True)
def world(z):return np.stack((z[:,0],np.zeros(len(z)),z[:,1]),axis=1)

def frames(y,decay,level):
    k,m=y[:,:2].T
    X,E,V,Ni=np.split(y[:,2:],4,axis=1)
    J,jp=jj(level);n=(m*m-decay*decay)/k
    six=np.stack([X,J*E,V,(J*J*k)[:,None]*Ni-J*jp*V,
                  jp*E+(J*m)[:,None]*Ni,n[:,None]*Ni],axis=1)
    return six,-Ni

def solve(size,steps,drop_steps):
    s=np.arange(size)*period/size;G,N,T,k,k_s=g['profile'](s)
    wave=1j*np.arange(size//2+1)*sigma;wave[-1]=0.
    def ds(y):
        if y.ndim==1:return irfft(rfft(y)*wave,n=size)
        return irfft(rfft(y,axis=0)*wave[:,None],n=size,axis=0)
    Y=np.column_stack([k,0*k,world(G)+[0,hard,0],world(T),np.tile([0,1.,0],(size,1)),-world(N)])
    records={0.:Y.copy()}
    grid=np.arange(size);du=period/size
    def cubic(a,delta):
        # Periodic monotone cubic Hermite interpolation in material arclength.
        xx=grid+delta/du;lo=np.floor(xx).astype(np.int64);z=xx-lo
        lo%=size;hi=(lo+1)%size
        diff=np.roll(a,-1)-a;prev=np.roll(diff,1);sl=np.zeros_like(a)
        use=(prev*diff)>0
        sl[use]=2*prev[use]*diff[use]/(prev[use]+diff[use])
        H=z*z*(3-2*z)
        return (1-H)*a[lo]+H*a[hi]+z*(1-z)**2*sl[lo]-z*z*(1-z)*sl[hi]
    def local_reaction(p,q,v,h):
        J,jv=jj(v);alpha=jv/J;dv=d(v)
        return p+h*alpha*p*(1-q*q+(dv*p)**2),q-h*alpha*q*(1+q*q-(dv*p)**2)
    def transport_frame(y,m,n,h):
        X,E,V,N=np.split(y[:,2:],4,axis=1)
        mag=np.hypot(m,n);inv=np.divide(1,mag,out=np.zeros_like(mag),where=mag>0)
        W=(m[:,None]*E+n[:,None]*V)*inv[:,None];angle=mag*h
        sn=np.sin(angle)[:,None];cm=(-2*np.sin(angle/2)**2)[:,None]
        turn=cm*W+sn*N
        dx=(np.sinc(angle/np.pi)-1)[:,None]*h*W+((-cm[:,0])*inv)[:,None]*N
        X=X+h*V+(n*inv)[:,None]*dx
        return np.column_stack([X,E+(m*inv)[:,None]*turn,V+(n*inv)[:,None]*turn,N+cm*N-sn*W])
    def advance(a,b,n,record):
        nonlocal Y
        h=(b-a)/n
        p=1/Y[:,0];q=Y[:,1]*p
        for i in range(n):
            v=a+h*i;vm=v+h/2;J=jj(vm)[0];dm=d(vm)
            p0,q0=local_reaction(p,q,v+h/4,h/2)
            plus=q0+dm*p0;minus=q0-dm*p0
            # These foot corrections follow the opposite characteristic during the half step.
            shift=.5*h*(plus+minus)/J
            cminus=cubic(minus,shift);cplus=cubic(plus,shift)
            u=cubic(plus,h*cminus/J);w=cubic(minus,h*cplus/J)
            pn=(u-w)/(2*dm);qn=(u+w)/2
            pn,qn=local_reaction(pn,qn,v+3*h/4,h/2)
            if not np.isfinite(pn).all() or pn.min()<=0:
                raise ValueError(('characteristic angular curvature failed',size,v,pn.min(),pn.max()))
            pavg=(p+pn)/2;qavg=(q+qn)/2
            m=qavg/pavg;nn=qavg*qavg/pavg-dm*dm*pavg
            blocks=transport_frame(Y,m,nn,h)
            Y=np.column_stack([1/pn,qn/pn,blocks]);p,q=pn,qn
            if (i+1)%record==0 or i==n-1:records[round(v+h,12)]=Y.copy()
    advance(0,width,steps,steps//10)
    advance(width,last,drop_steps,drop_steps//4)
    six=[];norms=[];errors=[];levels=[];shape=[]
    for v,y in records.items():
        W,no=frames(y,d(v),v);J,jp=jj(v)
        gram=W[:,1:3]@W[:,1:3].transpose(0,2,1)
        ng=np.diag([1/J,1.]);error=np.abs(ng@gram@ng-np.eye(2)).max()
        native=max(np.max(np.linalg.norm(ds(W[:,0])-W[:,1],axis=1)),
                   np.max(np.linalg.norm(ds(W[:,1])-W[:,3],axis=1)),
                   np.max(np.linalg.norm(ds(W[:,2])-W[:,4],axis=1)))
        shape.append(np.column_stack([y[:,0],y[:,1],(y[:,1]**2-d(v)**2)/y[:,0]]))
        levels.append(v);six.append(W);norms.append(no);errors.append([error,native])
    k,m=Y[:,:2].T
    X,E,V,Ni=np.split(Y[:,2:],4,axis=1)
    q=m/k;qp=ds(q);A=j*(1+q*q)-qp
    limits=np.divide(J0,-A,out=np.full(size,np.inf),where=A<0)
    ruling_limit=float(limits.min())
    kflat=k*(1+q*q)
    # An offset along straight rulings is an exact physical surface with an explicit complete intrinsic cone development.
    def cone(v):
        radius=J0/j
        # Positive quadratic root t(s,v) computed without subtracting nearly equal radii.
        t=v*(2+v/radius)/(1+np.sqrt(1+(1+q*q)*(v/radius)*(2+v/radius)))
        actual=X+t[:,None]*(V-q[:,None]*E)
        s_new=s+np.arctan2(-q*t,radius+t)/j
        jac=J0+A*t
        kfuture=kflat*J0/jac
        return actual,s_new,t,jac,kfuture
    v_safe=min(.24,.60*ruling_limit)
    cv=np.linspace(0,v_safe,13)
    con=[cone(v) for v in cv]
    summary=dict(angles=size,negative_steps=steps,drop_steps=drop_steps,
                 gram_peak=float(np.max(np.asarray(errors)[:,0])),angular_jet_check=float(np.max(np.asarray(errors)[:,1])),
                 weak_axis_six=six[-1][size//4].tolist(),strong_axis_six=six[-1][0].tolist(),
                 characteristic_integral_lower=300*slope*width**2/2,
                 characteristic_integral_actual=quad(lambda x:300*slope*x/np.sqrt(1-(300*one.sol(x)[1])**2),0,width)[0],
                 min_k=float(k.min()),max_q=float(abs(q).max()),max_qprime=float(qp.max()),
                 ruling_singularity_time=ruling_limit,explicit_cone_axial_width=v_safe,
                 smallest_cone_jac=float(np.min([a[3].min() for a in con])),
                 max_flat_entry_principal=float(kflat.max()),max_cone_principal=float(max(a[4].max() for a in con)))
    allb=np.asarray(shape)
    Kmin=((allb[:,:,0]+allb[:,:,2])-np.hypot(allb[:,:,0]-allb[:,:,2],2*allb[:,:,1]))/2
    Kmax=((allb[:,:,0]+allb[:,:,2])+np.hypot(allb[:,:,0]-allb[:,:,2],2*allb[:,:,1]))/2
    summary['all_belt_abs_k']=float(max(abs(Kmin).max(),abs(Kmax).max()))
    def sample_screen(radius,stretch):
        ids=np.arange(0,size,max(1,size//768))
        X0=np.asarray(six)[:,ids,0];N0=np.asarray(norms)[:,ids]
        Xc=np.stack([cone(v)[0][ids] for v in np.linspace(0,stretch,15)[1:]])
        Nc=np.broadcast_to(-Ni[ids],Xc.shape)
        beltX=np.concatenate([X0,Xc]);beltN=np.concatenate([N0,Nc])
        # Also include the complete intervening straight cylinder and the reflected lower shoulder.
        base=world(G)[ids]+np.linspace(-hard,hard,25)[:,None,None]*np.array([0,1.,0])
        bn=np.broadcast_to(world(N)[ids],base.shape)
        ref=np.array([1,-1,1])
        Xs=np.concatenate([beltX*ref,base,beltX]).reshape(-1,3)
        Ns=np.concatenate([beltN*ref,bn,beltN]).reshape(-1,3)
        plus=Xs+radius*Ns;minus=Xs-radius*Ns
        dual=float(cKDTree(plus).query(minus,k=1,workers=1)[0].min()-2*radius)
        return dual
    times=[]
    for v1 in sorted(set([0.,min(.01,v_safe),min(.03,v_safe),v_safe])):
        c=cone(v1)
        times.append([v1,float(c[4].max()),sample_screen(.944,v1)])
    summary['complete_sampled_cone_principal_and_opposite_ball_gap']=times
    print('whole true negative, falling and conical collars',json.dumps(summary),flush=True)
    np.savez_compressed(out/f'complete-nonconstant-curvature-saddle-and-cone-{size}.npz',material_s=s,period=period,
            horizontal_core_normal_angles=np.unwrap(np.arctan2(N[:,1],N[:,0])),
            horizontal_core_normal_angle_s=k_at_waist(size),horizontal_core_normal_angle_ss=k_s,
            levels=np.asarray(levels),world_six=np.asarray(six),world_outward=np.asarray(norms),inward_orthonormal_shape=allb,
            metric_J_Jp=np.array([jj(v) for v in levels]),angular_derivative_errors=np.asarray(errors),
            cone_axial_depth=cv,cone_world=np.stack([a[0] for a in con]),cone_material_s=np.stack([a[1] for a in con]),
            cone_ruling_t=np.stack([a[2] for a in con]),cone_ruling_jac=np.stack([a[3] for a in con]),cone_principal=np.stack([a[4] for a in con]),
            cone_initial_six=six[-1],cone_q=q,cone_qs=qp,cone_initial_J=J0,cone_initial_Jprime=j)
    return summary,np.array(six),np.array(norms)

def k_at_waist(size):
    return g['profile'](np.arange(size)*period/size)[3]

if config.get('reuse_proved_density_and_cap_artifact'):
    bank=Path(sys.argv[3])
    name='fixed-radial-target-from-both-regular-poles-to-the-complete-real-hyperbolic-collar.npz'
    with np.load(next(bank.rglob(name))) as previous_density:
        c1,c2=previous_density['positive_corrections']
        means=np.mean(previous_density['positive_pulse_intervals'][:,:2],axis=1)
    print('Retaining the saved regular-pole densities, physical upper and lower caps and all 256 angular derivatives',flush=True)
else:
    # Use a single specified rotational metric through both regular poles. Input angles and levels fix the meridian units.
    L=float(config['full_reference_pole_arclength']);start=hard+last
    pulse=[(1.83,2.18,.03),(4.83,5.54,.035)]
    means=[(a+b)/2 for a,b,e in pulse]
    total=sigma+j
    target=J0+j*(L-start)
    c1=(target-total*(L-means[1]))/(means[1]-means[0]);c2=total-c1
    def step(x):
        x=np.clip(x,0.,1.)
        return x**4*(35-84*x+70*x*x-20*x**3)
    def forcing(l):
        return -sum(c*step((l-a)/e)*step((b-l)/e)/(b-a-e) for c,(a,b,e) in zip((c1,c2),pulse))
    def body(l,z):return [z[1],forcing(l),sigma/z[0]]
    early=solve_ivp(lambda l,z:[sigma/jj(l-hard)[0]],(hard,start),[sigma*hard],
                        method='DOP853',rtol=2.3e-14,atol=3e-16,max_step=.001,dense_output=True)
    parts=[]
    jstate=np.array([J0,j,early.y[0,-1]])
    knots=sorted(set([start,*[v for a,b,e in pulse for v in (a,a+e,b-e,b)]]))
    for a,b in zip(knots,knots[1:]):
        row=solve_ivp(body,(a,b),jstate,method='DOP853',rtol=2.3e-14,atol=4e-16,max_step=.004,dense_output=True)
        parts.append(row);jstate=row.y[:,-1]
    hi=knots[-1]
    assert abs(jstate[0]-sigma*(L-hi))<1e-10 and abs(jstate[1]+sigma)<1e-10
    pole_const=jstate[2]+np.log(L-hi)
    def density(l):
        if l<hard:
            J,jp,jpp,V=1.,0.,0.,sigma*l
        elif l<start:
            J,jp=jj(l-hard);jpp=d(l-hard)**2*J;V=early.sol(l)[0]
        elif l<hi:
            row=parts[min(np.searchsorted(knots[1:],l,side='right'),len(parts)-1)]
            J,jp,V=row.sol(l);jpp=forcing(l)
        else:
            gap=L-l;J=sigma*gap;jp=-sigma;jpp=0
            z=(np.exp(2*pole_const)-gap*gap)/(np.exp(2*pole_const)+gap*gap)
            den=((np.exp(pole_const)+np.exp(-pole_const)*gap*gap)/2)**2
            return [l,J,jp,jpp,z,den,-2/(1+z),2/(1+z)**2]
        z=np.tanh(V);den=(J*np.cosh(V)/sigma)**2;h=1-z*z
        dz=2*(jp/sigma+z)/h
        dd=2*(1+J*jpp/(sigma*sigma*h))/h+4*z*(jp/sigma+z)/(h*h)
        return [l,J,jp,jpp,z,den,dz,dd]
    ell=np.unique(np.r_[np.linspace(0,L,4097),hard,hard+width,start,knots])
    tensor=np.array([density(x) for x in ell])
    np.savez_compressed(out/'fixed-radial-target-from-both-regular-poles-to-the-complete-real-hyperbolic-collar.npz',
        half_meridian_table=tensor,column_names=['ell','J','Jprime','Jsecond','sphere_z','density','log_density_z','log_density_zz'],
        material_period=period,pole_arclength=L,first_full_negative_width=width,zero_K_return_width=transition,
        positive_corrections=[c1,c2],positive_pulse_intervals=pulse,pole_conformal_constant=pole_const)
    # A second fixed target uses two genuine radius-two regular spherical pole caps.
    R=2.;h_pole=4.394
    rise=.12
    round_edge=hi+rise
    def roundK(l):return step((l-hi)/rise)/(R*R)
    x=L-round_edge
    Jround=sigma*R*np.sin(x/R);jround=-sigma*np.cos(x/R)
    back=solve_ivp(lambda l,y:[y[1],-roundK(l)*y[0]],(round_edge,hi),[Jround,jround],
                   method='DOP853',rtol=2.3e-14,atol=2e-16,max_step=.002,dense_output=True)
    rightJ,rightj=back.y[:,-1]
    ctot=j-rightj;ctarget=J0+j*(hi-start)-rightJ
    rc1=(ctarget-ctot*(hi-means[1]))/(means[1]-means[0]);rc2=ctot-rc1
    def openforce(l):
        return -sum(c*step((l-a)/e)*step((b-l)/e)/(b-a-e) for c,(a,b,e) in zip((rc1,rc2),pulse))
    round_parts=[];rz=np.array([J0,j,early.y[0,-1]])
    for a,b in zip(knots,knots[1:]):
        val=solve_ivp(lambda l,y:[y[1],openforce(l),sigma/y[0]],(a,b),rz,method='DOP853',
                      rtol=2.3e-14,atol=3e-16,max_step=.004,dense_output=True)
        round_parts.append(val);rz=val.y[:,-1]
    assert abs(rz[0]-rightJ)<1e-10 and abs(rz[1]-rightj)<1e-10 and min(rc1,rc2)>0
    closing=solve_ivp(lambda l,y:[sigma/back.sol(l)[0]],(hi,round_edge),[rz[2]],method='DOP853',
                      rtol=2.3e-14,atol=3e-16,max_step=.002,dense_output=True)
    pc=closing.y[0,-1]+np.log(np.tan((L-round_edge)/(2*R)))
    def round_density(l):
        if l<start:return density(l)
        if l<hi:
            row=round_parts[min(np.searchsorted(knots[1:],l,side='right'),len(round_parts)-1)]
            J,jp,v0=row.sol(l);jpp=openforce(l)
        elif l<round_edge:
            J,jp=back.sol(l);jpp=-roundK(l)*J;v0=closing.sol(l)[0]
        else:
            x=L-l;t=np.tan(x/(2*R));exp2=np.exp(2*pc)
            z=(exp2-t*t)/(exp2+t*t);dn=1+z+exp2*(1-z)
            value=(2*R*np.exp(pc)/dn)**2
            return [l,sigma*R*np.sin(x/R),-sigma*np.cos(x/R),-sigma*np.sin(x/R)/R,z,value,
                    -2*(1-exp2)/dn,2*(1-exp2)**2/dn**2]
        z=np.tanh(v0);H=1-z*z;value=(J*np.cosh(v0)/sigma)**2
        return [l,J,jp,jpp,z,value,2*(jp/sigma+z)/H,2*(1+J*jpp/(sigma*sigma*H))/H+4*z*(jp/sigma+z)/H**2]
    levels=np.linspace(round_edge,L,65)
    s_cap=np.arange(256)*period/256
    ex=np.column_stack([np.cos(sigma*s_cap),np.zeros(len(s_cap)),np.sin(sigma*s_cap)])
    ep=np.column_stack([-np.sin(sigma*s_cap),np.zeros(len(s_cap)),np.cos(sigma*s_cap)])
    ey=np.array([0.,1,0.])
    cap=[];capn=[]
    for l in levels:
        x=(L-l)/R;si,co=np.sin(x),np.cos(x)
        n=si*ex+co*ey
        cap.append(np.stack([(h_pole-R)*ey+R*n,R*sigma*si*ep,-co*ex+si*ey,
                          -R*sigma*sigma*si*ex,-sigma*co*ep,-n/R],axis=1));capn.append(n)
    cap=np.asarray(cap);capn=np.asarray(capn)
    pole_six=np.zeros((2,6,3));pole_six[:,0]=[[0,-h_pole,0],[0,h_pole,0]]
    pole_six[:,1]=[1,0,0];pole_six[:,2]=[0,0,1]
    pole_six[0,[3,5],1]=1/R;pole_six[1,[3,5],1]=-1/R
    ecap=np.unique(np.r_[ell,round_edge])
    np.savez_compressed(out/'fixed-mixed-curvature-sphere-target-and-its-two-complete-physical-positive-caps.npz',
            half_meridian_table=np.array([round_density(k) for k in ecap]),column_names=['ell','J','Jprime','Jsecond','sphere_z','density','log_density_z','log_density_zz'],
            positive_corrections=[rc1,rc2],material_period=period,pole_arclength=L,material_s=s_cap,levels=levels,
            upper_six=cap,lower_six_outward_radial=cap*[1,-1,1],upper_normal=capn,lower_normal=capn*[1,-1,1],
            two_pole_regular_six=pole_six,cap_radius=R,cap_pole_height=h_pole)
    print('whole genuine round caps',round_edge,pc,rc1,rc2,'flat target',c1,c2,flush=True)
    s256=np.arange(256)*period/256
    _,nor,tang,kap,kap_s=g['profile'](s256)
    np.savez_compressed(out/'new-waist-spherical-coordinate-angular-map-and-its-first-two-derivatives.npz',
        material_s=s256,horizontal_core_normal_angles=np.unwrap(np.arctan2(nor[:,1],nor[:,0])),
        horizontal_core_normal_angle_s=kap,horizontal_core_normal_angle_ss=kap_s,period=period)
previous=None;all_summary=[]
for size,steps,drop_steps in config['native_refinements']:
    summary,W,N=solve(size,steps,drop_steps)
    if previous is not None:
        ws,ns=previous;stride=W.shape[1]//ws.shape[1]
        summary['refinement_max_xyz']=float(np.max(np.linalg.norm(W[:,::stride,0]-ws[:,:,0],axis=-1)))
        summary['refinement_max_normal']=float(np.max(np.linalg.norm(N[:,::stride]-ns,axis=-1)))
        summary['refinement_max_all_six']=float(np.max(np.linalg.norm(W[:,::stride]-ws,axis=-1)))
        print('registration versus previous independent resolution',summary['refinement_max_xyz'],summary['refinement_max_normal'],summary['refinement_max_all_six'],flush=True)
    previous=(W,N);all_summary.append(summary)
    (out/'full-cauchy-cone-and-jacobi-summary.json').write_text(json.dumps({'radial_J_Jprime':[float(J0),float(j)],
                 'positive_correctors':[c1,c2],'pulse_means':list(means),'all':all_summary},indent=2))
