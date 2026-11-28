"""Same-point shape objective and independent closed-torus diagnostics."""
from functools import lru_cache
import numpy as np
from scipy.optimize import minimize
from scipy.spatial import cKDTree
import jax
import jax.numpy as j
import bent_wide_track_torus_fields as fld

A=fld.A
RADIUS=.03*2.206


def grid(n,m,shift):
    s=fld.PER*(np.arange(n)+shift)/n
    extra=np.array([.0,.125,.248,.27,.32,.44,.65,1.35,1.61,1.95,
                    fld.PER/2-.18,fld.PER/2-.08,fld.PER/2])
    s=np.unique(np.r_[s,extra,fld.PER-extra[1:]])
    s=s[s<fld.PER]
    v=np.unique(np.r_[2*np.pi*(np.arange(m)+shift)/m,0.,np.pi/2,np.pi,np.pi+.1,np.pi-.1,3*np.pi/2])
    return s,v


def arranged(n,m,phase,shift,ds):
    s,v=grid(n,m,shift)
    fr=np.concatenate([fld.frames(s+i*ds,phase) for i in [-1,0,1]],axis=0)
    k=fld.frames(s,0.)[:,-2]
    metric=1+A*k[:,None]*np.cos(v)[None,:]
    return s,v,fr,metric


def neighbors(points,count):
    pts=points.reshape(-1,3)
    _,nb=cKDTree(pts).query(pts,k=min(count+1,len(pts)))
    return nb[:,1:]


@lru_cache(maxsize=64)
def objective(family,ns,nv,pan,q,ds,dv,weights):
    pos=fld.model(family,ns,nv,pan,q,"position")
    wg,wk,wb,wa,wp,wr=weights
    def calc(raw,frame,v,metric,pairs):
        coeff=raw.reshape(-1,3)
        allv=j.concatenate([v-dv,v,v+dv])
        z=pos(frame,allv,coeff).reshape(3,-1,3,v.shape[0],3)
        p=z[1,:,1]
        fs=(z[2,:,1]-z[0,:,1])/(2*ds)
        fv=(z[1,:,2]-z[1,:,0])/(2*dv)
        fss=(z[2,:,1]-2*p+z[0,:,1])/(ds*ds)
        fvv=(z[1,:,2]-2*p+z[1,:,0])/(dv*dv)
        fsv=(z[2,:,2]-z[2,:,0]-z[0,:,2]+z[0,:,0])/(4*ds*dv)
        U=fs/metric[...,None];V=fv/A
        dot=lambda x,y:j.sum(x*y,axis=-1)
        E,F,G=dot(U,U),dot(U,V),dot(V,V)
        det=j.maximum(E*G-F*F,1e-12)
        normal=j.cross(U,V)/j.sqrt(det)[...,None]
        h=(dot(normal,fss)/metric**2,dot(normal,fsv)/(metric*A),dot(normal,fvv)/A**2)
        trace=(G*h[0]-2*F*h[1]+E*h[2])/det
        gauss=(h[0]*h[2]-h[1]**2)/det
        kp=.5*(j.sqrt(trace**2+1e-14)+j.sqrt(j.maximum(trace**2-4*gauss,1e-14)))
        gr=j.stack((E-1,F,F,G-1),axis=-1)
        shared=j.mean(gr**2)+.20*(j.mean(gr**4)+1e-20)**.5
        area=j.maximum(.68-j.sqrt(det),0)
        flat=p.reshape(-1,3);norm=normal.reshape(-1,3)
        d=flat[pairs]-flat[:,None,:]
        length=j.sum(d*d,axis=-1)
        pairing=j.abs(j.sum(d*norm[:,None,:],axis=-1))
        balls=j.maximum(2*RADIUS*pairing/j.maximum(length,1e-15)-1,0)
        # Squared signed binormal residual with a regularized cross-product norm.
        cross=j.cross(fv,fvv);mag=j.sqrt(dot(cross,cross)+1e-20)
        bn=U+cross/mag[...,None]
        return (wg*shared+wk*j.mean(j.maximum(RADIUS*kp-.90,0)**2)+
                wb*j.mean(balls**2)+wa*j.mean(area**2)+wp*j.mean(bn**2)+
                wr*j.mean(coeff**2)),(j.max(j.abs(gr)),j.max(kp),j.max(balls))
    return jax.jit(jax.value_and_grad(calc,has_aux=True))


