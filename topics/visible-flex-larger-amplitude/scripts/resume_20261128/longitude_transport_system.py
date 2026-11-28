"""Two scalar metric equations on all true longitudinal circles with a free anchor."""
from functools import lru_cache
import numpy as np
from scipy.optimize import minimize
from scipy.spatial import cKDTree
import jax
jax.config.update("jax_enable_x64",True)
import jax.numpy as j
from jax import lax
import longitude_transport_fields as f

R=.03*2.20592


def grid(spec,phase,verify=False):
    a,b=spec["verify" if verify else "train"]
    shift=.731 if verify else .326
    x=(np.arange(a)+shift)*f.P/(2*a)
    v=(np.arange(b)+shift)*2*np.pi/b
    times=(0.,phase)
    marks=[0.,.07,.14,.20,.248,.448,f.P/2-.18,f.P/2]
    for t in times:
        sc=f.guide.ref.table(float(t),24)[1][:,2]
        marks+=sc[(sc>0.)&(sc<f.P/2)].tolist()
    return np.unique(np.r_[x,marks]),np.unique(np.r_[v,0.,np.pi/2,np.pi-.1,np.pi,np.pi+.1,3*np.pi/2])


def environment(spec,t):
    x,v=grid(spec,t)
    d=spec["angular_step"]
    v3=np.stack((v-d,v,v+d),axis=1)
    ar=f.words(v3.ravel(),float(t)).reshape(len(v),3,3,4)
    bd=f.bank(float(t),spec["nodes"])
    ini=f.bank(0.,spec["initial_turn_nodes"])
    world=f.guide.station(x,float(t))
    return x,v,tuple(j.asarray(y) for y in (x,v3,ar,*world,*bd,*ini))


def normalized(P,U,V,UU,UV,VV):
    dot=lambda x,y:j.sum(x*y,axis=-1)
    a,b,c=dot(U,U),dot(U,V),dot(V,V)
    cross=j.cross(U,V);norm=j.sqrt(dot(cross,cross)+1e-28);n=cross/norm[...,None]
    l,m,nn=dot(n,UU),dot(n,UV),dot(n,VV)
    det=j.maximum(norm**2,1e-28)
    trace=(c*l-2*b*m+a*nn)/det;gauss=(l*nn-m*m)/det
    curvature=.5*(j.sqrt(trace**2+1e-26)+j.sqrt(j.maximum(trace**2-4*gauss,1e-26)))
    return n,norm,curvature


@lru_cache(maxsize=32)
def functions(m,k,family,dv):
    axes=f.keys(m,k,family)
    line=f.kernels(m,k,family)[0]
    get=f.raw_factory(axes,family)
    def trans(x,v,c,z,ar):
        return get(x,v,c,z,v,ar)[0]
    dx=jax.jacfwd(trans,argnums=0);dd=jax.jacfwd(dx,argnums=0)
    spatial=jax.vmap(lambda x,v,c,z,ar:(trans(x,v,c,z,ar),dx(x,v,c,z,ar),
                     dd(x,v,c,z,ar)),in_axes=(0,None,None,None,None))
    def pack(raw,env):
        z=raw.reshape(len(axes),3)*j.asarray(f.free(axes))
        x,v3,ar,center,tan,nor,kap,ks,theta,*tables=env
        bd=tuple(tables[:4]);ini=tuple(tables[4:]);up=j.array([0.,0.,1.])
        def single(inp):
            v,source=inp
            info=line(v,z,v,source,bd)
            hh,g,gx=f.split_info(info,bd[0].shape[0]);c,beta,res,slope=hh
            tr,tx,txx=spatial(x,v,c,z,source)
            xx,zz=tr.T
            jac=1.+kap*xx
            p=center+xx[:,None]*nor+zz[:,None]*up
            px=jac[:,None]*tan+tx[:,0,None]*nor+tx[:,1,None]*up
            pxx=(ks*xx+2*kap*tx[:,0])[:,None]*tan+(txx[:,0]-kap*jac)[:,None]*nor+txx[:,1,None]*up
            add,addx,_=f.primitives(x,bd[0],g,gx,j)
            length=x+f.A*j.cos(v)*theta+add
            speed=1+f.A*j.cos(v)*kap+addx
            target=length-beta
            si=f.inverse_initial(target,v,ini)
            theta0=f.quintu(si,ini[0],ini[3],ini[1],ini[2])
            return p,px,pxx,length,speed,theta0,beta,res,slope,jac
        def per_v(inp):
            vv,aa=inp
            vals=lax.map(jax.checkpoint(single),(vv,aa))
            p,px,pxx,ell,num,theta0,beta,res,slope,jac=vals
            pv=(p[2]-p[0])/(2*dv)
            pxv=(px[2]-px[0])/(2*dv)
            pvv=(p[2]-2*p[1]+p[0])/dv**2
            length_v=(ell[2]-ell[0])/(2*dv)
            bv=(beta[2]-beta[0])/(2*dv)
            g=-f.A*j.sin(vv[1])*theta0[1]+bv-length_v
            actual=j.sqrt(j.sum(px[1]**2,axis=-1)+1e-28)
            norm,area,curvature=normalized(p[1],px[1],pv,pxx[1],pxv,pvv)
            srel=actual/num[1]
            tangent=j.sum(px[1]*pv,axis=-1)/actual+actual*g/num[1]
            crossrel=area/(actual*f.A)
            d=tangent/f.A
            eq1=srel*srel-1.;eq2=srel*d;eq3=d*d+crossrel*crossrel-1.
            gram=.5*(j.abs(eq1+eq3)+j.sqrt((eq1-eq3)**2+4*eq2**2+1e-28))
            measures=j.stack((gram,d,crossrel-1.,eq1,eq2,eq3,curvature,
                         j.broadcast_to(res[1],actual.shape),j.broadcast_to(slope[1],actual.shape),
                         num[1],jac[1],area),axis=-1)
            return p[1],norm,measures
        return lax.map(jax.checkpoint(per_v),(v3,ar))
    return pack,jax.jit(pack)


