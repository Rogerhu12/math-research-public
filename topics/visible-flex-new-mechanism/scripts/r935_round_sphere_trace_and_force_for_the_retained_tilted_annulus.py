"""Round-sphere trace and force directions on the fixed rounded-bridge target, from the actual two spatial derivatives."""
import numpy as np
from r935_spatially_rounded_meridians_between_a_tilted_disk_and_a_round_rim import step


def step_prime(t):
    u=np.clip(t,0.,1.)
    return 30*u*u*(1-u)**2


def fixed_and_derivative(P,y,q):
    cfg=P.cfg;k=cfg['material_angles'];p=np.arange(k)*2*np.pi/k
    yy,pp=np.meshgrid(y,p,indexing='ij');Y=P.field('bridge',yy,pp,q).reshape(len(y),k,6,3)
    R,A,RR,RA=Y[:,:,1],Y[:,:,2],Y[:,:,3],Y[:,:,4]
    def dot(U,V):return np.einsum('ayj,ayj->a',U,V)/k
    E=dot(R,R);F=dot(R,A);G=dot(A,A)
    Ey=2*dot(R,RR);Fy=dot(RR,A)+dot(R,RA);Gy=2*dot(A,RA)
    m0=np.sqrt(E-F**2/G);m0y=(Ey-2*F*Fy/G+F**2*Gy/G**2)/(2*m0)
    e=cfg['open_fraction'];r=cfg['length_window'];t=(y-e)/(1-2*e)
    left,right=t/r,(1-t)/r;normal=(1-2*e)*(1-r)
    w=step(left)*step(right)/normal
    wy=(step_prime(left)*step(right)-step(left)*step_prime(right))/(normal*(1-2*e)*r)
    c=np.sqrt(q[1:3]@q[1:3]+1e-12);B=P.a+cfg['budget_radius']*(1.5*np.pi-1)+np.hypot(P.b+c,q[3])
    floor=P.gap+w*(B-P.gap);fy=wy*(B-P.gap)
    diff=m0-floor;h=np.hypot(diff,1e-5*w);m=(m0+floor+h)/2
    numerator=diff*(m0y-fy)+1e-10*w*wy
    my=(m0y+fy+np.divide(numerator,h,out=np.zeros_like(h),where=h>0))/2
    M=P.frozen(y,q)
    dE=2*m*my+2*F*Fy/G-F**2*Gy/G**2
    return M,np.stack((dE,Fy,Gy),axis=1)


def trace_force(R,q,y,p,der=False,values=False):
    y=np.asarray(y);p=np.asarray(p);yy,pp=np.meshgrid(y,p,indexing='ij')
    M,My=fixed_and_derivative(R.parent,y,R.fixed)
    actual=R.field('bridge',yy,pp,q,der)
    if der:Y,J=actual
    else:Y=actual
    scale=np.pi/(2*R.b+R.cfg['side_arclength'])
    k=scale*R.gap;theta=scale*(R.a+R.gap*y);s=np.sin(theta);cot=np.cos(theta)/s
    E,F,G=M[:,0,0],M[:,0,1],M[:,1,1];dy,df,dg=My.T
    rhs=np.column_stack((dy/(2*k*k)+E*cot/k-dg/(2*s*s),df/k**2+F*cot/k))
    trace=(E/k**2+G/s**2)
    orth=np.zeros_like(M);orth[:,0,0]=E/k**2;orth[:,1,1]=G/s**2;orth[:,0,1]=orth[:,1,0]=F/(k*s)
    eigen_floor=float(np.min(np.linalg.eigvalsh(orth)))
    if eigen_floor<=0:raise ValueError('background metric is degenerate on the finite material grid')
    def rep(a):return np.repeat(a,len(p),axis=0)
    sx=rep(s);c=rep(cot)/k
    S=Y[:,3]/k**2+c[:,None]*Y[:,1]+Y[:,5]/sx[:,None]**2
    d0=np.einsum('nd,nd->n',Y[:,1],Y[:,1])/k**2+np.einsum('nd,nd->n',Y[:,2],Y[:,2])/sx**2
    m=(d0-rep(trace))/2
    a=np.einsum('nd,nid->ni',S,Y[:,1:3])-rep(rhs)
    residual=np.column_stack((m,(3*np.pi/8)*a[:,0]/k,(3*np.pi/8)*a[:,1]/sx))/eigen_floor
    norm=np.hypot(residual[:,1],residual[:,2])
    info=dict(sampled_minimum_background_metric_eigenvalue=eigen_floor,
              maximum_normalized_trace=float(np.max(abs(residual[:,0]))),
              maximum_normalized_covector_with_three_pi_eighths=float(np.max(norm)),
              trace_location=[float(yy.ravel()[np.argmax(abs(m))]),float(pp.ravel()[np.argmax(abs(m))])],
              force_location=[float(yy.ravel()[np.argmax(norm)]),float(pp.ravel()[np.argmax(norm)])],
              sampled_squared_objective=float(np.sum(sx[:,None]*residual**2)/np.sum(sx)),continuous_bound=False)
    if values:return (residual*np.sqrt(sx/np.sum(sx))[:,None]).ravel()
    if not der:return info
    DS=J[:,3]/k**2+c[:,None,None]*J[:,1]+J[:,5]/sx[:,None,None]**2
    dm=np.einsum('nd,ndj->nj',Y[:,1],J[:,1])/k**2+np.einsum('nd,ndj->nj',Y[:,2],J[:,2])/sx[:,None]**2
    da=np.einsum('ndj,nid->nij',DS,Y[:,1:3])+np.einsum('nd,nidj->nij',S,J[:,1:3])
    jac=np.concatenate((dm[:,None],(3*np.pi/8)*da[:,0:1]/k,(3*np.pi/8)*da[:,1:2]/sx[:,None,None]),axis=1)/eigen_floor
    mass=np.sqrt(sx/np.sum(sx))
    return info,(residual*mass[:,None]).ravel(),(jac*mass[:,None,None]).reshape(-1,len(q))


