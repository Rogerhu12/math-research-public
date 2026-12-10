"""Invert the homogeneous support of the complete rolling cap along actual spatial rays."""
from scipy.special import betainc
from r940_invert_actual_spatial_rays_on_the_compact_smooth_maximum_cap_and_measure_the_complete_registered_metric import (
    unit,frame,target,finite_diam,Curve,Mouth,ConvexJoin,TAU,dot,step,stepd,cKDTree,Path,np,sys,json,hashlib)

def positions(shape,n):
    # Homogeneous support gradients on the whole sphere, including below the physical mouth.
    # Extra lower hemisphere values are only used to bracket the minimizer. The final normal must be in the real Gauss disk.
    r=shape.r;phi=np.arctan2(n[:,1],n[:,0])-r.phase
    beta=np.arcsin(np.clip(n[:,2],-1,1));surf=shape.curve
    vals=n@shape.centers.T;D=np.array(shape.donor[1:]);O=np.array([0.,0.,shape.donor[0]])
    denom=np.linalg.norm(n*D,axis=1);Y=O+n*D**2/denom[:,None]
    sample=np.c_[vals,dot(Y,n)];mx=sample.max(axis=1);wts=np.exp((sample-mx[:,None])/shape.temp)
    mass=wts.sum(axis=1);wts/=mass[:,None];soft=mx+shape.temp*np.log(mass)
    mean=wts[:,:-1]@shape.centers+wts[:,-1,None]*Y
    GB=mean+(soft-dot(mean,n))[:,None]*n+shape.shift*(np.array([0,0,1.])+shape.threshold*n)
    HB=soft+shape.shift*(n[:,2]+shape.threshold)
    rows,jj=np.where((vals>=np.roll(vals,1,axis=1))&(vals>np.roll(vals,-1,axis=1)))
    if len(np.unique(rows))!=len(n):raise ValueError("missing local maximum")
    s=shape.samples[jj].copy();nn=n[rows]
    for _ in range(6):
        _,_,_,_,y,yp,ypp,_=surf.data(s)
        s-=np.clip(dot(yp,nn)/np.minimum(-1e-12,dot(ypp,nn)),-.012,.012)
    y=surf.data(s)[4];v=dot(y,nn);peak=np.full(len(n),-np.inf);np.maximum.at(peak,rows,v)
    best=np.zeros(len(n),int);ix=np.flatnonzero(v==peak[rows]);best[rows[ix]]=ix
    diff=peak-HB;t=np.clip((diff/shape.delta+1)/2,0,1);frac=step(t);theta=abs(diff)
    loc=abs(diff)<shape.delta
    theta[loc]=-diff[loc]+4*shape.delta*(t[loc]*frac[loc]-.5*betainc(7,6,t[loc]))
    X=frac[:,None]*y[best]+(1-frac)[:,None]*GB+(surf.B+(theta-diff*(2*frac-1))/2)[:,None]*n
    B=r.lat(phi);w=(beta-B)/(np.pi/2-B);mask=(w>0)&(w<.67)
    if np.any(mask):
        p=phi[mask];w=w[mask];b=beta[mask];base=B[mask];d=shape.cuspdelta;c=r.c(p);cs=r.c(p,1)
        v=1.5*np.sqrt(d)*(np.sqrt(w*(w+d))-d*np.arcsinh(np.sqrt(w/d)))
        vp=1.5*np.sqrt(d*w/(w+d));tt=(w-.15)/.52
        v1=vp*(1-step(tt))-v*stepd(tt)/.52;v*=1-step(tt)
        nn,E,M=frame(p,b,r.phase);ell=np.pi/2-base
        X[mask]+=(c*v)[:,None]*nn+(cs*v+c*v1*(w-1)*r.lat(p,1)/ell)[:,None]*E/np.cos(b)[:,None]+(c*v1/ell)[:,None]*M
    return X

