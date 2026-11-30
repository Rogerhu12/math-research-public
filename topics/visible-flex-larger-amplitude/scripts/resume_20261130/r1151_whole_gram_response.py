"""Physical full-Gram whitening and source-specific training addresses for Run 142."""
import numpy as np
from math import pi
from r1151_thick_dwell_sphere import A,S,RC,ANGLE,HALF_PI,World as Donor


def phases(n):
    return np.linspace(0., HALF_PI, int(n))


def addresses(w,c,t,nr,nq):
    x=np.linspace(0.,1.,int(nr))
    b=np.asarray(w.chart_breaks(c,t))
    x=np.r_[x,b,(b[:-1]+b[1:])*.5]
    if c%2==1:
        centres=(w.model(0.).center,w.model(float(t)).center)
        sign=1 if c%4==1 else -1
        for a in centres:
            v=(a+RC*ANGLE*np.array([-4.,-1.5,-.75,-.4,0.,.4,.75,1.5,4.]))/S
            x=np.r_[x,v if sign==1 else 1.-v]
        x=np.r_[x,.5]
    x=np.unique(np.clip(x,0.,1.))
    # Regular polar charts are observed separately. Omit only the singular
    # chart address; nearby points and both physical Cartesian pole jets remain.
    if c==0: x=x[x>0.]
    if c==4: x=x[x<1.]
    q=np.arange(int(nq))*(2.*pi/int(nq))
    return np.meshgrid(x,q,indexing="ij")


def whiten(j0,j):
    x0,v0=j0[...,1,:],j0[...,2,:]
    a=np.linalg.norm(x0,axis=-1)
    if np.any(a<=0.): raise ArithmeticError("zero initial x tangent")
    projection=np.sum(x0*v0,axis=-1)/a**2
    g=np.linalg.norm(v0-projection[...,None]*x0,axis=-1)
    if np.any(g<=0.): raise ArithmeticError("zero initial angle transverse length")
    x=j[...,1,:]/a[...,None]
    y=(j[...,2,:]-projection[...,None]*j[...,1,:])/g[...,None]
    return x,y,a,projection,g


def eig(u,v,w):
    half=.5*(u+w)
    gap=np.hypot(.5*(u-w),v)
    return half-gap,half+gap


def geometry(j0,j,second=True):
    x,y,a,p,g=whiten(j0,j)
    u=np.sum(x*x,axis=-1)-1.
    v=np.sum(x*y,axis=-1)
    z=np.sum(y*y,axis=-1)-1.
    lo,hi=eig(u,v,z)
    res={"operator":np.maximum(np.abs(lo),np.abs(hi)),
         "meridian":np.abs(u),"mixed":np.abs(v),"hoop":np.abs(z),
         "lambda_min":lo,"lambda_max":hi,
         "area_ratio":np.linalg.norm(np.cross(x,y),axis=-1)}
    if second:
        dx,dq=j[...,1,:],j[...,2,:]
        cross=np.cross(dx,dq)
        nlen=np.linalg.norm(cross,axis=-1)
        if np.any(nlen==0.): raise ArithmeticError("degenerate physical tangent plane")
        n=cross/nlen[...,None]
        xx=np.sum(dx*dx,axis=-1)
        beta=np.sum(dx*dq,axis=-1)/xx
        yy=nlen**2/xx
        ii=np.sum(n*j[...,3,:],axis=-1)
        ij=np.sum(n*j[...,4,:],axis=-1)
        jj=np.sum(n*j[...,5,:],axis=-1)
        low,high=eig(ii/xx,(ij-beta*ii)/nlen,(jj-2.*beta*ij+beta**2*ii)/yy)
        res.update({"principal":np.maximum(np.abs(low),np.abs(high)),
                    "gauss":low*high})
    return res


def point(c,x,q,t):
    return {"chart":int(c),"x":float(x),"q":float(q),"alpha":float(t)}


def update(table,k,value,address,minimum=False):
    if not np.isfinite(value): raise ArithmeticError("nonfinite "+k)
    if k not in table or ((value<table[k]["value"]) if minimum else (value>table[k]["value"])):
        table[k]={"value":float(value),"at":address}


def scan(w,target,ts,nr,nq,*,second=False,collect=0,keep_sections=False):
    maxima={}
    secs={}
    hits=[]
    count=0
    for t in ts:
        for c in range(5):
            x,q=addresses(w,c,t,nr,nq)
            j0=target.read(c,x,q,0.)
            j=w.read(c,x,q,t) if second else w.tangents(c,x,q,t)
            vals=geometry(j0,j,second)
            count+=x.size
            for k,v in vals.items():
                minimum=k in ("lambda_min","area_ratio","gauss")
                i=int(np.argmin(v) if minimum else np.argmax(v))
                loc=point(c,x.flat[i],q.flat[i],t)
                update(maxima,k,v.flat[i],loc,minimum)
                if keep_sections:
                    update(secs.setdefault(str(c),{}),k,v.flat[i],loc,minimum)
            if collect and c not in (0,4) and t!=0.:
                a=vals["operator"].ravel()
                # Cover distinct meridional stations as well as global hot rows.
                best_q=np.argmax(vals["operator"],axis=1)
                ids=np.ravel_multi_index((np.arange(x.shape[0]),best_q),x.shape)
                ids=ids[np.argsort(a[ids])[-collect:]]
                top=np.argsort(a)[-collect:]
                ambient=np.linspace(0,x.size-1,collect,dtype=int)
                for i in np.unique(np.r_[ids,top,ambient]):
                    hits.append((float(a[i]),int(c),float(x.flat[i]),float(q.flat[i]),float(t)))
        for c in (0,4):
            j0=target.pole(c,0.)
            j=w.pole(c,t)
            for k,val in geometry(j0,j,True).items():
                if not second and k in ("principal","gauss"): continue
                loc=dict(point(c,0. if c==0 else 1.,0.,t),coordinates="polar Cartesian")
                update(maxima,k,float(val),loc,k in ("lambda_min","area_ratio","gauss"))
    return {"samples_in_regular_charts":count,"phases":len(ts),"extrema":maxima,
            "chart_extrema":secs},hits


