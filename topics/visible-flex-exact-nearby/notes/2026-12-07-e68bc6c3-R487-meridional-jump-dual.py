"""Directed meridional jumped tests on the two physical finite angular spaces.

A ball X stores a binary64 center and an outward radius; all arrays are
runner-local. The kernels use exact positive dyadic rates, including the
arbitrary Neumann evaluation rates. Only the input H1 norm uses 1+9*j*j.
"""
import json
import sys
from pathlib import Path
from functools import lru_cache
import numpy as np

ROUND=4.e-13
TINY=1.e-250
def inflate(x):
    return np.nextafter(np.maximum(0.,x)*(1+ROUND)+TINY,np.inf)
class Ball:
    def __init__(self,c,r=0.):
        self.c=np.asarray(c);self.r=np.asarray(r)
    def __getitem__(self,k):
        return Ball(self.c[k],np.broadcast_to(self.r,self.c.shape)[k])
    def __add__(self,b):
        if not isinstance(b,Ball):b=Ball(b)
        c=self.c+b.c
        return Ball(c,inflate(self.r+b.r+ROUND*(abs(self.c)+abs(b.c))))
    __radd__=__add__
    def __neg__(self):return Ball(-self.c,self.r)
    def __sub__(self,b):return self+(-b)
    def __rsub__(self,a):return -self+a
    def __mul__(self,b):
        if not isinstance(b,Ball):b=Ball(b)
        c=self.c*b.c
        return Ball(c,inflate(abs(self.c)*b.r+abs(b.c)*self.r+self.r*b.r+ROUND*abs(c)))
    __rmul__=__mul__
    def inv(self):
        q=abs(self.c)-self.r-ROUND*abs(self.c)
        if np.any(q<=0.):raise ArithmeticError('interval denominator touches zero')
        c=1/self.c
        return Ball(c,inflate(abs(c)*self.r/q+ROUND*abs(c)))
    def __truediv__(self,b):return self*(b if isinstance(b,Ball) else Ball(b)).inv()
    def T(self):return Ball(self.c.swapaxes(-1,-2),np.broadcast_to(self.r,self.c.shape).swapaxes(-1,-2))
    def matmul(self,b):
        c=self.c@b.c
        q=abs(self.c)@abs(b.c)
        return Ball(c,inflate(abs(self.c)@b.r+self.r@abs(b.c)+self.r@b.r+ROUND*q))
    def mag(self):return inflate(abs(self.c)+self.r)
def stack(xs,axis=0):
    return Ball(np.stack([x.c for x in xs],axis),np.stack([np.broadcast_to(x.r,x.c.shape) for x in xs],axis))
def cat(xs,axis=-1):
    return Ball(np.concatenate([x.c for x in xs],axis),np.concatenate([np.broadcast_to(x.r,x.c.shape) for x in xs],axis))
def midpoint_hull(l,r):
    c=(l+r)*.5
    return Ball(c,inflate(np.maximum(c-l,r-c)+ROUND*(abs(l)+abs(r))))
def series(x):
    return Ball(x[...,0],inflate(np.sum(abs(x[...,1:]),axis=-1)))
def mat(v,j,chan):
    i=j[:,None];k=j[None,:]
    p=v[:,i+k];d=v[:,abs(i-k)]
    if chan==1:return (p+d*np.sign(k-i))*(1.5*k)
    if chan==2:return (p-d)*(4.5*i*k)
    return (p+d)*(-.5)
def expminus_point(x):
    if np.any(x<0.) or np.max(x)>1000.:raise ArithmeticError('exponential domain')
    # Evaluate exp(-x/2048) to degree 16, |x/2048|<1/2. Taylor
    # remainder < 0.5^17/17! < 2.2e-20. The positive absolute sum
    # is < 1.65, so the 32 rounded arithmetic operations cost < 1e-14.
    y=-x/2048
    p=np.ones_like(x,dtype=float)
    for k in range(16,0,-1):p=1+y*p/k
    err=np.full_like(p,1.1e-14)
    for k in range(11):
        err=inflate(2*abs(p)*err+err*err+2.e-15*p*p)
        p=p*p
    return Ball(p,err)
