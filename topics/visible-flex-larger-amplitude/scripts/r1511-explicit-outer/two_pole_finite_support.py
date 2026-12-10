"""Two-sided finite-amplitude support-potential continuation on one physical sphere.

Potential phi=|X|^2/2 and u^2=2phi-|grad phi|_g^2. The scalar
Gauss defect drives both Codazzi defects. Develop each meridian from
each regular pole, compare the complete equatorial frames, then blend
the actual positions on a fixed broad overlap. The final audits use this
single closed world map and eight material points, with free end poses.
"""
import json
from pathlib import Path
import numpy as np
from scipy.special import eval_jacobi
from hard_chord_full_movie import reference, radial
from full_opposite_ring_movie import CENTER, RING
from free_material_movie import radial_fields
OUT=Path("finite_support_native")
OUT.mkdir(exist_ok=True)


def grid(per,Q,degree,high):
    h=reference(*CENTER,per,True)
    S=h[0,-1];mid=len(h[0])-1
    s,r,z,p,c,k=np.c_[h,h[:,-2::-1]]
    s[mid+1:]=2*S-s[mid+1:]
    z[mid+1:]*=-1;p[mid+1:]*=-1
    q=np.arange(Q)*2*np.pi/Q
    cr=np.cos(q);si=np.sin(q);safe=r.copy();safe[[0,-1]]=1.
    nor=r*c-z*p;ps=r*p+z*c
    az=c/safe;az[[0,-1]]=k[[0,-1]]
    E=np.stack(np.broadcast_arrays(p[:,None]*cr,p[:,None]*si,c[:,None]+0*q),axis=-1)
    T=np.stack(np.broadcast_arrays(-si+0*r[:,None],cr+0*r[:,None],np.zeros((len(r),Q))),axis=-1)
    N=np.cross(T,E)
    labels=[(j,n,phase,odd) for j in range(high+1)
            for phase in range(1+(j>0)) for odd in (0,1) for n in range(degree)]
    B=np.zeros((6,len(r),Q,len(labels)))
    a=np.pi/(2*S)
    for index,(j,n,phase,odd) in enumerate(labels):
        w,d,dd=radial(s,S,j,n,odd)
        v=np.sin(j*q) if phase else np.cos(j*q)
        vq=j*np.cos(j*q) if phase else -j*np.sin(j*q)
        parts=[w[:,None]*v,d[:,None]*v,(w/safe)[:,None]*vq,dd[:,None]*v,
               (d/safe-p*w/safe**2)[:,None]*vq,
               (p*d/safe-j*j*w/safe**2)[:,None]*v]
        B[:,:,:,index]=np.array(parts)
        beta=.5 if odd else -.5
        P=eval_jacobi(n,j,beta,1.)
        P1=.5*(n+j+beta+1)*eval_jacobi(n-1,j+1,beta+1,1.) if n else 0.
        for ip,sign in [(0,1.),(-1,-1.)]:
            # Regular pole chart is the tangent xy plane. E0=sign*er.
            par=sign if odd else 1.
            B[:,ip,:,index]=0.
            if j==0:
                B[0,ip,:,index]=par*P
                B[[3,5],ip,:,index]=-par*a*a*(odd*P+4*P1)
            if j==1:
                B[1,ip,:,index]=sign*par*a*P*v
                B[2,ip,:,index]=par*a*P*vq
            if j==2:
                B[3,ip,:,index]=2*par*a*a*P*v
                B[4,ip,:,index]=sign*par*a*a*P*vq
                B[5,ip,:,index]=-2*par*a*a*P*v
    idx=np.flatnonzero(np.abs(r-RING)<2e-10)
    assert len(idx)==2
    weight=np.sqrt(np.maximum(.04,r/r.max()))[:,None]+q*0
    return dict(s=s,r=r,z=z,p=p,c=c,k=k,az=az,ps=ps,u=nor,K=k*az,
                E=E,T=T,N=N,B=B,labels=labels,S=S,Q=Q,mid=mid,
                rings=idx,wt=weight/np.sqrt(np.sum(weight**2)))


