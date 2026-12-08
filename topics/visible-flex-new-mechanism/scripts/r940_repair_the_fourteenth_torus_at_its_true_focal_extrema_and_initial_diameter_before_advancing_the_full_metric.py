"""Geometry-first repair of the returned fourteenth torus, with full six jets."""
import json
import time
import numpy as np
from scipy.optimize import minimize
from scipy.spatial import ConvexHull
from scipy.spatial.distance import cdist


def smooth(x):
    x=np.clip(x,0.,1.)
    return x**3*(10+x*(-15+6*x))


class Cap:
    def __init__(self,current,parent,end,restore_amount,growth,width):
        self.current=current;self.parent=parent;self.end=end
        self.restore_amount=restore_amount;self.growth=growth;self.width=width
        self.growth_width=.035*end

    def six(self,t,x):
        q=float(smooth(t/self.width))
        W=self.current.six(t,x)
        if self.restore_amount and q<1:
            W+=self.restore_amount*(1-q)*(self.parent.six(t,x)-W)
        return W*(1+self.growth*float(smooth(t/self.growth_width)))


def focal(W):
    T=W[...,1:3,:]
    Z=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(-1,-2)))
    n=np.cross(T[...,0,:],T[...,1,:]);n/=np.linalg.norm(n,axis=-1)[...,None]
    h=np.einsum('...jd,...d->...j',W[...,3:,:],n)[...,[0,1,1,2]].reshape(*n.shape[:-1],2,2)
    return 1/np.max(abs(np.linalg.eigvalsh(Z@h@Z.swapaxes(-1,-2))),axis=-1)


def focal_rows(W):
    rows=[];labels=[]
    for x in W:
        r=focal(x);i=np.argmin(r);rows.append(float(r[i]));labels.append(int(i))
    return np.array(rows),np.array(labels)


def diameter(shape,P,x):
    hull=ConvexHull(P).vertices
    station=[]
    for i in range(0,len(hull),80):
        u=hull[i:i+80];D=cdist(P[u],P[hull])
        a,b=np.unravel_index(D.argmax(),D.shape);station.append((float(D[a,b]),int(u[a]),int(hull[b])))
    sample,_,_=max(station)
    refined=[];seen=[]
    for v,i,j in sorted(station,reverse=True):
        if v<sample-.025:break
        uv=x[[i,j]]
        if any(min(np.linalg.norm(uv-ot),np.linalg.norm(uv-ot[::-1]))<.04 for ot in seen):continue
        seen.append(uv)
        def obj(z):
            w=shape.six(0.,z.reshape(2,2)%1);d=w[0,0]-w[1,0]
            return -float(d@d),np.r_[-2*w[0,1:3]@d,2*w[1,1:3]@d]
        z=uv.ravel();bounds=[(a-.034,a+.034) for a in z]
        fit=minimize(obj,z,method='L-BFGS-B',jac=True,bounds=bounds,
            options={'ftol':5e-15,'gtol':2e-10,'maxiter':55})
        refined.append([float(np.sqrt(max(0,-fit.fun))),*fit.x.tolist()])
        if len(seen)>=3:break
    return max(sample,max(v[0] for v in refined)),dict(sample=sample,refined=refined)


def initial_focal(shape,W,x):
    values=focal(W);selected=[];results=[]
    for i in np.argsort(values):
        if any(np.linalg.norm(np.minimum(abs(x[i]-u),1-abs(x[i]-u)))<.04 for u in selected):continue
        selected.append(x[i])
        def obj(z):return float(focal(shape.six(0.,z[None]%1))[0])
        u=x[i];dv=np.diag([.0019,.0025])
        fit=minimize(obj,u,method='Nelder-Mead',bounds=[(a-.032,a+.032) for a in u],
            options={'initial_simplex':np.vstack([u,u+dv]),'maxiter':78,'xatol':2e-7,'fatol':3e-10})
        results.append([float(fit.fun),*fit.x.tolist()])
        if len(selected)==3:break
    return sorted(results)


def local_extrema(shape,x,t,r,ix,number=5):
    starts=[]
    for i in np.argsort(r):
        if any(abs(int(i)-j)<3 and np.linalg.norm(x[ix[i]]-x[ix[j]])<.09 for j in starts):continue
        starts.append(int(i))
        if len(starts)==number:break
    out=[];end=float(t[-1])
    for j in starts:
        z=np.r_[t[j],x[ix[j]]]
        def cost(z):
            return float(focal(shape.six(float(np.clip(z[0],0,end)),z[None,1:]%1))[0])
        off=np.diag([end*.003,.0019,.0025])
        sim=np.vstack([z,z+(off if z[0]<end-1e-8 else np.diag([-end*.003,.0019,.0025]))])
        opt=minimize(cost,z,method='Nelder-Mead',
            bounds=[(max(0,z[0]-.04*end),min(end,z[0]+.04*end)),(z[1]-.026,z[1]+.026),(z[2]-.04,z[2]+.04)],
            options={'initial_simplex':sim,'maxiter':85,'xatol':2e-7,'fatol':3e-10})
        out.append([float(opt.fun),*opt.x.tolist(),int(opt.nfev)])
    return sorted(out)


