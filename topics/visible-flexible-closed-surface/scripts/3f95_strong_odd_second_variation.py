"""Use the actual second variation to test off-reflection physical bending on the fixed 2d9 metric."""
import argparse
import importlib.util
from pathlib import Path
import numpy as np
from scipy.linalg import eigh,lu_factor,lu_solve

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("full_static",HERE/"3f95_strong_c218_constant_full_xyz.py")
B=importlib.util.module_from_spec(sp);sp.loader.exec_module(B)
T,S,C=B.T,B.S,B.C


def packed(v,w):
    return np.stack((T.dot(v,v)-1,np.sqrt(2.)*T.dot(v,w),T.dot(w,w)-1),axis=-1)


def linear(v,w,p,q):
    return np.stack((2*T.dot(v,p),np.sqrt(2.)*(T.dot(v,q)+T.dot(w,p)),2*T.dot(w,q)),axis=-1)


def square(p,q):
    return np.stack((T.dot(p,p),np.sqrt(2.)*T.dot(p,q),T.dot(q,q)),axis=-1)


def spectrum(a):
    return T.spectrum(a[...,0],a[...,1]/np.sqrt(2.),a[...,2])


def operators(v,w,vel,target=None):
    initial=packed(v,w)
    if target is None:
        peak=spectrum(initial)
        weight=1+24*(peak/max(float(peak.max()),1e-24))**4
    else:weight=target
    weight=weight/weight.sum()
    W=weight.ravel()
    R=initial.reshape(-1,3)
    p=np.stack([x.reshape(-1,3) for x,y in vel])
    q=np.stack([y.reshape(-1,3) for x,y in vel])
    J=np.stack([linear(v,w,x,y).reshape(-1,3) for x,y in vel])
    # Q_ij=(D_i^T D_j+D_j^T D_i)/2: with packed shear sqrt(2)*F
    # the contraction R:Q_ij is e p_i.p_j + f(p_i.q_j+q_i.p_j)+g q_i.q_j.
    def gram(a,b,ww):
        return (a*ww[None,:,None]).reshape(len(a),-1)@b.reshape(len(b),-1).T
    JJ=gram(J,J,W)
    half=gram(p,p,W*R[:,0])+gram(q,q,W*R[:,2])
    shear=gram(p,q,W*R[:,1]/np.sqrt(2.))
    h=JJ+2*(half+shear+shear.T)
    d=gram(p,p,W)+gram(q,q,W)
    grad=(J*(W[:,None]*R)[None,:,:]).sum(axis=(1,2))
    return .5*(h+h.T),.5*(d+d.T),grad,initial,weight


def selected_compression(t,u,v,w,number):
    R=packed(v,w);mid=.5*(R[...,0]+R[...,2]);rad=np.hypot(.5*(R[...,0]-R[...,2]),R[...,1]/np.sqrt(2.))
    negative=rad-mid
    angle=.5*np.arctan2(np.sqrt(2.)*R[...,1],R[...,0]-R[...,2])+np.pi/2
    cells=[]
    for rs in np.array_split(np.arange(len(t)),22):
        for us in np.array_split(np.flatnonzero((u>0)&(u<np.pi/3)),14):
            if not len(us):continue
            a=negative[np.ix_(rs,us)];i,j=np.unravel_index(a.argmax(),a.shape)
            cells.append((a[i,j],rs[i],us[j]))
    kept=[];seen=[]
    for score,i,j in sorted(cells,reverse=True):
        if score<=0 or any(abs(t[i]-a)<.019 and abs(u[j]-b)<.095 for a,b in seen):continue
        kept.append((i,j,angle[i,j],score));seen.append((t[i],u[j]))
        if len(kept)==number:break
    return kept,dict(compression_max=float(negative.max()),stretch_max=float((mid+rad).max()))


def asymmetric(W):
    # In the rotating cylindrical frame reflection fixes R,Z and negates T.
    # The opposite spatial parity has R,Z sine and T cosine, including T0.
    z=W.copy()
    z[:,0,(0,2)]=0;z[:,1::2,0]=0;z[:,1::2,2]=0;z[:,2::2,1]=0
    return z


