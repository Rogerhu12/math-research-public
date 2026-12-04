"""Transport the actual difference of two marked polar donors, with a small true upper collar and no twist of the lower shoulder."""
import numpy as np

def smooth(t):
    x=np.clip(t,0.,1.)
    return x**3*(10-15*x+6*x*x),30*x*x*(1-x)**2,60*x*(1-x)*(1-2*x)

def transition(t,a,b):
    g,g1,g2=smooth((t-a)/(b-a))
    return g,g1/(b-a),g2/(b-a)**2

def cap_sample(t,L,start,end):
    d=L-t;x=np.clip((d-start)/(end-start),0.,1.)
    S,S1,_=smooth(x)
    # The nonnegative radial derivative drops from one to zero across this interval.
    integ=x-2.5*x**4+3*x**5-x**6
    f=np.where(d<=start,d,start+(end-start)*integ)
    return 1-f,1-S,S1/(end-start)

def posed(W,donor,t,v,L,newL,pose,beta,recipe):
    t,v=np.broadcast_arrays(t,v)
    yaw,dx,dy,dz=pose[:4];co,si=np.cos(yaw),np.sin(yaw)
    rot=np.array([[co,-si,0.],[si,co,0.],[0.,0.,1.]])
    tau,t1,t2=cap_sample(t,L,recipe['sample'][0],recipe['sample'][1])
    F=donor(tau,v+beta)@rot.T
    F[0]+=np.array([dx,dy,dz])
    F-=donor(tau,v)
    ex=lambda x:np.asarray(x)[...,None]
    dX,dt,du,dtt,dtu,duu=F
    w,wx,wxx=transition(t,L*recipe['span'][0],L*recipe['span'][1])
    Y=(W+np.stack((ex(w)*dX,ex(wx)*dX+ex(w*t1)*dt,ex(w)*du,
        ex(wxx)*dX+ex(2*wx*t1+w*t2)*dt+ex(w*t1*t1)*dtt,ex(wx)*du+ex(w*t1)*dtu,ex(w)*duu)))
    height,h1,h2=transition(t,.045*L,.955*L);shift=newL-L
    lower=1+min(0.,shift)*1.875/(.91*L)
    if lower<=0:raise ArithmeticError('the new common arclength clock reverses')
    s=t+shift*height;p=1+shift*h1;q=shift*h2
    Y[3]=Y[3]/ex(p*p)-Y[1]*ex(q/p**3)
    Y[1]/=ex(p);Y[4]/=ex(p)
    return Y,s,lower

def temporal_profile(G,coords,radial,curve,L,knots,fit=None):
    """Fit a nonnegative compact radial conformal enlargement using the same registered chart."""
    from scipy.optimize import linprog
    from scipy.interpolate import BSpline
    from r938_change_the_world_position_using_the_variations_of_both_harmonic_boundary_fluxes_and_the_marked_annular_metric import frame
    J,x,D,U,sc,data=frame(G,coords,radial,L)
    eig=np.linalg.eigvalsh(U@np.swapaxes(U,1,2))
    if eig.min()<=0:raise ArithmeticError('registered metric is degenerate')
    e=.5*np.log(eig)
    K=np.r_[np.zeros(4),knots,np.ones(4)];B=BSpline(K,np.eye(len(K)-4),3)
    C=B(x)[:,4:-4]
    if fit is None:
        # Areas/lapse only increase in this optional new target, so every already valid
        # hard-rim distance lower bound is inherited, including the closed-sphere arcs.
        D=np.ones((len(x),1))
        con=np.r_[np.c_[-C,-D],np.c_[C,-D]]
        rhs=np.r_[-e[:,1],e[:,0]]
        res=linprog(np.r_[np.full(C.shape[1],.0001),1.],A_ub=con,b_ub=rhs,bounds=[(0,.17)]*C.shape[1]+[(0,None)],method='highs')
        if not res.success:raise ArithmeticError(res.message)
        fit=res.x[:-1]
    w=C@fit
    def metric(eq):
        scaled=eig*np.exp(-2*eq[:,None])
        return dict(relative=float(np.max(abs(scaled-1))),log_stretch=float(np.max(abs(.5*np.log(scaled)))))
    # Amount which no scalar rescaling can remove on each sampled material point.
    stretch=.25*np.log(eig[:,1]/eig[:,0])
    omega=.25*np.log(eig[:,0]*eig[:,1])
    return fit,dict(original=metric(np.zeros_like(w)),radial=metric(w),
        maximum_anisotropy=float(stretch.max()),log_area_scale=[float(omega.min()),float(omega.max())],
        residual_log_area_scale=[float((omega-w).min()),float((omega-w).max())])
