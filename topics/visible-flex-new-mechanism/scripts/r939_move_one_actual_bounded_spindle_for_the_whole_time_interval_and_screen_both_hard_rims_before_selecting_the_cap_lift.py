"""Move one fixed physical spindle through a complete time interval and test its two registered rims."""
import numpy as np
from r939_restore_the_five_physical_spindles_at_arbitrary_common_material_points_with_the_polar_change_and_the_moving_reference_surface import coupled,restore

cap=coupled.cap
TAU=2*np.pi


def ease(t):
    return t*t*t*(10+t*(-15+6*t))


def window(x,lo,hi):
    t=np.clip((x-lo)/(hi-lo),0.,1.)
    return (ease(t),30*t*t*(1-t)**2/(hi-lo),60*t*(1-t)*(1-2*t)/(hi-lo)**2)


def stack_read(world,x,u,chunk):
    x,u=np.broadcast_arrays(x,u); x=x.ravel();u=u.ravel()
    keys=('X','T','acc','N','K','I')
    cols={k:[] for k in keys}
    for start in range(0,len(x),chunk):
        sl=slice(start,start+chunk);F=world.eval(x[sl],u[sl],True)
        for key in keys:cols[key].append(F[key])
    return {k:np.concatenate(v) for k,v in cols.items()}


def select(F,ids):
    return {k:v[ids] for k,v in F.items()}


def shear_pull(F,slope,second):
    T=F['T'];a=F['acc']
    J=np.broadcast_to(np.eye(2),(len(T),2,2)).copy();J[:,0,1]=slope
    d=np.einsum('nia,njb,nabd->nijd',J,J,a)
    d[:,0,0]+=T[:,1]*second[:,None]
    out=dict(F,T=J@T,acc=d)
    out['I']=out['T']@out['T'].transpose(0,2,1)
    return out


class Motion:
    def __init__(self,world,op):
        self.world=world
        S,H,cut,yaw=world.world.cap.S,world.world.pole,world.world.cap.alpha,world.world.yaw
        self.h0,self.H=op['initial_h'],H
        if max(abs(S-op['S']),abs(cut-op['cut']),abs(H-op['H']))>1e-7:raise ArithmeticError('Different source disk')
        self.cap=cap.Replacement(S,self.h0,cut,H,yaw,op['h_range'],op['shape_window'],op['open_pad'])
        self.lo,self.hi=op['world_window']
        self.phase=op['phase_window'];self.r=op['r']
        self.initial_radius=op['initial_radius'];self.chunk=op['chunk']
        if min(self.cap.lower_jacobian(h) for h in op['h_range'])<=0:raise ArithmeticError('The cap replacement loses vertical ordering')
        if not self.cap.cap_floor>self.hi or min(self.lo,self.cap.lo)<op['lower_hard_ceiling']:
            raise ArithmeticError('A full hard open collar leaves the constant part of a physical cutoff')
        self.open_floor=self.cap.cap_floor

    def physical(self,F,h,yaw,lift,bound_chart=None):
        # The yaw is taken on each physical horizontal plane after replacing the cap.
        # The subsequent height change leaves horizontal coordinates intact.
        if lift<0 and 1+35*lift/(16*(self.hi-self.lo))<=0:raise ArithmeticError('Vertical translation folds')
        C=(bound_chart if bound_chart is not None else self.cap.bind(F)).read(h)
        x,y,z=cap.coordinates(C);w=cap.gate(z,self.lo,self.hi)[0]
        angle=yaw*w;co,si=angle.cos(),angle.sin()
        return cap.form(cap.unpack((co*x-si*y,si*x+co*y,z+lift*w)),C)

    def eval(self,time,x,u,endpoint):
        a=ease(float(time)); lo,hi=self.phase
        w,wp,wpp=window(x,lo,hi)
        lower=a*np.pi/2;upper=a*endpoint['phase']
        foot=u+lower+(upper-lower)*w
        old=stack_read(self.world,x,foot,self.chunk)
        old=shear_pull(old,(upper-lower)*wp,(upper-lower)*wpp)
        return self.physical(old,self.h0+a*(endpoint['h']-self.h0),a*endpoint['yaw'],a*endpoint['lift'])

    def hard(self,time,endpoint):
        X,N=self.world.world.hard
        S=np.zeros_like(N);S[np.arange(len(N)),np.argmin(abs(N),axis=1)]=1
        e=np.cross(N,S);e/=np.linalg.norm(e,axis=1)[:,None]
        F=dict(X=X,N=N,T=np.stack((e,np.cross(N,e)),axis=1),acc=np.zeros((len(N),2,2,3)))
        if self.world.field is not None:F=self.world.field.make(F).read(self.world.controls)
        a=ease(float(time))
        Y=self.physical(F,self.h0+a*(endpoint['h']-self.h0),a*endpoint['yaw'],a*endpoint['lift'])
        return Y['X'],Y['N']


