"""Fixed-g finite-amplitude mirrored whole-sphere movie with a forced chord.

The continuum input is the two-parameter root in the R1588 thick box. The
material zero-time body is its surface of revolution. The final y-antipodes
are pulled in by exactly 2.43 each in a D2-symmetric real spatial map. Only
the final chord and the zero-time whole body are fixed; interior times are
unknowns in one interpolated simultaneous metric fit.
"""
from pathlib import Path
import json
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root
from scipy.special import eval_jacobi
from smooth_normal_drop_controls import Shape
from two_drop_sphere_23 import J
OUT=Path("macro_movie_native")
OUT.mkdir(exist_ok=True)
ANCHOR=2.43


def reference(lam, ratio, per, want_samples):
    model=Shape(.6,.25,.72,np.log([2.0134,3.2061,lam,ratio]))
    # y=[a2,f2,a3,f3,z,proper-length,r]; r integral is essential on turn.
    j=J
    data=[]
    for left,right,k in model.parts:
        if k==0:
            rr=np.linspace(0,right,per+1)
            scale=np.sqrt(1+(.6*rr)**2)
            ss=.5*(rr*scale+np.arcsinh(.6*rr)/.6)
            if want_samples:
                for i,r in enumerate(rr):
                    data.append((ss[i],r,.3*r*r,1/scale[i],.6*r/scale[i],.6/scale[i]**3))
            r=right
            f=r**j
            state=np.r_[np.stack([-.6*r*j*f/(j+1),f],axis=-1).ravel(),
                        .3*r*r,ss[-1],right]
            continue
        cuts=left+(right-left)*(np.array([0,.09,.91,1]) if k in (1,3,5) else np.array([0,1]))
        sample=np.linspace(left,right,per+1)[1:]
        for a,b in zip(cuts[:-1],cuts[1:]):
            def geometry(x):
                if k==5:
                    from smooth_normal_drop_controls import ramp
                    h,dh=ramp(x)
                    angle=model.th+(.5*np.pi-model.th)*h
                    return np.cos(angle),np.sin(angle),(.5*np.pi-model.th)*dh/model.turn,model.turn
                _,p,c,cur,speed=model.calc(k,x)
                return p,c,cur,speed
            def rhs(x,y):
                p,c,_,speed=geometry(x)
                r=y[6] if k==5 else x
                ai=y[[0,2]];fi=y[[1,3]]
                da=-((j*j-1)*p*ai+j*j*c*fi)/r
                return np.r_[np.stack([da,-p/c*da],axis=-1).ravel()*speed,
                             c*speed,speed,p*speed]
            sol=solve_ivp(rhs,(a,b),state,method="DOP853",atol=2e-14,rtol=8e-14,
                          dense_output=want_samples,max_step=(b-a)/4)
            if not sol.success:
                raise RuntimeError(sol.message)
            if want_samples:
                for x in sample[(sample>a)&(sample<=b)]:
                    y=sol.sol(x);p,c,cur,_=geometry(x)
                    data.append((y[5],y[6] if k==5 else x,y[4],p,c,cur))
            state=sol.y[:,-1]
    if not want_samples:
        return state[[1,3]]
    tab=np.array(data)
    tab[:,2]-=state[4]
    assert abs(tab[-1,1]-state[6])<1e-9
    return tab.T


def radial(s,S,k,n,odd):
    a=np.pi/(2*S)
    x=s*a
    h=np.sin(x);c=np.cos(x)
    b=h**k
    d=(k*a*h**(k-1)*c) if k else np.zeros_like(h)
    dd=k*a*a*((k-1)*h**max(k-2,0)*c*c-b) if k else np.zeros_like(h)
    if odd:
        b,d,dd=b*c,d*c-a*b*h,dd*c-2*a*d*h-a*a*b*c
    v=np.cos(2*x);dv=-2*a*np.sin(2*x);ddv=-4*a*a*v
    beta=.5 if odd else -.5
    def p(m):
        if n<m:return np.zeros_like(s)
        f=1.
        for j in range(m):
            f*=.5*(n+k+beta+1+j)
        return f*eval_jacobi(n-m,k+m,beta+m,v)
    f,df,ddf=[p(i) for i in range(3)]
    return b*f,d*f+b*df*dv,dd*f+2*d*df*dv+b*(ddf*dv**2+df*ddv)


