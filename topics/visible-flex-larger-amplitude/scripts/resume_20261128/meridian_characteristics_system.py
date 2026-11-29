"""Constrained scalar characteristic shooting with independent physical two-jet measurements."""
from hashlib import sha256
import numpy as np
from scipy.spatial import cKDTree
import meridian_characteristics_fields as f

R=.03*2.20592
SMALL=("area","flow","J","radical","radius")


def grid(spec,t,verify=False):
    ns,nv=spec["verify" if verify else "train"]
    sh=.731 if verify else .326
    x=(np.arange(ns)+sh)*f.P/(2*ns)
    marks=[0.,.07,.14,.20,.248,.408,.50,.575,.65,f.P/2-.18,f.P/2]
    for p in (0.,float(t)):
        sc=f.guide.ref.table(p,24)[1][:,2]
        marks+=sc[(sc>0)&(sc<f.P/2)].tolist()
    v=(np.arange(nv)+sh)*2*np.pi/nv
    return np.unique(np.r_[x,marks]),np.unique(np.r_[v,0.,np.pi/2,np.pi-.1,np.pi,np.pi+.1,3*np.pi/2])


def partners(p,s,v,n):
    q=p.reshape(-1,3)
    full=np.r_[q,q*np.array([1.,-1.,-1.])]
    x,y=np.meshgrid(s,v)
    a=x.ravel();b=y.ravel();aa=np.r_[a,-a];bb=np.r_[b,-b]
    inds=cKDTree(full).query(q,k=min(n+5,len(full)))[1];out=[]
    for i,row in enumerate(inds):
        ds=np.abs((aa[row]-a[i]+f.P/2)%f.P-f.P/2)
        dv=np.abs((bb[row]-b[i]+np.pi)%(2*np.pi)-np.pi)
        valid=row[(ds>1e-11)|(dv>1e-11)].tolist()
        if not valid:raise FloatingPointError("no distinct material partner")
        out.append((valid+[valid[-1]]*n)[:n])
    return np.asarray(out,int)


def measurement(J,extra,s,v,pairs):
    pos,fs,fv,fss,fsv,fvv=np.moveaxis(J,-2,0)
    lam=1+f.A*f.initial_k(s)[None,:]*np.cos(v)[:,None]
    U=fs/lam[...,None];V=fv/f.A
    dot=lambda p,q:np.sum(p*q,axis=-1)
    E,F,G=dot(U,U),dot(U,V),dot(V,V)
    gram=.5*(np.abs(E+G-2)+np.sqrt((E-G)**2+4*F**2))
    c=np.cross(U,V);area=np.linalg.norm(c,axis=-1)
    normal=c/np.maximum(area,1e-16)[...,None]
    l=dot(fss,normal)/lam**2;m=dot(fsv,normal)/(lam*f.A);n=dot(fvv,normal)/f.A**2
    det=np.maximum(area**2,1e-24)
    tr=(G*l-2*F*m+E*n)/det
    cur=(np.abs(tr)+np.sqrt(np.maximum(tr*tr-4*(l*n-m*m)/det,0.)))/2
    q=pos.reshape(-1,3);allq=np.r_[q,q*np.array([1.,-1.,-1.])]
    delta=allq[pairs]-q[:,None,:];dist=dot(delta,delta)
    ratio=2*R*np.abs(dot(delta,normal.reshape(-1,3)[:,None,:]))/np.maximum(dist,1e-24)
    ball=np.where(dist<1e-22,2.,ratio).max(axis=1).reshape(area.shape)
    return dict(gram=gram,ss=E-1,sv=F,vv=G-1,area=area,curvature=cur,normal_ball=ball,**extra)


def residual(z,spec,t,family,s,v,ss,vv,pairs,weights):
    field=f.Field(z,spec,family,float(t),False)
    J,e=field.physical(ss,vv,False,True)
    if pairs is None:pairs=partners(J[...,0,:],s,v,spec["neighbors"])
    d=measurement(J,e,s,v,pairs)
    wg,ws,wt,wk,wb=np.sqrt(weights)
    rows=[wg*d["ss"],wg*2**.5*d["sv"],wg*d["vv"],ws*d["scalar"],
          wt*d["p_compat"]/f.A,wk*np.maximum(R*d["curvature"]-.92,0.),
          wb*np.maximum(d["normal_ball"]-1.,0.),4*np.maximum(.3-d["flow"],0.),
          4*np.maximum(.3-d["J"],0.),12*d["raw_witness"]/f.A]
    n=np.prod(ss.shape)**.5
    r=np.r_[np.concatenate([q.ravel() for q in rows])/n,
            .20*wg*np.max(d["gram"]),.15*wk*np.max(np.maximum(R*d["curvature"]-1,0)),
            .15*wb*np.max(np.maximum(d["normal_ball"]-1,0)),.01*z.ravel()]
    if not np.all(np.isfinite(r)):raise FloatingPointError("nonfinite actual training residual")
    return r,pairs


