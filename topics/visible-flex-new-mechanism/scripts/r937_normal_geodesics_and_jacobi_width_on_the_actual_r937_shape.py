"""Shoot full normal circles on the actual spatial R937 half; use the frozen eight-angle metric clock."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from r937_two_positive_material_maps_and_their_full_frozen_metric_variations import LEFT,RIGHT,SPAN,mesh


def accelerations(S,q):
    z,v=q[:,:2],q[:,2:4]
    Y=S.field(z[:,0],z[:,1]);T=Y[:,1:3];cross=np.cross(T[:,0],T[:,1])
    area=np.linalg.norm(cross,axis=1);h=T@T.swapaxes(1,2)
    if np.any(area<=0) or not np.isfinite(Y).all():raise ArithmeticError('singular or nonfinite physical geodesic input')
    n=cross/area[:,None];II=np.einsum('nj,nij->ni',n,Y[:,3:6])
    K=(II[:,0]*II[:,2]-II[:,1]**2)/area**2
    acc=Y[:,3]*v[:,:1]**2+2*Y[:,4]*v[:,:1]*v[:,1:]+Y[:,5]*v[:,1:]**2
    dv=np.linalg.solve(h,-(T@acc[:,:,None]))[:,:,0]
    return np.column_stack((v,dv,q[:,5],-K*q[:,4]))


def target_clock(M,nodes,order):
    u,w=leggauss(order);l,r=nodes[:-1,None],nodes[1:,None]
    ts=(l+r+(r-l)*u)/2
    G=M.matrix(ts.ravel(),True)[0];C=G[:,1,1];F=G[:,0,1]
    m=np.sqrt(np.linalg.det(G)/C).reshape(ts.shape);c=(F/C).reshape(ts.shape)
    h=(r-l).ravel()/2
    return h*(m@w),h*(c@w)


def shoot(space,original_chart,M,extent,angles=48,intervals=96,offset=0.):
    end=LEFT+extent*SPAN
    if not LEFT<end<RIGHT:raise ValueError('need a short interior collar')
    cuts=[float(x) for x in mesh() if LEFT<float(x)<end]
    nodes=np.unique(np.r_[LEFT,end,.051875,np.linspace(LEFT,end,intervals+1),cuts])
    nodes=nodes[(nodes>=LEFT)&(nodes<=end)]
    # The two actual rims are always retained. Near-coincident interior cuts are
    # left intact; the quadrature is evaluated inside each source interval.
    ds,tw=target_clock(M,nodes,6);sl,tl=target_clock(M,nodes,3)
    p=2*np.pi*(np.arange(angles)+offset)/angles
    z=np.column_stack((np.full(angles,LEFT),p));Y=space.field(*z.T)
    T=Y[:,1:3];h=T@T.swapaxes(1,2);G=h[:,1,1]
    vt=np.sqrt(G/np.linalg.det(h));v=np.column_stack((vt,-vt*h[:,0,1]/G))
    outward=(v[:,:,None]*T).sum(axis=1);j=np.sqrt(G);js=-(Y[:,5]*outward).sum(axis=1)/j
    q=np.column_stack((z,v,j,js));states=[q.copy()];stopped=None
    for i,step in enumerate(ds):
        try:
            k1=accelerations(space,q);k2=accelerations(space,q+step*k1/2)
            k3=accelerations(space,q+step*k2/2);k4=accelerations(space,q+step*k3)
            nxt=q+step*(k1+2*k2+2*k3+k4)/6
            if not np.isfinite(nxt).all() or np.min(nxt[:,0])<LEFT-1.e-12 or np.max(nxt[:,0])>=RIGHT:
                raise ArithmeticError('ray left original annulus')
            if np.min(nxt[:,4])<=0:raise ArithmeticError('Jacobi width reached zero in the numerical chart')
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:
            stopped=dict(next_material_t=float(nodes[i+1]),reason=str(ex));break
        q=nxt;states.append(q.copy())
    count=len(states);nodes=nodes[:count];q=np.asarray(states)
    twist=np.r_[0.,np.cumsum(tw[:count-1])];distance=np.r_[0.,np.cumsum(ds[:count-1])]
    material=p[None,:]-twist[:,None];raw=q[:,:,:2]
    src=space.field(raw[:,:,0],raw[:,:,1]);hv=src[:,:,1:3];X=src[:,:,0]
    V=(q[:,:,2:4,None]*hv).sum(axis=2);Gtar=M.matrix(nodes,True)[0]
    modes=np.fft.fftfreq(angles,d=1./angles)
    circle=np.fft.ifft(1j*modes[None,:,None]*np.fft.fft(X,axis=1),axis=1).real
    width=np.linalg.norm(circle,axis=2);D=np.sqrt(Gtar[:,1,1])
    eigenwidth=(q[:,:,4]/D[:,None])**2
    worst=np.unravel_index(np.argmax(abs(eigenwidth-1)),eigenwidth.shape)
    # Store the material output of the old map at real raw ray coordinates.
    old=original_chart.field(raw[:,:,0].ravel(),raw[:,:,1].ravel())[0].reshape(*raw.shape)
    log=dict(requested_extent=extent,achieved_material_t=float(nodes[-1]),stopped=stopped,
             angles=angles,radial_intervals=intervals,source_panels=len(ds),
             meridian_distance=float(distance[-1]),target_clock_difference=float(sum(abs(ds-sl))),
             target_twist_difference=float(sum(abs(tw-tl))),
             max_speed_squared_error=float(np.max(abs((V*V).sum(axis=2)-1))),
             maximum_finite_circle_orthogonality=float(np.max(abs((V*circle).sum(axis=2)))),
             maximum_circle_and_jacobi_width_difference=float(np.max(abs(width-q[:,:,4]))),
             worst_jacobi_squared_ratio=float(eigenwidth[worst]),
             worst_material_label=(float(nodes[worst[0]]),float(material[worst]%(2*np.pi))),
             jacobi_ratio_by_radius=np.max(abs(eigenwidth-1),axis=1).tolist(),
             all_rays_positive_until_reported_radius=bool(np.all(q[:,:,4]>0)),continuous_certificate=False)
    near=int(np.argmin(abs(nodes-.051875)))
    log['closest_to_previous_peak']=dict(t=float(nodes[near]),ratios=[float(eigenwidth[near].min()),float(eigenwidth[near].max())],
       spatial_circle_ratios=[float(np.min((width[near]/D[near])**2)),float(np.max((width[near]/D[near])**2))])
    return nodes,material,old,log
