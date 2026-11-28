"""Position, SO(3) frame and zero-safe signed PDE on the entire R805 material half."""
from functools import lru_cache
import numpy as np
from scipy.optimize import minimize
from scipy.spatial import cKDTree
import jax
jax.config.update("jax_enable_x64",True)
import jax.numpy as j
import halfturn_darboux_fields as f


R=.03*2.20592
A=f.A


def dot(x,y):
    return j.sum(x*y,axis=-1)


def seed_frames(jet):
    p,fs,fv,fss,fsv,fvv=np.moveaxis(jet,-2,0)
    d=lambda x,y:np.sum(x*y,axis=-1,keepdims=True)
    length=lambda x:np.maximum(np.linalg.norm(x,axis=-1,keepdims=True),1e-14)
    w=fs/length(fs)
    z=fv-d(fv,w)*w
    t=z/length(z)
    def derivatives(dx,dy):
        dw=(dx-w*d(w,dx))/length(fs)
        dz=dy-(d(dy,w)+d(fv,dw))*w-d(fv,w)*dw
        dt=(dz-t*d(t,dz))/length(z)
        return dw,dt
    ws,ts=derivatives(fss,fsv)
    wv,tv=derivatives(fsv,fvv)
    normal=np.cross(w,t)
    hb=np.concatenate((d(tv,normal),d(wv,normal),d(ws,normal)),axis=-1)
    return np.stack((w,t,ws,ts,wv,tv),axis=-2),hb


def grid(spec,t,verify):
    n,m=spec["verify" if verify else "train"]
    shift=.717 if verify else .313
    s=(np.arange(n)+shift)*f.P/(2*n)
    v=(np.arange(m)+shift)*2*np.pi/m
    near=np.array([.0,.07,.14,.248,.27,.42,.67,1.5])
    marks=[0.,.248,f.P/2]
    for phase in (0.,t):
        idx=f.ref.table(float(phase),24)[1][:,2]
        marks.extend(idx[(idx>0.)&(idx<f.P/2)].tolist())
    s=np.unique(np.r_[s,near,marks,f.P/2-near])
    # Include the maximal signed end-torsion labels, not just circle quadrants.
    c=np.arcsin(.375)
    v=np.unique(np.r_[v,0.,c,np.pi/2,np.pi-c,np.pi-.10,np.pi,np.pi+.10,
                       np.pi+c,3*np.pi/2,2*np.pi-c])
    ss,vv=np.meshgrid(s,v,indexing="ij")
    return ss.ravel(),vv.ravel()


def data(spec,t,family,amplitude,verify=False):
    s,v=grid(spec,t,verify)
    ds,dv=spec["stencil"]
    axes=f.keys(spec["s_modes"],spec["v_modes"],family)
    shifts=((0.,0.),(ds,0.),(-ds,0.),(0.,dv),(0.,-dv))
    bases=[];frames=[];fields=[]
    for us,uv in shifts:
        jj=f.seed(s+us,v+uv,t,amplitude)
        if us==uv==0.:center=jj
        ff,hh=seed_frames(jj)
        frames.append(ff);fields.append(hh)
        bases.append(f.basis(s+us,v+uv,axes)[:,:3,:])
    # Only central physical two-jets are differentiated for curvature.
    full=f.basis(s,v,axes)
    us,rev=np.unique(s,return_inverse=True)
    kap=f.frame_words(0.,us.astype("<f8").tobytes())[3][rev]
    lam=1.+A*kap*np.cos(v)
    lv=-A*kap*np.sin(v)
    lvv=-A*kap*np.cos(v)
    arrays=(center,full,np.stack(bases),np.stack(frames),np.stack(fields),
            lam,lv,lvv,f.freedoms(axes,family))
    return s,v,tuple(j.asarray(z) for z in arrays)


def cayley(r,x):
    first=j.cross(r,x)
    return x+2*(first+j.cross(r,first))/(1+dot(r,r))[...,None]


