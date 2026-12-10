"""A posteriori Cauchy-error diagnostics for the actual positive pole cut.

The first region measures angular analytic stability and cleared-denominator
Fourier residuals of an explicitly stored radial Chebyshev field. The second
uses real characteristic speeds on the negative-curvature part. The sums,
time sampling and ODE inputs in this driver are floating-point diagnostics.
"""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from numpy.polynomial import chebyshev as ch
from finite_polar_cauchy import rim
from smooth_normal_drop_controls import Shape
from full_opposite_ring_movie import CENTER

OUT=Path("first_drop_native");OUT.mkdir(exist_ok=True)
SH=Shape(.6,.25,.72,np.log([2.0134,3.2061,*CENTER]))
C=1/1.1386
H=.80
BOOT=.001


def geom(r):
    _,p,c,k,_=SH.calc(1,r)
    return p,c,k,c*k/r


def get_slice(C,i):
    return C[:,i]


def pad(a,n):
    return np.pad(a,(n,n))


def add(*terms):
    N=max(len(a) for a in terms)
    return sum(pad(a,(N-len(a))//2) for a in terms)


def make_model(lam,J,N,L):
    q=np.arange(N)*2*np.pi/N
    n,m=rim(N,lam,0.)[0][-2:]
    freq=np.fft.fftfreq(N)*N;mask=abs(freq)<=J
    def fourier(x):
        return np.fft.fftshift(np.fft.fft(x)/N)[N//2-J:N//2+J+1]
    def pr(x,degree=0):
        return np.fft.ifft(np.fft.fft(x)*(1j*freq)**degree*mask).real
    def rhs(r,y):
        p,c,k,K=geom(r);n,m=y.reshape(2,N)
        ell=(K+m*m)/n
        return np.r_[pr(pr(m,1)+p*(ell-n))/(r*p),pr(pr(ell,1)-2*p*m)/(r*p)]
    y=np.r_[pr(n),pr(m)];patches=[]
    starts=[.75,.795,.900,1.020,1.125,1.165]
    for aa,bb in zip(starts,starts[1:]):
        nodes=np.linspace(aa,bb,max(3,int(np.ceil((bb-aa)/.012)))+1)
        for a,b in zip(nodes,nodes[1:]):
            ode=solve_ivp(rhs,[a,b],y,method="DOP853",rtol=2e-13,atol=1e-14,
                          max_step=(b-a)/3,dense_output=True)
            if not ode.success:raise ValueError(ode.message)
            cc=np.cos(np.arange(L+1)*np.pi/L)
            raw=ode.sol((a+b+(b-a)*cc)/2).reshape(2,N,L+1)
            co=[]
            for v in raw:
                ff=np.stack([fourier(v[:,i]) for i in range(L+1)])
                # Keep the actual parity and the actual bounded polynomial.
                # Each coefficient below the physical cutoff is retained only
                # when the entire Chebyshev row is visible above roundoff.
                ff[:,np.arange(-J,J+1)%2!=0]=0.
                coeff=ch.chebfit(cc,ff,L)
                scale=np.max(abs(coeff),axis=0)
                coeff[:,scale<4e-15]=0.
                co.append(coeff)
            patches.append((a,b,np.stack(co)));y=ode.y[:,-1]
    return patches


def prepare(a,b,co,X):
    J=(co.shape[-1]-1)//2;jj=np.arange(-J,J+1)
    ans=[]
    for xx in X:
        r=(a+b+(b-a)*xx)/2
        p,c,k,K=geom(r)
        n,m=[ch.chebval(xx,cc) for cc in co]
        nr,mr=[ch.chebval(xx,ch.chebder(cc))*(2/(b-a)) for cc in co]
        dn=1j*jj*n;dm=1j*jj*m
        nn=np.convolve(n,n);mm=np.convolve(m,m);mm[2*J]+=K
        f=add(r*p*np.convolve(n,nr),-np.convolve(n,dm),-p*mm,p*nn)
        g=add(r*p*np.convolve(nn,mr),-2*np.convolve(np.convolve(m,n),dm),
              np.convolve(mm,dn),2*p*np.convolve(nn,m))
        ans.append((r,p,K,n,m,dn,dm,f,g))
    return ans


def norm(z,rho):
    ii=len(z)//2
    return float(abs(z)@np.exp(rho*abs(np.arange(-ii,ii+1))))


def analytic(rows,rho):
    W=H;convect=react=res=0.
    ilo=1e10
    for r,p,K,n,m,dn,dm,f,g in rows:
        n0=float(n[len(n)//2].real)
        nlo=2*n0-norm(n,rho)-BOOT
        ilo=min(ilo,nlo)
        if nlo<.0005:return 1e8,1e8,1e8,ilo
        iv=1/nlo;M=norm(m,rho)+W*BOOT
        Ln=(M*M+abs(K))*iv**2;Lm=2*M*iv
        A=max(Ln/W,W+Lm)/(r*p)
        B=((2*(M*M+abs(K))*iv**3+2*W*M*iv**2)*norm(dn,rho)+
           (2*M*iv**2+2*W*iv)*norm(dm,rho))/(W*r*p)
        B+=(max(Ln+1,W*Lm)+2)/r
        error=(norm(f,rho)*iv+norm(g,rho)*iv**2/W)/(r*p)
        convect=max(convect,A);react=max(react,B);res=max(res,error)
    return convect,react,res,ilo


def physical(z,N):
    n=len(z)//2
    return (np.exp(2j*np.pi*np.arange(N)[:,None]*np.arange(-n,n+1)/N)@z).real


def hyperbolic(rows,mesh):
    bound=res=peak=0.;lowest=1e10
    for r,p,K,n,m,dn,dm,f,g in rows:
        n,m,dn,dm,f,g=[physical(x,mesh) for x in (n,m,dn,dm,f,g)]
        ec=(K+m*m)/n
        C0=(abs(ec+n)+np.hypot(ec-n,2*m))/2
        peak=max(peak,float(C0.max()));lowest=min(lowest,float(n.min()))
        if K>=0:raise ValueError("hyperbolic comparison received positive curvature")
        eta=np.sqrt(-K)
        # Central difference for this diagnostic of the time scalar only.
        dr=2e-6;Kr=(geom(r+dr)[-1]-geom(r-dr)[-1])/(2*dr)
        M=np.max((abs(m)+eta)/n)+.01
        D=max(np.max(abs(dm/n-(m+sign*eta)*dn/n**2)) for sign in (-1,1))
        h=(abs(p)*(1+3*M*M)+D)/(r*p)+abs(Kr/(2*K))
        f=f/(r*p*n);g=g/(r*p*n**2)
        dz=max(np.max(abs(g-(m+sign*eta)*f/n)/n) for sign in (-1,1))
        bound=max(bound,h);res=max(res,dz)
    return bound,res,peak,lowest


def cap_initial_ratio(lam,J,rho):
    n,m=rim(1024,lam,0.)[0][-2:]
    vals=[]
    for x in (n,m):
        c=abs(np.fft.fft(x)/len(x))
        low=np.arange(J+1,min(61,len(x)//2))
        # This is a reported resolved tail, not an enclosure of omitted modes.
        filt=c[low]>3e-17
        vals.append(float(2*np.sum(c[low[filt]]*np.exp(rho*low[filt]))))
    return vals


def run(tag,lam,J,N,L,mesh):
    recovered=Path("first_drop_previous")/f"model_{tag}.npz"
    if tag=="L24":
        raw=np.load(recovered)
        patches=[(float(a),float(b),co) for (a,b),co in zip(raw["bounds"],raw["coeffs"])]
        assert all(c.shape==(2,L+1,2*J+1) for _,_,c in patches)
    else:patches=make_model(lam,J,N,L)
    np.savez_compressed(OUT/f"model_{tag}.npz",bounds=np.array([(a,b) for a,b,_ in patches]),
                       coeffs=np.stack([c for _,_,c in patches]))
    X=np.cos(np.pi*np.arange(12)/11)
    rows=[prepare(a,b,co,X) for a,b,co in patches]
    split=next(i for i,(a,b,co) in enumerate(patches) if abs(a-.9)<1e-8)
    rho=.002;segments=[]
    for i in range(split-1,-1,-1):
        a,b,co=patches[i];base=rho;trial=base
        for j in range(16):
            A,B,e,iv=analytic(rows[i],trial)
            if A>90:break
            new=base+1.01*A*(b-a)
            if new<=trial:break
            trial=new+.000001
        A,B,e,iv=analytic(rows[i],trial)
        ok=A<90 and trial>=base+A*(b-a)
        segments.append([i,trial,A,B,e,iv,bool(ok)])
        if not ok:break
        rho=trial
    carry=0.;apos=0.;ef=0.
    if len(segments)==split and all(h[-1] for h in segments):
        err=cap_initial_ratio(lam,J,rho)
        carry=err[0]+err[1]/H
        for i,trial,A,B,e,iv,ok in reversed(segments):
            a,b,c=patches[i]
            if i:
                prev=patches[i-1][2];jump=[ch.chebval(-1,cc)-ch.chebval(1,dd) for cc,dd in zip(c,prev)]
                carry+=norm(jump[0],trial)+norm(jump[1],trial)/H
            carry=np.exp(B*(b-a))*(carry+e*(b-a))
            apos+=B*(b-a);ef=max(ef,e)
        initial=err
    else:initial=None;carry=None
    out=[]
    # Display the error needed at the start of the genuinely hyperbolic
    # slab and its growth to every following material evaluation slice.
    ampl=0.;defect=0.;peak0=0.
    for i in range(split,len(patches)):
        a,b,_=patches[i]
        h,d,C,lo=hyperbolic(rows[i],mesh)
        eta=np.sqrt(-geom(a)[-1]);cur=patches[i][2];prev=patches[i-1][2]
        n1,m1=[physical(ch.chebval(-1,cc),mesh) for cc in cur]
        n0,m0=[physical(ch.chebval(1,cc),mesh) for cc in prev]
        defect+=max(np.max(abs((m1+j*eta)/n1-(m0+j*eta)/n0)) for j in (-1,1))
        ampl+=h*(b-a);defect=np.exp(h*(b-a))*(defect+d*(b-a));peak0=max(peak0,C)
        out.append([b,ampl,defect,C,lo,d])
    rec=dict(tag=tag,lam=lam,J=J,N=N,degree=L,independentQ=mesh,zero=brentq(lambda r:geom(r)[-1],.795,.945),
             analyticComplete=len(segments)==split and all(h[-1] for h in segments),rho=rho,bootstrap=BOOT,
             analyticLogFactor=apos,analyticEnd=carry,initialTail=initial,peakPositiveResidual=ef,
             firstSegment=segments[-1],hyperbolicLogFactor=ampl,hyperbolicResidual=defect,
             targetSlices=[z for z in out if min(abs(z[0]-p) for p in (1.02,1.125,1.165))<1e-8],
             peakActual=peak0)
    (OUT/f"analysis_{tag}.json").write_text(json.dumps(dict(summary=rec,analytic=segments,hyperbolic=out),indent=2))
    print("POLAR-VALIDATION-DIAGNOSTIC",json.dumps(rec),flush=True)


if __name__=="__main__":
    for args in (("L24",1.20,24,128,7,96),("L40",1.20,40,192,9,144),
                 ("U24",1.17,24,128,7,96),("U40",1.17,40,192,9,144)):
        run(*args)
