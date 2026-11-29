"""Entire closed R855 shell, two ordered normal-ball signs, and the true unaligned witness."""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.spatial import ConvexHull, Delaunay, cKDTree
from scipy.spatial.distance import pdist,cdist
from r855_balanced_enneper_world_source import T,ZTOP,RB,enneper_jets

RIM=RB+.001
STATIC_RADIUS=.070
ROUNDING=.003
EPS=.005
MARKS=((.11,.02,.020),(-.15,.06,.024),(.04,-.19,.028))
MARK_HEIGHT=.000025


BOTTOM=-.81
QUARTER=STATIC_RADIUS+np.pi*ROUNDING/2
WALL_RADIUS=RIM+QUARTER
WALL_TOP=ZTOP-QUARTER
WALL_BOTTOM=BOTTOM+QUARTER
if WALL_TOP<=WALL_BOTTOM:raise ValueError('nonpositive vertical side')

def bend(s):
    t=np.asarray(s)
    local=np.where(t<.25,2*np.pi*t,np.where(t>.75,2*np.pi*(1-t),0.))
    k=np.sqrt(np.maximum(0.,np.sin(2*local)))
    k=k/(STATIC_RADIUS*k+ROUNDING)
    theta=np.where(t<.25,local,np.where(t>.75,np.pi-local,np.pi/2))
    return theta,k
def rim(t,order):
    t=np.asarray(t)
    x=np.where(t<.25,2*np.pi*t,np.where(t>.75,2*np.pi*(1-t),np.pi/2))
    a=np.maximum(0.,np.sin(x));b=np.maximum(0.,np.cos(x))
    h=np.sqrt(2*a*b)
    su=np.pi/2+np.arctan2(a-b,h)
    dif=np.arctanh(h/(a+b))
    ic=(su+dif)/2;isn=(su-dif)/2
    r=RIM+STATIC_RADIUS*a+ROUNDING*ic
    up=STATIC_RADIUS*(1-b)+ROUNDING*isn
    r=np.where((t>=.25)&(t<=.75),WALL_RADIUS,r)
    z=np.where(t<.25,ZTOP-up,np.where(t>.75,BOTTOM+up,WALL_TOP+2*(t-.25)*(WALL_BOTTOM-WALL_TOP)))
    return r,z
def marks(x,y):
    a=np.zeros_like(x);dx=a.copy();dy=a.copy();xx=a.copy();xy=a.copy();yy=a.copy()
    for u,v,r in MARKS:
        X=x-u;Y=y-v;q=np.maximum(0.,1-(X*X+Y*Y)/r**2)
        a+=MARK_HEIGHT*q**2.5
        c=-5*MARK_HEIGHT*q**1.5/r**2;b=15*MARK_HEIGHT*np.sqrt(q)/r**4
        dx+=c*X;dy+=c*Y;xx+=c+b*X*X;yy+=c+b*Y*Y;xy+=b*X*Y
    return a,dx,dy,xx,xy,yy


def forms(p):
    _,a,b,aa,ab,bb=p[:6]
    n=np.cross(a,b);area=np.linalg.norm(n,axis=-1)
    if np.min(area)<=1.e-13:raise ValueError('nonregular true patch')
    n=n/area[...,None]
    dp=lambda v,w:np.sum(v*w,axis=-1)
    e,f,g=dp(a,a),dp(a,b),dp(b,b)
    l,m,h=dp(n,aa),dp(n,ab),dp(n,bb)
    tr=(l*g+h*e-2*m*f)/area**2
    det=(l*h-m*m)/area**2
    k=abs(tr/2)+np.sqrt(np.maximum(0.,tr**2/4-det))
    return n,k