def rotated_frame(r,rs,rv,reference):
    w,t,ws,ts,wv,tv=j.moveaxis(reference,-2,0)
    ww,wws=jax.jvp(cayley,(r,w),(rs,ws))
    tt,tts=jax.jvp(cayley,(r,t),(rs,ts))
    wwv=jax.jvp(cayley,(r,w),(rv,wv))[1]
    ttv=jax.jvp(cayley,(r,t),(rv,tv))[1]
    nn=j.cross(ww,tt)
    sig=j.stack((dot(ttv,nn),dot(wwv,nn),dot(wws,nn)),axis=-1)
    return (ww,tt,nn,wws,tts,wwv,ttv),sig


def measures(raw,inputs,pairs,family,ds,dv):
    ref,physmat,mat,frames,signed,lam,lv,lvv,mask=inputs
    words=raw.reshape(mask.shape)*mask
    jets=ref+j.einsum("ndk,kc->ndc",physmat,words[:,:3])
    p,fs,fv,fss,fsv,fvv=j.moveaxis(jets,-2,0)
    angular=j.einsum("zndk,kc->zndc",mat,words[:,3:6])
    (w,t,normal,ws,ts,wv,tv),der=rotated_frame(angular[:,:,0],angular[:,:,1],angular[:,:,2],frames)
    if family=="derived-frame":
        sig=der
    else:
        sig=signed+j.einsum("znk,kc->znc",mat[:,:,0],words[:,6:9])
    h,b,e=j.moveaxis(sig[0],-1,0)
    c=lv/A;d=lam*b/A
    cs=(sig[1]-sig[2])/(2*ds)
    cv=(sig[3]-sig[4])/(2*dv)
    gauss=A*h*e-lam*b*b+lvv
    codh=A*cs[:,0]-lam*cv[:,1]-2*lv*b
    codb=A*cs[:,1]-A*cv[:,2]+lv*h
    gc=j.stack((gauss,codh,codb),axis=-1)
    col=lambda a:a[:,None]
    conn=j.stack((wv[0]-col(b)*normal[0],tv[0]-col(h)*normal[0],
                  A*(ws[0]+col(c)*t[0]-col(e)*normal[0]),
                  A*(ts[0]-col(c)*w[0]-col(d)*normal[0])),axis=1)
    u=fs/lam[:,None];z=fv/A
    recon=j.stack((u-w[0],z-t[0]),axis=1)
    E,F,G=dot(u,u),dot(u,z),dot(z,z)
    gram=.5*(j.abs(E+G-2)+j.sqrt((E-G)**2+4*F*F+1e-36))
    normal_phys=j.cross(u,z)
    area=j.sqrt(dot(normal_phys,normal_phys)+1e-30)
    normal_phys=normal_phys/area[:,None]
    l=dot(fss,normal_phys)/lam**2
    m=dot(fsv,normal_phys)/(lam*A)
    n=dot(fvv,normal_phys)/A**2
    det=j.maximum(area**2,1e-20)
    tr=(G*l-2*F*m+E*n)/det
    kd=(l*n-m*m)/det
    kp=.5*(j.sqrt(tr**2+1e-28)+j.sqrt(j.maximum(tr**2-4*kd,1e-28)))
    expanded=j.concatenate((p,p*j.asarray(f.Q)),axis=0)
    gap=expanded[pairs]-p[:,None,:]
    balls=2*R*j.abs(j.sum(gap*normal_phys[:,None,:],axis=-1))/j.maximum(j.sum(gap**2,axis=-1),1e-20)
    balls=j.where(j.sum(gap**2,axis=-1)<1e-24,2.,balls)
    return (gram,j.max(j.abs(recon),axis=(1,2)),j.max(j.abs(conn),axis=(1,2)),
            gauss,codh,codb,area,kp,j.max(balls,axis=1)),(recon,conn,gc,E,F,G,balls,words)


@lru_cache(maxsize=64)
def make_cost(family,ds,dv,weights):
    def objective(raw,inp,nb):
        vals,draw=measures(raw,inp,nb,family,ds,dv)
        gram,re,co,gu,cdh,cdb,area,kp,ball=vals
        recon,conn,gc,E,F,G,balls,words=draw
        peak=lambda z:j.sqrt(j.mean(z**4)+1e-28)
        wg,wr,wf,wp,wk,wb=weights
        err=(wg*(j.mean((E-1)**2+2*F**2+(G-1)**2)+.18*peak(gram))
             +wr*j.mean(recon**2)+wf*j.mean(conn**2)+wp*j.mean(gc**2)
             +wk*j.mean(j.maximum(R*kp-.92,0)**2)
             +wb*j.mean(j.maximum(balls-1,0)**2)+5*j.mean(j.maximum(.65-area,0)**2)
             +.00008*j.mean(words**2))
        return err
    return jax.jit(jax.value_and_grad(objective))