def make(center,per,Q,degree,high):
    s,r,z,p,c,cur=reference(*center,per,True)
    poleZ=z[0];S=s[-1]
    # Add the exact limiting Cartesian pole six-jet after the positive radii.
    s,r,z,p,c,cur=[v[1:] for v in (s,r,z,p,c,cur)]
    q=2*np.pi*np.arange(Q)/Q;co=np.cos(q);si=np.sin(q)
    def xyz(x,y,z):return np.stack(np.broadcast_arrays(x,y,z),axis=-1).reshape(-1,3)
    Z=np.zeros((len(r),Q))
    ref=[xyz(r[:,None]*co,r[:,None]*si,z[:,None]+Z),
         xyz(p[:,None]*co,p[:,None]*si,c[:,None]+Z),
         xyz(-si+Z,co+Z,Z),
         xyz((-cur*c)[:,None]*co,(-cur*c)[:,None]*si,(cur*p)[:,None]+Z),
         xyz(-si*p[:,None],co*p[:,None],Z),
         xyz(-co*r[:,None],-si*r[:,None],Z)]
    columns=[];labels=[]
    # Use true Cartesian fields, with the upper and lower halves reflected.
    # D2 parity ensures the two chosen antipodes stay on the y-axis.
    for component in range(3):
        modes=list(range(0,high+1,2)) if component==2 else list(range(1,high+1,2))
        for k in modes:
            cf=np.sin(k*q) if component==1 else np.cos(k*q)
            dq=k*np.cos(k*q) if component==1 else -k*np.sin(k*q)
            for n in range(degree):
                b,db,ddb=radial(s,S,k,n,component==2)
                scalars=[b[:,None]*cf,db[:,None]*cf,b[:,None]/r[:,None]*dq,
                         ddb[:,None]*cf,db[:,None]*dq,-k*k*b[:,None]*cf]
                col=np.zeros((6,len(r)*Q,3))
                col[:,:,component]=np.array([a.ravel() for a in scalars])
                columns.append(col);labels.append([component,k,n])
    C=np.stack(columns,axis=-1)
    final_axis=(len(r)-1)*Q+Q//4
    target=C[0,final_axis,1].copy()
    pole=np.array([[0.,0.,poleZ],[1,0,0],[0,1,0],[0,0,.6],[0,0,0],[0,0,.6]])
    Cp=np.zeros((6,1,3,len(labels)))
    alpha=np.pi/(2*S)
    for colid,(coord,k,n) in enumerate(labels):
        beta=.5 if coord==2 else -.5
        P=eval_jacobi(n,k,beta,1.)
        if coord<2 and k==1:
            Cp[1+coord,0,coord,colid]=alpha*P
        if coord==2 and k==0:
            dP=.5*(n+k+beta+1)*eval_jacobi(n-1,k+1,beta+1,1.) if n else 0.
            Cp[0,0,2,colid]=P
            Cp[[3,5],0,2,colid]=-alpha**2*(P+4*dP)
        if coord==2 and k==2:
            Cp[3,0,2,colid]=2*alpha**2*P
            Cp[5,0,2,colid]=-2*alpha**2*P
    return dict(base=np.concatenate([np.array(ref),pole[:,None,:]],axis=1),
                cols=np.concatenate([C,Cp],axis=1),A=target,labels=labels,
                radius=np.r_[np.repeat(r,Q),1.],initialBound=12.1,S=S,
                waist=r[-1],Q=Q,per=per)


def time_interp(x,T):
    n=len(x)//T
    return np.vstack([np.zeros(n),x.reshape(T,n)])


def cost_and_jac(c,world,T,energy,jacobian):
    base=world["base"];cols=world["cols"]
    P=base.shape[1];n=cols.shape[-1]
    weights=np.ones(P)/np.sqrt(P)
    curve=time_interp(c,T)
    jac=[];values=[]
    for seg in range(T):
        for t in (.5,1.):
            x=(1-t)*curve[seg]+t*curve[seg+1]
            U=base[1]+cols[1]@x
            V=base[2]+cols[2]@x
            rv=np.stack([np.sum(U*U,axis=1)-1,np.sum(U*V,axis=1),
                         np.sum(V*V,axis=1)-1],axis=1)
            # Smooth L4 energy gives the optimizer a genuine peak penalty.
            v=rv*np.sqrt(1+4*rv*rv)
            values.append((v*weights[:,None]).ravel())
            if jacobian:
                row=np.stack([2*np.einsum('ij,ijk->ik',U,cols[1]),
                              np.einsum('ij,ijk->ik',U,cols[2])+np.einsum('ij,ijk->ik',V,cols[1]),
                              2*np.einsum('ij,ijk->ik',V,cols[2])],axis=1)
                row*=((1+8*rv*rv)/np.sqrt(1+4*rv*rv)*weights[:,None])[:,:,None]
                row=row.reshape(3*P,n)
                jac.append((seg,t,row))
    reg=energy[None,:]*curve[1:]
    values.append(reg.ravel())
    return np.concatenate(values),jac


def project(x,A):
    v=x.copy();v[-len(A):]+=A*(-ANCHOR-A@v[-len(A):])/(A@A)
    return v


