"""Fit both complete spatial endpoints, all temporal controls, and prescribed material and image loads."""
import numpy as np
from scipy.linalg import solve
from scipy.spatial.distance import cdist
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r940b_two_complete_positive_rational_endpoint_surfaces_and_their_native_material_jets import bernstein


def farthest(x):
    ds=cdist(x,x);i,j=np.unravel_index(ds.argmax(),ds.shape)
    return int(i),int(j),float(ds[i,j])


def row(clock,shape,vector):
    return np.einsum('i,j,d->ijd',clock,shape,vector).ravel()


def hull_slope(P,which):
    i,j,d=farthest(P[which]);g=np.zeros_like(P)
    if d>0:
        g[which,i]=(P[which,i]-P[which,j])/d
        g[which,j]=-g[which,i]
    return d,g.ravel()


def solve_positions(model,P,grids,initial,terminal,initial_target,terminal_target):
    # Each tuple includes regular true Y(t), the native material dictionary there,
    # the frozen reference Gram, actual directed inherited pairs, and material-side flag.
    D,dD=hull_slope(P,0);D1,dD1=hull_slope(P,3)
    if min(D,D1)<=0:raise ArithmeticError('a physical endpoint has zero hull diameter')
    tau=D/10;dtau=dD/10
    fixed,shape,material=[],[],[]
    flags=[]
    def add(bucket,raw,slope,weight):
        if np.isfinite(raw) and np.all(np.isfinite(slope)):
            bucket.append((weight*float(raw),weight*np.asarray(slope)))
    for t,Y,F,h,pairs,registered in grids:
        w=bernstein(t);Y=model.at(Y,F,t,P);T=Y[:,1:3];S=Y[:,3:]
        g=T@T.swapaxes(1,2);L=np.linalg.inv(np.linalg.cholesky(g))
        n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
        I=np.einsum('nid,nd->ni',S,n)[:,[0,1,1,2]].reshape(-1,2,2)
        eig,U=np.linalg.eigh(L@I@L.swapaxes(1,2))
        r=np.linalg.inv(np.linalg.cholesky(h));A=r@T;H=A@A.swapaxes(1,2)-np.eye(2)
        if registered:
            err=np.max(abs(np.linalg.eigvalsh(H)),axis=1);hot=np.argsort(err)[-14:]
            general=np.linspace(0,len(T)-1,min(26,len(T)),dtype=int)
            for i in np.unique(np.r_[general,hot]):
                B=r[i]@F[i,1:3]
                ww=(1.6 if i in hot else .5)/np.sqrt(len(hot))
                for k,j,amp in ((0,0,1.),(0,1,np.sqrt(2.)),(1,1,1.)):
                    J=row(w,B[k],A[i,j])+row(w,B[j],A[i,k])
                    add(fixed,-H[i,k,j],J,amp*ww)
        for j in (0,1):
            val=eig[:,j];ids=np.argsort(abs(val))[-12:]
            for i in ids:
                k=val[i]
                if abs(tau*k)<.82:continue
                v=U[i,:,j]@L[i];b=np.array((v[0]**2,2*v[0]*v[1],v[1]**2))
                gamma=np.linalg.solve(g[i],T[i]@(b@S[i]))
                d2=row(w,b@F[i,3:]-gamma@F[i,1:3],n[i])
                dk=d2-2*k*row(w,v@F[i,1:3],v@T[i])
                add(fixed,np.clip(tau*k,-.86,.86)-tau*k,tau*dk+k*dtau,1.8/np.sqrt(len(ids)))
        if len(pairs):
            i,j=pairs.T;d=Y[j,0]-Y[i,0]
            nd=np.einsum('nd,nd->n',n[i],d);sq=np.einsum('nd,nd->n',d,d)
            for sign in (-1.,1.):
                value=(2*tau*sign*nd-sq)/tau**2
                active=np.argsort(value)[-14:]
                for u in active:
                    if value[u]<-.004:continue
                    a,b=i[u],j[u];f=F[b,0]-F[a,0]
                    coeff=np.linalg.solve(g[a],T[a]@d[u])
                    dn=row(w,f-coeff@F[a,1:3],n[a])
                    J=(2*sign*(tau*dn+nd[u]*dtau)-2*row(w,f,d[u]))/tau**2-2*value[u]*dtau/tau
                    add(fixed,-.002-value[u],J,1.7/np.sqrt(len(active)))
        flags.append(dict(time=float(t),registered=registered,
            gram=float(np.max(abs(np.linalg.eigvalsh(H)))),curvature=float(tau*np.max(abs(eig)))))
    F0,F1=initial,terminal;X=F0[:,0]@P[0];Y=F1[:,0]@P[3]
    b0,b1=bernstein(0.),bernstein(1.)
    # One body-wide physical diameter comparison, with both endpoints allowed to move.
    def chord(points,F,w):
        i,j,l=farthest(points)
        return l,row(w,F[i,0]-F[j,0],(points[i]-points[j])/max(l,1.e-15)),[i,j]
    c0,j0,p0=chord(X,F0,b0);c1,j1,p1=chord(Y,F1,b1)
    modes=[(c1-D,j1-dD,'terminal expansion',p1),(c0-D1,j0-dD1,'terminal contraction',p0)]
    gap,gj,kind,pair=max(modes,key=lambda a:a[0])
    add(shape,max(0.,.12-gap/D),(gj-.12*dD)/D,5.)
    # A second entire-image change is supplied by the actual independent macroscopic donor.
    # This targets nonrigid Cartesian displacement even at an initially zero registration gap.
    for ids,F,b,pts,target in ((0,F0,b0,X,initial_target),(3,F1,b1,Y,terminal_target)):
        sample=np.linspace(0,len(pts)-1,min(24,len(pts)),dtype=int)
        # Remove independent translations, which carry no geometric or material signal.
        goal=target-target.mean(axis=0)+pts.mean(axis=0)
        for i in sample:
            for j in range(3):
                add(shape,(goal[i,j]-pts[i,j])/D,row(b,F[i,0]-F[:,0].mean(axis=0),np.eye(3)[j])/D,
                    .8/np.sqrt(len(sample)))
    reg=registration(X,Y,18)
    for comp in reg['components']:
        ii=np.asarray(comp['indices'],int);v=np.asarray(comp['weights']);v/=v.sum()
        R=np.asarray(comp['rotation']);y=Y[ii]-v@Y[ii];x=X[ii]-v@X[ii]
        residual=y-x@R.T;lb=np.sqrt(max(0.,comp['lower_squared']))
        if lb<=1.e-11*D:continue
        J=sum(v[k]*(row(b1,F1[i,0],d)-row(b0,F0[i,0],R.T@d)) for k,(i,d) in enumerate(zip(ii,residual,strict=True)))/lb
        add(material,max(0.,.315-lb/D),(J-.315*dD)/D,5.)
    offers=[]
    for name,records in (('all_physical_rows',fixed+shape+material),('physical_geometry',fixed),
                         ('both_endpoint_shapes',shape+material)):
        if not records:continue
        b=np.array([v[0] for v in records]);A=np.stack([v[1] for v in records])
        scale=np.maximum(.12/D,np.sqrt(np.sum(A*A,axis=0)))
        B=A/scale;H=B.T@B+.082**2*np.eye(B.shape[1])
        step=solve(H,B.T@b,assume_a='pos')/scale
        delta=step.reshape(P.shape)
        mag=np.linalg.norm(delta,axis=2).max()
        delta*=min(1.,.24*D/max(mag,1.e-12))
        offers.append((name,delta))
    return offers,dict(finite_model=flags,initial_whole_diameter_upper_float=D,
        terminal_whole_diameter_upper_float=D1,both_parity_packet_lower=float(reg['lower']),
        actual_whole_image_objective=kind,source_pair=pair,union_chord_minus_opposite_control_diameter=gap)


