"""Finite SO(3) coframes on the certified two-mode reference sphere.

A single globally defined rotation R=exp(omega) makes both target
tangent columns exactly orthonormal at every amplitude. Close the
rotated one-form as a full three-component equation. Reconstruct the
actual closed Cartesian movie from both poles, with a smooth correction
for any measured monodromy. Only the material RMS is prescribed.
"""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_trapezoid
from two_pole_finite_support import grid, procrustes
from free_material_movie import radial_fields
OUT=Path("finite_rotation_native")
OUT.mkdir(exist_ok=True)


def exact_modes(g,per):
    r,p,c,k=[g[z][:,None] for z in ("r","p","c","k")]
    E,T,N=[g[z] for z in ("E","T","N")]
    Q=g["Q"];q=2*np.pi*np.arange(Q)/Q
    h=radial_fields(per);modes=[];displacements=[]
    rs=np.where(r>1e-10,r,1.);cs=np.where(c>1e-10,c,1.)
    for n,phase in ((2,0.),(3,.41)):
        i=2*(n-2)
        a=np.r_[0,h[:,i],0][:,None];f=np.r_[0,h[:,i+1],0][:,None]
        ad=-((n*n-1)*p*a+n*n*c*f)/rs
        fd=-p*ad/cs
        add=-((n*n-1)*(-k*c*a+p*ad)+n*n*(k*p*f+c*fd)+p*ad)/rs
        x=(c*(n-1/n)*a-p*n*f)/rs
        xd=((k*p*a+c*ad)*(n-1/n)+(k*c*f-p*fd)*n-p*x)/rs
        y=ad/cs;yd=(add-k*p*y)/cs
        z=ad/n;zd=add/n
        sn=np.sin(n*q-phase);co=np.cos(n*q-phase)
        comb=lambda A,B,C:A[...,None]*E+B[...,None]*T+C[...,None]*N
        w=comb(x*sn,y*co,z*sn)
        ds=comb((xd+k*z)*sn,yd*co,(zd-k*x)*sn)
        dt=comb((n*x-p*y)*co/rs,(p*x-n*y+c*z)*sn/rs,(n*z-c*y)*co/rs)
        w[[0,-1]]=0.;ds[[0,-1]]=0.;dt[[0,-1]]=0.
        if n==2:
            v=np.c_[np.sin(q-phase),np.cos(q-phase),np.zeros(Q)]
            dq=np.c_[np.cos(q-phase),-np.sin(q-phase),np.zeros(Q)]
            ds[0]=-2*v;ds[-1]=-2*v
            dt[0]=-2*dq;dt[-1]=2*dq
        er=np.c_[np.cos(q),np.sin(q),np.zeros(Q)]
        Y=(a*co)[...,None]*er-(a*sn/n)[...,None]*T
        Y[...,2]+=f*co
        scale=5. if n==2 else 20.
        modes.append(np.array([w,ds,dt])/scale)
        displacements.append(Y/scale)
    return modes,displacements


def setup(per,Q,degree,high):
    g=grid(per,Q,degree,high)
    modes,Y=exact_modes(g,per)
    fields=list(modes);regular=[.00006,.00006]
    for index,(j,n,ph,odd) in enumerate(g["labels"]):
        if not (j or n or odd):continue
        for ax in range(3):
            v=np.zeros_like(modes[0])
            v[...,ax]=g["B"][:3,:,:,index]
            fields.append(v)
            regular.append(.00025*(1+j*j+n*n))
    g["W"]=np.stack(fields,axis=-1);g["Y"]=np.stack(Y,axis=-1)
    g["regular"]=np.array(regular)
    del g["B"]
    S=g["S"];z=np.clip((g["s"]-.55*S)/(.90*S),0,1)
    g["eta"]=z**3*(10-15*z+6*z*z)
    g["eta1"]=30*z*z*(1-z)**2/(.90*S)
    g["eta2"]=60*z*(1-z)*(1-2*z)/(.90*S)**2
    g["X0"]=g["r"][:,None,None]*np.stack(
        [np.cos(2*np.pi*np.arange(Q)/Q),np.sin(2*np.pi*np.arange(Q)/Q),np.zeros(Q)],axis=1)[None,:,:]
    g["X0"][:,:,2]=g["z"][:,None]
    return g


def coefficients(w):
    t=np.linalg.norm(w,axis=-1)
    f=np.sinc(t/np.pi)[...,None]
    f1=(.5*np.sinc(t/(2*np.pi))**2)[...,None]
    f2=np.where(t<.025,1/6-t*t/120+t**4/5040,
                (1-np.sinc(t/np.pi))/np.maximum(t*t,1e-10))[...,None]
    return f,f1,f2