def state(g,A,pick=None):
    if A.ndim==1:A=A[:,None]
    B=g["B"] if pick is None else g["B"][:,:,pick,:]
    b,bs,bt,aa,ab,dd=np.einsum("kijc,cn->kijn",B,A,optimize=True)
    col=lambda name:g[name][:,None,None]
    u2=col("u")**2+2*b-2*col("ps")*bs-bs*bs-bt*bt
    u=np.sqrt(np.maximum(.36,u2))
    L=(aa-col("k")*col("u"))/u
    M=ab/u;P=(dd-col("az")*col("u"))/u
    d=L*P-M*M-col("K")
    return u2,u,bs+col("ps"),bt,L,M,P,d


def skew_exp(v):
    sq=np.einsum("...i,...i->...",v,v)
    th=np.sqrt(sq)
    x,y,z=np.moveaxis(v,-1,0)
    K=np.zeros(v.shape[:-1]+(3,3))
    K[...,0,1]=-z;K[...,1,0]=z;K[...,0,2]=y
    K[...,2,0]=-y;K[...,1,2]=-x;K[...,2,1]=x
    return np.eye(3)+np.sinc(th/np.pi)[...,None,None]*K+(
        .5*np.sinc(th/(2*np.pi))**2)[...,None,None]*(K@K)


def world(g,A,pick,full):
    # state axes are (s, material angle, simultaneous coefficient trials).
    u2,u,phi_s,bt,L,M,_,_=state(g,A,pick)
    E0=g["E"][:,pick,None,:]; T0=g["T"][:,pick,None,:];N0=g["N"][:,pick,None,:]
    v=(L+g["k"][:,None,None])[...,None]*T0-M[...,None]*E0
    step=.5*np.diff(g["s"])[:,None,None,None]*(v[1:]+v[:-1])
    trans=skew_exp(step)
    mid=g["mid"]
    both=np.broadcast_to(np.eye(3),trans.shape[1:]).copy()
    runs=[]
    for lo,hi,di in ((0,len(g["s"]),1),(len(g["s"])-1,-1,-1)):
        Q=both.copy();store={}
        for k in range(lo,hi,di):
            if full or k==mid or k in g["rings"]:store[k]=Q
            if k+di!=hi:Q=Q@(trans[k] if di>0 else np.swapaxes(trans[k-1],-2,-1))
        runs.append(store)
    left,right=runs
    align=left[mid][0]@np.swapaxes(right[mid][0],-2,-1)
    Y0=phi_s[...,None]*E0+bt[...,None]*T0+u[...,None]*N0
    def mult(Q,v):return (Q@v[...,None])[...,0]
    al=align[None,...]
    if not full:
        lo,hi=g["rings"]
        xyz=np.concatenate([mult(left[lo],Y0[lo]),mult(al@right[hi],Y0[hi])],axis=0)
        mis=left[mid]-al@right[mid]
        return xyz,mis
    ql=np.stack([left[i] for i in range(len(g["s"]))])
    qr=al@np.stack([right[i] for i in range(len(g["s"]))])
    xl,xr=mult(ql,Y0),mult(qr,Y0)
    el,er=mult(ql,E0),mult(qr,E0)
    nl,nr=mult(ql,N0),mult(qr,N0)
    scale=.68*g["S"]
    t=np.clip((g["s"]-.66*g["S"])/scale,0,1)
    chi=(1-10*t**3+15*t**4-6*t**5)[:,None,None,None]
    ds=(-30*t*t+60*t**3-30*t**4)[:,None,None,None]/scale
    dds=(-60*t+180*t*t-120*t**3)[:,None,None,None]/scale**2
    X=chi*xl+(1-chi)*xr
    U=chi*el+(1-chi)*er+ds*(xl-xr)
    A2=L[...,None]*(chi*nl+(1-chi)*nr)+2*ds*(el-er)+dds*(xl-xr)
    return X[:,:,0],U[:,:,0],A2[:,:,0],np.max(np.abs(ql[mid]-qr[mid]))