def keep_whole_image_chord(base,delta,chord_weights,direction,ratio=1.61):
    """Change both endpoints while retaining an oriented terminal chord against the entire initial hull."""
    s=np.asarray(chord_weights);e=np.asarray(direction)
    def slack(P):
        return float((s@P[3])@e-ratio*farthest(P[0])[2])
    if slack(base)<=0.:
        return [],dict(initial_oriented_margin=slack(base),retained=False)
    # Intersection of all e.dY >= ratio*|Pi-Pj| is convex. Along a line through a
    # feasible point the admissible interval ends at its first boundary.
    full=base+delta;lo,hi=0.,1.
    if slack(full)>=0.:lo=1.
    else:
        for _ in range(42):
            m=(lo+hi)/2
            if slack(base+m*delta)>=0.:lo=m
            else:hi=m
    protected=base+lo*delta
    # An alternative retains the full coordinated physical direction and repairs
    # just the missing scalar chord support by the minimum squared terminal-control change.
    fixed=full.copy();gap=max(0.,-slack(fixed))
    if gap:fixed[3]+=gap*s[:,None]*e[None,:]/(s@s)
    return [('entire_chord_line',protected),('terminal_support_correction',fixed)],dict(
        initial_oriented_margin=slack(base),full_margin=slack(full),fraction=lo,
        projected_float_margin=slack(fixed),retained=True,ratio=ratio,
        source='float proposal; accepted physical endpoints use the directed all-label diameter and exact chord test')