def train(x,phase,family,spec,weights,nit,report):
    ns,nv=spec['s_modes'],spec['v_modes']
    n,m=spec['train']
    ds,dv=spec['steps']
    pan,q=spec['panels'],spec['quad']
    s,v,frame,metric=arranged(n,m,phase,.37,ds)
    fn=objective(family,ns,nv,pan,q,ds,dv,tuple(weights))
    pos=fld.compiled(family,ns,nv,pan,q,"position")
    initial=x.copy();actual=[]
    for block in range(2):
        z=np.asarray(pos(j.array(fld.frames(s,phase)),j.array(v),j.array(x)))
        pairs=neighbors(z,spec['neighbors'])
        active=j.array(pairs)
        def value(xx):
            (f,aux),grad=fn(j.array(xx),j.array(frame),j.array(v),j.array(metric),active)
            if not np.isfinite(float(f)) or not np.all(np.isfinite(np.asarray(grad))):
                # A failed numerical root is an invalid trial. Its return points
                # to this block's last finite start; no other family is substituted.
                dx=xx-start
                return 1.e8+1.e5*np.dot(dx,dx),2.e5*dx
            return float(f),np.asarray(grad,float)
        start=x.ravel().copy()
        initial_cost=value(start)[0]
        if initial_cost>=1e8:raise FloatingPointError('no finite initial shape/length solve')
        scale=np.array([1/(1+.55*i+.8*k) for i,k,sc,vc in fld.keys(ns,nv)])
        extent=spec['box']*scale.repeat(3)
        bounds=[(min(a,-b),max(a,b)) for a,b in zip(start,extent)]
        sol=minimize(value,start,jac=True,method='L-BFGS-B',bounds=bounds,
              options={'maxiter':nit,'ftol':1e-13,'gtol':2e-8,'maxls':14,'maxcor':9})
        x=sol.x.reshape(-1,3)
        actual.append(dict(block=block,nit=int(sol.nit),nfev=int(sol.nfev),initial=initial_cost,
                           final=float(sol.fun),message=str(sol.message)))
        report(actual[-1])
    return x,actual


def metrics(s,v,t,x,family,spec):
    n,m=spec['s_modes'],spec['v_modes']
    raw=fld.eval_jet(s[:,None],v[None,:],t,x,family,n,m,spec['panels'],spec['quad'])
    f,fs,fv,fss,fsv,fvv=np.moveaxis(raw,-2,0)
    lam=1+A*fld.frames(s,0.)[:,-2,None]*np.cos(v)[None,:]
    u=fs/lam[...,None];z=fv/A
    dot=lambda p,q:np.sum(p*q,axis=-1)
    e,b,g=dot(u,u),dot(u,z),dot(z,z)
    gram=.5*(np.abs(e+g-2)+np.sqrt((e-g)**2+4*b*b))
    norm=np.cross(u,z);ar=np.linalg.norm(norm,axis=-1)
    nrm=norm/np.maximum(ar,1e-14)[...,None]
    l=dot(nrm,fss)/lam**2;mm=dot(nrm,fsv)/(lam*A);nn=dot(nrm,fvv)/A**2
    tr=(g*l-2*b*mm+e*nn)/np.maximum(ar**2,1e-18)
    det=(l*nn-mm*mm)/np.maximum(ar**2,1e-18)
    curvature=.5*(np.abs(tr)+np.sqrt(np.maximum(tr*tr-4*det,0.)))
    cross=np.cross(fv,fvv);cn=np.linalg.norm(cross,axis=-1)
    binerr=np.linalg.norm(u+cross/np.maximum(cn,1e-13)[...,None],axis=-1)
    def ext(val,maximum=True):
        i,k=np.unravel_index((np.argmax if maximum else np.argmin)(val),val.shape)
        return [float(val[i,k]),float(t),float(s[i]),float(v[k])]
    gr=ext(gram)
    if family=="length-locked":
        rootfn=fld.compiled(family,n,m,spec['panels'],spec['quad'],"roots")
        rv=np.asarray(rootfn(j.array(fld.frames(s,t)),j.array(v),j.array(x)))
        length_error=float(np.max(np.abs(rv[...,0])))
        inverse_error=float(np.max(np.abs(rv[...,1])))
        min_bracket=float(np.min(rv[...,2]))
    else:
        length_error=inverse_error=min_bracket=0.
    return {'gram':gr,'length_root_max':length_error,'inverse_root_max':inverse_error,'inverse_panel_min':min_bracket,'ss':ext(np.abs(e-1)),'sv':ext(np.abs(b)),'vv':ext(np.abs(g-1)),
            'curvature':ext(curvature),'area':ext(ar,False),'binormal':ext(binerr),
            'meridian_curvature_numerator':ext(cn,False),'min_world_x':float(np.min(f[...,0]))}