def active_neighbors(points,count,s,v):
    # Include opposite longitudinal half: Q takes (s,v) to (-s,-v).
    # material addresses and normals must follow the same duplicated field.
    # Training also uses separately the reflected source normals via symmetry.
    expanded=np.r_[points,points*f.Q]
    ids=cKDTree(expanded).query(points,k=min(len(expanded),count+3))[1]
    es=np.r_[s,-s];ev=np.r_[v,-v]
    out=[]
    for row,indices in enumerate(ids):
        su=np.abs((es[indices]-s[row]+f.P/2)%f.P-f.P/2)
        vu=np.abs((ev[indices]-v[row]+np.pi)%(2*np.pi)-np.pi)
        kept=indices[(su>2e-12)|(vu>2e-12)].tolist()
        if not kept:raise ValueError("no distinct finite neighbor")
        out.append((kept+[kept[-1]]*count)[:count])
    return np.array(out,dtype=np.int32)


def training_pairs(p,n,s,v):
    # Reflection indices are left intact in the associated full position array.
    return active_neighbors(p,n,s,v)


def train(words,spec,t,family,amplitude,weights,report):
    ss,vv,inp=data(spec,t,family,amplitude)
    ds,dv=spec["stencil"]
    fn=make_cost(family,ds,dv,tuple(weights))
    shape=words.shape
    hist=[]
    limits=np.array([.15,.15,.15,.45,.45,.45,1.2,1.2,3.])
    active=np.asarray(inp[-1],bool)
    for block in range(2):
        p=np.asarray(inp[0][:,0]+j.einsum("nk,kc->nc",inp[1][:,0],j.asarray(words[:,:3]*active[:,:3])))
        pairs=j.asarray(training_pairs(p,spec["neighbors"],ss,vv))
        initial=words.ravel().copy()
        def objective(z):
            val,grad=fn(j.asarray(z),inp,pairs)
            g=np.asarray(grad)
            if not np.isfinite(float(val)) or not np.all(np.isfinite(g)):
                delta=z-initial
                return 1e10+np.dot(delta,delta),2.*delta
            return float(val),g
        bounds=[(-a,a) if on else (0.,0.) for a,on in zip(np.tile(limits,shape[0]),active.ravel())]
        start=objective(initial)[0]
        if start>=1e10:raise FloatingPointError("nonfinite initial Darboux evaluation")
        opt=minimize(objective,initial,method="L-BFGS-B",jac=True,bounds=bounds,
                     options={"maxiter":spec["iterations"],"maxcor":9,"maxls":14,
                              "gtol":2e-8,"ftol":1e-14})
        words=opt.x.reshape(shape)
        h={"block":block,"nit":int(opt.nit),"nfev":int(opt.nfev),"initial":start,
           "value":float(opt.fun),"message":str(opt.message)}
        hist.append(h);report(h)
    return words,hist


@lru_cache(maxsize=32)
def verification(family,ds,dv):
    return jax.jit(lambda z,inp,pairs:measures(z,inp,pairs,family,ds,dv)[0])


def metric_rows(words,spec,t,family,amplitude):
    s,v,inp=data(spec,t,family,amplitude,True)
    z=np.asarray(inp[0][:,0]+j.einsum("nk,kc->nc",inp[1][:,0],j.asarray(words[:,:3]*inp[-1][:,:3])))
    nb=training_pairs(z,spec["neighbors"],s,v)
    values=verification(family,*spec["stencil"])(j.asarray(words.ravel()),inp,j.asarray(nb))
    names=("gram","position_frame","frame_equations","gauss","codazzi_h","codazzi_b",
           "area","curvature","normal_ball")
    result={}
    for key,series in zip(names,values):
        a=np.asarray(series)
        if not np.all(np.isfinite(a)):raise FloatingPointError("nonfinite "+key)
        index=np.argmin(a) if key=="area" else np.argmax(np.abs(a))
        result[key]=[float(a[index]),float(t),float(s[index]),float(v[index])]
    return result
