"""Reconstruct whole positive-stroke annuli with physical latitude changes.

The material target is the single R1594 metric.  The two endpoint cap
images and the terminal pole separation agree with the parabolic-cap
experiment.  Its new cap timing respects the unique initial mode two.
Every physical latitude is rescaled and parametrized by true arclength.
A final common angular origin is integrated to cancel the mean mixed
entry; a uniform material phase on the upper cap is free.
"""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import simpson, cumulative_trapezoid
from scipy.special import eval_legendre
from parabolic_caps_stroke import build,hard,world,polar_frames,STROKE,ramp
from finite_rotation_coframe import coefficients
from free_material_movie import radial_fields
from hard_chord_full_movie import reference
from full_opposite_ring_movie import CENTER
import two_pole_finite_support as grid_module

# The inherited grid labels one diagnostic ring. Our rows never use those
# labels. At odd radial orders the old drop midpoint is not a node; both
# genuine r=1.25 circles are nodes at every order used here.
grid_module.RING=1.25

OUT=Path("arclength_positive_caps_native")
OUT.mkdir(exist_ok=True)
TIMES=np.array([0.,.15,.4,.7,1.])
GAMMA=.6
ELL=np.log(1.2)


def second_stroke(per):
    s,r,z,p,c,k=reference(*CENTER,per,True)
    fields=radial_fields(per)[:len(s)-1]
    a=np.r_[0.,fields[:,0]];f=np.r_[0.,fields[:,1]]
    rs=np.where(r>0,r,1.);cs=np.where(c>0,c,1.)
    ad=-(3*p*a+4*c*f)/rs;fd=-p*ad/cs
    A=(1.25*ad**2+fd**2)/2
    B=((1.5*a)**2+4*f**2)/(2*rs**2)
    integrand=(k*r*B/cs**2-A/cs)*(.5*GAMMA*ELL)**2
    # Two reflected halves cancel the factor one half in the second-order
    # chord coefficient.  Pole boundary terms vanish for this exact field.
    return float(simpson(integrand,x=s))


def interp_rows(nodes,rows,t):
    i=min(np.searchsorted(nodes,t,side="right")-1,len(nodes)-2)
    f=(t-nodes[i])/(nodes[i+1]-nodes[i])
    return rows[i]*(1-f)+rows[i+1]*f