def train(z,spec,t,family,amplitude,weights,report):
    s,v=grid(spec,t);ss,vv=np.meshgrid(s,v)
    axes=f.keys(spec["s_modes"],spec["v_modes"],family)
    mask=f.free(axes);dim=z.shape
    width=np.array([.012,.080,.110])
    freq=np.array([(1.+.25*i+.5*h)**-2 for i,h,*_ in axes])[:,None]
    limits=width*np.ones(dim);direction_scale=width*freq*mask
    rng=np.random.default_rng(int.from_bytes(sha256((family+str(t)+str(dim)).encode()).digest()[:8],"big"))
    hist=[];z=z.copy()
    def attempt(w,pairs):
        try:return residual(w,spec,t,family,s,v,ss,vv,pairs,weights)[0]
        except (ValueError,ArithmeticError,FloatingPointError,np.linalg.LinAlgError):return None
    for block in range(2):
        r,nb=residual(z,spec,t,family,s,v,ss,vv,None,weights)
        value=float(r@r);start=value;accepted=0;evals=1;rejected=0
        memory=[];counter=0
        for it in range(spec["iterations"]):
            # Distinct dense and low-mode directions all move one physical field.
            # The small least-squares space retains recent secants between updates.
            q=rng.normal(size=dim)*direction_scale
            if it%4==0:q[:,1:]=0.
            if it%4==1:q[:,0]=0.
            size=spec["secant_scale"]
            dz=np.clip(z+size*q,-limits,limits)-z
            if not np.any(dz):continue
            rz=attempt(z+dz,nb);evals+=1
            if rz is None:
                dz=-.3*dz;rz=attempt(z+dz,nb);evals+=1
            if rz is None:
                rejected+=1;continue
            memory.append((dz.ravel()/size,(rz-r)/size))
            memory=memory[-spec["secant_memory"]:]
            AA=np.column_stack([p[1] for p in memory]);DD=np.column_stack([p[0] for p in memory])
            jt=AA.T@AA;damp=1e-7+1e-4*np.trace(jt)/len(jt)
            step=-(DD@np.linalg.solve(jt+damp*np.eye(len(jt)),AA.T@r)).reshape(dim)
            scale=np.max(np.abs(step)/(width+.00001))
            step/=max(1.,scale/.25)
            for factor in (1.,.25,.0625):
                candidate=np.clip(z+factor*step,-limits,limits)*mask
                new=attempt(candidate,nb);evals+=1
                if new is not None and float(new@new)<value:
                    z=candidate;r=new;value=float(r@r);accepted+=1;counter+=1
                    if counter==3:memory=[];counter=0
                    break
        item={"block":block,"nit":spec["iterations"],"nfev":evals,"initial":start,
              "final":value,"accepted":accepted,"inadmissible_directions":rejected}
        hist.append(item);report(item)
    return z,hist


def metric_rows(z,spec,t,family,amplitude):
    s,v=grid(spec,t,True);ss,vv=np.meshgrid(s,v)
    J,d=f.actual(ss,vv,t,z,spec,family,True)
    nb=partners(J[...,0,:],s,v,spec["neighbors"])
    vals=measurement(J,d,s,v,nb)
    # Independent coarser integration of the original characteristics over the
    # whole u interval, compared at the same material labels and physical phase.
    alt=f.Field(z,spec,family,float(t),False)
    alternate=alt.physical(ss,vv,True)
    vals["ode_position_disagreement"]=np.linalg.norm(J[...,0,:]-alternate[...,0,:],axis=-1)
    result={}
    for key,words in vals.items():
        a=np.asarray(words)
        if not np.all(np.isfinite(a)):raise FloatingPointError("nonfinite "+key)
        idx=np.argmin(a) if key in SMALL else np.argmax(np.abs(a))
        result[key]=[float(a.flat[idx]),float(t),float(ss.flat[idx]),float(vv.flat[idx])]
    return result
