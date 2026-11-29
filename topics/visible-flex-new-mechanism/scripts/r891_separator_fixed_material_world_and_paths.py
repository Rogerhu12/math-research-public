"""Read the same developed material map on any grid, including both hard stops."""
import numpy as np
from r891_separator_support_and_whole_radial_target import base_clock
from r891_separator_development_and_shared_material_chart import Chart,ORD
from r891_separator_support_and_whole_radial_target import RISE,ONSET,G_END,HALF,TOP,RIM,D0

def initial(clock,S):
    d=np.linspace(0.,1.,257)
    return np.interp(S,clock(d),d)


def solve_two(A,B,r):
    det=A[...,0]*B[...,1]-A[...,1]*B[...,0]
    if np.min(det)<=0:raise ValueError("material inverse lost positive determinant")
    return np.stack(((r[...,0]*B[...,1]-r[...,1]*B[...,0])/det,
                     (A[...,0]*r[...,1]-A[...,1]*r[...,0])/det),axis=-1)


def inverse(chart,x,phi):
    x,phi=np.broadcast_arrays(x,phi);S=x*chart.length;u=initial(chart.clock,S);th=phi.copy()
    goal=np.stack((S,phi),axis=-1)
    for unused in range(26):
        old,A,B=chart.parts(u,th,ORD[:3]);res=old-goal
        size=np.max(abs(res),axis=-1)
        if np.max(size)<3e-12:break
        d=solve_two(A,B,res)
        mask=size>2e-13
        for k in range(13):
            if not mask.any():break
            indices=np.where(mask)
            U=np.clip(u[indices]-d[indices][...,0]*2.**-k,0.,1.)
            T=th[indices]-d[indices][...,1]*2.**-k
            val=chart.parts(U,T,ORD[:1])[0]
            ok=np.max(abs(val-goal[indices]),axis=-1)<size[indices]
            accepted=tuple(i[ok] for i in indices)
            u[accepted]=U[ok];th[accepted]=T[ok];mask[accepted]=False
        if mask.any():raise ValueError("bracketed material inversion stalled")
    parts=chart.parts(u,th,ORD)
    err=float(np.max(abs(parts[0]-goal)))
    if err>4e-11:raise ValueError("unresolved material coordinates")
    return u,th,parts,err


def material(sh,rec,x,phi,blend):
    chart=Chart(rec,blend);floor=chart.lower_bounds()
    if floor['det']<=0:raise ValueError("finite physical chart has no positive global interpolation bound")
    t,s=np.meshgrid(x,phi,indexing="ij")
    u,th,c,err=inverse(chart,t,s);W=sh.sampled(u,th,six=True)["X"]
    A,B=c[1:3]
    v=solve_two(A,B,np.stack((np.full_like(u,chart.length),np.zeros_like(u)),axis=-1))
    w=solve_two(A,B,np.stack((np.zeros_like(u),np.ones_like(u)),axis=-1))
    def linear(y):
        return W[...,1,:]*y[...,0,None]+W[...,2,:]*y[...,1,None]
    def quad(rows,v,w):
        return (rows[0]*v[...,0,None]*w[...,0,None]+rows[1]*(v[...,0,None]*w[...,1,None]+
                v[...,1,None]*w[...,0,None])+rows[2]*v[...,1,None]*w[...,1,None])
    def second(a,b):
        move=solve_two(A,B,-quad(c[3:],a,b))
        return linear(move)+quad([W[...,j,:] for j in (3,4,5)],a,b)
    six=np.stack((W[...,0,:],linear(v),linear(w),second(v,v),second(v,w),second(w,w)),axis=1)
    return dict(six=six,world_u=u,world_theta=th,inverse_residual=err,chart_floor=floor)


def rows(sh,target,rec,x,phi,blend):
    out=material(sh,rec,x,phi,blend)
    six=out["six"];D=target.values(target.length*np.asarray(x))[0]
    a=six[:,1]/target.length;b=six[:,2]/D[:,None,None]
    gram=np.stack((np.sum(a*a,axis=-1)-1,np.sum(a*b,axis=-1),np.sum(b*b,axis=-1)-1),axis=-1)
    half=(gram[...,0]+gram[...,2])/2;spread=np.hypot((gram[...,0]-gram[...,2])/2,gram[...,1])
    eta=np.abs(half)+spread
    peak=np.unravel_index(np.argmax(eta),eta.shape)
    out.update(D=D,gram=gram,eta=float(eta[peak]),rms=float(np.sqrt(np.mean(gram*gram))),
               peak=list(map(int,peak)),peak_three=gram[peak],positive_degree_by_control=True)
    return out