def ray_newton(shape,ds,guess):
    n=guess.copy();out=np.arange(len(n));d=ds.copy()
    bestnorm=n.copy();besterr=np.full(len(n),np.inf)
    for iteration in range(34):
        if not len(n):break
        p=np.arctan2(n[:,1],n[:,0])-shape.r.phase;b=np.arcsin(np.clip(n[:,2],-1,1))
        n,E,M=frame(p,b,shape.r.phase)
        X,Q=shape.anchors(p,b);den=dot(n,d);h=dot(n,X);rad=h/den
        err=np.linalg.norm(unit(X)-d,axis=1)
        impr=err<besterr[out];besterr[out[impr]]=err[impr];bestnorm[out[impr]]=n[impr]
        need=err>3e-10
        if not np.any(need):break
        n=n[need];d=d[need];out=out[need];Q=Q[need];X=X[need];E=E[need];M=M[need];rad=rad[need];err=err[need]
        rr=rad[:,None]*d-X;a,b,c=Q.T;det=a*c-b*b
        v=dot(rr,E);w=dot(rr,M);dv=(c*v-b*w)/det;dw=(a*w-b*v)/det
        direction=dv[:,None]*E+dw[:,None]*M
        rate=np.minimum(1.,.18/np.maximum(1e-20,np.linalg.norm(direction,axis=1)))
        un=np.arange(len(n));nextn=n.copy();ok=np.zeros(len(n),bool)
        for _ in range(16):
            if not len(un):break
            trial=unit(n[un]+rate[un,None]*direction[un])
            tp=np.arctan2(trial[:,1],trial[:,0])-shape.r.phase;tb=np.arcsin(np.clip(trial[:,2],-1,1))
            valid=(tb>shape.r.lat(tp)+1e-13)&(tb<np.pi/2-1e-9)
            xx=positions(shape,trial);den2=dot(trial,d[un]);newrad=dot(trial,xx)/den2
            newerr=np.linalg.norm(unit(xx)-d[un],axis=1)
            descent=(newrad<rad[un]-1e-13)|(newerr<err[un]*(1-1e-5))
            good=valid&(den2>.02)&descent
            nextn[un[good]]=trial[good];ok[un[good]]=True;un=un[~good];rate[un]*=.5
        n=nextn[ok];d=d[ok];out=out[ok]
    return bestnorm,besterr

def dual_rescue(shape,d,e1,e2):
    # For a frozen first coordinate, the second partial of the homogeneous support is nondecreasing.
    # Partial minimization remains convex, hence its first derivative is nondecreasing as well.
    def at(x,y):
        nn=unit(d+x[:,None]*e1+y[:,None]*e2);X=positions(shape,nn)
        return dot(X,e1),dot(X,e2),nn
    def min_y(x):
        lo=np.full(len(d),-2.);hi=-lo
        for _ in range(10):
            bad_l=at(x,lo)[1]>0;bad_h=at(x,hi)[1]<0
            if not np.any(bad_l|bad_h):break
            lo[bad_l]*=2;hi[bad_h]*=2
        else:raise ValueError("second dual coordinate failed to bracket")
        for _ in range(48):
            md=(lo+hi)/2;g=at(x,md)[1];lo=np.where(g<0,md,lo);hi=np.where(g>=0,md,hi)
        return at(x,(lo+hi)/2)
    lo=np.full(len(d),-2.);hi=-lo
    for _ in range(8):
        gl=min_y(lo)[0];gh=min_y(hi)[0]
        if np.all((gl<=0)&(gh>=0)):break
        lo[gl>0]*=2;hi[gh<0]*=2
    else:raise ValueError("first dual coordinate failed to bracket")
    for _ in range(48):
        m=(hi+lo)/2;g=min_y(m)[0];lo=np.where(g<0,m,lo);hi=np.where(g>=0,m,hi)
    return min_y((lo+hi)/2)[2]

