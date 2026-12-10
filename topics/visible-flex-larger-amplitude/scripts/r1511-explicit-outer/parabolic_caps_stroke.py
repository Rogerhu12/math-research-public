"""Two exact finite parabolic polar caps with a positive hard pole stroke.

The actual R1594 metric is unchanged on both full polar disks at all times.
Unknown SO(3) directions on the remainder supply whole-sphere Cartesian
positions. The upper pole is displaced outwards by 4.71, with its rigid pose
free. The negative pole-collapse family cannot occur in this problem.
"""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_trapezoid
from finite_rotation_coframe import setup,coefficients
OUT=Path("exact_parabolic_caps_native")
OUT.mkdir(exist_ok=True)
GAMMA=.6
STROKE=4.71


def ramp(x):
    t=np.clip(x,0,1)
    return t**3*(10-15*t+6*t*t),30*t*t*(1-t)**2,60*t*(1-t)*(1-2*t)


def build(per,Q,n,m):
    g=setup(per,Q,n,m);s=g["s"];S=g["S"];q=np.arange(Q)*2*np.pi/Q
    left,right=per,len(s)-1-per
    g["caps"]=(left,right)
    u=np.minimum(s,2*S-s)
    width=s[2*per]-s[per]
    open_,der,_=ramp((u-s[per])/width)
    se=np.where(s<=S,1.,-1.)
    der*=se/width
    W=g["W"]
    W[1]=open_[:,None,None,None]*W[1]+der[:,None,None,None]*W[0]
    W[2]*=open_[:,None,None,None];W[0]*=open_[:,None,None,None]
    add=[];reg=[]
    # A constant upper rigid pose has zero derivatives throughout that cap.
    cut,dc,_=ramp((s-.60*S)/(.80*S));dc/=.80*S
    for j in range(3):
        col=np.zeros_like(W[...,0]);col[0,:,:,j]=cut[:,None];col[1,:,:,j]=dc[:,None]
        add.append(col);reg.append(.0002)
    et=g["T"];er=np.stack([np.cos(q),np.sin(q),np.zeros(Q)],axis=1)
    for sign in (1,-1):
        t=(u-s[per])/(S-s[per]);present=(t>0)&(t<1)&(se==sign)
        b=np.where(present,np.sin(np.pi*t)**4,0)
        bd=np.where(present,4*np.pi*np.sin(np.pi*t)**3*np.cos(np.pi*t)*se/(S-s[per]),0)
        col=np.zeros_like(W[...,0])
        col[0]=-sign*b[:,None,None]*et;col[1]=-sign*bd[:,None,None]*et
        col[2]=sign*(b/np.maximum(g["r"],1e-30))[:,None,None]*er
        add.append(col);reg.append(.00015)
    g["W"]=np.concatenate([W,np.stack(add,axis=-1)],axis=-1)
    g["regular"]=np.r_[g["regular"],reg]
    x=(s-.57*S)/(.86*S)
    g["blend"],g["blend1"],g["blend2"]=ramp(x)
    g["blend1"]/=.86*S;g["blend2"]/=(.86*S)**2
    g["open"]=open_;g["open1"]=der
    return g


def elementary_integral(x,k):
    # Integral sqrt(1+k*u^2) du from 0 to x.
    A=np.sqrt(np.maximum(1e-20,1+k*x*x))
    K=np.sqrt(np.maximum(abs(k),1e-30))
    v=np.where(k>=0,np.arcsinh(K*x),np.arcsin(np.clip(K*x,-1,1)))
    return np.where(abs(k)>1e-10,(x*A+v/K)/2,x+k*x**3/6)


def polar_frames(r,q,sg,ell,phase):
    co=np.cos(q-phase);si=np.sin(q-phase);ca=np.cos(phase);sa=np.sin(phase)
    x=r*co;y=r*si;lam=np.exp(ell)
    g=GAMMA
    ka=(1-lam**2)*g*g;kb=(1-lam**-2)*g*g
    A=np.sqrt(1+ka*x*x);B=np.sqrt(1+kb*y*y)
    def vec(a,b,c):
        return np.stack(np.broadcast_arrays(ca*a-sa*b,sa*a+ca*b,c),axis=-1)
    pos=vec(elementary_integral(x,ka),elementary_integral(y,kb),sg*.5*g*(lam*x*x+y*y/lam))
    fx=vec(A,0*x,sg*g*lam*x);fy=vec(0*y,B,sg*g*y/lam)
    E=sg[...,None]*(co[...,None]*fx+si[...,None]*fy)/np.sqrt(1+(g*r)**2)[...,None]
    T=-si[...,None]*fx+co[...,None]*fy
    N=np.cross(T,E)
    ee=vec(sg*co,sg*si,g*r)/np.sqrt(1+(g*r)**2)[...,None]
    tt=vec(-si,co,0*x)
    nn=np.cross(tt,ee)
    R=np.stack([E,T,N],axis=-1)@np.swapaxes(np.stack([ee,tt,nn],axis=-1),-1,-2)
    return R,pos


