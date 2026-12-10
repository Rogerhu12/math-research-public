"""Shoot toward two actual polar caps from an arclength-parametrized spatial waist.

The reference metric, terminal pole distance and paraboloid disks are fixed.
All waist curves are centrally symmetric with only odd native Fourier modes;
the material angular coordinate is their actual normalized arclength.
"""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import PchipInterpolator
from scipy.optimize import least_squares
from finite_polar_cauchy import rim
from hard_chord_full_movie import reference
from full_opposite_ring_movie import CENTER
from free_material_movie import radial_fields
from smooth_normal_drop_controls import Shape,ramp

OUT=Path("waist_cauchy_native")
OUT.mkdir(exist_ok=True)
TAU=1.174
CAP=.75
SH=Shape(.6,.25,.72,np.log([2.0134,3.2061,*CENTER]))
s,rr,zz,_,_,_=reference(*CENTER,144,True)
S=s[-1];RW=rr[-1];HALF=-zz[0];SB=s[144]
V2=radial_fields(144)[len(s)-2,0]*.6*np.log(1.20)/2
GATE=np.pi*TAU/np.interp(S-np.pi*TAU/2,s,rr)


def unit(v):
    return v/np.maximum(1e-13,np.linalg.norm(v,axis=-1))[:,None]


def evaluate(par,modes,x,order):
    x=np.asarray(x)
    result=np.zeros((len(x),3))
    for j,(a,b) in zip(modes,par.reshape(len(modes),2,3)):
        z=j*x+order*np.pi/2
        result+=j**order*(np.cos(z)[:,None]*a+np.sin(z)[:,None]*b)
    return result


def weights(word,t,modes):
    v=word.reshape(len(modes),2,3).copy()*t*t
    v[0,0,0]+=1.;v[0,1,1]+=1.
    # Actual first-order registered mode-two displacement in the waist plane.
    # cos2q*er - .5 sin2q*etheta has coefficients at frequencies one and three.
    if t:
        v[0,0,0]+=.75*(V2/RW)*t*(1-t)
        v[0,1,1]-=.75*(V2/RW)*t*(1-t)
        v[1,0,0]+=.25*(V2/RW)*t*(1-t)
        v[1,1,1]+=.25*(V2/RW)*t*(1-t)
    return v


def curve(word,modes,t,Q):
    par=weights(word,t,modes)
    grid=np.linspace(0.,2*np.pi,max(8*Q,192)+1)
    vel=np.linalg.norm(evaluate(par,modes,grid,1),axis=1)
    total=np.r_[0.,np.cumsum(np.diff(grid)*(vel[1:]+vel[:-1])*.5)]
    scale=RW*2*np.pi/max(total[-1],1e-12)
    native=PchipInterpolator(total,grid)(np.arange(Q)*total[-1]/Q)
    X,d1,d2,d3=[scale*evaluate(par,modes,native,k) for k in range(4)]
    speed=np.linalg.norm(d1,axis=1);cross=np.cross(d1,d2)
    B=unit(cross);T=unit(d1);N=np.cross(B,T)
    curvature=np.linalg.norm(cross,axis=1)/np.maximum(speed,1e-10)**3
    torsion=np.einsum("qa,qa->q",cross,d3)/np.maximum(np.sum(cross**2,axis=1),1e-14)
    return X,B,T,N,curvature,-torsion


def ports(Q,t):
    ell=t*np.log(1.20);upper=ell+(-np.log(1.17)-np.log(1.20))*t*t
    length=2*HALF+4.71*t**3-.03901*t*t*(1-t)
    lower,_=rim(Q,np.exp(ell),0.)
    upper,_=rim(Q,np.exp(upper),t*np.pi/5)
    refl=np.array([1.,1.,-1.]);e=np.array([0.,0.,length/2])
    lo=(lower[0]-e,*lower[1:])
    hi=(upper[0]*refl+e,upper[1]*refl,upper[2]*refl,upper[3]*refl,upper[4],upper[5])
    return length,lo,hi


def dot(u,v):
    return np.sum(u*v,axis=-1)


def projected_length(L,ua,ub,disp):
    direct=unit(disp);C=1/TAU
    alpha=np.arccos(np.clip(dot(ua,direct),-1,1))
    beta=np.arccos(np.clip(dot(ub,direct),-1,1))
    cut=np.clip((alpha-beta+C*L)/(2*C),0,L)
    def integral(angle,ell):
        h=np.minimum(ell,angle/C)
        return ell-h+(np.sin(angle)-np.sin(angle-C*h))/C
    return integral(alpha,cut)+integral(beta,L-cut)