@lru_cache(maxsize=32)
def objective(m,k,family,dv,weights):
    pack=functions(m,k,family,dv)[0]
    def loss(raw,env,nb):
        pts,n,vals=pack(raw,env)
        p=pts.reshape(-1,3);normal=n.reshape(-1,3)
        full=j.concatenate((p,p*j.array([1.,-1.,-1.])),axis=0)
        gap=full[nb]-p[:,None]
        dsq=j.sum(gap*gap,axis=-1)
        balls=2*R*j.abs(j.sum(gap*normal[:,None],axis=-1))/j.maximum(dsq,1e-20)
        balls=j.where(dsq<1e-22,2.,balls)
        gram,d,ortho,ss,sv,vv,kp,res,slope,speed,jac,area=j.moveaxis(vals,-1,0)
        wg,wd,wj,wk,wb=weights
        mean=j.mean
        return (wg*(mean(ss**2+2*sv**2+vv**2)+.20*j.sqrt(mean(gram**4)+1e-24))
                +wd*mean(d**2)+wj*mean(ortho**2)+wk*mean(j.maximum(R*kp-.92,0)**2)
                +wb*mean(j.maximum(balls-1,0)**2)+15*mean(res**2)
                +5*mean(j.maximum(.30-speed,0)**2+j.maximum(.30-jac,0)**2)
                +2*mean(j.maximum(.15-slope,0)**2)+.00008*mean(raw**2))
    return jax.jit(jax.value_and_grad(loss))


def partners(pts,x,v,n):
    p=pts.reshape(-1,3)
    full=np.r_[p,p*np.array([1.,-1.,-1.])]
    ss,vv=np.meshgrid(x,v)
    a=ss.ravel();b=vv.ravel();aa=np.r_[a,-a];bb=np.r_[b,-b]
    inds=cKDTree(full).query(p,k=min(n+4,len(full)))[1];out=[]
    for i,row in enumerate(inds):
        ds=np.abs((aa[row]-a[i]+f.P/2)%f.P-f.P/2)
        dv=np.abs((bb[row]-b[i]+np.pi)%(2*np.pi)-np.pi)
        lr=row[(ds>2e-12)|(dv>2e-12)].tolist()
        if not lr:raise FloatingPointError("no distinct material partners")
        out.append((lr+[lr[-1]]*n)[:n])
    return np.asarray(out,np.int32)