def procrustes(X,X0):
    # X=(8, simultaneous trial, 3), same eight actual material labels.
    V=X-X.mean(axis=0)
    Y=X0-X0.mean(axis=0)
    cov=np.einsum("ia,inb->nab",Y,V)
    L,_,R=np.linalg.svd(cov)
    diff=V-np.einsum("ia,nab->inb",Y,L@R)
    return np.sqrt(np.mean(np.sum(diff**2,axis=-1),axis=0))


def row(g,x,target,marks,need):
    u2,u,ps,bt,L,M,N,d=[a[:,:,0] for a in state(g,x)]
    B=g["B"];wt=g["wt"]
    if need:
        du2=2*(B[0]-ps[:,:,None]*B[1]-bt[:,:,None]*B[2])
        dD=(N[:,:,None]*B[3]+L[:,:,None]*B[5]-2*M[:,:,None]*B[4])/u[:,:,None]
        dD-=(d+g["K"][:,None])[:,:,None]*du2/np.maximum(u2,.36)[:,:,None]
    entries=[(4*wt*d,(4*wt[:,:,None]*dD).reshape(-1,len(x)) if need else None)]
    ia=u2<1.21
    if ia.any():
        entries.append((wt[ia]*(u2[ia]-1.21),
                        wt[ia,None]*du2[ia] if need else None))
    # The full measured spectral curvature of this scalar trial is audited
    # separately from the curvature of the welded physical world.
    for a in np.pi*np.arange(6)/6:
        co=np.cos(a);si=np.sin(a)
        cur=L*co*co+2*M*si*co+N*si*si
        bad=abs(cur)>.82
        if bad.any():
            j=None
            if need:
                dc=(B[3]*co*co+2*B[4]*co*si+B[5]*si*si)/u[:,:,None]
                dc-=.5*cur[:,:,None]*du2/np.maximum(u2,.36)[:,:,None]
                j=(wt[bad]*np.sign(cur[bad]))[:,None]*dc[bad]
            entries.append((wt[bad]*(np.abs(cur[bad])-.82),j))
    pick=np.arange(0,g["Q"],g["Q"]//4)
    eps=2e-6
    par=np.c_[x,x[:,None]+eps*np.eye(len(x))] if need else x[:,None]
    X,mis=world(g,par,pick,False)
    dist=procrustes(X,marks)
    vals=np.concatenate([1.4*(dist-target)[:,None],
                         .16*np.moveaxis(mis,1,0).reshape(len(dist),-1)],axis=1)
    entries.append((vals[0],((vals[1:]-vals[0])/eps).T if need else None))
    reg=np.array([.00012*(1+j*j+n*n) for j,n,_,_ in g["labels"]])
    entries.append((reg*x,np.diag(reg) if need else None))
    return np.concatenate([e.ravel() for e,_ in entries]),(
        np.vstack([j for _,j in entries]) if need else None),float(dist[0])


def first(g,per,mix):
    vv=radial_fields(per)
    target=np.zeros((len(g["s"]),g["Q"]))
    q=2*np.pi*np.arange(g["Q"])/g["Q"]
    for j,amp,ang in [(2,mix[0],0.),(3,mix[1],.41)]:
        k=2*(j-2)
        a=np.r_[0,vv[:,k],0];f=np.r_[0,vv[:,k+1],0]
        z=(g["r"]*a+g["z"]*f)[:,None]*np.cos(j*q-ang)
        target+=amp*z/max(np.max(np.abs(z)),1e-20)
    return np.linalg.lstsq(g["B"][0].reshape(target.size,-1),
                           target.ravel(),rcond=2e-12)[0]


def audit(g,a,marks):
    Q=g["Q"];pick=np.arange(Q)
    X,U,A,jump=world(g,a,pick,True)
    fq=np.fft.fftfreq(Q)*Q
    derivative=lambda y,order:np.fft.ifft(np.fft.fft(y,axis=1)*(1j*fq[None,:,None])**order,axis=1).real
    r=g["r"][1:-1,None,None]
    V=derivative(X,1)[1:-1]/r
    B=derivative(X,2)[1:-1]/r**2
    Ym=derivative(U,1)[1:-1]/r
    Xmid=X[1:-1];U=U[1:-1];A=A[1:-1]
    N=np.cross(V,U);area=np.linalg.norm(N,axis=2)
    N/=np.maximum(area,1e-16)[:,:,None]
    dot=lambda x,y:np.einsum("ijk,ijk->ij",x,y)
    E,F,G=dot(U,U),dot(U,V),dot(V,V)
    L,M,P=dot(N,A),dot(N,Ym),dot(N,B)
    H=(L*G-2*M*F+P*E)/(2*np.maximum(area**2,1e-30))
    K=(L*P-M*M)/np.maximum(area**2,1e-30)
    ev=.5*abs(E+G-2)+np.hypot(.5*(E-G),F)
    named=np.concatenate([X[i,::Q//4] for i in g["rings"]])[:,None,:]
    D=float(procrustes(named,marks)[0])
    u2,u,_,_,Lc,Mc,Pc,d=state(g,a)
    Cpole=np.max(.5*abs((Lc+Pc)[[0,-1]])+np.hypot(.5*(Lc-Pc)[[0,-1]],Mc[[0,-1]]))
    return dict(G=float(np.max(ev)),E=float(np.max(abs(E-1))),F=float(np.max(abs(F))),
                Q=float(np.max(abs(G-1))),C=float(max(Cpole,np.max(abs(H)+np.sqrt(np.maximum(0,H**2-K))))),
                area=float(area.min()),support=float(min(dot(N,Xmid).min(),u[[0,-1]].min())),
                scalarGauss=float(np.max(abs(d))),u2=float(u2.min()),frameJump=float(jump),
                marks=D,ratio=D/12.10)


def run(per,Q,degree,highest,iterations,mix):
    g=grid(per,Q,degree,highest)
    fine=grid(2*per+12,2*Q,degree,highest)
    d=len(g["labels"]);zero=np.zeros(d)
    def baseline(m):
        want=np.arange(0,m["Q"],m["Q"]//4)
        X,_=world(m,zero,want,False);return X[:,0]
    marks=baseline(g);fm=baseline(fine)
    direction=first(g,per,mix)
    scales=(.15,.40,.75,1.2,1.85,2.435)
    x=.3*direction;old=np.zeros_like(x);records=[];words=[]
    for goal in scales:
        trust=.002
        history=[]
        for it in range(iterations):
            y,J,ds=row(g,x,goal,marks,True)
            H=J.T@J;H.flat[::d+1]+=trust
            step=np.linalg.solve(H,-J.T@y)
            used=0.;val=y@y
            for f in (1.,.5,.25,.1,.04,.015):
                xx=x+f*step
                if state(g,xx)[0].min()<.7:continue
                v,_,_=row(g,xx,goal,marks,False)
                if v@v<val: x=xx;used=f;break
            trust=max(2e-5,trust*.65) if used else min(30.,trust*3)
            history.append([float(val),float(ds),used])
        audits=[audit(fine,(1-t)*old+t*x,fm) for t in (.25,.5,.75,1.)]
        records.append(dict(target=goal,accepted=sum(v[-1]>0 for v in history),
                            endpoint=audits[-1],spanGram=max(v["G"] for v in audits),
                            spanC=max(v["C"] for v in audits),minArea=min(v["area"] for v in audits)))
        words.append(x.copy());old=x.copy()
    np.save(OUT/f"actual_potential_{degree}_{highest}.npy",np.array(words))
    return dict(nodes=[per,Q],fine=[2*per+12,2*Q],modes=highest,degree=degree,unknowns=d,
                iterations=iterations,mix=mix,baseline=audit(fine,zero,fm),stages=records)


if __name__=="__main__":
    results=[]
    for opts in ((6,16,3,4,12,[1.,.53]),(8,20,4,5,17,[-.63,1.])):
        result=run(*opts);results.append(result)
        print("FINITE-SUPPORT",json.dumps(result),flush=True)
        (OUT/"mathematics.json").write_text(json.dumps(results,indent=2))