def hard(g,time):
    Q=g["Q"];q=2*np.pi*np.arange(Q)[None,:]/Q
    sg=np.where(g["s"]<=g["S"],1.,-1.)[:,None]
    r=g["r"][:,None];p=g["p"][:,None]
    phase=np.where(sg>0.,0.,np.pi/5)
    size=np.where(sg>0.,np.log(1.20),-np.log(1.17))*time
    active=1-g["open"][:,None]
    ell=active*size;de=-g["open1"][:,None]*size
    R,pos=polar_frames(r,q,sg,ell,phase)
    h=2e-7
    Rs=((polar_frames(r+h,q,sg,ell,phase)[0]-polar_frames(r-h,q,sg,ell,phase)[0])*p[...,None,None]
        +(polar_frames(r,q,sg,ell+h,phase)[0]-polar_frames(r,q,sg,ell-h,phase)[0])*de[...,None,None])/(2*h)
    Rq=(polar_frames(r,q+h,sg,ell,phase)[0]-polar_frames(r,q-h,sg,ell,phase)[0])/(2*h)
    dot=lambda mat,v:(mat@v[...,None])[...,0]
    E,T,N=[g[k] for k in ("E","T","N")]
    he,ht,hn=[dot(R,v) for v in (E,T,N)]
    curl=dot(Rq,E)/np.maximum(r,1e-20)[...,None]-dot(Rs,T)
    l,u=g["caps"];curl[:l+1]=0.;curl[u:]=0.
    if time==0:
        R[:]=np.eye(3);Rs[:]=0.;curl[:]=0.
        he,ht,hn=E,T,N
    # Both full cap formulas are local positions about their real poles.
    return dict(he=he,ht=ht,hn=hn,hardcurl=curl,acc=dot(Rs,E)-g["k"][:,None,None]*hn,
                pos=pos,time=time)


def world(g,hard,P):
    w,ws,wq=np.einsum("fijac,cn->fijna",g["W"],P,optimize=True)
    f,f1,f2=coefficients(w)
    def rotate(v):
        c=np.cross(w,v)
        return v+f*c+f1*np.cross(w,c)
    def jac(d):
        return d-f1*np.cross(w,d)+f2*np.cross(w,np.cross(w,d))
    us,uq=jac(ws),jac(wq)
    he,ht=hard["he"][:,:,None,:],hard["ht"][:,:,None,:]
    U=rotate(he)
    curl=np.cross(uq,he)-np.cross(us,ht)+hard["hardcurl"][:,:,None,:]
    s=g["s"];l,u=g["caps"]
    base=g["X0"][:,:,None,:]
    # Integrate the difference from the exact reference on the open annulus.
    dU=U[l:u+1]-g["E"][l:u+1,:,None,:]
    dr=cumulative_trapezoid(dU,s[l:u+1],axis=0,initial=0.)
    cap=rotate(hard["pos"][:,:,None,:])
    cap[:l+1,:,:,2]+=g["z"][0]
    cap[u:,:,:,2]+=g["z"][-1]+hard["time"]*STROKE
    anchor=cap[l]-base[l]
    X=cap.copy()
    X[l:u+1]=base[l:u+1]+anchor[None,...]+dr
    gap=X[u]-cap[u]
    X[l:u+1]-=g["blend"][l:u+1,None,None,None]*gap
    actualU=U-g["blend1"][:,None,None,None]*gap[None,...]
    A=rotate(np.cross(us,he)+hard["acc"][:,:,None,:])-g["blend2"][:,None,None,None]*gap[None,...]
    return X,actualU,A,curl,gap


def quantities(g,hard,P):
    X,U,A,curl,gap=world(g,hard,P);Q=g["Q"]
    freq=(1j*np.fft.fftfreq(Q)*Q)[None,:,None,None]
    deriv=lambda y,k:np.fft.ifft(np.fft.fft(y,axis=1)*freq**k,axis=1).real
    r=g["r"][1:-1,None,None,None]
    V=deriv(X,1)[1:-1]/r;M=deriv(U,1)[1:-1]/r;B=deriv(X,2)[1:-1]/r**2
    us=U[1:-1];N=np.cross(V,us);ar=np.linalg.norm(N,axis=-1)
    N/=np.maximum(ar,1e-24)[...,None]
    dot=lambda a,b:np.einsum("...i,...i->...",a,b)
    e,f,h=dot(us,us),dot(us,V),dot(V,V)
    a,b,c=dot(N,A[1:-1]),dot(N,M),dot(N,B)
    center=.5*(X[0,0]+X[-1,0])
    supp=dot(N,X[1:-1]-center[None,None,:,:])
    return X,curl,gap,ar,supp,(e,f,h),(a,b,c)