def audit(curve,model,nTimes):
    T=len(curve)-1
    base=model["base"];cols=model["cols"];r=model["radius"]
    maxg=maxc=0.;mins=1e100;minarea=1e100
    worst=None;endDelta=0.
    for t in np.linspace(0,1,nTimes):
        k=min(T-1,int(t*T));h=t*T-k
        x=(1-h)*curve[k]+h*curve[k+1]
        X,U,V,A,M,B=base+cols@x
        N=np.cross(V,U);area=np.linalg.norm(N,axis=1)
        N/=np.maximum(area[:,None],1e-40)
        E=np.sum(U*U,axis=1);F=np.sum(U*V,axis=1);G=np.sum(V*V,axis=1)
        ll=np.sum(A*N,axis=1);mm=np.sum(M*N,axis=1)/r
        nn=np.sum(B*N,axis=1)/(r*r)
        mean=(G*ll-2*F*mm+E*nn)/(2*np.maximum(area*area,1e-48))
        K=(ll*nn-mm*mm)/np.maximum(area*area,1e-48)
        cc=abs(mean)+np.sqrt(np.maximum(0,mean*mean-K))
        ge=.5*abs(E+G-2)+np.hypot(.5*(E-G),F)
        im=int(ge.argmax())
        if ge[im]>maxg:
            maxg=float(ge[im]);worst=[float(t),im]
        maxc=max(maxc,float(cc.max()));mins=min(mins,float(np.min(np.sum(X*N,axis=1))))
        minarea=min(minarea,float(area.min()))
    endDelta=float(-model["A"]@curve[-1])
    return dict(G=maxg,maximumCurvature=maxc,CDupperUsing12_1=12.1*maxc,
                support=mins,minimumAreaRatio=minarea,halfChordChange=endDelta,
                materialRatioLower=endDelta/12.1,worst=worst)


def solve(center,T,n,Q,degree,high,iterations):
    model=make(center,n,Q,degree,high)
    A=model["A"];d=len(A)
    # Exact final chord. Its interpolating ordinate at the initial movie is
    # a seed only; every interior ordinate remains a genuine free unknown.
    x=np.concatenate([-(t/T)*ANCHOR*A/(A@A) for t in range(1,T+1)])
    x=project(x,A)
    energy=np.array([.0007*(1+k*k+n*n) for _,k,n in model["labels"]])
    initial=audit(time_interp(x,T),model,2*T+1)
    best=x.copy();bestval=np.inf;trust=.035;accepted=0
    history=[]
    for it in range(iterations):
        v,j=cost_and_jac(x,model,T,energy,True)
        size=T*d;H=np.zeros((size,size));g=np.zeros(size)
        off=0
        for seg,t,row in j:
            vals=v[off:off+len(row)];off+=len(row)
            blocks=[(seg,t)]
            if seg:blocks.append((seg-1,1-t))
            inner=row.T@row;rhs=row.T@vals
            for u,w in blocks:
                sl=slice(u*d,(u+1)*d);g[sl]+=w*rhs
                for u2,w2 in blocks:
                    sl2=slice(u2*d,(u2+1)*d);H[sl,sl2]+=w*w2*inner
        reg=np.tile(energy,T)
        g+=reg*reg*x
        H.flat[::size+1]+=reg*reg+trust
        constraint=np.r_[np.zeros(size-d),A]
        rhs=np.c_[-g,constraint]
        d0,ds=np.linalg.solve(H,rhs).T
        direction=d0-ds*((constraint@d0)/(constraint@ds))
        old=float(v@v)
        if old<bestval:best,bestval=x.copy(),old
        step=0.
        for scale in (1.,.4,.16,.064):
            trial=project(x+scale*direction,A)
            vals,_=cost_and_jac(trial,model,T,energy,False)
            new=float(vals@vals)
            if new<old:
                x=trial;step=scale;accepted+=1
                if new<bestval:best,bestval=trial.copy(),new
                break
        trust=min(5.,trust*3.) if step==0 else max(.0001,trust*.7)
        history.append([it,old,step])
    curve=time_interp(best,T)
    check=make(center,max(32,n*3),max(64,Q*3),degree,high)
    auditFine=audit(curve,check,8*T+1)
    key=f"t{T}-q{Q}-k{high}"
    np.save(OUT/(key+".npy"),curve)
    return dict(T=T,space=[n,Q,degree,high],variables=T*d,iterations=iterations,
                accepted=accepted,center=list(center),initial=initial,
                fine=auditFine,history=history)


if __name__=="__main__":
    cost=lambda v:reference(v[0],v[1],1,False)
    center=root(cost,[1.7932809356078756,.2835615931524743],tol=4e-13).x
    results=[]
    for budget in [(3,7,20,4,5,20),(5,9,24,5,7,24)]:
        row=solve(center,*budget)
        results.append(row)
        (OUT/"mathematics.json").write_text(json.dumps(results,indent=2))
        print("MOVIE",json.dumps({k:v for k,v in row.items() if k!="history"}),flush=True)
