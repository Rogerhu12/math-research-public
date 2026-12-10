"""Finite determinant-preserving second-form shooting on both sides at once.

No division by the latitude curvature n occurs.  The input includes two
actual nonround Dirichlet polar disks of the same fixed R1594 metric.
All SL(2) shape controls are shared along the entire intervening region.
Opposite Cartesian developments are joined across a fixed broad overlap;
the metric and curvature below are evaluated on that joined physical map.
"""
import json
from pathlib import Path
import numpy as np
from scipy.special import eval_legendre
from scipy.integrate import simpson
from free_material_movie import radial_fields
from hard_chord_full_movie import reference
from full_opposite_ring_movie import CENTER
from mixed_finite_polar_disks import Cap
from finite_rotation_coframe import setup,coefficients
from two_pole_finite_support import procrustes
from parabolic_caps_stroke import ramp
from arclength_positive_caps import differentiation

OUT=Path("sl2_annulus_native")
OUT.mkdir(exist_ok=True)
CONFIG=[(.035,.025,0.),(.060,.020,0.),(.040,.045,0.),(.075,-.045,-.007)]
OLD=[0,1,2,4]


def stroke_coefficients(per):
    s,r,z,p,c,k=reference(*CENTER,per,True)
    data=radial_fields(per)[:len(s)-1]
    out=[]
    rs=np.where(r>0,r,1.);cs=np.where(c>0,c,1.)
    for j,index in ((2,0),(3,2)):
        a=np.r_[0.,data[:,index]];f=np.r_[0.,data[:,index+1]]
        ad=-((j*j-1)*p*a+j*j*c*f)/rs
        fd=-p*ad/cs
        A=((1+j**-2)*ad**2+fd**2)/2
        B=(((j-1/j)*a)**2+(j*f)**2)/(2*rs**2)
        out.append(float(simpson(k*r*B/cs**2-A/cs,x=s)))
    return np.array(out)


def newcap(i,t,first):
    s=np.array(CONFIG[first])*t+(np.array(CONFIG[i])-np.array(CONFIG[first]))*t*t
    cap=Cap(*s,5,12)
    if t==1:cap.co=np.load(Path("polar_inputs")/f"cap_5_{OLD[i]}.npy")
    elif t:cap.fit(7)
    return cap


def skew(v):
    f,g,_=coefficients(v)
    A=np.zeros(v.shape[:-1]+(3,3))
    x,y,z=np.moveaxis(v,-1,0)
    A[...,0,1]=-z;A[...,1,0]=z;A[...,0,2]=y;A[...,2,0]=-y;A[...,1,2]=-x;A[...,2,1]=x
    return np.eye(3)+f[...,None]*A+g[...,None]*(A@A)