def residual(g,h,P):
    X,curl,gap,ar,supp,(e,f,j),(a,b,c)=quantities(g,h,P)
    batch=P.shape[1];w=g["wt"][1:-1,:,None]
    out=[]
    def add(x,ax):out.append(np.moveaxis(x,ax,0).reshape(batch,-1))
    add(2.5*g["wt"][:,:,None,None]*curl,2)
    add(1.5*gap/np.sqrt(g["Q"]),1)
    for v in (e-1.,np.sqrt(2.)*f,j-1.):add(w*v,2)
    add(w*np.maximum(0.,1.19-supp),2)
    for beta in np.pi*np.arange(6)/6:
        s=np.sin(beta);t=np.cos(beta)
        I=t*t*e+2*t*s*f+s*s*j
        II=t*t*a+2*t*s*b+s*s*c
        add(2.1*w*np.maximum(0.,abs(II)-.84*I),2)
    add((g["regular"][:,None]*P).T,0)
    return np.concatenate(out,axis=1)


def audit(g,h,x):
    X,curl,gap,ar,supp,(e,f,j),(a,b,c)=quantities(g,h,x[:,None])
    H=(a*j-2*b*f+c*e)/(2*np.maximum(ar**2,1e-35))
    K=(a*c-b*b)/np.maximum(ar**2,1e-35)
    err=.5*abs(e+j-2)+np.hypot(.5*(e-j),f)
    l,u=g["caps"]
    inner=np.r_[np.arange(l),np.arange(u-1,len(err))]
    return dict(G=float(err.max()),rows=[float(np.max(abs(v))) for v in (e-1,f,j-1)],
                C=float(np.max(abs(H)+np.sqrt(np.maximum(0.,H**2-K)))),area=float(ar.min()),
                support=float(supp.min()),curl=float(np.max(np.linalg.norm(curl,axis=-1))),
                gap=float(np.max(np.linalg.norm(gap,axis=-1))),capG=float(np.max(err[inner])),
                poleChord=float(np.linalg.norm(X[-1,0,0]-X[0,0,0])),
                hardMark=STROKE*h["time"]/2,ratio=STROKE*h["time"]/(2*11.74))


def run(per,Q,n,m,steps,direction):
    g=build(per,Q,n,m);f=build(2*per+10,2*Q,n,m);d=len(g["regular"])
    x=np.zeros(d);last=x.copy();rows=[];words=[]
    for i,t in enumerate((.15,.4,.7,1.)):
        h=hard(g,t)
        # Seed actual meridional inclination toward increasing pole span.
        oldt=(0.,.15,.4,.7)[i]
        x[-2:]+=(t-oldt)*1.05
        x[:2]+=(t-oldt)*np.array(direction)
        trust=.0015;accepted=0
        for k in range(steps):
            val=residual(g,h,x[:,None])[0]
            J=np.empty((len(val),d));eps=1.2e-6
            for first in range(0,d,6):
                ids=np.arange(first,min(first+6,d))
                trial=np.repeat(x[:,None],len(ids),axis=1)
                trial[ids,np.arange(len(ids))]+=eps
                J[:,ids]=((residual(g,h,trial)-val)/eps).T
            H=J.T@J;H.flat[::d+1]+=trust
            dx=np.linalg.solve(H,-J.T@val);accepted_step=False
            for frac in (1.,.5,.25,.1,.04,.015):
                v=x+frac*dx
                y=residual(g,h,v[:,None])[0]
                if y@y<val@val:x=v;accepted+=1;accepted_step=True;break
            trust=max(5e-5,.65*trust) if accepted_step else min(50.,3*trust)
        audits=[audit(f,hard(f,oldt+(t-oldt)*tau),last+(x-last)*tau)
                for tau in (.25,.5,.75,1.)]
        rows.append(dict(t=t,accepted=accepted,endpoint=audits[-1],spanG=max(z["G"] for z in audits),
                         spanC=max(z["C"] for z in audits),spanMinArea=min(z["area"] for z in audits)))
        words.append(x.copy());last=x.copy()
    np.save(OUT/f"annulus_modes_{n}_{m}.npy",np.array(words))
    return dict(train=[per,Q],fine=[2*per+10,Q*2],degree=n,modes=m,unknowns=d,steps=steps,
                direction=direction,zero=audit(f,hard(f,0.),np.zeros(d)),stages=rows)


if __name__=="__main__":
    result=[]
    for args in ((6,16,2,3,9,[.4,.22]),(8,16,3,4,13,[-.27,.4])):
        z=run(*args);result.append(z)
        print("HARD-PARABOLAS",json.dumps(z),flush=True)
        (OUT/"mathematics.json").write_text(json.dumps(result,indent=2))