def invert(shape,coef,tree,markers,d):
    if np.max(abs(coef))>0:raise ValueError("only unperturbed compact convex join accepted")
    _,ix=tree.query(d);n,err=ray_newton(shape,d,markers[ix]);ix=np.flatnonzero(err>2e-8)
    if len(ix):
        di=d[ix];e1=unit(np.c_[-di[:,1],di[:,0],0*di[:,0]]);e2=np.cross(di,e1)
        n[ix]=dual_rescue(shape,di,e1,e2)
    p=np.arctan2(n[:,1],n[:,0])-shape.r.phase;b=np.arcsin(np.clip(n[:,2],-1,1))
    if np.any(b<=shape.r.lat(p)):raise ValueError("dual solution outside real mouth")
    x,q=shape.anchors(p,b);e=np.linalg.norm(unit(x)-d,axis=1)
    return x,n,q,e

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    files=[]
    for name,sha in cfg['members']:
        f=next(Path(sys.argv[3]).rglob(name))
        if hashlib.sha256(f.read_bytes()).hexdigest()!=sha:raise ValueError('unexpected member')
        files.append(np.load(f))
    raw,cap=files;u0=np.arange(len(raw['k']))*TAU/len(raw['k']);cr=Curve(raw,float(cap['radius']));X,N,T,V,_,_,_,Np=cr.data(u0)
    speed=np.linalg.norm(cr.f(u0,1)[:,:3],axis=1);z=dict(raw);z.update(X=X,N=N,T=T,V=V,k=dot(Np,T)/speed,m=dot(Np,V)/speed)
    r=Mouth(z);coef=cap['coefficients'];shape=ConvexJoin(r,cr,json.loads(str(cap['parameters'])),cfg['radial'],cfg['modes'])
    warm=cap['position'].reshape(-1,3);wn=cap['normals'].reshape(-1,3);tree=cKDTree(unit(warm));reports=[]
    cap_diameter=finite_diam(np.vstack([warm,raw['X']]))
    for alpha in cfg['alphas']:
        sv=np.r_[.015,np.linspace(.035,.97,cfg['rows']),.983,.992];u=(np.arange(cfg['angles'])+.37)*TAU/cfg['angles']
        d,ds,du,ang_floor,lat_floor=target(r,sv,u,alpha)
        allx=[];alln=[];allq=[];err=[]
        for D in np.array_split(d.reshape(-1,3),cfg['batches']):
            x,n,q,e=invert(shape,coef,tree,wn,D);allx.extend(x);alln.extend(n);allq.extend(q);err.extend(e)
        x,n,q=[np.asarray(v).reshape(*d.shape[:2],3) for v in [allx,alln,allq]];e=np.asarray(err).reshape(d.shape[:2])
        sup=dot(n,x);den=dot(n,d);ray=sup/den
        dx=lambda dd:ray[:,:,None]*(dd-(dot(n,dd)/den)[:,:,None]*d)
        v=np.stack([dx(ds),dx(du)],axis=-2);G=v@v.swapaxes(-1,-2);H=G.mean(axis=1)
        C=np.linalg.inv(np.linalg.cholesky(H))[:,None];w=np.linalg.eigvalsh(C@G@C.swapaxes(-1,-2))
        hi=float(abs(w-1).max());rad=(q[:,:,0]+q[:,:,2]-np.hypot(q[:,:,0]-q[:,:,2],2*q[:,:,1]))/2
        row=dict(alpha=alpha,maximum_ray_residual=float(e.max()),unresolved_rays=int(np.sum(e>1e-7)),jacobian_factors=[ang_floor,lat_floor],
                 radial_normal_dot=float(den.min()),actual_gram_peak=hi,gram_rms=float(np.sqrt(np.mean((w-1)**2))),radius_min=float(rad.min()),
                 rolling_flow=float(dot((x-cfg['required_radius']*n)*[1,1,.025],n).min()),double_radius=float(2*np.linalg.norm(x,axis=2).max()))
        reports.append(row)
        print(json.dumps(row),flush=True)
        if len(reports)==1 or hi<min(z['actual_gram_peak'] for z in reports[:-1]):
            dest=out/'new-small-shift-cap-with-globally-bracketed-spatial-rays-and-actual-gram.npz'
            np.savez_compressed(dest,s=sv,u=u,position=x,N=n,directions=d,world_columns=v,induced_metric=G,angular_mean=H,
                    radius_tensor=q,ray_error=e,alpha=alpha)
    (out/'true-spatial-ray-inverses-of-the-one-seat-rolling-cap.json').write_text(json.dumps(reports))
    print(json.dumps(dict(reflected_cap_and_rim_finite_diameter=cap_diameter,reports=reports,member=hashlib.sha256(dest.read_bytes()).hexdigest())),flush=True)
if __name__=='__main__':main()