def train(words,spec,t,family,amplitude,weights,report):
    m,k=spec["s_modes"],spec["v_modes"];axes=f.keys(m,k,family)
    x,v,env=environment(spec,t)
    fr=f.free(axes).ravel()
    limits=np.tile(np.array([.075,.075,.20]),len(axes))
    bd=[(-a,a) if on else (0.,0.) for a,on in zip(limits,fr)]
    fn=objective(m,k,family,spec["angular_step"],tuple(weights))
    model=functions(m,k,family,spec["angular_step"])[1]
    hist=[]
    for block in range(2):
        initial=words.ravel()
        pts=np.asarray(model(j.asarray(initial),env)[0]);pairs=j.asarray(partners(pts,x,v,spec["neighbors"]))
        def val(z):
            y,g=fn(j.asarray(z),env,pairs);g=np.asarray(g)
            if not np.isfinite(float(y)) or not np.all(np.isfinite(g)):
                delta=z-initial
                return 1e10+np.dot(delta,delta),2*delta
            return float(y),g
        start=val(initial)[0]
        if start>=1e10:raise FloatingPointError("nonfinite true root/position at start")
        sol=minimize(val,initial,method="L-BFGS-B",jac=True,bounds=bd,
            options={"maxiter":spec["iterations"],"gtol":2e-8,"ftol":1e-14,"maxls":14,"maxcor":9})
        words=sol.x.reshape(len(axes),3)
        h={"block":block,"nit":int(sol.nit),"nfev":int(sol.nfev),"initial":start,
           "final":float(sol.fun),"message":str(sol.message)}
        hist.append(h);report(h)
    return words,hist


def metric_rows(words,spec,t,family,amplitude):
    s,v=grid(spec,t,True)
    ss,vv=np.meshgrid(s,v);J,extra=f.actual(ss,vv,t,words,spec,family,True)
    p,fs,fv,fss,fsv,fvv=np.moveaxis(J,-2,0)
    kk=f.guide.station(s,0.)[3]
    lam=1+f.A*kk[None,:]*np.cos(v)[:,None]
    U=fs/lam[...,None];V=fv/f.A
    dot=lambda a,b:np.sum(a*b,axis=-1)
    E,F,G=dot(U,U),dot(U,V),dot(V,V)
    gram=.5*(np.abs(E+G-2)+np.sqrt((E-G)**2+4*F**2))
    cross=np.cross(U,V);area=np.linalg.norm(cross,axis=-1)
    normal=cross/np.maximum(area,1e-15)[...,None]
    l=dot(fss,normal)/lam**2;m=dot(fsv,normal)/(lam*f.A);n=dot(fvv,normal)/f.A**2
    det=np.maximum(area**2,1e-20);tr=(G*l-2*F*m+E*n)/det
    cur=.5*(np.abs(tr)+np.sqrt(np.maximum(tr**2-4*(l*n-m*m)/det,0.)))
    nb=partners(p,s,v,spec["neighbors"]);flat=p.reshape(-1,3)
    full=np.r_[flat,flat*np.array([1.,-1.,-1.])]
    gap=full[nb]-flat[:,None,:]
    sq=np.sum(gap**2,axis=-1)
    ball=2*R*np.abs(np.sum(gap*normal.reshape(-1,3)[:,None,:],axis=-1))/np.maximum(sq,1e-20)
    ball=np.where(sq<1e-22,2.,ball).max(axis=1).reshape(ss.shape)
    values=dict(gram=gram,ss=E-1,sv=F,vv=G-1,d=extra["material_d"],j=extra["material_j"],
                curvature=cur,normal_ball=ball,area=area,root=extra["C_equation"],
                inverse=extra["transport_residual"],slope=extra["C_slope"],
                speed_defect=extra["true_speed_minus_numerical"],speed=extra["signed_transport_speed"],radius=extra["centerline_radius"],height=extra["guide_height"],
                normal_cosine=extra["guide_normal_cosine"])
    independent=f.independent_length(v,t,words,spec,family)
    for i,key in enumerate(("independent_length","independent_slope","independent_J","independent_speed")):
        values[key]=np.broadcast_to(independent[:,i,None],ss.shape)
    result={}
    for key,a in values.items():
        if not np.all(np.isfinite(a)):raise FloatingPointError("nonfinite actual "+key)
        idx=(np.argmin(a) if key in ("area","slope","speed","normal_cosine","independent_slope","independent_J","independent_speed") else np.argmax(np.abs(a)))
        result[key]=[float(a.flat[idx]),float(t),float(ss.flat[idx]),float(vv.flat[idx])]
    return result
