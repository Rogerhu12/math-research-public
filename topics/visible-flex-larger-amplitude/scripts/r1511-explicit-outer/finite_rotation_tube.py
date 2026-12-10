"""Warm simultaneous finite motion with local physical controls at each curvature drop.

The inputs are the two completed finite_rotation_coframe families. New shape
variables vanish through third order at the ends of their material supports.
One solve prices a freely recentered ordinary-support tube. The other prices
actual two-sided normal balls via selected chords of each true world map.
"""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from finite_rotation_coframe import setup,evaluate,groups,metrics,physical
OUT=Path("whole_tube_native")
OUT.mkdir(exist_ok=True)
TAU=1.174


def localized(per,Q,n,m):
    g=setup(per,Q,n,m)
    s=g["s"];r=g["r"];q=2*np.pi*np.arange(Q)/Q;mid=g["mid"]
    new=[];reg=[]
    for lo,hi in [(per,2*per),(3*per,4*per)]:
        for l,u in ((s[lo],s[hi]),(2*g["S"]-s[hi],2*g["S"]-s[lo])):
            w=.80*(u-l);x=(s-(u+l)/2)/w
            z=np.maximum(0.,1-x*x)
            a=z**4;ad=-8*x*z**3/w
            for k in (0,2,3,4):
                for phase in range(1+(k!=0)):
                    co=np.sin(k*q) if phase else np.cos(k*q)
                    dq=k*np.cos(k*q) if phase else -k*np.sin(k*q)
                    for ax in range(3):
                        col=np.zeros((3,len(s),Q,3))
                        col[0,:,:,ax]=a[:,None]*co
                        col[1,:,:,ax]=ad[:,None]*co
                        col[2,:,:,ax]=(a/np.maximum(r,1e-18))[:,None]*dq
                        new.append(col);reg.append(.00025*(1+k*k)/w)
    g["old"]=len(g["regular"])
    g["regular"]=np.r_[g["regular"],reg]
    g["W"]=np.concatenate([g["W"],np.stack(new,axis=-1)],axis=-1)
    return g


