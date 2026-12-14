"""Whole-latitude clocks and both remaining entries of the spindle return metric."""
import argparse
import json

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.ndimage import gaussian_filter
from scipy.integrate import cumulative_simpson

V0 = 1.025
S0 = np.arccos(-.157)


def smooth(u):
    z=np.clip(u,0,1)
    return z**3*(10-15*z+6*z*z)


def logmax(x,y,width=.0008):
    return (x+y+np.sqrt((x-y)**2+width**2))/2


def clocks(a,v,s):
    """Tangent angle on the upper half; full arclength parameter runs -pi..pi."""
    av=abs(v)
    # Near the hard latitudes this is a smooth majorant; it stays uniformly
    # away from pi/2 in the clamped polar extension where the circle is exact.
    cv=np.cos(np.minimum(av,V0))
    sinv=np.sin(np.minimum(np.sqrt(av*av+.001**2),V0))
    seam=np.arccos(np.clip((-.157+.29*sinv)/cv,-1,1))+.003
    b=a+(1-a)*smooth((av-V0-.025)/.32)
    seam=logmax(seam,b*(np.pi/2+.003))
    r=.208/cv
    front=seam/b
    q0=np.pi-front
    remaining=np.pi-seam
    scale=(b+r)*np.sin(q0)
    desired=(remaining+r*q0)/scale
    lo=q0; hi=np.pi/2+0*q0
    for _ in range(43):
        mid=(lo+hi)/2
        too_large=mid/np.sin(mid)>desired
        hi=np.where(too_large,mid,hi)
        lo=np.where(too_large,lo,mid)
    q=(lo+hi)/2
    rad=scale/np.sin(q)-r
    line=np.maximum(0,remaining+r*q0-scale*np.pi/2)
    turn=r*(q-q0)
    d=s-seam[...,None]
    ph0=np.pi/2+s/b[...,None]
    back=1.5*np.pi-(q0[...,None]+np.maximum(0,d)/r[...,None])
    cap=1.5*np.pi-q[...,None]+np.maximum(0,d-turn[...,None]-line[...,None])/rad[...,None]
    out=np.where(d<=0,ph0,np.where(d<turn[...,None],back,cap))
    return out,b,rad,r,cap