def path_and_shape(sh,rec):
    u=rec["grid"]
    def clock(x):
        return np.array([base_clock(float(t))[0:2] for t in x])
    t,a=clock(u).T
    z=t/ONSET
    f=np.where(t<ONSET,ONSET**2*z**5*(1-z+2*z*z/7),t*t-ONSET*t+2*ONSET**2/7)/G_END
    ft=np.where(t<ONSET,ONSET*z**4*(5-6*z+2*z*z),2*t-ONSET)/G_END
    phase=np.pi/2+.45*(1-2*f);tp=-.9*ft*a
    p=sh.sampled(u,phase)
    speed=np.hypot(p["b1"]+p["b2"]*tp,p["c1"]+p["c2"]*tp)
    chord=np.hypot(.885-RIM,TOP-HALF);length=float(np.trapezoid(speed,u))
    pts=p["X"]
    return dict(angles=phase,speeds=speed,points=pts,trapezoid=length,
                polyline=float(np.linalg.norm(np.diff(pts,axis=0),axis=-1).sum()),
                true_far_chord=float(chord),signed_shortfall=float(chord-length))


def source_rows(rec):
    # Cell integration measure prevents the very short regularization panels
    # from being treated as equally long physical meridians.
    u=rec["grid"];half=np.diff(u)/2
    wt=np.sqrt(np.r_[half,0.]+np.r_[0.,half])*np.sqrt(len(u))
    src=rec["curvature_density"]
    end=rec["end_defects"]
    return np.r_[(src*wt[:,None]).ravel(),(rec["gauss_integrals"]-1).ravel(),
                 end[0].ravel(),.10*end[1].ravel(),.01*end[2].ravel()]


def scheduled_paths(sh,rec,grid,n,blend):
    from r888_admissible_path_lengths_and_all_world_columns import paths
    ph,omega=[np.stack(c) for c in zip(*[paths(float(x),n) for x in grid],strict=True)]
    x=np.broadcast_to(grid[:,None],ph.shape)
    chart=Chart(rec,blend)
    u,theta,pr,err=inverse(chart,x,ph)
    J=solve_two(pr[1],pr[2],np.stack((np.full_like(x,chart.length),omega),axis=-1))
    f=sh.sampled(u,theta);du,da=J[...,0],J[...,1]
    speed=np.hypot(f['b1']*du+f['b2']*da,f['c1']*du+f['c2']*da)
    length=np.trapezoid(speed,grid,axis=0)
    chord=np.hypot(.885-RIM,TOP-HALF)
    return dict(speed=speed,positions=f['X'],material_angles=ph,angular_rates=omega,
                lengths=length,signed=1-length/chord,chart_error=err,
                polyline=np.linalg.norm(np.diff(f['X'],axis=0),axis=-1).sum(axis=0))

def separator_shape(sh,angle):
    """Sample the actual separating ring at t=.439 and retain its signed distances."""
    lo=0.;hi=1.
    for unused in range(55):
        x=(lo+hi)/2
        if base_clock(x)[0]<RISE-.001:lo=x
        else:hi=x
    u=(lo+hi)/2
    angle=np.asarray(angle)
    f=sh.sampled(np.full_like(angle,u),angle)
    center=np.array([.21,0.])
    n=np.stack((np.cos(angle),np.sin(angle)),axis=-1)
    points=f['X'];support=np.sum((points[:,:2]-center)*n,axis=1)
    chordsq=(.885-RIM)**2+(TOP-HALF)**2
    v0=.5*(.777+np.sqrt(max(0.,chordsq-(TOP-HALF)**2)))
    return dict(u=u,physical_height=points[:,2],points=points,normal_angle=angle,
                radial_support=support,sampled_minimum=float(np.min(support)),
                row=(v0-support),critical_support=v0,continuous_from_sample=False)