def shape(g,P):
    curl,gap,X,U,A=evaluate(g,P,True)
    Q=g["Q"];r=g["r"][1:-1,None,None,None]
    freq=(1j*np.fft.fftfreq(Q)*Q)[None,:,None,None]
    def dq(y,k):return np.fft.ifft(np.fft.fft(y,axis=1)*freq**k,axis=1).real
    V=dq(X,1)[1:-1]/r; M=dq(U,1)[1:-1]/r; B=dq(X,2)[1:-1]/r**2
    E=X[1:-1];S=U[1:-1];n=np.cross(V,S);area=np.linalg.norm(n,axis=-1)
    n/=np.maximum(area,1e-20)[...,None]
    dot=lambda v,w:np.sum(v*w,axis=-1)
    e,f,h=dot(S,S),dot(S,V),dot(V,V)
    a,b,c=dot(n,A[1:-1]),dot(n,M),dot(n,B)
    npoles=np.cross(U[[0,-1]],np.roll(U[[0,-1]],-Q//4,axis=1))*np.array([-1.,1.])[:,None,None,None]
    npoles/=np.maximum(1.e-20,np.linalg.norm(npoles,axis=-1))[...,None]
    nall=np.concatenate([n.reshape(-1,P.shape[1],3),npoles[:,0]],axis=0)
    xall=np.concatenate([E.reshape(-1,P.shape[1],3),X[[0,-1],0]],axis=0)
    return X,xall,nall,area,(e,f,h),(a,b,c),curl,gap


def center(X,N):
    x=X[:,0];n=N[:,0]
    G=np.c_[n,np.ones(len(n))]
    sol=linprog([0.,0.,0.,-1.],A_ub=G,b_ub=np.sum(x*n,axis=1),bounds=[(None,None)]*4,method="highs")
    if not sol.success:raise ValueError(sol.message)
    return sol.x


def worst_pairs(X,N):
    v=X[:,0];n=N[:,0];hits=[];bound=1e20;indices=[0,0]
    # Federer upper bounds use every ordered pair. Distinct coinciding
    # positions are handled separately from the zero diagonal.
    for k in range(0,len(v),64):
        dd=v[None,:,:]-v[k:k+64,None,:]
        dist2=np.einsum("ijk,ijk->ij",dd,dd)
        dot=np.abs(np.einsum("ijk,ik->ij",dd,n[k:k+64]))
        ratio=np.divide(dist2,2*dot,out=np.full_like(dist2,np.inf),where=(dot>1e-10)&(dist2>1e-12))
        ix=np.unravel_index(np.argmin(ratio),ratio.shape)
        if ratio[ix]<bound:bound=float(ratio[ix]);indices=[k+int(ix[0]),int(ix[1])]
        d=np.sqrt(np.maximum(dist2,1e-12))
        violation=(2*TAU*dot-dist2)/np.maximum(d,.15)
        for j in range(len(dd)):
            j2=int(np.argmax(violation[j]))
            if violation[j,j2]>0:hits.append((float(violation[j,j2]),k+j,j2))
    hits.sort(reverse=True)
    return [(i,j) for _,i,j in hits[:56]],bound,indices


def active(g,P,sets,style):
    X,x,n,*rest=shape(g,P[:,None])
    ids=int(np.argmax(metrics(g,X,sets)[:,0]))
    c=center(x,n)
    pairs,reach,_=worst_pairs(x,n)
    return ids,c,pairs,reach


def residual(g,P,sets,A,style,last):
    d=len(g["regular"]);ntr=P.shape[1];v=P[:d]
    X,x,n,ar,(e,f,h),(a,b,c),curl,gap=shape(g,v)
    ids,oldcenter,pairs,_=A
    wt=g["wt"][1:-1,:,None]
    vals=[]
    def add(y,dim):vals.append(np.moveaxis(y,dim,0).reshape(ntr,-1))
    add(2.6*g["wt"][:,:,None,None]*curl,2)
    add(.7*gap/np.sqrt(g["Q"]),1)
    for u in (e-1,np.sqrt(2.)*f,h-1):add(wt*u,2)
    add(.6*wt*np.log(np.maximum(.01,ar)),2)
    for beta in np.pi*np.arange(6)/6:
        s=np.sin(beta);t=np.cos(beta)
        form=a*t*t+2*b*s*t+c*s*s
        metric=e*t*t+2*f*s*t+h*s*s
        add(3.*wt*np.maximum(0.,abs(form)-.84*metric),2)
    if style=="star":
        support=np.einsum("ijk,ijk->ij",n,x-P[d:].T[None,:,:])
        add(2.4*np.maximum(1.19-support,0.)/np.sqrt(len(x)),1)
    else:
        if pairs:
            i,j=np.array(pairs).T
            delta=x[j]-x[i];dist=np.linalg.norm(delta,axis=-1)
            normal=np.abs(np.sum(delta*n[i],axis=-1))
            add(1.75*np.maximum(0.,2*TAU*normal-dist**2)/(np.maximum(dist,.15)*np.sqrt(56)),1)
    if last:
        D=metrics(g,X,sets)[ids]
        add(2.8*np.minimum(0.,D-2.358)[:,None],0)
    add((g["regular"][:,None]*v).T,0)
    return np.concatenate(vals,axis=1)


def jac(g,x,sets,A,style,terminal):
    v=residual(g,x[:,None],sets,A,style,terminal)[0];J=np.empty((len(v),len(x)))
    eps=1.5e-6
    for i in range(0,len(x),8):
        ids=np.arange(i,min(i+8,len(x)))
        p=np.repeat(x[:,None],len(ids),axis=1);p[ids,np.arange(len(ids))]+=eps
        J[:,ids]=((residual(g,p,sets,A,style,terminal)-v)/eps).T
    return v,J


def evaluate_movie(g,words,sets,style,need):
    T,d=words.shape;p=len(g["regular"])
    aug=np.vstack([np.zeros(d),words])
    H=np.zeros((T*d,T*d)) if need else None
    grad=np.zeros(T*d) if need else None
    value=0.
    for t in range(T):
        for frac in (.5,1.):
            x=aug[t]*(1-frac)+aug[t+1]*frac
            goals=active(g,x[:p],sets,style)
            last=(t==T-1 and frac==1.)
            if need:
                v,J=jac(g,x,sets,goals,style,last)
                G=J.T@J;b=J.T@v
                blocks=[(t,frac)]+([(t-1,1-frac)] if t and frac<1. else [])
                for i,w in blocks:
                    grad[i*d:(i+1)*d]+=w*b
                    for j,y in blocks:H[i*d:(i+1)*d,j*d:(j+1)*d]+=w*y*G
            else:v=residual(g,x[:,None],sets,goals,style,last)[0]
            value+=v@v
    return value,H,grad


def audit(g,words,sets,dense):
    rows=[];p=len(g["regular"])
    stack=np.vstack([np.zeros(words.shape[1]),words])
    for i in range(len(words)):
        for t in dense:
            v=(1-t)*stack[i,:p]+t*stack[i+1,:p]
            a=physical(g,v,sets)
            X,x,n,*_=shape(g,v[:,None])
            cen=center(x,n);pairs,ub,ij=worst_pairs(x,n)
            polar=X[[-1,0],0,0]
            a.update(ratioUsingTightDiameter=float(a['lower']/11.74),optSupport=float(cen[3]),center=cen[:3].tolist(),pairBound=ub,pair=ij,
                     poleChord=float(np.linalg.norm(polar[1]-polar[0])))
            rows.append(a)
    return dict(endpoint=rows[-1],worstG=max(a["G"] for a in rows),maxC=max(a["C"] for a in rows),
                minArea=min(a["area"] for a in rows),minSupport=min(a["optSupport"] for a in rows),
                smallestPairBound=min(a["pairBound"] for a in rows),rows=rows)


def run(per,Q,n,m,steps,style):
    g=localized(per,Q,n,m);sets=groups(g);p=len(g["regular"])
    raw=np.load(Path("previous")/f"rotations_{n}_{m}.npy",allow_pickle=False)
    assert raw.shape==(4,g["old"])
    words=np.zeros((4,p+(3 if style=="star" else 0)))
    words[:,:g["old"]]=raw
    if style=="star":
        for j in range(4):
            _,x,norm,*_=shape(g,words[j,:p,None])
            words[j,p:]=center(x,norm)[:3]
    start=words.copy();trust=.002;history=[]
    for it in range(steps):
        old,H,b=evaluate_movie(g,words,sets,style,True)
        H.flat[::len(b)+1]+=trust
        step=np.linalg.solve(H,-b).reshape(words.shape)
        used=0.
        for frac in (1.,.5,.25,.125,.05,.02):
            v=words+frac*step
            # A finite, shape-derived mark is required at all accepted
            # terminal iterates. No intermediate position data are imposed.
            _,_,XX=evaluate(g,v[-1,:p,None])
            if metrics(g,XX,sets).max()<2.35:continue
            new,_,_=evaluate_movie(g,v,sets,style,False)
            if new<old:words=v;used=frac;break
        trust=max(5e-5,trust*.7) if used else min(200.,trust*4)
        history.append([it,float(old),used,trust])
    fine=localized(per+8,Q*2,n,m);fs=groups(fine)
    first=audit(fine,start,fs,(.5,1.));end=audit(fine,words,fs,(.25,.5,.75,1.))
    (OUT/f"dense_{style}.json").write_text(json.dumps(dict(start=first,end=end,history=history)))
    np.save(OUT/f"word_{style}.npy",words)
    del first["rows"],end["rows"]
    return dict(style=style,train=[per,Q],fine=[per+8,2*Q],old=g["old"],unknowns=words.size,
                originalSteps=steps,accepted=sum(h[2]>0 for h in history),start=first,end=end)


if __name__=="__main__":
    allrows=[]
    for opt in [(6,16,2,3,7,"star"),(8,16,3,4,9,"balls")]:
        row=run(*opt);allrows.append(row)
        print("WHOLE-TUBE",json.dumps(row),flush=True)
        (OUT/"mathematics.json").write_text(json.dumps(allrows,indent=2))