def force_step(R,q,grids,cfg):
    sets=[];diag=[]
    for ny,np_,offset in grids:
        y=(np.arange(ny)+offset)/(ny+1);p=2*np.pi*(np.arange(np_)+offset)/np_
        info,v,A=trace_force(R,q,y,p,True);sets.append((v,A));diag.append(info)
    f=np.concatenate([v for v,A in sets]);mat=np.vstack([A for v,A in sets])
    freq=np.tile(np.r_[0.,np.repeat(np.arange(1,R.cfg['modes']+1),2)],R.parent.nr)
    scale=np.r_[cfg['pose_trust'],np.repeat(cfg['spatial_trust']/(1+.15*freq),3),np.full(len(R.tables),cfg['slope_trust']),
                np.repeat([min(cfg['spatial_trust'],1.8*a[2]**2) for a in R.sites],3)]
    # Hold the tilt angle in this direction. Every other spatial coefficient is affine.
    free=np.arange(1,len(q));A=mat[:,free]*scale[free]
    ridge=cfg['force_ridge'];x=np.linalg.solve(A.T@A+ridge*ridge*np.eye(len(free)),-A.T@f)
    x=np.clip(x,-1.,1.);x/=max(1.,np.sum(abs(x))/cfg['step_one_norm'])
    dx=np.zeros(len(q));dx[free]=x*scale[free]
    # Rays and compact bases do not move either port. The translations must respect the same trusted box.
    for j in range(1,4):
        lo,hi=cfg['pose_ranges'][j];dx[j]=np.clip(dx[j],lo-q[j],hi-q[j])
    for j in range(R.first,R.start_local):dx[j]=np.clip(dx[j],-2-q[j],2-q[j])
    f1=[]
    for ny,np_,offset in grids:
        y=(np.arange(ny)+offset)/(ny+1);p=2*np.pi*(np.arange(np_)+offset)/np_
        f1.append(trace_force(R,q+dx,y,p,values=True))
    linear=mat@dx;quad=np.concatenate(f1)-f-linear
    coef=np.array([f@f,2*f@linear,linear@linear+2*f@quad,2*linear@quad,quad@quad])
    der=np.arange(1,5)*coef[1:];roots=np.polynomial.polynomial.polyroots(der) if np.any(der) else []
    options=[0.,1.]+[float(z.real) for z in roots if abs(z.imag)<1e-8 and 0<z.real<1]
    chosen=min(options,key=lambda t:np.polynomial.polynomial.polyval(t,coef))
    return ('global round trace and fixed-metric force with a finite quartic spatial step',chosen*dx),dict(
        grids=diag,squared_objective_coefficients=coef.tolist(),chosen_scale=chosen,unscaled_step_one_norm=float(np.sum(abs(dx))))