def run(scene,parent,H,old,chart,END,MARK,support,weights,price):
    start=time.monotonic(); gx=chart.grid(159,67)
    times=np.unique(np.r_[np.linspace(0,END,95),np.arange(48)/80])
    W=old.sample(scene,gx,times);r,ix=focal_rows(W)
    oldD,oldFeet=diameter(scene,W[0,:,0],gx);base_local=local_extrema(scene,gx,times,r,ix)
    observed=dict(diameter=oldD,diameter_witnesses=oldFeet,grid_r=float(r.min()),grid_time=float(times[r.argmin()]),
        grid_material=gx[ix[r.argmin()]].tolist(),local=base_local,initial_focal=float(r[0]))
    print('ORIGINAL ACTIVE FOCAL',observed,flush=True)
    # Initial restoration acts only in this specified short actual time window.
    # On the rest of the movie the complete three physical updates are retained.
    width=.13*END;v=smooth(times/width);grow=smooth(times/(.035*END));starts=np.where(v<1)[0]
    diff=old.sample(parent,gx,times[starts])-W[starts]
    probe=(chart.grid(69,31)+[.271/69,.417/31])%1
    test_times=np.unique(np.r_[np.linspace(0,END,45),times[r.argmin()]])
    zz=np.linalg.inv(np.linalg.cholesky(H(probe)))
    def metric(shape):
        T=zz[None]@old.sample(shape,probe,test_times)[:,:,1:3]
        e=np.linalg.eigvalsh(T@T.swapaxes(-1,-2))
        return float(abs(e-1).max())
    before=metric(scene)
    # One appended sign-independent phase scale may increase all true reached
    # radii. Every tested initial diameter comes from its own restored shape.
    tries=[];good=[]
    for a in (0.,.22,.45,.70,1.,1.2):
        work=W.copy()
        work[starts]+=a*(1-v[starts,None,None,None])*diff
        rad,ind=focal_rows(work)
        base_shape=Cap(scene,parent,END,a,0,width)
        d0,ab=diameter(base_shape,work[0,:,0],gx)
        initial=initial_focal(base_shape,work[0],gx)
        room=min(rad[0],initial[0][0])-.1*d0
        if room<=0:
            tries.append(dict(restore=a,blocked_initial=float(room),initial_extrema=initial));continue
        reserve=min(.00018,.65*room);need=.1*d0+reserve
        gamma=max(0.,float(np.max((need/rad[1:]-1)/grow[1:])))
        if gamma>.025:
            tries.append(dict(restore=a,blocked_growth=gamma));continue
        raw=Cap(scene,parent,END,a,gamma,width)
        rg=rad*(1+gamma*grow)
        extrem=local_extrema(raw,gx,times,rg,ind)
        for radius,t,uu,vv,_ in extrem:
            vq=float(smooth(t/raw.growth_width))
            if vq<1e-12 and radius<.1*d0+min(.00012,.7*reserve):
                gamma=np.inf;break
            if vq>1e-12:
                r0=radius/(1+float(raw.growth)*vq)
                gamma=max(gamma,(need/r0-1)/vq)
        if not np.isfinite(gamma) or gamma>.025:
            tries.append(dict(restore=a,blocked_locals=extrem));continue
        gamma=max(0.,gamma)+.000015
        cand=Cap(scene,parent,END,a,gamma,width)
        m=metric(cand)
        rec=dict(restore=a,growth=gamma,initial_diameter=d0,diameter_witnesses=ab,initial_focal_extrema=initial,requested_reserve=reserve,metric=m,local_before_scale=extrem)
        tries.append(rec)
        score=abs(gamma)+.0023*a+.1*max(0.,m-before)
        good.append((score,cand,rec))
    fallback=None
    for _,cand,rec in sorted(good,key=lambda x:x[0]):
        a=cand.restore_amount;gamma=cand.growth
        work=W.copy();work[starts]+=a*(1-v[starts,None,None,None])*diff
        work*=1+gamma*grow[:,None,None,None]
        mark=old.sample(cand,MARK,[0,END])
        geom=old.true_geo(work,mark)
        rad,ind=focal_rows(work);loc=local_extrema(cand,gx,times,rad,ind)
        d0=geom['diameters'][0]
        # Inspect shifted material near the prior contacts. A second whole
        # time/space mesh has independent sample ordinates in both variables.
        tx=np.unique(np.r_[np.linspace(0,END,99),times[r.argmin()],times[rad.argmin()]])
        fx=(chart.grid(163,69)+[.313/163,.267/69])%1
        independent=old.sample(cand,fx,tx)
        g2=old.true_geo(independent,mark);r2,j2=focal_rows(independent)
        loc2=local_extrema(cand,fx,tx,r2,j2)
        D=max(d0,g2['diameters'][0],rec['initial_diameter'])
        margin=min(rec['initial_focal_extrema'][0][0],geom['focal'],*geom['radii'],g2['focal'],*g2['radii'],loc[0][0],loc2[0][0])-.1*D
        witness=old.sample(cand,support,[0,END])[:,:,0]
        fullprice=float(price(witness[0],witness[1],weights,True)[0])
        rec.update(whole_O3_support=fullprice,focal_extrema=loc,shifted_focal_extrema=loc2,geometry=geom,shifted_geometry=g2,margin=margin)
        print('ACTUAL REPAIR',a,gamma,margin,flush=True)
        if margin>0 and fullprice>.3*D and (fallback is None or margin>fallback[0]):fallback=(margin,cand,rec)
        if margin>.000035 and fullprice>.3*D+.003:
            return cand,dict(original=observed,initial_metric=before,accepted=rec,attempts=tries,elapsed=time.monotonic()-start),True
    if fallback is not None:
        _,cand,rec=fallback
        return cand,dict(original=observed,initial_metric=before,accepted=rec,attempts=tries,elapsed=time.monotonic()-start),True
    return scene,dict(original=observed,initial_metric=before,accepted=None,attempts=tries,elapsed=time.monotonic()-start),False
