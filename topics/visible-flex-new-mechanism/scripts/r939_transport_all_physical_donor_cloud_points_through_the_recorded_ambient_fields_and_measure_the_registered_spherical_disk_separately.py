"""Transport the true comparison cloud including the extra sampled constant-height polar sections."""
import numpy as np
from scipy.special import ellipeinc
import r939_restore_either_fresh_or_archived_full_material_jets_of_the_timed_oblique_strain_repairs_on_the_same_bounded_initial_sphere as adapter


def artificial_chart(X,N):
    axis=np.eye(3)[np.argmin(abs(N),axis=1)]
    u=np.cross(N,axis);u/=np.linalg.norm(u,axis=1)[:,None]
    T=np.stack((u,np.cross(u,N)),axis=1)
    H=np.zeros((len(X),2,2,3))
    return dict(X=X,T=T,acc=H,N=N,II=np.zeros((len(X),2,2)),G=T@T.transpose(0,2,1))


def recover(movie,t,s):
    first=movie.parent;sc=first.parent;rb=sc.parent;ba=rb.parent;st=ba.parent
    # The original shoulder and the extra horizontal polar donor sections are real spatial samples.
    X,N=st.motion.hard(t,st.parameters)
    F=artificial_chart(X,N)
    if t:
        shear=adapter.previous.old.retained.shear
        prior=shear.balanced
        F=prior.stored.full_horizontal_jet(F,s*st.C,st.knots)
        xx,yy,zz=prior.cap.coordinates(F);w=prior.cap.gate(zz,ba.lo,ba.hi)[0]
        F=prior.cap.form(prior.cap.unpack((xx,yy,zz+float(ba.spline(s))*w)),F)
        C,pos=rb.parameters(t)
        F=shear.Shear(F,C,rb.z_grid,rb.horizontal_grid).Y
        F=adapter.previous.old.retained.speed.PositiveHeight(F['X'][:,2],rb.speed_grid).apply(F,pos)
        c=s*sc.C[0]+4*s*(1-s)*sc.C[1]+float(sc.time(s))*sc.v
        op=sc.op
        b=adapter.previous.old.spatial.Basis(F['X'],op['z_grid'],op['x_centers'],op['y_centers'],op['wx'],op['wy'])
        f,g,H=b.evaluate(c,0.)
        F=adapter.previous.old.cone.field(F['X'],F['T'],F['N'],F['II'],sc.e,f,g,H,F['acc'])
        q=s*first.C[0]+4*s*(1-s)*first.C[1]+first.time(s)*first.v
        F=adapter.previous.patch.Patches(F,first.definition).read(q)
        q=adapter.timed.clock(s)@movie.C+movie.time(s)*movie.v
        F=adapter.previous.patch.Patches(F,movie.regions).read(q*np.repeat(adapter.timed.gates(s,movie.period),6))
    normal=np.cross(F['T'][:,1],F['T'][:,0]);normal/=np.linalg.norm(normal,axis=1)[:,None]
    return F['X'],normal


def disk_ids(X,pole,S,h,yaw,cut):
    u=np.array([np.cos(yaw),np.sin(yaw)])
    v=np.array([-u[1],u[0]])
    xx=(X[:,:2]-pole[:2])@u/S;yy=(X[:,:2]-pole[:2])@v
    zz=X[:,2]-pole[2]+S*h
    eta=np.clip(xx,-1.48,1.48)
    for _ in range(9):
        eta-=np.clip((ellipeinc(eta,h*h)-xx)/np.sqrt(1-(h*np.sin(eta))**2),-.25,.25)
    omega=h*np.arctan2(yy,zz)
    theta=np.arccos(np.clip(np.cos(eta)*np.cos(omega),-1.,1.))
    level=np.hypot(yy,zz)-S*h*np.cos(eta)
    return (theta<=cut+2e-7)&(abs(level)<2e-6),theta,level
