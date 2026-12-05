"""Use both fixed hard openings, real spatial contacts and two independent interior metric factors."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import lstsq
import r938_compute_the_annular_harmonic_coordinates_both_hard_boundary_fluxes_and_their_spatial_variations as iso
import r938_change_the_world_position_using_the_variations_of_both_harmonic_boundary_fluxes_and_the_marked_annular_metric as shape
import r938_move_the_two_real_earlier_wide_collars_and_the_complete_annulus_using_both_marked_energies_and_normal_balls as moves
import r938_transport_only_the_true_marked_polar_donor_difference_and_fit_the_radial_conformal_factor_of_the_resulting_annulus as patch

def radial_basis(x,knots):
    t=np.r_[[0.]*4,knots,[1.]*4]
    return BSpline(t,np.eye(len(t)-4),3)(x)[...,4:-4]

def sites(W,thin,path,diam):
    points=[]
    def add(p,width):
        if len(points)==22 or any(np.linalg.norm(np.asarray(q[:3])-p)<.43*min(q[3],width) for q in points):
            return
        points.append([*np.asarray(p,dtype=float),width])
    for p in diam['points']:
        pos=np.asarray(p).copy();pos[2]=abs(pos[2]);add(pos,.60)
    for i in (2,4,6):add(np.asarray(path['points'][i]),.47)
    for g in (W,*thin):
        cur=shape.curvature(g)[3];X=g[0].reshape(-1,3)
        n=len(points)
        for i in np.argsort(-np.max(abs(cur),axis=1)):
            add(X[i],.32 if g is W else .26)
            if len(points)>=n+4:break
    for i in (len(W[0])//3,2*len(W[0])//3):
        for j in np.linspace(0,W.shape[2],4,endpoint=False).astype(int):add(W[0,i,j],.63)
    return np.array(points)

def physical_columns(W,x,L,centers):
    x=np.broadcast_to(x,W.shape[1:-1])
    low=patch.transition(x,.002,.14);hi=patch.transition(x,.86,.998)
    g=low[0]*(1-hi[0]);gs=(low[1]*(1-hi[0])-low[0]*hi[1])/L
    gss=(low[2]*(1-hi[0])-2*low[1]*hi[1]-low[0]*hi[2])/L**2
    X,T,U,A,M,V=W
    out=[]
    for c in centers:
        e=X-c[:3];w2=c[3]**2
        dot=lambda v,y: np.einsum('...j,...j->...',v,y)
        q=np.maximum(0.,1-dot(e,e)/w2)
        q1=-2*dot(e,T)/w2;q2=-2*dot(e,U)/w2
        qs=3*q*q*q1;qu=3*q*q*q2
        qss=6*q*q1*q1-6*q*q*(dot(T,T)+dot(e,A))/w2
        qsu=6*q*q1*q2-6*q*q*(dot(T,U)+dot(e,M))/w2
        quu=6*q*q2*q2-6*q*q*(dot(U,U)+dot(e,V))/w2
        a=q**3
        out.append([g*a,g*qs+gs*a,g*qu,g*qss+2*gs*qs+gss*a,g*qsu+gs*qu,g*quu])
    return np.moveaxis(np.array(out),0,-1)

def move(W,C,z):
    return W+np.einsum('k...j,jc->k...c',C,z,optimize=True)

def frame(W,L,basis,radial,locked,knots):
    P=iso.geometry(W,L)[0]
    pos=iso.coordinates(basis,radial,locked)
    F=shape.frame(P,pos,radial,L)
    return F,radial_basis(F[1],knots)

def metric(F,B,sigma,nu):
    U=F[3].copy()
    s=B@sigma;v=B@nu
    U[:,0]*=np.exp(-s-v)[:,None];U[:,1]*=np.exp(-s)[:,None]
    H=U@np.swapaxes(U,1,2);eig=np.linalg.eigvalsh(H)
    if eig.min()<=0:raise ArithmeticError('the registered metric lost rank')
    return dict(relative=float(abs(eig-1).max()),log_stretch=float(abs(.5*np.log(eig)).max()),
        extremes=[float(eig.min()),float(eig.max())])

def direction(grids,xx,L,basis,radial,locked,knots,points,path,diam,fixed,path_r,trust):
    W=grids[0];boxes=[physical_columns(w,x,L,points) for w,x in zip(grids,xx)]
    F,B=frame(W,L,basis,radial,locked,knots);Ji,_,_,U,scale,_=F
    eig,V=np.linalg.eigh(U@np.swapaxes(U,1,2));logs=.5*np.log(eig)
    # RMS terms keep interior variations visible when the global peak lies on a held rim.
    wt=.8+2*abs(logs)/max(abs(logs).max(),1e-12);wt*=1.8/np.sqrt(wt.size)
    r=diam['radius'];bends=[shape.curvature(g) for g in grids]
    ids=[np.argsort(-abs(b[3]).max(axis=1))[:35] for b in bends]
    ray=[np.argmax(abs(b[3][j]),axis=1) for b,j in zip(bends,ids)]
    ks=np.concatenate([b[3][i,j] for b,i,j in zip(bends,ids,ray)])
    kb=1.8/np.sqrt(len(ks))
    pp,dcontacts=moves.contacts(W,fixed,r,24);mass=1.8/np.sqrt(len(pp))
    ix=np.array(path['indices']);p=W[0,ix[:,0],ix[:,1]]
    edge=np.diff(p,axis=0);d=np.linalg.norm(edge,axis=1)
    if np.max(d)>=2*path_r:raise ArithmeticError('selected path has an ineligible edge')
    units=edge/(d*np.sqrt(1-(d/(2*path_r))**2))[:,None]
    # The finite farthest pair is kept as an active constraint at its true original indices.
    pdiam=np.array(diam['points']);axis=(pdiam[0]-pdiam[1])/diam['finite_diameter']
    flat=W[0].reshape(-1,3)
    def locate(p):
        flip=np.sign(p[2]) or 1.;t=p*np.array([1.,1.,flip]);j=np.argmin(np.linalg.norm(flat-t,axis=1))
        return (int(j),flip) if np.linalg.norm(flat[j]-t)<1e-9 else (None,flip)
    boundary=[locate(p) for p in pdiam]
    # The reference meridian length is the integral of the full new lapse.
    gx,gw=np.polynomial.legendre.leggauss(10);ends=np.r_[0,knots,1]
    gx=((ends[:-1,None]+ends[1:,None]+np.diff(ends)[:,None]*gx)/2).ravel()
    gw=(np.diff(ends)[:,None]*gw/2).ravel()
    av=gw@radial_basis(gx,knots)
    res=np.r_[(wt*logs).ravel(),kb*np.maximum(r*abs(ks)-.96,0),
        mass*np.maximum(pp,0),1.65*min(0,path['value']/L-1),1.60*max(diam['finite_diameter']/3.065-1,0)]
    cols=[];unit=np.eye(3)
    for i in range(len(points)):
        for a in unit:
            dd=[C[...,i,None]*a for C in boxes];dw=dd[0]
            dP=np.stack((L*dw[1],dw[2]),axis=-2).reshape(-1,2,3)
            dU=(np.swapaxes(Ji,1,2)@dP)*scale[:,:,None]
            eigdot=np.einsum('nij,nic,nlj,nlc->nj',V,U,V,dU)/eig
            dk=np.concatenate([shape.dcurv(b,h)[ii,jj] for b,h,ii,jj in zip(bends,dd,ids,ray)])
            dp=dw[0].reshape(-1,3)
            ds=[np.zeros(3) if j is None else dp[j]*[1,1,flip] for j,flip in boundary]
            dl=np.sum(units*np.diff(dw[0,ix[:,0],ix[:,1]],axis=0))
            cols.append(np.r_[(wt*eigdot).ravel(),kb*r*np.sign(ks)*dk,mass*dcontacts(dw),
                              1.65*dl/L,1.6*axis@(ds[0]-ds[1])/3.065])
    n=B.shape[1]
    for lapse in (False,True):
        for j in range(n):
            val=-B[:,j,None]*(V[:,0,:]**2 if lapse else np.ones_like(eig))
            cols.append(np.r_[(wt*val).ravel(),np.zeros(len(ks)+len(pp)),-1.65*path['value']/L*av[j],0])
    J=np.array(cols).T;mx=len(points)*3
    reg=.12*(.05+np.linalg.norm(J,axis=0));reg[mx:]+=.02
    second=np.diff(np.eye(n),2,axis=0)
    D=np.zeros((2*len(second),mx+2*n))
    D[:len(second),mx:mx+n]=.55*second;D[len(second):,mx+n:]=.55*second
    step=lstsq(np.vstack((J,np.diag(reg),D)),np.r_[-res,np.zeros(len(cols)+len(D))],lapack_driver='gelsy')[0]
    world=step[:mx].reshape(-1,3);sigma=step[mx:mx+n];nu=step[mx+n:]
    peaks=np.max([np.linalg.norm(move(w*0,c,world).reshape(6,-1,3),axis=2).max(axis=1) for w,c in zip(grids,boxes)],axis=0)
    ws=min(1.,float(np.min(np.asarray(trust)/np.maximum(peaks,1e-15))))
    ms=min(1.,.15/max(abs(step[mx:]).max(),1e-15))
    return world*ws,sigma*ms,nu*ms,dict(centers=len(points),columns=len(cols),rows=len(res),world_scale=ws,
          metric_scale=ms,unit_jet_peaks=peaks.tolist(),base_log_stretch=float(abs(logs).max()))
