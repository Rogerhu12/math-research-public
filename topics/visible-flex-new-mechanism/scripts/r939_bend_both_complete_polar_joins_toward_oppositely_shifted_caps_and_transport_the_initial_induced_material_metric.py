"""Move both complete ends of a sphere while testing distances to the genuine material waist and polar rim."""
import numpy as np
from scipy.spatial.distance import cdist
from scipy.spatial import cKDTree
import r939_change_the_five_physical_transverse_speeds_and_two_positive_labels_while_protecting_the_waist_to_whole_cap_distances as previous
import r939_join_the_quarter_shifted_wide_waists_to_counterrotated_nonround_ruled_caps_by_closed_physical_turns_at_each_world_bearing as frames
import r939_enclose_the_unchanged_true_waist_to_complete_polar_disk_distance_gap_of_the_five_frame_schur_world_and_both_compact_mirror_bending_ranges as directed
g=previous.g


def pose(t,place):
    h,p,phi,extra=place
    w=frames.smooth(t)
    c=w*np.sqrt(p*p-h*h)*np.array([np.cos(phi),np.sin(phi)])
    return c,(h-1.87)*w,extra*w


def profile(z,t):
    upper=1.30+.57*frames.smooth(t)-.60
    x=(z-.112)*(1/(upper-.112))
    clipped=np.clip(x.a[0],0.,1.)
    A=x.a.copy();A[0]=clipped;A[1:]*=((x.a[0]>0)&(x.a[0]<1))
    q=g.Jet.array(A)
    change=q*q*q*(10-15*q+6*q*q)
    bump=(4*q*(1-q)).power(3)
    return change,bump


def transform(W,t,place,bow):
    """Each full horizontal plane is mapped by a proper radial map, yaw and translation."""
    c,dz,angle=pose(t,place);amp,r,dx,dy=bow
    X,Y,Z=[g.Jet.array(W[...,j]) for j in range(3)]
    step,bump=profile(Z,t);gate=amp*bump
    inverse_radius=(X*X+Y*Y+.06**2).power(-.5)
    scale=1-gate+gate*r*inverse_radius
    h=X*scale+dx*gate;k=Y*scale+dy*gate
    theta=step*angle;cs=theta.cos();sn=theta.sin()
    return np.stack(((cs*h-sn*k+c[0]*step).a,(sn*h+cs*k+c[1]*step).a,(Z+dz*step).a),axis=-1)


def hard_pose(t,place,hard):
    c,dz,theta=pose(t,place);X,N=hard
    X=X.copy();N=N.copy();high=X[:,2]>.32
    old=1.3+.57*frames.smooth(t)
    if (np.any(X[high,2]<old-.60) or np.any(X[~high,2]>.112)):
        raise ArithmeticError('A protected donor cloud enters the proposed deformation interval')
    cs,sn=np.cos(theta),np.sin(theta);rotation=np.array([[cs,sn],[-sn,cs]])
    X[high,:2]=X[high,:2]@rotation+c;N[high,:2]=N[high,:2]@rotation;X[high,2]+=dz
    return X,N


def rigid_port(W,t,place,is_top):
    if not is_top:return W
    c,dz,theta=pose(t,place);Y=W.copy();cs,sn=np.cos(theta),np.sin(theta)
    Y[...,:2]=Y[...,:2]@np.array([[cs,sn],[-sn,cs]]);Y[0,...,:2]+=c;Y[0,...,2]+=dz
    return Y


def rings(t,n):
    u=2*np.pi*np.arange(n)/n
    shift=round(t*n/4)
    if abs(t*n/4-shift)>1e-10:raise ValueError('Select a marked circle grid closed under the sampled waist shifts')
    L=np.array([[float(y.mid()) for y in directed.waist((k+shift)%n,n)[0]] for k in range(n)])
    cp=frames.prev.donor.donor(t);w=frames.smooth(t);beta=t*np.pi/2
    theta=np.r_[np.full(n,.71),0.];q=np.r_[u+2*beta,0.]
    V,_=cp.samples(theta,q);P=V[0].copy()
    cs,sn=np.cos(-beta),np.sin(-beta);P[:,:2]=P[:,:2]@np.array([[cs,sn],[-sn,cs]])
    P[:,2]+=.18-.38*w
    return L,P


def pair_bounds(W,s,L,P,source_count,edges,r):
    """One admissible chord-arc route per ordered pair; free terminal labels remain distinct."""
    sample=np.arange(0,W.shape[2],max(1,W.shape[2]//source_count))
    ib=np.unique([np.argmin(abs(s[:,0]-v*s[-1,0])) for v in np.linspace(.016,.984,edges)])
    levels=[L]+[W[0,j,sample] for j in ib]+[P]
    prices=[np.where(np.eye(len(L),dtype=bool),0.,np.inf)]
    for j in range(1,len(levels)):
        result=np.full((len(L),len(levels[j])),np.inf)
        for i in range(j):
            ds=cdist(levels[i],levels[j])+(.0056 if i==0 else 0.)+2e-11
            w=np.where(ds<2*r,2*r*np.arcsin(np.minimum(ds/(2*r),1.)),np.inf)
            result=np.minimum(result,(prices[i][:,:,None]+w[None,:,:]).min(axis=1))
        prices.append(result)
    U=prices[-1]
    # The vertical waist cylinder connects top label i to lower source label i+n/2.
    # Lower material label i+n/2 is sent back to this same horizontal point by inversion.
    opp=(U.T[:,:,None]+.02+np.roll(U,len(L)//2,axis=0)[None,:,:]).min(axis=1)
    return U,opp


def lower(t,place,L,P):
    c,dz,theta=pose(t,place);cs,sn=np.cos(theta),np.sin(theta)
    Q=P.copy();Q[:,:2]=P[:,:2]@np.array([[cs,sn],[-sn,cs]])+c;Q[:,2]+=dz
    return np.maximum(cdist(L,Q)-.0056,0.),cdist(Q,-Q)


def gap(U,L):
    scale=np.divide(L,U,out=np.zeros_like(L),where=U>0)
    i=np.unravel_index(np.argmax(scale),scale.shape)
    q=scale[i]**2
    return dict(relative_error=float((q-1)/(q+1)),indices=list(map(int,i)),upper=float(U[i]) if np.isfinite(U[i]) else None,lower=float(L[i]))


def ball_and_curvature(W,hard,r):
    Y=W.reshape(6,-1,3);N,_,_,k,_=previous.geom.geometry(Y)
    X=np.vstack((Y[0],hard[0]));A=np.vstack((N,hard[1]))
    X=np.vstack((X,-X));A=np.vstack((A,-A))
    tree=cKDTree(X);balls=[]
    for sg in (-1,1):
        d,ids=tree.query(X+sg*r*A,k=2);distance=np.where(ids[:,0]==np.arange(len(X)),d[:,1],d[:,0])
        j=int(np.argmin(distance));balls.append(dict(sign=sg,excess=float(r-distance[j]),source=j))
    peak=np.unravel_index(np.argmax(abs(k)),k.shape)
    return dict(curvature=float(np.max(abs(k))),peak_node=int(peak[0]),ordered_balls=balls,
                diameter=float(2*np.max(np.linalg.norm(X,axis=1))))


def gram(W):
    V=W[1:3].transpose(1,2,3,0)
    return V.swapaxes(-1,-2)@V


def relative(G,W):
    C=np.linalg.inv(np.linalg.cholesky(G));ev=np.linalg.eigvalsh(C@gram(W)@C.swapaxes(-1,-2))
    return [float(ev.min()),float(ev.max())]