def expminus(x):
    # Monotone endpoint evaluation is important deep inside the annulus.
    scale=ROUND*(abs(x.c)+x.r)+TINY
    l=expminus_point(np.maximum(0.,x.c+x.r+scale))
    u=expminus_point(np.maximum(0.,x.c-x.r-scale))
    return midpoint_hull(np.maximum(0.,l.c-l.r),np.minimum(1.,u.c+u.r))
def true_inverse(D):
    L=np.linalg.inv(D.c)
    eye=np.broadcast_to(np.eye(D.c.shape[-1]),D.c.shape)
    prod=L@D.c
    C=inflate(abs(eye-prod)+abs(L)@D.r+ROUND*(eye+abs(L)@abs(D.c)))
    v=inflate(np.max(C.sum(axis=-1),axis=-1))
    if np.max(v)>=.25:raise ArithmeticError('interval matrix preconditioner too wide')
    t=inflate(C@abs(L));t2=inflate(C@t)
    tail=inflate(v/(1-v)*np.max(t2,axis=-2).max(axis=-1))
    return Ball(L,inflate(t+t2+tail[:,None,None]))
def trig_cells(m,K=1024):
    j=np.arange(m+1)[:,None];k=np.arange(K+1)[None,:]
    # Exact integer-reduced π-grid, pi in [3.141592653589792,3.141592653589795].
    def cs(t):
        t=(t%(2*K));sg=np.where(t>K//2,np.where(t<3*K//2,-1.,1.),1.)
        r=np.abs(((t+K//2)%K)-K//2)*np.pi/K
        u=-r*r;v=np.ones_like(r)
        for q in range(12,0,-1):v=1.+u*v/((2*q-1)*(2*q))
        # pi/2 to degree 24; scalar absolute summation error < 4e-14.
        return sg*v
    ph=j*k;w=(np.pi/(2*K)+1e-15)*j
    c=cs(ph);ss=cs(K//2-ph)
    return [Ball(c,inflate(np.broadcast_to(w,c.shape)+1e-13)),Ball(-3*j*ss,inflate(3*j*(w+1e-13)+np.zeros_like(ss)))]

def compact_profiles(t):
    # The exact profile is the convolution of the centered two primitives with
    # a fixed nonnegative unit mass supported on [0,1/1024]. On each full
    # interval include every possible translation before estimating the hull.
    h=1/256;a=1/256;ell=7/32;eps=1/1024
    yl=(6.230920331077976-t[1:])/h-eps-2.e-11
    yh=(6.230920331077981-t[:-1])/h+2.e-11
    c=[np.zeros(len(yl)) for k in range(3)]
    r=[np.zeros(len(yl)) for k in range(3)]
    for i in np.where((yh>=a)&(yl<=a+4*ell))[0]:
        lo,hi=max(a,yl[i]),min(a+4*ell,yh[i])
        points=[lo,hi]+[a+x*ell for x in range(5) if lo<=a+x*ell<=hi]
        q=[];qp=[]
        for y in points:
            v=[max(0.,y-a-b*ell) for b in [0,1,3,4]]
            q.append(h*h*.5*(v[0]**2-2*v[1]**2+2*v[2]**2-v[3]**2))
            qp.append(-h*(v[0]-2*v[1]+2*v[2]-v[3]))
        qpp=[]
        for l0,r0,k in [(-np.inf,a,0),(a,a+ell,1),(a+ell,a+3*ell,-1),(a+3*ell,a+4*ell,1),(a+4*ell,np.inf,0)]:
            if yl[i]<=r0 and yh[i]>=l0:qpp.append(k)
        if yl[i]<=a or yh[i]>=a+4*ell:q.append(0.);qp.append(0.)
        for j,(xx,fee) in enumerate([(q,4.e-18),(qp,4.e-16),(qpp,1.e-14)]):
            bl,br=min(xx)-fee,max(xx)+fee
            c[j][i]=(bl+br)*.5;r[j][i]=max(c[j][i]-bl,br-c[j][i])+fee
    return tuple(Ball(x,inflate(y)) for x,y in zip(c,r))

def read_matrices(dest,m,phase=False):
    cl=np.asarray(json.loads((dest/"ritz-clock.json").read_text()),dtype=float)
    idx=cl[:,2].astype(int);t=np.r_[cl[:,0],cl[-1,1]];N=len(idx);j=np.arange(m+1)
    if np.any(cl[1:,0]!=cl[:-1,1]) or t[0]!=0 or t[-1]<11.96:raise ValueError('incomplete coefficient clock')
    all=np.memmap(dest/'ritz-coefficients.bin',dtype='<f8',mode='r',shape=(N,8,15,4))
    x=series(all[idx]);D,S,G,V=[mat(x[:,k,:],j,k) for k in range(4)]
    par=[]
    for a in [3,11]:
        du=series(cl[:,a:a+4]);gv=series(cl[:,a+4:a+8])
        par.append((du[:,None]*x[:,4,:m+1],gv[:,None]*x[:,5,:m+1]+du[:,None]*x[:,6,:m+1]))
    par.append((Ball(np.zeros((N,m+1)),np.zeros((N,m+1))),x[:,7,:m+1]))
    if phase:
        d,dp,dpp=compact_profiles(t)
        par.append((dp[:,None]*x[:,4,:m+1],d[:,None]*x[:,5,:m+1]+dp[:,None]*x[:,6,:m+1]))
    return t,D,S,G+V,par
def whole_targets(values,where):return values[where]
def weighted_gram(A,w):
    return A.T().matmul(A*Ball(w[:,None],np.zeros_like(w)[:,None]))
def both_states(rates,h,Q,keep,reverse=False):
    # Compare one scalar recurrence entry to constant lower and upper Q on
    # each closed source cell. Every partial cell remains between the starting
    # value and the two enclosures produced with the endpoint recurrences.
    a=expminus(h[:,None,None]*rates);b=(Ball(1.)-a)/rates
    state=Ball(np.zeros(Q.c.shape[1:]),np.zeros(Q.c.shape[1:]))
    co=np.empty((sum(keep),*Q.c.shape[1:]),dtype=float);re=co.copy()
    inds=np.cumsum(keep)-1
    for i in (range(len(keep)-1,-1,-1) if reverse else range(len(keep))):
        then=a[i]*state+b[i]*Q[i]
        if keep[i]:
            lv=np.minimum(state.c-state.r,then.c-then.r);hv=np.maximum(state.c+state.r,then.c+then.r)
            z=midpoint_hull(lv,hv);co[inds[i]]=z.c;re[inds[i]]=z.r
        state=then
    return Ball(co,re)
def functionals(dest,m,ratefactor,loaded,normal=None):
    t,D,S,G,par=loaded;e=m+1;j=np.arange(e);n=3*j
    o=np.where(j,3*j,1.).astype(float);lam=o*ratefactor
    rates=np.r_[lam,o];pair=rates[:,None]+rates[None,:]
    weights=np.where(j,.5,1.);ome2=1+n*n;HW=Ball(1/weights,np.zeros(e));HW0=Ball(1/(weights*ome2),ROUND/(weights*ome2))
    Hlen=Ball(t[1:]-t[:-1],inflate(ROUND*(abs(t[:-1])+abs(t[1:]))))
    tcell=midpoint_hull(t[:-1],t[1:]);N=len(t)-1;T=Ball(t[-1])
    keep=(t[1:]>=4.67141821484562)&(t[:-1]<=6.23092033107799)
    zeta=trig_cells(m)
    hit=np.where(keep)[0];invD=true_inverse(D[keep]);sm=S[keep].T()
    tot=None;param=None
    for sign in [1,-1]:
        d=tcell if sign==1 else T-tcell
        e2=expminus(d[:,None]*(2*lam));A=(1+e2)*lam;B=(1-e2)*sign
        e3=expminus(d[:,None]*(2*o));C=(1-e3)*(-sign);F=(1+e3)*(-o)
        eye=np.eye(e)
        L1=cat([D*A[:,None,:]+S*B[:,None,:],C[:,None,:]*eye])
        L0=cat([S.T()*A[:,None,:]+G*B[:,None,:],F[:,None,:]*eye])
        # Weights are exact rationals; charge their float enclosures.
        GG=L1.T().matmul(L1*HW[None,:,None])+L0.T().matmul(L0*HW0[None,:,None])
        array=both_states(pair,Hlen,GG,keep,sign<0)
        ct=((1-expminus(d[keep,None]*(2*lam)))*2).inv()
        cv=(1+expminus((T-d[keep])[:,None]*(2*o)))/((1-expminus(T*(2*o)))*2)
        c=cat([ct,cv]);Gscaled=array*c[:,:,None]*c[:,None,:]
        tot=Gscaled if tot is None else tot+Gscaled
        # Three columns: original eta, additional known southern parameter,
        # and frozen auxiliary amplitude. Each column includes its signed
        # value-test and derivative-test contributions.
        source=stack([A*bp+B*bq for bp,bq in par],axis=-1)
        agg=both_states(lam[:,None]+np.zeros((e,len(par))),Hlen,source,keep,sign<0)*ct[:,:,None]
        param=agg if param is None else param+agg
    param=param-stack([bp[keep] for bp,bq in par],axis=-1)
    ident=np.broadcast_to(np.eye(e),(sum(keep),e,e))
    lift=cat([Ball(ident,np.zeros_like(ident)),sm],axis=-2)
    GE=invD.T().matmul(lift.T().matmul(tot).matmul(lift)).matmul(invD)
    PE=invD.T().matmul(param);eta=PE[:,:,0];nu=PE[:,:,1];kw=PE[:,:,2]
    # L2 material density forcing paired against each finite jumped test.
    # Both distances to the ends exceed 4.65 over the negative band.
    den=(1-expminus(Ball(4.65)*(2*lam)))*2
    fweight=Ball(weights/(lam),ROUND*weights/lam)/(den*den)
    GF=invD.T().matmul(invD*fweight[None,:,None])
    Hn=[3.264217e-8,3.908859e-8][m==7];Et=[1.602290e-9,1.814232e-9][m==7]
    if normal is not None:
        return second_jets(m,normal,keep,hit,t,invD,sm,lift,tot,param,fweight,zeta)
    angleResults=[];raw=[]
    for wave in zeta:
        result=np.zeros(len(hit));rawv=np.zeros(len(hit))
        for block in range(0,len(hit),20):
            sl=slice(block,min(block+20,len(hit)))
            def quad(Q):
                # Evaluate values on the closed angular cells by direct
                # interval substitution. Entries carry both radial and
                # floating point uncertainty.
                E=Q[sl].matmul(wave)
                v=E*wave
                center=v.c.sum(axis=1)
                rad=inflate(np.sum(v.r+ROUND*abs(v.c),axis=1))
                return inflate(np.sqrt(np.maximum(0.,center+rad)))
            def vector(U):
                z=U[sl,:,None].T().matmul(wave)
                return z.mag()[:,0,:]
            hf=quad(GE);et=vector(eta);kt=vector(kw);vt=vector(nu);ft=quad(GF)
            p1=inflate(Hn*np.sqrt(hf*hf+(et/16)**2+kt*kt))
            p2=inflate(Hn*hf+Et*et+Hn*kt)
            out=inflate(np.minimum(p1,p2)+7.620e-9*ft+7.860204e-10*vt)
            result[sl]=np.max(out,axis=1);rawv[sl]=np.max(hf,axis=1)
        angleResults.append(result);raw.append(rawv)
    return angleResults,raw
def compare_clock(dest,m,loaded):
    t,D,S,G,par=loaded;e=m+1;j=np.arange(e)
    cl=np.asarray(json.loads((dest/"ritz-clock.json").read_text()));meta=np.asarray(json.loads((dest/"strong-jump-clock.json").read_text()))
    keep=(t[1:]>4.67141821484562)&(t[:-1]<6.23092033107799)
    # The extra-equal endpoint case is absent on the calibrated original clock.
    if not np.array_equal(keep,(t[1:]>=4.67141821484562)&(t[:-1]<=6.23092033107799)):raise ValueError("turn unexpectedly equals a material knot")
    order=np.argsort(meta[:,0]);meta=meta[order]
    if not np.array_equal(t[:-1][keep],meta[:,0]) or not np.array_equal(t[1:][keep],meta[:,1]):raise ValueError("different true negative clocks")
    small=np.fromfile(dest/"strong-jump-coefficients.bin","<f8").reshape(len(meta),3,15,2)[order]
    h=Ball(small[:,:,:,0],small[:,:,:,1]);xall=np.memmap(dest/'ritz-coefficients.bin',dtype='<f8',mode='r',shape=(len(cl),8,15,4))
    x=series(xall[cl[keep,2].astype(int)]);u=midpoint_hull(meta[:,6],meta[:,7]);w=midpoint_hull(meta[:,4],meta[:,5])
    dc=midpoint_hull(meta[:,2],meta[:,3]);body=Ball(np.ones((len(meta),15))*0.,np.ones((len(meta),15))*1.31e-8)
    # D and S are positive-conormal meridional and mixed matrices. A projected
    # coefficient c acting against z_theta has the signed odd moment -c_j.
    T=(-mat(h[:,0,:],j,0))-2*S[keep]
    XF=x[:,2,:]+body;U=mat(XF,j,0)*(9*j*j)[None,None,:]+mat(-h[:,1,:],j,1)+mat(x[:,3,:],j,0)-mat(body,j,2)
    # For the auxiliary frozen profile its global relative correction is
    # charged to the signed body. The southern control has no support here.
    eta=(par[0][1][keep]+series(cl[keep,3:7])[:,None]*h[:,2,:e])-dc[:,None]*x[:,4,:e]
    aux=x[:,7,:e];zero=Ball(np.zeros((len(meta),e)),np.zeros((len(meta),e)))
    fc=[eta,zero,aux]
    if len(par)==4:
        d,dp,dpp=compact_profiles(t)
        fc.append(d[keep,None]*x[:,5,:e]+dp[keep,None]*(x[:,6,:e]+h[:,2,:e])-dpp[keep,None]*x[:,4,:e])
    forcing=stack(fc,axis=-1)
    return T,U,u,w,forcing
def second_jets(m,normal,keep,hit,t,invD,sm,lift,tot,param,fweight,zeta):
    T,U,u,w,forcing=normal;e=m+1;j=np.arange(e);nn=3*j
    ide=np.broadcast_to(np.eye(e),(len(hit),e,e));I=Ball(ide,np.zeros_like(ide));Zero=Ball(np.zeros_like(ide),np.zeros_like(ide))
    E=Ball(np.broadcast_to(np.diag(1/np.where(j,2.,1.)),ide.shape),np.zeros_like(ide))
    Hn=[3.264217e-8,3.908859e-8][m==7];Et=[1.602290e-9,1.814232e-9][m==7]
    phase=forcing.c.shape[-1]==4
    Xi=[7.525166e-6,8.678192e-6][m==7] if phase else 0.
    if phase:
        Hn=inflate(Hn+Xi*[.000781874,.000615376][m==7])
        Et=[1.941667e-9,2.115303e-9][m==7]
    scenarios=[(T.T().matmul(invD),U.T().matmul(invD),zeta[0],True),
               (T.T().matmul(invD)-I*u[:,None,None],U.T().matmul(invD),zeta[0],True),
               (I,-I*u[:,None,None],zeta[1],False),
               (I*u[:,None,None],I*(-nn*nn)[None,:,None],zeta[0],False)]
    output=[];raw=[]
    for V0,V1,wave,normal_source in scenarios:
        A=invD.matmul(V0)
        L=cat([A,sm.matmul(A)-V1],axis=-2)
        GE=L.T().matmul(tot).matmul(L);PE=A.T().matmul(param);GF=A.T().matmul(A*fweight[None,:,None])
        if normal_source:PE=PE+invD.T().matmul(forcing)
        PF=invD.T().matmul(E).matmul(invD)
        vals=[];rprice=[]
        for i in range(0,len(hit),16):
            sl=slice(i,min(i+16,len(hit)))
            def quad(Q):
                z=Q[sl].matmul(wave)*wave
                return inflate(np.sqrt(np.maximum(0.,z.c.sum(axis=1)+inflate(np.sum(z.r+ROUND*abs(z.c),axis=1)))))
            def mag(k):return PE[sl,:,k,None].T().matmul(wave).mag()[:,0,:]
            a=quad(GE);b=mag(0);c=mag(2);nu=mag(1);v=quad(GF)
            compact=mag(3)*Xi if phase else 0.
            known=1.14e-8*quad(PF) if normal_source else 0.
            full=inflate(np.minimum(Hn*np.sqrt(a*a+(b/16)**2+c*c),Hn*a+Et*b+Hn*c)+7.620e-9*v+7.860204e-10*nu+known+compact)
            low=w.c[sl]-w.r[sl]-ROUND*abs(w.c[sl])
            if np.any(low<.998):raise ValueError("physical weight outside the negative enclosure")
            vals.extend(inflate(np.max(full,axis=1)/low**2));rprice.extend(inflate(np.max(a,axis=1)/low**2))
        output.append(np.asarray(vals));raw.append(np.asarray(rprice))
    return output,raw
def main(dest,second=False,phase=False):
    output=[]
    for m in [3,7]:
        data=read_matrices(dest,m,phase);allvals=[];plain=[]
        normal=compare_clock(dest,m,data) if second else None
        for factor in [.5,.75,1.,1.5]:
            v,r=functionals(dest,m,factor,data,normal)
            allvals.append(np.asarray(v));plain.append(np.asarray(r))
            print("JUMP_RATE",m,factor,[float(np.max(c)) for c in v],flush=True)
        v=np.min(np.asarray(allvals),axis=0);r=np.min(np.asarray(plain),axis=0)
        if second:
            output.append(dict(m=m,leaves=v.shape[1],phaseIncrementIncluded=phase,units="orthonormal physical Hessian at the lock",pureCoordinate=float(v[0].max()),normalNormal=float(v[1].max()),normalTangent=float(v[2].max()),tangentTangent=float(v[3].max()),weightedFieldRiesz=[float(z.max()) for z in r]))
            continue
        output.append(dict(m=m,state='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',bodyL2=7.620e-9,leaves=v.shape[1],rates=[.5,.75,1.,1.5],closedHalfAngles=1024,
                          radialOverW=float(inflate(v[0].max()/.9987)),mixedOverW2=float(inflate(v[1].max()/.9987**2)),
                          fullFieldRiesz=[float(np.max(t)) for t in r]))
    print(("CONTINUOUS_ORTHONORMAL_HESSIAN " if second else "CONTINUOUS_MERIDIONAL_JUMPS ")+json.dumps(output),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),'--second' in sys.argv,'--phase' in sys.argv)
