#!/usr/bin/env python3
"""R862 target-metric Darboux transfer around both actual periods of the shoulder/cap atlas."""
import numpy as np
from scipy.spatial.transform import Rotation
from r862_true_caps_and_both_concave_port_fans import EY
from r859_r862_true_unit_meridian_and_spatial_moments import norm,unit,scaled


def frame(t,v):
    t=unit(t);n=unit(np.cross(t,v));return np.stack((t,np.cross(n,t),n),axis=-1)


def form(sf):
    v=sf.node;normal=unit(np.cross(v[:,:,1],v[:,:,2]))
    return np.einsum('swjk,swk->swj',v[:,:,3:],normal)


def advance(omega,velocity,steps):
    # Parallel middle Lie steps with actual nonuniform material increments and translations.
    count,lanes,_=omega.shape
    R=np.broadcast_to(np.eye(3),(lanes,3,3)).copy();p=np.zeros((lanes,3))
    for i,h in enumerate(steps):
        half=Rotation.from_rotvec(.5*h*omega[i]).as_matrix()
        q=R@half;p+=h*(q@velocity[i,:, :,None])[...,0];R=q@half
    return R,p


def relative(a,x,b,y):
    at=a.swapaxes(-1,-2)
    return at@b,(at@(y-x)[...,None])[...,0]


def invert(z):
    r,p=z;rr=r.swapaxes(-1,-2);return rr,-(rr@p[...,None])[...,0]


def compose(a,b):
    r,p=a;k,q=b;return r@k,p+(r@q[...,None])[...,0]


def transfers(sf):
    g=sf.g;paths=sf.p;H=form(sf);l,m,n=np.moveaxis(H,-1,0)
    def avg(a):return (a[:-1]+a[1:])*.5
    ds=np.diff(np.r_[g.s,g.P]);dw=np.diff(g.w)
    o=np.stack((m,-l/sf.U,-sf.Uw),axis=-1);u=np.stack((sf.U,0*sf.U,0*sf.U),axis=-1)
    o=avg(np.concatenate((o,o[:1]),axis=0));u=avg(np.concatenate((u,u[:1]),axis=0))
    ra,pa=advance(o,u,ds)
    wrot=np.stack((n,-m/sf.U,0*n),axis=-1).swapaxes(0,1);vel=np.zeros_like(wrot);vel[...,1]=1.
    rw,pw=advance(avg(wrot),avg(vel),dw)
    ends=[];sites=[]
    for id,sg in enumerate((-1,1)):
        r=g.sq+g.qd*g.sj;f=sf.cap.field(r[:,0],r[:,2],sg)
        U=1-g.sk*g.qd;edge=sf.node[:,0 if sg<0 else -1]
        e1=scaled(U*g.st[:,0],f[:,1])+scaled(U*g.st[:,2],f[:,2])
        e2=sg*(scaled(g.sj[:,0],f[:,1])+scaled(g.sj[:,2],f[:,2]))
        rr=frame(e1,e2);ends.append((rr,f[:,0]))
        acc=paths.rim[id][2]
        sites.append(np.stack((norm(edge[:,0]-f[:,0]),norm(edge[:,1]-e1),norm(edge[:,2]-e2),
            norm(edge[:,5]-acc),np.linalg.norm(frame(edge[:,1],edge[:,2])-rr,axis=(-1,-2))),axis=1))
    target=relative(ends[0][0],ends[0][1],ends[1][0],ends[1][1])
    top=np.flatnonzero(g.sq[:,2]>=0)
    mirror=(g.P-g.s[top])%g.P;delta=abs(g.s[:,None]-mirror[None,:]);bot=np.argmin(np.minimum(delta,g.P-delta),axis=0)
    # Positive and negative cap segments are true flat isometries; their exact SE3 transports are
    # the physical frame/position differences at the two ends of each original vertical cap segment.
    def capedge(i,start,end):
        r,p=ends[i];return relative(r[start],p[start],r[end],p[end])
    z=compose((rw[top],pw[top]),capedge(1,top,bot))
    z=compose(z,invert((rw[bot],pw[bot])));rt,pt=compose(z,capedge(0,bot,top))
    a=np.stack(sites,axis=1);e=np.stack((np.linalg.norm(rw-target[0],axis=(-1,-2)),norm(pw-target[1])),axis=-1)
    return dict(angular_rotation=ra-np.eye(3),angular_translation=pa,transverse_rotation=rt-np.eye(3),
        transverse_translation=pt,radial_transfer_error=e,both_ends=a,upper_s=g.s[top])


def peak(v):
    return float(np.max(np.abs(v))) if np.size(v) else 0.


def summary(rec):
    a=rec['both_ends'];e=rec['radial_transfer_error']
    return {'angular_period_rotation':peak(np.linalg.norm(rec['angular_rotation'],axis=(-1,-2))),
        'angular_period_translation':peak(norm(rec['angular_translation'])),
        'true_cap_transverse_period_rotation':peak(np.linalg.norm(rec['transverse_rotation'],axis=(-1,-2))),
        'true_cap_transverse_period_translation':peak(norm(rec['transverse_translation'])),
        'radial_metric_end_rotation':peak(e[:,0]),'radial_metric_end_position':peak(e[:,1]),
        'two_rim_position':peak(a[...,0]),'two_rim_angular_first':peak(a[...,1]),'two_rim_radial_first':peak(a[...,2]),
        'two_rim_radial_second':peak(a[...,3]),'two_rim_frame':peak(a[...,4])}