def space(per,Q,J,K):
    g=setup(per,Q,1,3);s=g["s"][per:-per];S=g["S"]
    sig=(s-s[0])/(s[-1]-s[0])
    r=g["r"][per:-per];p=g["p"][per:-per];c=g["c"][per:-per];k=g["k"][per:-per]
    E=g["E"][per:-per];T=g["T"][per:-per];N=-g["N"][per:-per]
    X=g["X0"][per:-per];az=c/r
    # The exact infinitesimal frame rotations are converted into an
    # SL(2) congruence at the reference: dn=-2*n0*a, dm=k*b+(n0-k)*theta.
    seeds=[]
    for j in (0,1):
        ws=g["W"][1,per:-per,:,:,j];wq=g["W"][2,per:-per,:,:,j]
        dn=np.sum(wq*E,axis=-1);dm=np.sum(ws*E,axis=-1)
        denom=(k*k+(az-k)**2)[:,None]
        seeds.append(np.stack([-dn/(2*az[:,None]),dm*k[:,None]/denom,
                               dm*(az-k)[:,None]/denom],axis=-1))
    # The inherited j=3 seed has phase 0.41. The actual hard heights
    # select cos(3q), so shift the three scalar coframe entries together.
    mode=np.fft.fftfreq(Q)*Q
    seeds[1]=np.fft.ifft(np.fft.fft(seeds[1],axis=1)*
                         np.exp(1j*mode*.41/3)[None,:,None],axis=1).real
    chi,_,_=ramp(np.minimum(sig,1-sig)/.18)
    q=2*np.pi*np.arange(Q)/Q;fields=[]
    for v in range(K):
        radial=np.sin(np.pi*sig)**2*eval_legendre(v,2*sig-1)
        radial[[0,-1]]=0.
        for j in range(J+1):
            for ph in range(1+(j>0)):
                angular=np.sin(j*q) if ph else np.cos(j*q)
                f=radial[:,None]*angular[None,:]
                for axis in range(3):
                    b=np.zeros((len(s),Q,3));b[...,axis]=f
                    fields.append(b)
    beta,db,ddb=ramp((sig-.32)/.36)
    D=differentiation(s)[0]
    return dict(s=s,r=r,c=c,p=p,k=k,E=E,T=T,N=N,X=X,az=az,K=k*az,q=q,J=J,
              F=np.stack(fields,axis=-1),seeds=seeds,chi=chi,der=D,per=per,
              beta=beta,db=db/((s[-1]-s[0])*.36),ddb=ddb/((s[-1]-s[0])*.36)**2,
              zPole=float(g["z"][-1]),wt=np.sqrt(r/(np.sum(r)*Q))[:,None,None],
              ri=np.argmin(abs(r[:len(r)//2]-1.25)),Q=Q)


def initial(g,caplo,caphi,time,choice):
    q=g["q"];z=g["zPole"];Q=g["Q"];l=[]
    for sign,cap in ((1,caplo),(-1,caphi)):
        (X,U,T,N,n,m),err=cap.rim(Q,1.,0.)
        if sign==-1:
            X=X*np.array([1,1,-1]);U=-U*np.array([1,1,-1]);T=T*np.array([1,1,-1])
            N=np.cross(U,T);m=-m
        k0=g["k"][0];n0=g["az"][0]
        # Positive cap, solved intrinsic K. The orientation of the two
        # parameter meridians is already reflected above.
        L=(k0*n0+m*m)/n
        a=.5*np.log(L/k0);b=m/(k0*np.exp(a))
        M=np.stack([a,b,np.zeros_like(a)],axis=-1)
        frame=np.stack([U,T,N],axis=-1)
        l.append((X,frame,M,err,cap.rim_gap))
    ii=np.arange(len(g["s"]))<len(g["s"])//2
    chi=g["chi"];aa=np.where(ii[:,None,None],l[0][2][None,:,:],l[1][2][None,:,:])
    # Both beta_j are derivatives of the actual boundary height at launch.
    s2,s3,_=CONFIG[choice]
    base=(1-chi[:,None,None])*aa+chi[:,None,None]*time*(
          .6*s2*.5*5*g["seeds"][0]+.6*s3/(2*.75)*20*g["seeds"][1])
    return l,base


def world(g,port,base,P,t,kind):
    nctrl=g["F"].shape[-1];Q=g["Q"];B=P.shape[1]
    A=base[:,:,None,:]+np.einsum("sqac,cb->sqba",g["F"],P[:nctrl],optimize=True)
    a,b,th=np.moveaxis(A,-1,0);ex=np.exp(np.clip(a,-3,3));cs=np.cos(th);si=np.sin(th)
    m11=cs*ex;m21=si*ex;m12=cs*b-si/ex;m22=si*b+cs/ex
    kr=g["k"][:,None,None];az=g["az"][:,None,None]
    l=kr*m11*m11+az*m21*m21;m=kr*m11*m12+az*m21*m22;n=kr*m12*m12+az*m22*m22
    E,T,N=[g[k][:,:,None,:] for k in ("E","T","N")]
    F0=np.stack([E,T,N],axis=-1);ds=np.diff(g["s"])
    omega=m[...,None]*E-(l-kr)[...,None]*T
    aa=skew(.5*ds[:,None,None,None]*(omega[1:]+omega[:-1]))
    RL=np.empty((len(l),Q,B,3,3));RR=RL.copy()
    RL[0]=port[0][1][:,None,:,:]@np.swapaxes(F0[0],-1,-2)
    upper=skew(P[nctrl:nctrl+3].T)
    RR[-1]=upper[None,...]@port[1][1][:,None,:,:]@np.swapaxes(F0[-1],-1,-2)
    for i in range(1,len(l)):
        RL[i]=RL[i-1]@aa[i-1]
        RR[-1-i]=RR[-i]@np.swapaxes(aa[-i],-1,-2)
    ul=(RL@E[...,None])[...,0];ur=(RR@E[...,None])[...,0]
    nl=(RL@N[...,None])[...,0];nr=(RR@N[...,None])[...,0]
    ul0=ul-E;ur0=ur-E;X0=g["X"][:,:,None,:]
    st=(4.71*t*t*t+g["d2"]*t*t*(1-t)) if kind=="pole" else P[-1]
    low=port[0][0][:,None,:].copy();low[:,:,2]-=g["zPole"]
    up=(upper[None,...]@port[1][0][:,None,:,None])[...,0]
    up[:,:,2]+=g["zPole"]+st
    L=X0+low[None,...]-X0[0:1]
    L=np.broadcast_to(L,(len(l),Q,B,3)).copy()
    L[1:]+=np.cumsum(.5*ds[:,None,None,None]*(ul0[1:]+ul0[:-1]),axis=0)
    R=X0+up[None,...]-X0[-1:]
    R[:-1]-=np.cumsum((.5*ds[:,None,None,None]*(ur0[1:]+ur0[:-1]))[::-1],axis=0)[::-1]
    eta=g["beta"][:,None,None,None];der=g["db"][:,None,None,None];dd=g["ddb"][:,None,None,None]
    X=L+eta*(R-L);U=ul+eta*(ur-ul)+der*(R-L)
    acc=l[...,None]*(nl+eta*(nr-nl))+2*der*(ur-ul)+dd*(R-L)
    fq=(1j*np.fft.fftfreq(Q)*Q)[None,:,None]
    def d(x):
        w=fq[...,None] if x.ndim==4 else fq
        return np.fft.ifft(np.fft.fft(x,axis=1)*w,axis=1).real
    def sd(x):
        return (g["der"]@x.reshape(len(x),-1)).reshape(x.shape)
    r=g["r"][:,None,None];p=g["p"][:,None,None]
    H1=sd(n-az)-(d(m)+p*(l-kr-n+az))/r
    H2=sd(m)-(d(l)-2*p*m)/r
    V=d(X)/r[...,None];M=d(U)/r[...,None];C=d(V)/r[...,None]
    dot=lambda a,b:np.sum(a*b,axis=-1)
    normal=np.cross(V,U);area=np.linalg.norm(normal,axis=-1);normal/=np.maximum(area,1e-30)[...,None]
    e,f,j=dot(U,U),dot(U,V),dot(V,V)
    l1,m1,n1=dot(normal,acc),dot(normal,M),dot(normal,C)
    den=np.maximum(area**2,1e-25)
    mean=(l1*j-2*m1*f+n1*e)/(2*den)
    gauss=(l1*n1-m1*m1)/den
    curvature=abs(mean)+np.sqrt(np.maximum(0,mean**2-gauss))
    mid=np.array([0.,0.,1.])[None,None,None,:]*(.5*np.asarray(st))[...,None]
    supp=dot(normal,X-mid)
    k=g["ri"];ix=np.arange(0,Q,Q//4)
    ref=np.r_[g["X"][k,ix],g["X"][-k-1,ix]]
    points=np.concatenate([X[k,ix],X[-k-1,ix]],axis=0)
    mark=procrustes(points,ref)
    length=2*g["zPole"]+st
    residuals=(H1,H2,e-1,f,j-1,curvature,supp,area)
    return residuals,mark,length,np.max(np.linalg.norm((L-R)[len(l)//2],axis=-1),axis=0),float(np.max(abs(l*n-m*m-kr*az)))


def residual(g,port,base,P,t,kind,reg):
    (h1,h2,e,f,j,c,s,a),mark,length,gap,_=world(g,port,base,P,t,kind)
    wt=g["wt"];bs=P.shape[1]
    def flatten(v):return np.moveaxis(v,2,0).reshape(bs,-1)
    rows=[flatten(wt*v) for v in (1.2*h1,1.2*h2,e,1.4142*f,j,
          1.6*np.maximum(0,c-.854),np.maximum(0,1.174-s),np.maximum(0,.78-a))]
    rows.append((reg[:,None]*P).T)
    if kind=="rings":
        rows.extend([(2*(mark-2.36*t))[:,None],(1.4*np.maximum(0,2.36-length))[:,None]])
    return np.concatenate(rows,axis=1)


def audit(g,port,base,x,t,kind):
    (a,b,e,f,j,C,s,ar),mark,length,gap,gauss=world(g,port,base,x[:,None],t,kind)
    G=.5*abs(e+j)+np.hypot(.5*(e-j),f)
    return dict(gram=float(G.max()),rows=[float(np.max(abs(v))) for v in (e,f,j)],
                gauss=gauss,codazzi=[float(np.max(abs(a))),float(np.max(abs(b)))],
                curvature=float(C.max()),support=float(s.min()),area=float(ar.min()),
                mark=float(mark[0]),poles=float(np.ravel(length)[0]),gap=float(gap[0]),
                cap=[p[3:] for p in port])


def run(kind,pair,J,K,steps,per,Q):
    g=space(per,Q,J,K);gf=space(2*per+4,2*Q,J,K);d=g["F"].shape[-1]+3+(kind=="rings")
    reg=np.r_[np.full(d-3-(kind=="rings"),.003),np.full(3,.001),([.0001] if kind=="rings" else [])]
    x=np.zeros(d);rows=[];words=[]
    s2,s3,_=CONFIG[pair[0]]
    d2=float(MOMENTS@np.square([.6*s2/2,.6*s3/(2*.75)]))
    g["d2"]=gf["d2"]=d2
    for t in (0.,.25,.50,.75,1.):
        previous=x.copy()
        cl=newcap(pair[0],t,pair[0]);ch=newcap(pair[1],t,pair[0])
        port,base=initial(g,cl,ch,t,pair[0]);portf,bf=initial(gf,cl,ch,t,pair[0])
        trust=.002;accepted=0
        for it in range(steps if t else 0):
            v=residual(g,port,base,x[:,None],t,kind,reg)[0]
            jac=np.empty((len(v),d));eps=1.5e-6
            for first in range(0,d,5):
                ids=np.arange(first,min(first+5,d));trial=np.repeat(x[:,None],len(ids),axis=1)
                trial[ids,np.arange(len(ids))]+=eps
                jac[:,ids]=((residual(g,port,base,trial,t,kind,reg)-v)/eps).T
            H=jac.T@jac;H.flat[::d+1]+=trust
            step=np.linalg.solve(H,-jac.T@v);ok=False
            for fac in (1.,.5,.2,.07,.02,.006):
                test=x+fac*step;z=residual(g,port,base,test[:,None],t,kind,reg)[0]
                if z@z<v@v:x=test;accepted+=1;ok=True;break
            trust=max(.00015,.66*trust) if ok else min(80.,4*trust)
        z=dict(t=t,accepted=accepted,finish=audit(gf,portf,bf,x,t,kind))
        if t:
            sub=[]
            for w in (.25,.5,.75):
                tm=t-.25+.25*w
                # Cubic interpolation gives the first-stage controls zero
                # initial derivative, as required by the chosen first mode.
                mix=w*w*(3-2*w)
                cm=newcap(pair[0],tm,pair[0]);cp=newcap(pair[1],tm,pair[0])
                pi,bi=initial(gf,cm,cp,tm,pair[0])
                sub.append(dict(t=tm,**audit(gf,pi,bi,(1-mix)*previous+mix*x,tm,kind)))
            z["interior"]=sub
        print("SL2-STAGE",kind,json.dumps(z),flush=True);rows.append(z);words.append(x.copy())
        np.save(OUT/f"physical_{kind}.npy",np.array(words))
        (OUT/f"result_{kind}.json").write_text(json.dumps(rows,indent=2))
    return dict(kind=kind,pair=pair,controls=d,steps=steps,train=[per,Q],fine=[2*per+4,2*Q],secondPoleCoefficient=d2,stages=rows)


if __name__=="__main__":
    MOMENTS=stroke_coefficients(200)
    print("INITIAL-FINITE-CHORD-COEFFICIENTS",MOMENTS.tolist(),flush=True)
    for args in (("pole",(0,1),3,3,9,6,16),("rings",(2,3),4,4,12,8,24)):
        print("FULL-SL2",json.dumps(run(*args)),flush=True)