def selected(hits,n):
    if len(hits)<=n: return hits
    # Retain actual radial and angular locations. Every chart/phase group supplies
    # its genuine largest row before selecting the remaining global and spread rows.
    grouped={}
    for h in hits:
        k=(h[1],h[-1])
        if k not in grouped or grouped[k][0]<h[0]:
            grouped[k]=h
    winners=set(grouped.values())
    unique=sorted(set(hits)-winners,reverse=True)
    extra=max(0,n-len(winners))
    high=int(extra*.72)
    result=list(winners)+unique[:high]
    tail=unique[high:]
    if tail and len(result)<n:
        result.extend(tail[i] for i in np.linspace(0,len(tail)-1,n-len(result),dtype=int))
    return sorted(result,key=lambda it:(it[-1],it[1],it[2],it[3]))


def directional_rows(w,target,hits):
    from itertools import groupby
    rows=[]; values=[]; spectral=[]; signed=[]
    for (t,c), group in groupby(hits,lambda h:(h[-1],h[1])):
        gh=list(group)
        xx=np.array([r[2] for r in gh]); qq=np.array([r[3] for r in gh])
        j=w.tangents(c,xx,qq,t); jo=target.read(c,xx,qq,0.)
        x,y,a,p,g=whiten(jo,j)
        dc=w.columns(c,xx,qq,t)
        dx=dc[:,1,:,:]/a[:,None,None]
        dy=(dc[:,2,:,:]-p[:,None,None]*dc[:,1,:,:])/g[:,None,None]
        raw=np.stack((np.sum(x*x,axis=-1)-1.,np.sum(x*y,axis=-1),
                      np.sum(y*y,axis=-1)-1.),axis=1)
        rr=np.stack((2.*np.einsum('ij,ijk->ik',x,dx),
                     np.einsum('ij,ijk->ik',y,dx)+np.einsum('ij,ijk->ik',x,dy),
                     2.*np.einsum('ij,ijk->ik',y,dy)),axis=1)
        theta=.5*np.arctan2(2.*raw[:,1],raw[:,0]-raw[:,2])
        for u,v in [(np.cos(theta),np.sin(theta)),(-np.sin(theta),np.cos(theta))]:
            spectral.append(u[:,None]**2*rr[:,0,:]+(2.*u*v)[:,None]*rr[:,1,:]+v[:,None]**2*rr[:,2,:])
            signed.append(u*u*raw[:,0]+2.*u*v*raw[:,1]+v*v*raw[:,2])
        rows.append(rr.reshape(-1,w.plan.n)); values.append(raw.ravel())
    return np.vstack(rows),np.concatenate(values),np.vstack(spectral),np.concatenate(signed)


def ordered_probe(w,t,nx=5,nq=12):
    ps=[]; ns=[]; addresses_=[]
    qs=np.arange(nq)*2.*pi/nq
    for c in range(5):
        u=np.linspace(.08,.92,nx)
        x,q=np.meshgrid(u,qs,indexing="ij")
        j=w.read(c,x,q,float(t))
        cr=np.cross(j[...,1,:],j[...,2,:])
        nm=cr/np.linalg.norm(cr,axis=-1,keepdims=True)
        ps.append(j[...,0,:].reshape(-1,3))
        ns.append(nm.reshape(-1,3))
        addresses_.extend((c,float(v),float(a)) for v,a in zip(x.flat,q.flat))
    p=np.vstack(ps); n=np.vstack(ns)
    peak=(-1.,0,0,0.)
    for k in range(0,len(p),96):
        d=p[None,:,:]-p[k:k+96,None,:]
        d2=np.einsum('ijk,ijk->ij',d,d)
        dot=np.einsum('ijk,ik->ij',d,n[k:k+96])
        with np.errstate(divide="ignore",invalid="ignore"):
            val=np.where(d2>0,2.*dot/d2,0.)
        i,j=np.unravel_index(np.argmax(np.abs(val)),val.shape)
        if abs(val[i,j])>peak[0]: peak=(abs(val[i,j]),k+i,j,val[i,j])
    return {"inverse_normal_chord":float(peak[0]),"signed_value":float(peak[3]),
            "phase":float(t),"from":addresses_[peak[1]],"to":addresses_[peak[2]],
            "ordered_distinct_count":len(p)*(len(p)-1)}