def algebra(word,modes,t,Q,old=None):
    X,B,T,N,n,m=curve(word,modes,t,Q)
    length,lo,hi=ports(Q,t) if old is None else old
    rr=np.linalg.norm(X[:,:2],axis=1)
    lens=np.hypot(rr,np.abs(X[:,2])+length/2)-S
    l=m*m/np.maximum(n,.001)
    rows=[np.maximum(0,l+n-1/TAU),np.maximum(0,.035-n),
          np.maximum(0,lens),np.array([max(0,RW*np.mean(n)-2.6)])]
    rimvals=[];ballmax=[];localgate=[];gaps=[]
    for sign,cap in ((1,lo),(-1,hi)):
        P,U,_,Nc,_,_=cap
        dif=X-P
        raw=np.linalg.norm(dif,axis=1)-projected_length(S-SB,U,sign*B,dif)
        rows.append(1.4*np.maximum(0,raw))
        rimvals.append(float(np.max(raw)))
        # Tangent-ball exterior at both true hard pieces, through all angular pairs.
        dif=X[:,None]-P[None,:]
        dist=dot(dif,dif)
        ball1=2*TAU*abs(dot(dif,N[:,None]))-dist
        ball2=2*TAU*abs(dot(dif,Nc[None,:]))-dist
        vals=np.maximum(ball1,ball2)/np.maximum(1.,np.sqrt(dist))
        rows.append(np.maximum(0,np.max(vals,axis=1)))
        ballmax.append(float(np.max(vals)))
    for off in range(1,Q//2+1):
        dif=np.roll(X,-off,axis=0)-X
        chord=np.linalg.norm(dif,axis=1)
        ball=(2*TAU*abs(dot(dif,N))-chord*chord)/np.maximum(.1,chord)
        localgate.append(ball)
        if off*2*np.pi/Q>=GATE:gaps.append(2*TAU-chord)
    ww=np.asarray(localgate);wsep=np.asarray(gaps)
    rows.extend([np.maximum(0,ww.max(axis=0)),np.maximum(0,wsep.max(axis=0))])
    # The reference signed curvature convention is N=E x T, E=B.
    stats=dict(curvature=float(np.max(l+n)),minN=float(min(n)),waistMeanN=float(RW*np.mean(n)),
               signedMixed=float(2*np.pi*RW*np.mean(m)),absoluteMixed=float(2*np.pi*RW*np.mean(abs(m))),
               lens=float(max(lens)),rimTravel=rimvals,capBalls=ballmax,
               waistBalls=float(ww.max()),separationDeficit=float(wsep.max()),
               poleChord=length,maxRadius=float(np.max(np.linalg.norm(X,axis=1))))
    return rows,stats


def seed(ids,modes):
    v=np.zeros((len(modes),2,3));a,b,c,ph=ids
    v[0,1,1]=-.12
    v[1,0,:]=[a,.05,b*np.cos(ph)]
    v[1,1,:]=[-.05,-a,b*np.sin(ph)]
    if len(modes)>2:v[2,1,:]=[c,-c,.09]
    return v.ravel()


def design(modes,initial,Q,budget):
    pp=[ports(Q,t) for t in (.65,1.)]
    def residual(v):
        rr=[]
        for (t,p,wt) in zip((.65,1.),pp,(.42,1.)):
            h,_=algebra(v,modes,t,Q,p)
            rr.extend(wt*row/np.sqrt(len(row)) for row in h)
        rr.append(.004*(v-initial))
        return np.concatenate(rr)
    ls=least_squares(residual,initial,max_nfev=budget,x_scale='jac',
                     ftol=1e-9,xtol=1e-9,gtol=1e-9)
    independent=[dict(t=t,**algebra(ls.x,modes,t,144)[1]) for t in (0.,.25,.50,.75,1.)]
    return ls.x,dict(status=int(ls.status),calls=ls.nfev,objective=float(ls.cost),audits=independent)


def shoot(word,modes,t,Q,jmax,upper):
    X,U,T,N,n,m=curve(word,modes,t,Q)
    if upper:
        ids=(-np.arange(Q))%Q
        X,U,T,N,n,m=X[ids],-U[ids],-T[ids],N[ids],n[ids],m[ids]
    _,lo,hi=ports(Q,t)
    target=hi if upper else lo
    # In the upper outward polar chart the angular parameter is minus
    # the lower graph angle.  Its oriented surface normal is inward.
    if upper:
        ids=(-np.arange(Q))%Q
        P,V,G,Nb,nb,mb=target
        target=P[ids],V[ids],-G[ids],Nb[ids],nb[ids],-mb[ids]
    freq=np.fft.fftfreq(Q)*Q;keep=abs(freq)<=jmax
    def pr(z,der=0,allm=False):
        f=(1j*freq)**der*(1 if allm else keep)
        return np.fft.ifft(np.fft.fft(z,axis=0)*f.reshape((-1,)+(1,)*(z.ndim-1)),axis=0).real
    y=np.r_[RW,0.,n-1/RW,m,X.ravel(),U.ravel(),T.ravel(),N.ravel()]
    def decode(v,section,x):
        r,arc=v[:2]
        dn,em=v[2:2+2*Q].reshape(2,Q)
        F,U,T,N=v[2+2*Q:].reshape(4,Q,3)
        if section==5:
            h,hp=ramp(x);angle=SH.th+(np.pi/2-SH.th)*h
            p,c=np.cos(angle),np.sin(angle);k=(np.pi/2-SH.th)*hp/SH.turn;speed=SH.turn
        else:_,p,c,k,speed=SH.calc(section,x)
        n=c/r+dn;l=(k*c/r+em**2)/np.maximum(.005,n)
        C=.5*(abs(l+n)+np.hypot(l-n,2*em))
        return r,arc,p,c,k,speed,dn,n,em,l,C,F,U,T,N
    def rhs(x,v,i):
        r,_,p,c,k,d,dn,n,m,l,C,F,U,T,N=decode(v,i,x)
        return d*np.r_[p,1.,pr(pr(m,1)+p*(l-k-dn))/r,
                        pr(pr(l,1)-2*p*m)/r,U.ravel(),(l[:,None]*N).ravel(),
                        (m[:,None]*N).ravel(),(-l[:,None]*U-m[:,None]*T).ravel()]
    reason="reached true cap";hist=[];last=None
    for a,b,i in reversed(SH.parts[1:]):
        knots=a+(b-a)*(np.array([1.,.91,.09,0.]) if i in (1,3,5) else np.array([1.,0.]))
        for u,v in zip(knots,knots[1:]):
            def guard(x,y):
                *_,n,m,l,C,F,U,T,N=decode(y,i,x)
                return min(n.min()-.022,2.6-C.max())
            guard.terminal=True;guard.direction=0
            if guard(u,y)<=0:
                reason="initial curvature or latitude degeneracy"
                last=(i,u);break
            sol=solve_ivp(lambda x,y:rhs(x,y,i),(u,v),y,rtol=4e-10,atol=4e-10,
                          max_step=(u-v)/7,method="DOP853",events=guard,dense_output=True)
            last=(i,float(sol.t[-1]));y=sol.y[:,-1]
            if not sol.success:reason="ODE failure"
            elif len(sol.t_events[0]):reason="curvature or latitude degeneracy"
            for x in np.linspace(u,sol.t[-1],6):
                r,z,p,c,k,ds,dn,n,m,l,C,P,U,T,N=decode(sol.sol(x),i,x)
                Xq=pr(P,1,True)/r
                ee=dot(U,U)-1;gg=dot(Xq,Xq)-1;ff=dot(U,Xq)
                G=.5*abs(ee+gg)+np.hypot(.5*(ee-gg),ff)
                hist.append([float(-z),float(G.max()),float(C.max()),float(n.min()),
                             float(np.linalg.norm(Xq-T,axis=1).max())])
            if reason!="reached true cap":break
        if reason!="reached true cap":break
    i,xx=last
    r,z,p,c,k,ds,dn,n,m,l,C,P,U,T,N=decode(y,i,xx)
    aim=target
    errors=[float(np.max(np.linalg.norm(u-v,axis=1))) for u,v in zip((P,U,T,N),aim[:4])]
    return dict(upper=upper,t=t,order=jmax,Q=Q,reason=reason,depth=float(-z),
                radius=float(r),rimDistance=errors[0],rimFrame=errors[1:],
                peakGram=max((v[1] for v in hist),default=None),
                peakC=max((v[2] for v in hist),default=float(C.max())))


if __name__=='__main__':
    print("WAIST-SCALES",json.dumps(dict(S=S,rw=RW,capRadius=CAP,capMeridian=SB,
          poleInitial=2*HALF,modeTwoWaist=V2,widePairThreshold=GATE)),flush=True)
    pool=[]
    for i,(modes,sts,Q,updates) in enumerate((
            ((1,3),(.16,.26,0.,.3),32,32),
            ((1,3,5),(-.14,.21,.045,1.2),40,40),
            ((1,3,5),(.18,.16,.065,2.),48,40),
            ((1,3,5,7),(-.08,.19,-.03,.7),48,48))):
        initial=seed(sts,modes)
        x,diag=design(modes,initial,Q,updates)
        pool.append((modes,x,diag))
        np.save(OUT/f"waist_{i}.npy",x)
        (OUT/f"waist_{i}.json").write_text(json.dumps(diag,indent=2))
        print("WAIST-DESIGN",i,json.dumps(diag),flush=True)
    trials=[]
    for tag,(modes,x,diag) in enumerate(pool):
        for t in (0.,.5,1.):
            for j,Q in ((8,40),(14,72)):
                for upper in (False,True):
                    z=dict(trial=tag,**shoot(x,modes,t,Q,j,upper))
                    trials.append(z);print("WAIST-SHOOT",json.dumps(z),flush=True)
                    (OUT/"shoot.json").write_text(json.dumps(trials,indent=2))