def main(args):
    ns,nv,nt=args.angles,args.latitude,args.poses
    # Include constant end-time intervals; regularization in time cannot
    # change the true initial circle or the endpoint spindle parameters.
    t=np.linspace(-.12,1.12,nt)
    a=(1-.34*smooth(t))[:,None]
    v=np.linspace(0,np.pi/2,nv)[None,:]
    s=np.linspace(0,np.pi,ns)
    ds=s[1]-s[0]; dv=v[0,1]-v[0,0]
    phase,b,rad,r,_=clocks(a,v,s)
    # A smooth odd periodic continuation of the front expression, identical
    # to s on a strict neighborhood of the largest hard longitude.
    e=1.736; trans=.14
    k=np.clip((s-e)/trans,0,1)
    primitive=trans*(k**6-3*k**5+2.5*k**4)+np.maximum(s-e-trans,0)
    front=s-np.pi*primitive/(np.pi-e-trans/2)
    invariant=np.pi/2+s+(1/b[...,None]-1)*front
    residual=phase-invariant
    # The angle residual is odd across s=0 and s=pi. Use an explicit full
    # period for those directions; v is even at zero and constant near poles.
    full=np.concatenate((residual,-residual[:,:, -2:0:-1]),axis=2)
    smoothed=gaussian_filter(full,(args.time_sigma,args.v_sigma,args.s_sigma),
                            mode=("nearest","reflect","wrap"),truncate=3.5)[:,:,:ns]
    # Reimpose the literal front at numerical quadrature resolution. The
    # abstract construction uses compact smooth mollification inside a fixed
    # positive seam margin; the sampled blend also regularizes the turn zone.
    sv=np.arccos(np.clip((-.157+.29*np.sin(np.minimum(v,V0)))/
                          np.cos(np.minimum(v,V0)),-1,1))
    ramp=smooth((s[None,None,:]-sv[...,None])/.045)
    phase=invariant+smoothed*ramp
    phase[:,:,0]=np.pi/2
    phase[:,:,-1]=1.5*np.pi
    # Normalize the sampled rectangle to the same exact initial circle and
    # to the polar full circle; neither region needs a correction.
    phase-=phase[0:1]-(np.pi/2+s)
    phase=np.where((v>1.445)[...,None],np.pi/2+s,phase)
    bump=smooth((s-1.82)/.15)*smooth((2.54-s)/.15)
    # A broad free angular window has a negative and well-conditioned
    # vertical-closure derivative. Bracket first and retain the sign check.
    def vertical(value):
        ph=phase+value[...,None]*bump
        return cumulative_simpson(np.sin(ph),x=s,axis=2,initial=0)[:,:,-1]
    lower=np.full(phase.shape[:2],-.40)
    upper=-lower
    f_lower=vertical(lower); f_upper=vertical(upper)
    if np.any(f_lower<=0) or np.any(f_upper>=0):
        raise ValueError(("vertical bracket",f_lower.min(),f_upper.max(),abs(vertical(0*lower)).max()))
    for _ in range(38):
        middle=(lower+upper)/2
        positive=vertical(middle)>0
        lower=np.where(positive,middle,lower)
        upper=np.where(positive,upper,middle)
    lam=(lower+upper)/2
    phase+=lam[...,None]*bump
    xp=b[...,None]+cumulative_simpson(np.cos(phase),x=s,axis=2,initial=0)
    yp=cumulative_simpson(np.sin(phase),x=s,axis=2,initial=0)
    cv=np.cos(v)[...,None]
    x=cv*xp; y=cv*yp
    def height(a,v):
        nodes,weights=leggauss(28)
        z=np.zeros(np.broadcast_shapes(a.shape,v.shape))
        for l,h in ((0.,1.05),(1.05,1.37),(1.37,np.pi/2)):
            end=np.clip(v-l,0,h-l)
            u=l+end[...,None]*(nodes+1)/2
            w=smooth((u-1.05)/.32)
            f=(1-w)*np.sqrt(np.maximum(0,1-a[...,None]**2*np.sin(u)**2))+w*np.cos(u)
            z+=end*(f@weights)/2
        return z

    z=height(a,v)
    z=np.broadcast_to(z[...,None],x.shape)
    pos=np.stack((x,y,z),axis=-1)
    xs=np.stack((np.cos(phase)*cv,np.sin(phase)*cv,np.zeros_like(x)),axis=-1)
    xv=np.gradient(pos,dv,axis=1,edge_order=2)
    xvv=np.gradient(xv,dv,axis=1,edge_order=2)
    xsv=np.gradient(xs,dv,axis=1,edge_order=2)
    xss=np.gradient(xs,ds,axis=2,edge_order=2)
    normals=np.cross(xs,xv)
    area=np.linalg.norm(normals,axis=-1)
    normals/=np.maximum(area,1e-14)[...,None]
    d=lambda p,q:np.sum(p*q,axis=-1)
    # Work in the orthonormal round material frame. Report polar round
    # neighborhoods from the limit, not from division by cos(pi/2).
    nz=v.ravel()<np.pi/2-2.05*dv
    c=cv[:,nz]
    uu=xs[:,nz]/c[...,None]; vv=xv[:,nz]; n=normals[:,nz]
    gs=np.stack((np.stack((d(uu,uu),d(uu,vv)),axis=-1),
                 np.stack((d(uu,vv),d(vv,vv)),axis=-1)),axis=-2)
    curvature=np.stack((np.stack((d(n,xss[:,nz])/(c*c),d(n,xsv[:,nz])/c),axis=-1),
                        np.stack((d(n,xsv[:,nz])/c,d(n,xvv[:,nz])),axis=-1)),axis=-2)
    inside=(t>=0)&(t<=1)
    anchors=np.unique(np.r_[0,np.flatnonzero(inside)[::max(1,nt//9)],nt-1])
    common=np.mean(gs[anchors],axis=0)
    chol=np.linalg.inv(np.linalg.cholesky(common))
    gdev=np.max(abs(np.linalg.eigvalsh(chol@gs@np.swapaxes(chol,-1,-2))-1),axis=-1)
    chk=np.linalg.inv(np.linalg.cholesky(gs))
    focus=.201*np.max(abs(np.linalg.eigvalsh(chk@curvature@np.swapaxes(chk,-1,-2))),axis=-1)
    planar=np.min(np.minimum(rad[:,v.ravel()<=V0],np.broadcast_to(r,b.shape)[:,v.ravel()<=V0])
                  *np.cos(v[:,v.ravel()<=V0]),axis=1)
    reports=[]
    for it in np.unique(np.r_[0,anchors,nt-1]):
        ik=np.unravel_index(np.argmax(focus[it]),focus[it].shape)
        im=np.unravel_index(np.argmax(gdev[it]),gdev[it].shape)
        ss=gs[it,:,:,0,0]
        rec=dict(t=float(t[it]),a=float(a[it,0]),raw_plane_radius=float(planar[it]),
                 max_clock_error=float(np.max(abs(ss-1))),
                 perpendicular_shear=float(np.max(abs(gs[it,:,:,0,1]))),
                 max_vv_spread=float(np.max(abs(gs[it,:,:,1,1]-1))),
                 peak_mean_tensor=float(gdev[it][im]),peak_focus_ratio=float(focus[it][ik]),
                 focus_at_v_s=[float(v.ravel()[nz][ik[0]]),float(s[ik[1]])],
                 tensor_at_v_s=[float(v.ravel()[nz][im[0]]),float(s[im[1]])],
                 closure_error=float(np.max(abs(yp[it,:,-1]))))
        reports.append(rec)
    print("LATITUDE_AUDIT",json.dumps(reports),flush=True)
    open("latitude-return-summary.json","w").write(json.dumps(dict(
        settings=vars(args),poses=reports,normalized_clock="cos(v)^2",
        initial_diameter=2.0,hard_half_chord=float(np.sin(S0)-.66*np.sin(S0/.66)),
        note="The planar radius is for the unsmoothed construction. The two remaining coefficients and 3D focal prices are sampled."),indent=2))


if __name__=="__main__":
    par=argparse.ArgumentParser()
    par.add_argument("--angles",type=int,default=289)
    par.add_argument("--latitude",type=int,default=63)
    par.add_argument("--poses",type=int,default=31)
    par.add_argument("--s-sigma",type=float,default=1.25)
    par.add_argument("--v-sigma",type=float,default=.55)
    par.add_argument("--time-sigma",type=float,default=.70)
    main(par.parse_args())