def atoms(data,F,t,u,v,w,n,m,seeds):
    sites,diagnostic=selected_compression(t,u,v,w,seeds)
    if not sites:return [],diagnostic
    knots=np.r_[np.zeros(5),np.linspace(0.,1.,n+1),np.ones(5)]
    radial=np.array([knots[i+1:i+6].mean() for i in range(3,n+2)])
    ga=np.arange(len(u))*2*np.pi/len(u)
    sv,su=data.tensor(radial,ga)
    N=np.cross(su,sv);N/=np.linalg.norm(N,axis=-1,keepdims=True)
    lu=lu_factor(F.br.radial(radial,n,0))
    ea=np.concatenate([F.fixed(F.reference,F.ref,t[i:i+10]) for i in range(0,len(t),10)])
    k=3*np.arange(1,m+1)
    result=[]
    for i,j,phi,val in sites:
        s0=t[i];theta=u[j];p,z=np.cos(phi)*np.sqrt(ea[i,0]),np.sin(phi)*np.sqrt(ea[i,1])
        width=.035 if s0<.35 else .07
        rr=(radial[:,None]-s0)*data.L
        for freq in (42.,120.,220.):
            def wave(theta0,reflection=False):
                chi=ga[None,:]-theta0
                if reflection:chi=-ga[None,:]-theta0
                dr=np.sin(3*chi)/3
                window=np.exp(-.5*(rr/width)**2+(np.cos(3*chi)-1)/(3*.115)**2)
                return np.sin(freq*(p*rr+z*dr))/freq*window
            h=(wave(theta)-wave(theta,True))/2
            ft=np.fft.rfft(h[:,:,None]*N,axis=1)/len(ga)
            out=np.zeros((len(radial),1+2*m,3));out[:,0]=ft[:,0].real
            out[:,1::2]=2*ft[:,k].real;out[:,2::2]=-2*ft[:,k].imag
            c=asymmetric(lu_solve(lu,out.reshape(n-1,-1)).reshape(out.shape))
            result.append(c)
    diagnostic["sites"]=[[float(t[i]),float(u[j]),float(a),float(vv)] for i,j,a,vv in sites]
    return result,diagnostic


def small_basis(H,G):
    wg,ug=eigh(G)
    good=wg>max(wg[-1]*1e-9,1e-20)
    if not np.any(good):return np.array([]),np.empty((len(G),0))
    z=ug[:,good]/np.sqrt(wg[good])[None,:]
    h=z.T@H@z;val,pr=eigh((h+h.T)/2)
    return val,z@pr


def directions(data,F,n,m,count):
    t=np.unique(np.r_[np.linspace(0,1,n+1),np.linspace(.0001,.22,74),T.HOT])
    nu=6*m+96;u=np.arange(nu)*2*np.pi/nu
    vr,ur=data.tensor(t,u)
    g=np.concatenate([F.fixed(F.reference,F.ref,t[i:i+10]) for i in range(0,len(t),10)])
    a,b=np.sqrt(g[:,0])[:,None,None],np.sqrt(g[:,1])[:,None,None]
    v,w=vr/a,ur/b
    controls,diag=atoms(data,F,t,u,v,w,n,m,count)
    if not controls:return None,[],None
    sh=B.radial_tables(T.Shapes(n,m,t,u,data.L),F.br)
    vel=[]
    for c in controls:
        x,y=sh.jets(c);vel.append((x/a,y/b))
    H,G,first,R,weight=operators(v,w,vel)
    eig,Q=small_basis(H,G)
    T.emit("true-full-angular-odd-physical-Hessian",**diag,
           smallest_generalized_curvatures=eig[:8].tolist(),first_variation=first.tolist(),
           coordinate_directions=len(controls),finite_span=True)
    out=[]
    # Price some positive energy directions too. Weighted squared error and
    # full spectral maximum use different orderings of genuine candidates.
    stack=np.stack(controls)
    for j in range(min(7,len(eig))):
        co=np.einsum("i,irac->rac",Q[:,j],stack,optimize=True)
        pv,pu=sh.jets(co);pv/=a;pu/=b
        speed=max(np.linalg.norm(pv,axis=-1).max(),np.linalg.norm(pu,axis=-1).max())
        if speed<=1e-14:continue
        scale=.022/speed
        out.append((float(eig[j]),co*scale,pv*scale,pu*scale))
    return (sh,v,w,a,b,R),out,diag


