"""R910 wider R906 stationary shell and original Cartesian marks."""
from fractions import Fraction as Q
import numpy as np
from scipy.spatial import Delaunay
from r893_stationary_full_marked_surface import (
    STATIC_RADIUS, RB as OLD_RB, RIM as OLD_RIM, ZTOP, T, ROUNDING, EPS, MARKS, MARK_HEIGHT,
    marks, forms, enneper_jets, general_diameter, trig, rim as original_rim)

SHIFT=Q(3,10)
TRUE_RB=Q(OLD_RB)+SHIFT
TRUE_RIM=Q(OLD_RIM)+SHIFT
RB=float(TRUE_RB)
RIM=float(TRUE_RIM)

BELT=1/16
DROP=61/64
AMPLITUDE=35*DROP/(32*BELT)


def deformation(sn,cs):
    """Physical displacement and the added arclength density from the same exact law."""
    w0=np.sqrt((1-BELT)*(1+BELT))
    gap=np.maximum(0.,(BELT-cs)*(BELT+cs))
    d=gap/(sn+w0)
    a=2*w0
    # Positive integrated cubic in sin(theta)-w0.
    radial=AMPLITUDE/BELT**6*d**4*(a**3/4+d*(3*a*a/5+d*(a/2+d/7)))
    v=np.clip((BELT-cs)/(2*BELT),0.,1.)
    # Regularized beta(4,4), evaluated with nonnegative summands.
    drop=DROP*v**4*(1+(1-v)*(4+(1-v)*(10+20*(1-v))))
    extra=AMPLITUDE*(gap/(BELT*BELT))**3
    return radial,drop,extra


def rim(t,order=None):
    r,z=original_rim(t,order)
    sn,cs=trig(t)
    dr,dz,_=deformation(sn,cs)
    return r+dr+float(SHIFT),z-dz


def meridian_curvature(sn,cs):
    extra=deformation(sn,cs)[2]
    w=np.sqrt(sn)
    return w/((STATIC_RADIUS+extra)*w+ROUNDING)


def meridian_nodes(nr):
    belt=np.arccos(np.linspace(-BELT,BELT,17))/np.pi
    return np.unique(np.r_[0.,1.,EPS,1-EPS,np.linspace(0.,1.,max(23,nr)),belt])


def meridian_six(t,phi):
    t,phi=np.broadcast_arrays(np.asarray(t,float),np.asarray(phi,float))
    r,z=rim(t)
    sn,cs=trig(t)
    zeros=np.zeros_like(t)
    radial=np.stack((np.cos(phi),np.sin(phi),zeros),axis=-1)
    azimuth=np.stack((-np.sin(phi),np.cos(phi),zeros),axis=-1)
    vertical=np.array([0.,0.,1.])
    vec=lambda h:h[...,None]
    n=vec(sn)*radial+vec(cs)*vertical
    tangent=vec(cs)*radial-vec(sn)*vertical
    km=meridian_curvature(sn,cs)
    return np.stack((vec(r)*radial+vec(z)*vertical,tangent,vec(r)*azimuth,
                     -vec(km)*n,vec(cs)*azimuth,-vec(r)*radial)),n


def seam_read(phi):
    rows=[]
    for t,sign in ((0.,1.),(1.,-1.)):
        side,n=meridian_six(t,phi)
        r,z=rim(t)
        er=np.column_stack((np.cos(phi),np.sin(phi),np.zeros(len(phi))))
        ep=np.column_stack((-np.sin(phi),np.cos(phi),np.zeros(len(phi))))
        vertical=np.array([0.,0.,1.])
        flat=np.stack((RIM*er+z*vertical,sign*er,RIM*ep,0*er,sign*ep,-RIM*er))
        rows.append(dict(side=side,flat=flat,normal=n,difference=side-flat,
                         radial_error=float(r-RIM),physical_arclength_coordinates=True))
    return rows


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
    u=meridian_nodes(nr)
    R,Z=rim(u,order);sn,cs=trig(u);bp=meridian_curvature(sn,cs)
    rings=np.concatenate((R[:,None,None]*np.broadcast_to(ray,(len(u),n,2)),
                           np.broadcast_to(Z[:,None,None],(len(u),n,1))),axis=-1)
    normals=np.concatenate((sn[:,None,None]*ray,
                           np.broadcast_to(cs[:,None,None],(len(u),n,1))),axis=-1)
    k=np.maximum(abs(bp),abs(sn/R))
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


def mixed_circles(X,N,tau,t,order):
    rr,zz=rim(t,order);sn,cs=trig(t)
    rr=np.r_[RB,rr];zz=np.r_[ZTOP,zz]
    mr=np.r_[0.,sn];mz=np.r_[1.,cs]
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
        each=[]
        for z in (f,g,fd,gd,ft,gt):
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
    dz=np.maximum(0.,P[active,2]-(ZTOP-2*STATIC_RADIUS-DROP))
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
                        circle_min>=-5e-12 and tau*curvature<=1 and not np.any(bad) and distances[iw]>=.3*D and held>=.2*D),
                continuous_spatial_certificate=False)
