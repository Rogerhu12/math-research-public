"""A two-dimensional quadratic lift in the current physical tangent plane on the translating sphere."""
import numpy as np
from r938_three_true_principal_directions_for_the_returned_translating_sphere import dyadic_frame,apply_maps
from r938_local_normal_compression_of_the_translating_sphere_and_its_two_short_chord_moments import lateral,temporal
from r938_the_complete_translating_turn_and_its_longitudinal_material_inverse import compose,prod

GL,WG=np.polynomial.legendre.leggauss(8)

def spec(mesh,packet,row,kind,net,visit,cfg):
    t=float(row['time'])
    if not 0<t<1:return None
    Y,n,G,_,evals,dirs,curv=packet[:7]
    source=row['balls'][1] if kind=='ball' else row['curvature'][1]
    i=mesh.labels.index(tuple(source))
    T=Y[i,1:3];frame=dyadic_frame(T[0],T[1],n[i]);E=frame[:2];normal=frame[2]
    projection=float(n[i]@normal);B=T@E.T
    if abs(projection)<.25 or np.linalg.svd(B,compute_uv=False)[1]<1.e-9:return None
    ii=Y[i,[3,4,4,5]].reshape(2,2,3)@n[i];l=np.linalg.cholesky(T@T.T)
    h=np.linalg.solve(l,ii);h=np.linalg.solve(l,h.T).T
    w,V=np.linalg.eigh(h);cap=cfg['core_ratio'][visit%len(cfg['core_ratio'])]/cfg['radius']
    residual=l@((V*(np.clip(w,-cap,cap)-w))@V.T)@l.T
    H=np.linalg.solve(B,residual/projection);H=np.linalg.solve(B,H.T).T
    partner=None
    if kind=='ball':
        partner=row['balls'][2];j=mesh.labels.index(tuple(partner));d=Y[j,0]-Y[i,0];u=E@d
        # Only direct, resolved noncoincident physical chords enter this center fit.
        # All actual ordered observers, including integrated much shorter chords, remain in the trial.
        d2=float(u@u);ratio=cfg['pair_fraction'][visit%len(cfg['pair_fraction'])]
        if d2>1.e-13 and abs(float(n[i]@d))>1.e-13:
            want=-2.*float(n[i]@d)/projection
            H+=ratio*(want-u@H@u)*np.outer(u,u)/d2**2
    H=(H+H.T)/2
    radius=cfg['lift_widths'][visit%len(cfg['lift_widths'])]
    spec=dict(kind='physical_tangent_quadratic_lift',source_kind=kind,source_label=list(source),partner=partner,
              source_net=int(net),phase=t,time_radius=min(cfg['lift_times'][visit%len(cfg['lift_times'])],.9*t,.9*(1.-t)),
              center=Y[i,0].tolist(),frame=frame.tolist(),H=H.tolist(),width=radius,amplitude=1.,
              principal_curvatures=w.tolist(),local_eigenvalues=evals[i].tolist())
    return spec

def delta_six(Y,desc):
    frame=np.asarray(desc['frame']);C=np.asarray(desc['center']);H=np.asarray(desc['H']);width=desc['width']
    Z=Y@frame[:2].T;Z[:,0]-=C@frame[:2].T
    x,y=np.moveaxis(Z,2,0);z=.5*H[0,0]*prod(x,x)+H[0,1]*prod(x,y)+.5*H[1,1]*prod(y,y)
    for u,r in zip((x,y),width,strict=True):
        g=u/r;z=prod(z,compose(g,*lateral(g[:,0])))
    return z[:,:,None]*frame[2]

def differential(x,v,H,width,second):
    u=x/width;w=v/width
    f,fu,fuu=lateral(u[:,0]);g,gv,gvv=lateral(u[:,1])
    pair=f*g;d=fu*w[:,0]*g+f*gv*w[:,1]
    form=.5*np.einsum('ij,ij->i',x@H,x)
    first=np.einsum('ij,ij->i',x@H,v)
    if not second:return d*form+pair*first
    dd=fuu*w[:,0]**2*g+2*fu*gv*w[:,0]*w[:,1]+f*gvv*w[:,1]**2
    return dd*form+2*d*first+pair*np.einsum('ij,ij->i',v@H,v)

def moments(P,Q,h,M,desc):
    E=np.asarray(desc['frame'])[:2];n=np.asarray(desc['frame'])[2];H=np.asarray(desc['H']);width=np.asarray(desc['width'])
    U,F,B=np.moveaxis(M,1,0);z=(P-desc['center'])@E.T;z1=(Q-desc['center'])@E.T
    v=U@E.T;dz=h[:,None]*v
    d0=differential(z,v,H,width,False);front=differential(z,F@E.T,H,width,False)
    back=differential(z1,B@E.T,H,width,False);a=np.zeros(len(h));b=a.copy()
    lo=np.minimum(z,z+dz);hi=np.maximum(z,z+dz)
    live=np.flatnonzero(np.all((lo<2*width)&(hi>-2*width),axis=1))
    if len(live):
        cuts=[np.zeros(len(live)),np.ones(len(live))]
        for k in range(2):
            for j in (-2.,-1.,1.,2.):
                edge=j*width[k];use=(lo[live,k]<edge)&(edge<hi[live,k])
                x=np.zeros(len(live));x[use]=(edge-z[live[use],k])/dz[live[use],k]
                cuts.append(np.clip(x,0.,1.))
        cuts=np.sort(np.stack(cuts,axis=1),axis=1)
        for x,y in zip(cuts.T[:-1],cuts.T[1:],strict=True):
            choose=np.flatnonzero(y>x)
            if not len(choose):continue
            ids=live[choose];half=(y[choose]-x[choose])/2.;mid=(y[choose]+x[choose])/2.
            for knot,weight in zip(GL,WG,strict=True):
                t=mid+knot*half
                hess=differential(z[ids]+t[:,None]*dz[ids],v[ids],H,width,True)
                a[ids]+=weight*half*(1.-t)*hess;b[ids]+=weight*half*t*hess
    return np.stack((d0+h*a,front+a,back+b),axis=1)[:,:,None]*n

def apply(mesh,t,base,steps):
    Y,M=base
    for desc in steps:
        weight=desc['amplitude']*temporal(t,desc)
        if weight==0.:continue
        if desc.get('kind')!='physical_tangent_quadratic_lift':
            Y,M=apply_maps(mesh,t,(Y,M),[desc]);continue
        P=Y[mesh.short.starts,0];Q=Y[mesh.short.ends,0];h=np.asarray([edge[-1] for edge in mesh.short.edges])
        delta=delta_six(Y,desc)
        M=[v+weight*moments(P,Q,h,v,desc) for v in M];Y=Y+weight*delta
    return Y,M