def evaluate(g,pars,full=False):
    # Vectors use (s,q,trial,xyz). Derivative index two is d/dq divided by r.
    w,ws,wq=np.einsum("fijac,cn->fijna",g["W"],pars,optimize=True)
    E=g["E"][:,:,None,:];T=g["T"][:,:,None,:];N=g["N"][:,:,None,:]
    f,f1,f2=coefficients(w)
    def J(d):
        c=np.cross(w,d)
        return d-f1*c+f2*np.cross(w,c)
    def rotate(v):
        c=np.cross(w,v)
        return v+f*c+f1*np.cross(w,c)
    us,uq=J(ws),J(wq)
    curl=np.cross(uq,E)-np.cross(us,T)
    U=rotate(E)
    correction=U-E
    modes=g["W"][0,:,:,:,:2]
    linear=np.einsum("ijac,cn->ijna",modes,pars[:2])
    correction-=np.cross(linear,E)
    integral=cumulative_trapezoid(correction,g["s"],axis=0,initial=0.)
    # First variation has an exact primitive Y and is integrated exactly.
    primitive=np.einsum("ijac,cn->ijna",g["Y"],pars[:2])
    gap=integral[-1]-np.mean(integral[-1],axis=0)
    X=g["X0"][:,:,None,:]+primitive+integral-g["eta"][:,None,None,None]*gap[None,...]
    if not full:return curl,gap,X
    U=U-g["eta1"][:,None,None,None]*gap[None,...]
    A=rotate(np.cross(us,E)-g["k"][:,None,None,None]*N)-g["eta2"][:,None,None,None]*gap[None,...]
    return curl,gap,X,U,A