def differentiation(s,degree=5):
    first=np.zeros((len(s),len(s)));second=first.copy()
    for i,v in enumerate(s):
        lo=np.clip(i-degree//2,0,len(s)-degree-1)
        idx=np.arange(lo,lo+degree+1);shift=s[idx]-v
        a=np.max(abs(shift))
        H=(shift[None,:]/a)**np.arange(degree+1)[:,None]
        wanted=np.zeros((degree+1,2));wanted[1,0]=1/a;wanted[2,1]=2/a**2
        first[i,idx],second[i,idx]=np.linalg.solve(H,wanted).T
    return first,second


def operators(g,Q):
    s=g["s"];r=g["r"].copy();r[[0,-1]]=1
    D,DD=differentiation(s);g["D"]=D;g["DD"]=DD
    g["rsafe"]=r[:,None,None]
    g["freq"]=np.fft.fftfreq(Q)*Q
    g["q"]=np.arange(Q)*2*np.pi/Q


def seed(g,words,t,d2):
    oldt=t*t;P=interp_rows(TIMES,words,oldt)
    X=world(g,hard(g,oldt),P[:,None])[0][:,:,0].copy()
    q=g["q"][None,:];r=g["r"][:,None]
    coherent=.5*GAMMA*ELL*5*g["Y"][...,0]
    b=t*(1-t)
    X+=b*coherent
    upper=(g["s"]>g["S"])[:,None];sg=np.where(upper,-1.,1.)
    cutoff=1-g["open"];mask=cutoff>0
    rr=r[mask];si=sg[mask];up=upper[mask]
    previous=np.where(up,-np.log(1.17),ELL)*oldt
    oldphase=np.where(up,np.pi/5,0)
    final=np.where(up,ELL*t+(-np.log(1.17)-ELL)*t*t,ELL*t)
    phase=np.where(up,t*np.pi/5,0.)
    oldpos=polar_frames(rr,q,si,previous,oldphase)[1]
    newpos=polar_frames(rr,q,si,final,phase)[1]
    diff=newpos-oldpos
    pose=P[-5:-2]
    cross=np.cross(pose,diff)
    f,f1,_=coefficients(pose)
    diff+=up[...,None]*(f*cross+f1*np.cross(pose,cross))
    x=rr*np.cos(q);y=rr*np.sin(q)
    ext=ELL*np.stack([-GAMMA**2*x**3/3,GAMMA**2*y**3/3,
                       si*GAMMA*(x*x-y*y)/2],axis=-1)
    X[mask]+=cutoff[mask,None,None]*(diff-b*ext)
    stroke=d2*t*t+(STROKE-d2)*t**3
    blend=ramp((g["s"]-.55*g["S"])/(.90*g["S"]))[0]
    X[...,2]+=blend[:,None]*(stroke-STROKE*oldt)
    return X,stroke


def unit(a):
    return a/np.maximum(np.linalg.norm(a,axis=-1,keepdims=True),1e-20)


def space(g,X,degree):
    s=g["s"];q=g["q"];l,u=g["caps"]
    d=np.clip((s-s[l])/(s[u]-s[l]),0.,1.)
    mask=np.sin(np.pi*d)**4;mask[(s<=s[l])|(s>=s[u])]=0
    Z=X-X.mean(axis=1,keepdims=True)
    Xq=np.fft.ifft(np.fft.fft(X,axis=1)*(1j*g["freq"])[None,:,None],axis=1).real
    n=unit(np.cross(Xq,g["E"]))
    fields=[];weights=[]
    mats=np.array([np.diag([1,-1,0]),np.diag([-.5,-.5,1]),
                   [[0,1,0],[1,0,0],[0,0,0]],[[0,0,1],[0,0,0],[1,0,0]],
                   [[0,0,0],[0,0,1],[0,1,0]]])
    v=np.broadcast_to(np.eye(3)[:,None,None,:],(3,len(s),len(q),3))
    modes=[*v,*np.einsum("kab,sqb->ksqa",mats,Z)/3]
    for j in range(2,5):
        modes.extend([n*np.cos(j*q)[None,:,None],n*np.sin(j*q)[None,:,None]])
    for k in range(degree):
        b=mask*eval_legendre(k,2*d-1)
        for i,V in enumerate(modes):
            fields.append(b[:,None,None]*V)
            weights.append(.0005*(1+k)**2*(1+.1*i))
    return np.stack(fields,axis=-1),np.array(weights)


def jets(g,X0,F,P):
    X=X0[:,:,None,:]+np.einsum("sqic,cb->sqbi",F,P,optimize=True)
    n,m,b,_=X.shape;r=g["r"][:,None,None];r1=g["rsafe"]
    freq=g["freq"][:,None,None]
    def dq(x):
        fac=(1j*freq).reshape((1,m)+(1,)*(x.ndim-2))
        return np.fft.ifft(np.fft.fft(x,axis=1)*fac,axis=1).real
    def ds(x,D):
        return (D@x.reshape(n,-1)).reshape(x.shape)
    dot=lambda v,w:np.sum(v*w,axis=-1)
    Xq=dq(X)
    length=np.linalg.norm(Xq,axis=-1).mean(axis=1,keepdims=True)
    scale=np.divide(r,length,out=np.ones_like(length),where=length>1e-13)
    Y=X.mean(axis=1,keepdims=True)+scale[...,None]*(X-X.mean(axis=1,keepdims=True))
    # The source below the caps is the true analytic map. Its period is
    # already correct; preserve it through all arithmetic.
    l,u=g["caps"];Y[:l+1]=X[:l+1];Y[u:]=X[u:]
    dY=Y-g["X0"][:,:,None,:]
    V=g["E"][:,:,None,:]+ds(dY,g["D"])
    A=-g["k"][:,None,None,None]*g["N"][:,:,None,:]+ds(dY,g["DD"])
    W=dq(Y);Wq=dq(W);W1=dq(V)
    speed=np.linalg.norm(W,axis=-1)
    T=unit(W);N=unit(np.cross(W,V));sq=np.maximum(speed,1e-25)
    # theta_q=|Y_q|/r. The mean-zero primitive of its s derivative is
    # the lift in the original q variable. A further angular origin
    # cancels the mean normalized cross term in the true new angle.
    theta_q=speed/r1
    ts=(dot(W1,T)-g["p"][:,None,None]*theta_q)/r1
    inv=np.divide(1,1j*g["freq"],out=np.zeros(m,complex),where=g["freq"]!=0)
    oscill=np.fft.ifft(np.fft.fft(ts,axis=1)*inv[None,:,None],axis=1).real
    raw=dot(V,T)-r*oscill
    avg=(raw*theta_q).mean(axis=1,keepdims=True)
    mixed=raw-avg
    normal=V-dot(V,T)[...,None]*T
    e=dot(normal,normal)+mixed**2
    a,ab,g2=dot(V,V),dot(V,W),sq**2
    area=np.linalg.norm(np.cross(V,W),axis=-1)
    aa,bb,cc=dot(N,A),dot(N,W1),dot(N,Wq)
    den=np.maximum(area**2,1e-25)
    H=(aa*g2-2*ab*bb+cc*a)/(2*den)
    K=(aa*cc-bb**2)/den
    C=abs(H)+np.sqrt(np.maximum(0,H*H-K))
    pole=.5*(Y[0,0]+Y[-1,0])
    supp=dot(N,Y-pole[None,None,:,:])
    return (e[1:-1],mixed[1:-1],C[1:-1],supp[1:-1],
            area[1:-1]/np.maximum(sq[1:-1],1e-20),avg[1:-1,0]/r1[1:-1,0],
            scale[1:-1],Y)


def residual(g,X,F,P,reg):
    e,f,C,supp,area,_,scale,_=jets(g,X,F,P)
    wt=g["wt"][1:-1,:,None]
    def row(x):return np.moveaxis(x,2,0).reshape(P.shape[1],-1)
    return np.concatenate([row(wt*(e-1)),row(1.414214*wt*f),
                           row(.75*wt*np.maximum(C-.845,0)),
                           row(wt*np.maximum(1.18-supp,0)),
                           row(wt*np.maximum(.75-area,0)),(reg[:,None]*P).T],axis=1)


def audit(g,X,F,P,stroke):
    e,f,C,h,area,phase,scale,Y=jets(g,X,F,P[:,None])
    G=.5*np.abs(e-1)+np.hypot(.5*(e-1),f)
    i,j=np.unravel_index(np.argmax(G[:,:,0]),G[:,:,0].shape)
    return dict(G=float(G.max()),Es=float(np.max(abs(e-1))),F=float(np.max(abs(f))),
                curvature=float(C.max()),S=float(h.min()),normal=float(area.min()),
                upperAngle=float(np.trapezoid(phase[:,0],g["s"][1:-1])),
                minScale=float(scale.min()),maxScale=float(scale.max()),where=[int(i+1),int(j)],
                poleChord=float(np.linalg.norm(Y[-1,0,0]-Y[0,0,0])),mark=stroke/2)


def experiment(per,Q,n,m,order,steps,d2,replay=None):
    words=np.load(Path("previous")/f"annulus_modes_{n}_{m}.npy")
    words=np.vstack([np.zeros(words.shape[1]),words])
    g=build(per,Q,n,m);gf=build(per*2+5,Q*2,n,m)
    operators(g,Q);operators(gf,2*Q);rows=[];saved=[];last=None
    for stage,t in enumerate((0.,.25,.50,.75,1.)):
        X,st=seed(g,words,t,d2);F,reg=space(g,X,order)
        y=np.zeros(F.shape[-1]) if last is None else last.copy()
        Xf,_=seed(gf,words,t,d2);Ff,_=space(gf,Xf,order)
        before=audit(gf,Xf,Ff,y,st)
        damp=.001;accepted=0
        if replay is not None:
            y=replay[stage].copy();accepted=None
        for k in range(steps if t and replay is None else 0):
            w=residual(g,X,F,y[:,None],reg)[0];count=len(y)
            J=np.empty((len(w),count));eps=1.e-6
            for first in range(0,count,4):
                ids=np.arange(first,min(first+4,count))
                trial=np.repeat(y[:,None],len(ids),axis=1)
                trial[ids,np.arange(len(ids))]+=eps
                J[:,ids]=((residual(g,X,F,trial,reg)-w)/eps).T
            H=J.T@J;H.flat[::count+1]+=damp
            dx=np.linalg.solve(H,-J.T@w);success=False
            for frac in (1.,.5,.25,.1,.035,.012):
                z=y+frac*dx;rr=residual(g,X,F,z[:,None],reg)[0]
                if rr@rr<w@w:y=z;accepted+=1;success=True;break
            damp=max(1e-6,.65*damp) if success else min(40.,4*damp)
        mid=[]
        if last is not None:
            for u in (.25,.5,.75):
                tt=t-.25+.25*u;xx,ss=seed(gf,words,tt,d2);ff,_=space(gf,xx,order)
                # Keep the exact first two pole-stroke jets at t=0.
                mix=u**3 if t==.25 else u
                mid.append(audit(gf,xx,ff,(1-mix)*last+mix*y,ss))
        end=audit(gf,Xf,Ff,y,st)
        rows.append(dict(t=t,initial=before,end=end,accepted=accepted,
                         half_maxG=max([end["G"]]+[z["G"] for z in mid]),
                         half_maxC=max([end["curvature"]]+[z["curvature"] for z in mid])))
        saved.append(y.copy());last=y.copy()
    np.save(OUT/f"physical_words_{order}.npy",np.array(saved))
    return dict(train=[per,Q],fine=[per*2+5,Q*2],order=order,variables=len(last),steps=steps,rows=rows)


if __name__=="__main__":
    d2=[-0.03901627696657524,-0.03900946032771842,-0.039010027568788214]
    print("SECOND-STROKE",json.dumps(d2),flush=True)
    done=[]
    for args in ((7,20,2,3,4,8),(9,24,3,4,6,12)):
        old=np.load(Path("finished")/"physical_words_4.npy") if args[-2]==4 else None
        z=experiment(*args,d2[-1],replay=old);done.append(z)
        print("CLOSED-ARCLENGTH",json.dumps(z),flush=True)
        (OUT/"summary.json").write_text(json.dumps(dict(second=d2,words=done),indent=2))