def sample(patch,z,order,phase=0.,static_angles=None):
    t,s=patch.t,patch.s;nr=len(t);n=len(s)
    if t[0]!=0 or t[-1]!=1:raise ValueError('qualification grid must contain both true seams')
    r=np.linspace(0.,T,max(12,nr//2)+1)[1:-1,None]
    jets=enneper_jets(r,s[None,:])
    core=np.stack([np.stack([np.broadcast_to(v[k],(len(r),n)) for v in jets],axis=-1) for k in range(6)])
    def rotated(x):
        if phase==0.:return x
        new=x.copy()
        new[...,0]=np.cos(phase)*x[...,0]-np.sin(phase)*x[...,1]
        new[...,1]=np.sin(phase)*x[...,0]+np.cos(phase)*x[...,1]
        return new
    core=rotated(core)
    annulus=rotated(z['Y'])
    cn,ck=forms(core);an,ak=forms(annulus)
    P=[np.array([[0.,0.,0.]])];N=[np.array([[0.,0.,1.]])];K=[np.array([2.])]
    labels=[np.array([0],dtype=int)];tri=[];last=None;total=1
    def append_rows(X,V,C,name):
        nonlocal total,last
        for xx,vv,cc in zip(X,V,C,strict=True):
            row=np.arange(total,total+n);after=np.roll(row,-1)
            if last is None:tri.extend(zip(np.zeros(n,int),row,after))
            else:
                nxt=np.roll(last,-1)
                tri.extend(zip(last,row,after));tri.extend(zip(last,after,nxt))
            P.append(xx);N.append(vv);K.append(cc);labels.append(np.full(n,name))
            total+=n;last=row
    append_rows(core[0],cn,ck,0)
    append_rows(annulus[0],an,ak,1)
    # The original numbers s label the raw world curve. Ring sampling of all static pieces
    # uses the true physical azimuth of the same end vertices, including its nonuniform mark.
    ray=annulus[0,-1,:,:2]/RB
    if np.max(abs(np.linalg.norm(ray,axis=1)-1))>1.e-10:raise ValueError('outer round physical seam moved')
    if static_angles is not None:
        true=np.column_stack((np.cos(static_angles),np.sin(static_angles)))
        if np.max(abs(true-ray))>1.e-10:raise ValueError('physical outer disk lost fixed material labels')
        ray=true
    u=np.unique(np.r_[0.,1.,.25,.75,EPS,1-EPS,np.linspace(0.,1.,max(23,nr))])
    R,Z=rim(u,order);angle,bp=bend(u)
    rings=np.concatenate((R[:,None,None]*np.broadcast_to(ray,(len(u),n,2)),
                           np.broadcast_to(Z[:,None,None],(len(u),n,1))),axis=-1)
    normals=np.concatenate((np.sin(angle)[:,None,None]*ray,
                           np.broadcast_to(np.cos(angle)[:,None,None],(len(u),n,1))),axis=-1)
    k=np.maximum(abs(bp),abs(np.sin(angle)/R))
    append_rows(rings,normals,np.broadcast_to(k[:,None],(len(u),n)),2)
    lower=np.concatenate([r0*ray for r0 in np.linspace(0.,RIM,max(13,nr//2)+1)[1:-1]])
    ringlist=[lower,np.array([[0.,0.]])]
    u0=2*np.pi*np.arange(36)/36
    for a,b,c in MARKS:
        ringlist.append(np.array([[a,b]]))
        for f in (.45,.82,1.,1.16):
            ringlist.append(np.array([a,b])+f*c*np.column_stack((np.cos(u0),np.sin(u0))))
    xy=np.unique(np.round(np.concatenate(ringlist),14),axis=0)
    allxy=np.vstack((rings[-1,:,:2],xy))
    # Delaunay preserves every edge of the circular convex hull.
    faces=Delaunay(allxy).simplices[:,::-1]
    bottom_ids=np.r_[last,np.arange(total,total+len(xy))]
    tri.extend(bottom_ids[faces]);h,hx,hy,hxx,hxy,hyy=marks(*xy.T)
    norms=np.column_stack((-hx,-hy,-np.ones_like(h)));norms/=np.linalg.norm(norms,axis=1)[:,None]
    last_points=np.column_stack((xy,Z[-1]-h))
    P.append(last_points);N.append(norms)
    K.append(np.maximum(abs(hxx)+abs(hxy),abs(hyy)+abs(hxy)))
    labels.append(np.where(h>0,4,3))
    return (np.concatenate(P),np.concatenate(N),np.concatenate(K),
            np.concatenate(labels),np.asarray(tri,dtype=int))


def normal_chunk(P,N,tree,tau,first,last):
    bad=np.zeros(2,dtype=np.int64);worst=[None,None];count=0
    for i,neighbors in enumerate(tree.query_ball_point(P[first:last],2*tau*(1+2e-12)),start=first):
        j=np.asarray(neighbors,int);j=j[j!=i]
        if not len(j):continue
        d=P[j]-P[i];l=np.einsum('ij,ij->i',d,d)
        if l.min()<1.e-25:raise ValueError('distinct sampled material labels occupy one point')
        a=2*tau*(d@N[i])/l;count+=len(j)
        for index,sign in enumerate((1.,-1.)):
            v=sign*a;w=int(np.argmax(v));bad[index]+=np.count_nonzero(v>1+1.e-9)
            rec=[float(v[w]),i,int(j[w])]
            if worst[index] is None or rec[0]>worst[index][0]:worst[index]=rec
    return dict(count=count,bad=bad.tolist(),worst=worst)


def general_diameter(P,label):
    a=P[label<=1];b=P[label>1]
    extreme=lambda X:X[ConvexHull(X).vertices]
    aa=float(np.max(pdist(extreme(a))));bb=float(np.max(pdist(extreme(b))))
    def revolved(X,sign):
        return extreme(np.column_stack((sign*np.linalg.norm(X[:,:2],axis=1),X[:,2])))
    ab=float(np.max(cdist(revolved(a,1),revolved(b,-1))))
    return [aa,bb,ab]


def mixed_circles(X,N,tau,t,order):
    rr,zz=rim(t,order);ang,_=bend(t)
    rr=np.r_[RB,rr];zz=np.r_[ZTOP,zz]
    mr=np.r_[0.,np.sin(ang)];mz=np.r_[1.,np.cos(ang)]
    rad=np.linalg.norm(X[:,:2],axis=1)
    dot=np.sum(X[:,:2]*N[:,:2],axis=1);ans=[]
    for sign in (-1.,1.):
        a=tau*sign;dz=zz[None,:]-X[:,2,None]
        base=rr[None,:]**2+rad[:,None]**2+dz**2
        f=base-2*a*(dz*N[:,2,None]-dot[:,None])-2*rr[None,:]*np.linalg.norm(X[:,:2]+a*N[:,:2],axis=1)[:,None]
        g=base+2*a*(rr[None,:]*mr[None,:]+dz*mz[None,:])-2*rad[:,None]*abs(rr+a*mr)[None,:]
        # Entire stationary flat disk below the upper surface, at all possible radii.
        dz0=zz[-1]-X[:,2]
        norm=np.linalg.norm(X[:,:2]+a*N[:,:2],axis=1)
        q=np.clip(norm,0.,RIM)
        fd=q**2+rad**2+dz0**2-2*a*(dz0*N[:,2]-dot)-2*q*norm
        q=np.clip(rad,0.,RIM);gd=(q-rad)**2+dz0**2-2*a*dz0
        dz1=ZTOP-X[:,2]
        q=np.clip(norm,RB,RIM)
        ft=q**2+rad**2+dz1**2-2*a*(dz1*N[:,2]-dot)-2*q*norm
        q=np.clip(rad,RB,RIM);gt=(q-rad)**2+dz1**2+2*a*dz1
        lo=WALL_BOTTOM-X[:,2];hi=WALL_TOP-X[:,2];qw=WALL_RADIUS
        dw=np.clip(a*N[:,2],lo,hi)
        fw=qw**2+rad**2+dw**2-2*a*(dw*N[:,2]-dot)-2*qw*norm
        dw=np.clip(0.,lo,hi);gw=qw**2+rad**2+dw**2+2*a*qw-2*rad*abs(qw+a)
        each=[]
        for z in (f,g,fd,gd,ft,gt,fw,gw):
            idx=np.unravel_index(int(np.argmin(z)),z.shape)
            each.append([float(z[idx]),*[int(i) for i in idx]])
        ans.append(each)
    return ans


def shell_read(P,N,K,label,parts,tau,circles):
    DD=general_diameter(P,label);D=max(DD)
    x0=T-T**3/3;witness=np.array([x0,0.,T*T]);other=P.copy();active=label<=1
    other[active,:2]=np.column_stack((-P[active,1],P[active,0]))
    distances=np.linalg.norm(other-witness,axis=1);iw=int(np.argmin(distances))
    rr=np.linalg.norm(P[:,:2],axis=1)
    markrad=max(np.hypot(a,b)+c for a,b,c in MARKS)
    dz=np.maximum(0.,P[active,2]-BOTTOM)
    mark_separation=float(np.min(np.hypot(np.maximum(0.,rr[active]-markrad),dz)))
    bad=np.sum([it['bad'] for it in parts],axis=0)
    curvature=np.max(K);count=sum(it['count'] for it in parts)
    worst=[max((v['worst'][i] for v in parts if v['worst'][i] is not None),default=None) for i in range(2)]
    circle_min=min(v[0] for part in circles for sign in part for v in sign)
    held=1.5
    return dict(diameter_at_sampled_material_all_phases=D,diameters_active_static_mixed=DD,witness=witness.tolist(),
                opposite_witness_distance_at_nodes=float(distances[iw]),nearest_label_index=iw,
                nearest_opposite_world=other[iw].tolist(),held_diameter_at_least=held,
                sampled_max_curvature=float(curvature),radius_tested=tau,
                ordered_near_pairs=count,both_signs_bad=bad.tolist(),both_signs_worst=worst,
                all_relative_azimuths_mixed_disk_and_rim_sample_radii_minimum=circle_min,
                marked_region_separation_for_sampled_moving_points_all_angles=mark_separation,
                sampled_physical_pass=bool(tau>=.03*D and mark_separation>2*tau and
                        circle_min>=-5e-12 and tau*curvature<=1 and not np.any(bad) and held>=.2*D),
                continuous_spatial_certificate=False)