def groups(g):
    # Each group gives a rigorous lower bound in the full E(3) quotient
    # for its sampled world positions. Choose the most mobile group.
    Q=g["Q"];s=g["s"];S=g["S"];ring=g["rings"];mid=g["mid"]
    q8=np.arange(0,Q,Q//8);q4=q8[::2]
    fixed=[]
    for pos,angles in [(ring,q4),([mid],q8),([mid//3,len(s)-1-mid//3],q4),
                       ([0,mid,len(s)-1],q4)]:
        fixed.append((np.repeat(pos,len(angles)),np.tile(angles,len(pos))))
    return fixed


def metrics(g,X,sets):
    dim=X.shape[2]
    return np.stack([procrustes(X[i,j],g["X0"][i,j]) for i,j in sets],axis=0)


def residual(g,pars,target,sets,active):
    curl,gap,X=evaluate(g,pars)
    vals=metrics(g,X,sets)
    if active is None:active=int(np.argmax(vals[:,0]))
    # The full, unprojected integrability equation and all azimuthal
    # upper-pole positions are tested. Goal is fixed through each correction.
    weight=g["wt"][:,:,None,None]
    c=np.moveaxis(5.0*weight*curl,2,0).reshape(pars.shape[1],-1)
    p=np.moveaxis(.85*gap/np.sqrt(g["Q"]),1,0).reshape(pars.shape[1],-1)
    return np.c_[c,p,1.3*(vals[active]-target),pars.T*g["regular"]],active


def jacobian(g,x,target,sets):
    v,idx=residual(g,x[:,None],target,sets,None)
    v=v[0];d=len(x);eps=1.e-6
    J=np.empty((len(v),d))
    for i in range(0,d,6):
        ids=np.arange(i,min(i+6,d))
        trial=np.repeat(x[:,None],len(ids),axis=1)
        trial[ids,np.arange(len(ids))]+=eps
        V,_=residual(g,trial,target,sets,idx)
        J[:,ids]=((V-v)/eps).T
    return v,J


def physical(g,x,sets):
    curl,gap,X,U,A=evaluate(g,x[:,None],True)
    vals=metrics(g,X,sets)[:,0]
    X,U,A=[v[:,:,0] for v in (X,U,A)]
    Q=g["Q"];fq=np.fft.fftfreq(Q)*Q
    def dq(V,order):
        return np.fft.ifft(np.fft.fft(V,axis=1)*(1j*fq[None,:,None])**order,axis=1).real
    r=g["r"][1:-1,None,None]
    V=dq(X,1)[1:-1]/r;M=dq(U,1)[1:-1]/r;B=dq(X,2)[1:-1]/r**2
    N=np.cross(V,U[1:-1]);area=np.linalg.norm(N,axis=2)
    N/=np.maximum(area,1e-24)[:,:,None]
    dot=lambda v,w:np.sum(v*w,axis=2)
    E,F,G=dot(U[1:-1],U[1:-1]),dot(U[1:-1],V),dot(V,V)
    L,M,P=dot(N,A[1:-1]),dot(N,M),dot(N,B)
    H=(G*L-2*F*M+E*P)/(2*np.maximum(area**2,1e-40))
    K=(L*P-M*M)/np.maximum(area**2,1e-40)
    ev=.5*abs(E+G-2)+np.hypot(.5*(E-G),F)
    # At the two poles tangent columns are a common rotation of the
    # reference pole frame. Curvature in arbitrary meridian directions is
    # Nactual dot A; include all polar angles of the fine audit.
    polar_norm=np.cross(U[[0,-1]],np.roll(U[[0,-1]],-Q//4,axis=1))
    polar_norm/=np.maximum(1e-25,np.linalg.norm(polar_norm,axis=2))[:,:,None]
    polar_C=np.max(np.abs(dot(polar_norm,A[[0,-1]])))
    polar_support=np.min(dot(polar_norm,X[[0,-1]])*np.array([[-1.],[1.]]))
    return dict(G=float(np.max(ev)),entry=[float(np.max(np.abs(u))) for u in (E-1,F,G-1)],
                C=float(max(polar_C,np.max(abs(H)+np.sqrt(np.maximum(0,H**2-K))))),
                area=float(min(1.,area.min())),support=float(min(polar_support,dot(N,X[1:-1]).min())),
                curl=float(np.max(np.linalg.norm(curl,axis=-1))),
                gap=float(np.max(np.linalg.norm(gap,axis=-1))),
                lower=float(vals.max()),ratio=float(vals.max()/12.1),groups=vals.tolist())


def run(per,Q,deg,modes,steps,mix):
    g=setup(per,Q,deg,modes);sets=groups(g)
    h=setup(2*per+12,2*Q,deg,modes);fine_sets=groups(h)
    d=len(g["regular"])
    x=np.zeros(d);old=x.copy()
    # Keep the full target amplitude. At the first target choose the
    # non-infinitesimal multiple of the two genuine fields closest to it.
    samples=[]
    for s in (.12,.3,.65,1.,1.6,2.5):
        z=x.copy();z[:2]=np.array(mix)*s
        _,_,X=evaluate(g,z[:,None]);a=metrics(g,X,sets).max()
        samples.append((abs(a-.35),s))
    x[:2]=np.array(mix)*min(samples)[1]
    word=[];stages=[]
    for target in (.35,.85,1.55,2.435):
        trust=.0008;accepted=0
        for k in range(steps):
            v,J=jacobian(g,x,target,sets)
            H=J.T@J;H.flat[::d+1]+=trust
            direction=np.linalg.solve(H,-J.T@v);used=False
            for f in (1.,.5,.25,.1,.04,.015):
                trial=x+f*direction
                vals,_=residual(g,trial[:,None],target,sets,None)
                if vals[0]@vals[0]<v@v:
                    x=trial;used=True;accepted+=1;break
            trust=max(2.e-5,trust*.65) if used else min(20.,trust*3.)
        report=[physical(h,(1-t)*old+t*x,fine_sets) for t in (.25,.5,.75,1.)]
        stages.append(dict(target=target,accepted=accepted,endpoint=report[-1],
                           spanG=max(v["G"] for v in report),spanC=max(v["C"] for v in report),
                           spanArea=min(v["area"] for v in report)))
        word.append(x.copy());old=x.copy()
    np.save(OUT/f"rotations_{deg}_{modes}.npy",np.array(word))
    return dict(per=per,Q=Q,degree=deg,modes=modes,steps=steps,unknowns=d,mix=mix,
                inputCalibration=physical(h,np.zeros(d),fine_sets),
                linearClosure=[float(np.max(np.linalg.norm(
                    np.cross(g["W"][2,:,:,:,i],g["E"])-np.cross(g["W"][1,:,:,:,i],g["T"]),axis=2))) for i in (0,1)],
                stages=stages)


if __name__=="__main__":
    ans=[]
    for o in ((6,16,2,3,8,[1.,.55]),(8,16,3,4,11,[-.62,1.])):
        row=run(*o);ans.append(row)
        print("FINITE-ROTATION",json.dumps(row),flush=True)
        (OUT/"mathematics.json").write_text(json.dumps(ans,indent=2))