def path_lengths(world,a,d,shape,breaks,order,chunk):
    """Lengths of actual material paths u(x)=a+dx+c sin(pi x), evaluated on the original induced metric."""
    z,w=np.polynomial.legendre.leggauss(order)
    half=np.diff(breaks)[:,None]/2;mid=(breaks[:-1]+breaks[1:])[:,None]/2
    x=(mid+half*z).ravel();wt=(half*w).ravel()
    b=np.sin(np.pi*x);db=np.pi*np.cos(np.pi*x)
    result=[]
    for i in range(0,len(a),max(1,chunk//len(x))):
        sl=slice(i,i+max(1,chunk//len(x)));u=a[sl,None]+d[sl,None]*x+shape[sl,None]*b
        xp=np.broadcast_to(x,u.shape);F=stack_read(world,xp,u,chunk)
        du=(d[sl,None]+shape[sl,None]*db).ravel()
        v=F['T'][:,0]+du[:,None]*F['T'][:,1]
        result.extend(np.linalg.norm(v,axis=1).reshape(u.shape)@wt)
    return np.array(result)


def rim_bank(motion,opts):
    n=opts['rim_angles'];ids=np.arange(n)
    ai,di,ci=np.meshgrid(ids,opts['rim_steps'],opts['path_bows'],indexing='ij')
    a=TAU*ai.ravel()/n; d=TAU*di.ravel()/n; c=ci.ravel()
    breaks=np.array(opts['path_breaks'])
    coarse=path_lengths(motion.world,a,d,c,breaks,opts['path_orders'][0],motion.chunk).reshape(ai.shape)
    coarse_min=coarse.argmin(axis=2)
    # Retest each selected original path on a different, denser quadrature; use a common valid path on both.
    chosen=np.take_along_axis(ci,coarse_min[:,:,None],axis=2)[:,:,0]
    lfine=path_lengths(motion.world,a.reshape(ai.shape)[:,:,0].ravel(),d.reshape(ai.shape)[:,:,0].ravel(),
                       chosen.ravel(),breaks,opts['path_orders'][1],motion.chunk).reshape(chosen.shape)
    lc=np.take_along_axis(coarse,coarse_min[:,:,None],axis=2)[:,:,0]
    lower=stack_read(motion.world,np.zeros(n),TAU*ids/n+np.pi/2,motion.chunk)['X']
    # Output upper rigid phase is measured in fixed material arclength on the original spherical-metric cap.
    m=opts['upper_phases'];angles=np.arange(m)*TAU/m
    ub=TAU*ids[None,:]/n+angles[:,None]
    upper=stack_read(motion.world,np.ones_like(ub),ub,motion.chunk)
    if np.min(upper['X'][:,2])<=motion.open_floor-1e-8 or lower[:,2].max()>opts['lower_hard_ceiling']:
        raise ArithmeticError('A reported rim is outside its actual open donor')
    endpoints=(ids[:,None]+np.asarray(opts['rim_steps'])[None,:])%n
    return dict(a=ai[:,:,0],b=endpoints,lower=lower,upper=upper,upper_angles=angles,paths=lfine,
                lower_angles=TAU*ids/n,bows=chosen,coarse_lengths=lc,rim_max_length_difference=abs(lfine-lc).max())


def score_caps(motion,bank,opts):
    n=len(bank['lower']);m=len(bank['upper_angles']); U=bank['upper']
    bound_chart=motion.cap.bind(U)
    rows=[]
    for h in opts['terminal_shapes']:
        coords=bound_chart.read(h)['X'].reshape(m,n,3)
        for yaw in opts['terminal_yaws']:
            co,si=np.cos(yaw),np.sin(yaw)
            X=coords.copy();X[:,:,0]=co*coords[:,:,0]-si*coords[:,:,1];X[:,:,1]=si*coords[:,:,0]+co*coords[:,:,1]
            for j,angle in enumerate(bank['upper_angles']):
                D=X[j][bank['b']]-bank['lower'][:,None,:]
                L=bank['paths'];rad=(1+opts['epsilon'])*L**2-np.sum(D[:,:,:2]**2,axis=2)
                room=np.sqrt(np.maximum(0.,rad))-D[:,:,2]
                if rad.min()<0:room=np.where(rad<0,-np.inf,room)
                hit=np.unravel_index(np.argmin(room),room.shape)
                phase=np.pi/2+((angle-np.pi/2+np.pi)%TAU-np.pi)
                rows.append(dict(h=float(h),yaw=float(yaw),phase=float(phase),ceiling=float(max(-1e2,room[hit])),
                      impossible_horizontal=bool(rad.min()<0),source=int(hit[0]),target=int(bank['b'][hit]),length=float(L[hit]),
                      delta=D[hit].tolist(),minimum_radicand=float(rad.min())))
    return rows