def run(o):
    o.work.mkdir(parents=True,exist_ok=False)
    data=T.Actual(o.manifest,None)
    meta,inp,files,F,D=B.bind(o);field=F.clock
    train,odd,diag=directions(data,F,field.nw,field.M,o.sites)
    if not odd:
        T.emit("no-sampled-negative-stretch-site",physical=meta["physical_sha"]);return
    sh,v,w,a,b,R=train
    even=B.old_space(B.train(data,field.nw,field.M,o.iterations,16.,.003),field)[1]
    ev,eu=sh.jets(even);ev/=a;eu/=b
    base=float(spectrum(R).max());shortlist=[]
    for lam,co,pv,pu in odd:
        options=[]
        for e in (0.,.125,.375,.75,1.):
            ve,ue=v+e*ev,w+e*eu
            start,l,q=packed(ve,ue),linear(ve,ue,pv,pu),square(pv,pu)
            for d in (-1.,-.5,-.25,-.0625,-.015625,.015625,.0625,.25,.5,1.):
                peak=float(spectrum(start+d*(l+d*q)).max())
                if peak<base:options.append((peak,e,d))
        if options:
            score,e,d=min(options)
            shortlist.append((score,e,d,lam,co))
    original=D.scores(S.legacy.components(D.V0,D.U0))[0]
    T.emit("full-physical-second-variation-training",parent=meta["physical_sha"],base=base,
           training_proposals=[[z[0],z[1],z[2],z[3]] for z in sorted(shortlist,key=lambda x:x[0])],original=original)
    for j,(score,e,d,lam,co) in enumerate(sorted(shortlist,key=lambda x:x[0])):
        W=e*even+d*co
        center,recovered=B.old_space(W,field);oc=W-recovered
        x,y=D.delta(field.W+center-field.W)
        p,q=B.heterogeneous(D,oc,np.arange(len(D.t)))
        actual,sites=D.scores(S.legacy.components(D.V0+x+p,D.U0+y+q))
        even_only,_=D.scores(S.legacy.components(D.V0+x,D.U0+y))
        margin=S.nest.spectral_roundoff(D,inp.rational_bounds,max(original))
        if max(actual)+2*margin>=min(max(original),max(even_only)) or actual[0]+2*margin>=original[0]:continue
        realized=oc.copy()
        for h0,(axis,k) in enumerate(field.desc):
            ix=0 if k==0 else 2*(k//3)-(0 if axis==1 else 1)
            realized[:,ix,axis]=(field.W[:,h0]+center[:,h0])-field.W[:,h0]
        ok,shape=B.owned_geometry(data,realized)
        if not ok:continue
        folder=o.work/f"ranked-{j}";folder.mkdir()
        receipt=B.verify_general(meta,inp,files,field,W,dict(original=original,same_even_alone=even_only,actual=actual,sites=sites,shape=shape),folder)
        T.emit("actual-off-parity-second-order-position",even_scale=e,odd_scale=d,rayleigh=lam,**receipt)
        if receipt["whole_geometry"]:return
    T.emit("no-certified-whole-closed-odd-Hessian-descendant",input=meta["physical_sha"])


def fixture():
    rng=np.random.default_rng(2026)
    v=rng.normal(size=(11,30,3));w=rng.normal(size=v.shape)
    vel=[(rng.normal(size=v.shape),rng.normal(size=v.shape)) for _ in range(5)]
    H,G,first,R,W=operators(v,w,vel)
    y=rng.normal(size=5)
    dv=sum(z*c for z,(c,d) in zip(y,vel));du=sum(z*d for z,(c,d) in zip(y,vel))
    l,q=linear(v,w,dv,du),square(dv,du)
    F0=np.sum(W*np.sum(R*R,axis=-1))/2
    cubic=np.sum(W*np.sum(l*q,axis=-1));quartic=np.sum(W*np.sum(q*q,axis=-1))/2
    er=0.
    for s in (-.17,.233):
        actual=np.sum(W*np.sum(packed(v+s*dv,w+s*du)**2,axis=-1))/2
        exact=F0+s*(first@y)+s*s/2*(y@H@y)+s**3*cubic+s**4*quartic
        er=max(er,abs(actual-exact)/max(1.,abs(actual)))
    u=np.arange(90)*2*np.pi/90;t=np.linspace(0,1,17)
    co=asymmetric(rng.normal(size=(15,9,3)))
    sh=T.Shapes(16,4,t,u,1.23);pos=sh.synth(sh.radial(co,0))
    reflected=pos[:,(-np.arange(len(u)))%len(u)]*np.array([1,-1,1])
    parity=float(np.max(abs(pos+reflected)))
    val,vectors=small_basis(H,G)
    algebra=float(np.max(abs(H@vectors-G@vectors*val[None,:])))
    if er>2e-13 or parity>1e-13 or algebra>2e-11:raise ArithmeticError(("Physical Hessian or reflection fixture failed",er,parity,algebra))
    T.emit("whole-angular-physical-second-variation-fixture",quartic=er,parity=parity,generalized_eigen=algebra)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--fixture",action="store_true")
    p.add_argument("--manifest",type=Path);p.add_argument("--work",type=Path);p.add_argument("--sites",type=int,default=7)
    p.add_argument("--iterations",type=int,default=260);o=p.parse_args()
    if o.fixture:fixture()
    elif o.manifest and o.work:run(o)
    else:p.error("Supply actual fixed 2d9 complete physical manifest and temporary work folder")
