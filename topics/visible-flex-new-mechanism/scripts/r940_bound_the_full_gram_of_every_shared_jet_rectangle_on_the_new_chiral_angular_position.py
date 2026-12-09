"""Directed continuous Gram enclosure of every shared-position Hermite rectangle."""
import hashlib
import json
import math
import sys
from pathlib import Path
import numpy as np
from flint import arb,ctx

ctx.prec=192
Q=lambda a,b:arb(a)/b
def upper(x):return math.nextafter(float(arb(x).upper()),math.inf)
def lower(x):return math.nextafter(float(arb(x).lower()),-math.inf)
def B(x,r):return arb(x,arb(r).upper())
def rng(a,b):return B((a+b)/2,(b-a)/2)
def clamp(x):return arb(0).max(arb(1).min(x))

# The dyadic nodes are exact. Bound the actual interpolation operator once.
def grid():
    xs=[Q(round((1-math.cos(i*math.pi/10))*2**19),2**20) for i in range(11)]
    den=[math.prod(xs[i]-a for j,a in enumerate(xs) if i!=j) for i in range(11)]
    L=0.
    for k in range(2048):
        x=rng(Q(k,2048),Q(k+1,2048))
        L=max(L,upper(sum(abs(math.prod(x-a for j,a in enumerate(xs) if i!=j)/den[i]) for i in range(11))))
    assert L<2.6
    return xs,L


def hermite(xs,h,dr):
    polys=[[1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,Q(1,2),Q(-3,2),Q(3,2),Q(-1,2)],
           [0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,Q(1,2),-1,Q(1,2)]]
    M=np.zeros((len(xs),6));bounds=np.zeros(6);err=np.zeros(6)
    for k,P in enumerate(polys):
        for d in range(dr):P=[j*c for j,c in enumerate(P)][1:]
        for i,x in enumerate(xs):
            z=arb(0)
            for c in reversed(P):z=z*x+c
            z*=h**(k%3-dr);M[i,k]=float(z.mid())
            bounds[k]=max(bounds[k],upper(abs(z)))
            err[k]=max(err[k],upper(abs(z-arb(M[i,k]))))
    return M,bounds,err


def tangent(turn,phase):
    pi=arb.pi();low=Q(1,4);high=Q(14,5);transition=Q(1,25)
    gap=pi/2-Q(1,50);u1=pi-1+Q(1,100)
    x=phase.min(pi-phase);length=(1-low)*pi/(2*(high-low))
    v=(x-length+transition/2)/transition;t=clamp(v)
    ang=high*x-(high-low)*transition*(t**4*(Q(5,2)-3*t+t*t)+(v-1).max(arb(0)))
    if float(phase.mid())>math.pi/2:ang=pi-ang
    ep=clamp((phase-Q(1,20))/Q(3,10))
    ang+=Q(32,5)*(ep*(1-ep))**4
    w=phase-u1
    if float(w.mid())<0:w+=pi
    q=clamp(w/gap)
    ang+=Q(1,16)*(q*(1-q))**5
    sign=(-1)**turn
    return [-sign*ang.sin(),sign*ang.cos()]


def angular_poly(n,xs):
    # Quadratic interpolant of T at 0,1/2,1. A global |T'''|<25000 follows
    # from |k|<3.15, |k'|<141, |k''|<21000 on the explicit polynomial pieces.
    # For the chiral correction 6.4 [e(1-e)]^4, the third derivative is
    # bounded by 336*(1/4)^2+24*(1/4), divided by .30^3 times 6.4.
    pi=arb.pi();nodes=[]
    for k in range(2*n):
        turn=k//n;phase=pi*(k%n)/n
        nodes.append(tangent(turn,phase))
    nodes.append(nodes[0]);v=np.empty((n,len(xs),2));err=0.
    for j,x in enumerate(xs):
        weights=[2*(x-Q(1,2))*(x-1),4*x*(1-x),2*x*(x-Q(1,2))]
        for i in range(n):
            for a in range(2):
                z=sum(weights[k]*nodes[2*i+k][a] for k in range(3))
                v[i,j,a]=float(z.mid())
                err=max(err,upper(abs(z-arb(v[i,j,a]))))
    # max |x(x-.5)(x-1)| <= 1/16.
    approximation=upper(arb(25000)*(2*pi/n)**3/96)
    assert err<1e-13
    return v,err,approximation


def J2(nz,xs):
    h=Q(141,500)/nz
    def background(l,N,wide):
        a=(-125*l).exp();b=a*a
        return [Q(49,100)*((int(i==0)-2*a*(-125)**i+b*(-250)**i)/math.factorial(i)) for i in range(N+1)]
    def coefficients(x,y,A,N):
        q=[x,y]
        for i in range(N-1):q.append(sum(A[k]*q[i-k] for k in range(i+1))/((i+1)*(i+2)))
        return q
    maxi=[Q(49,100)*(int(i==0)+2*125**i+250**i)/math.factorial(i) for i in range(22)]
    major=coefficients(Q(102,100),Q(14,100),maxi,21)
    # These initial global J,J' bounds follow from the preceding open-shoulder proof.
    tail=upper(sum(major[k]*major[11-k] for k in range(12))*h**11)
    x=arb(1);y=arb(0);out=np.empty((nz,len(xs)));err=0.
    for i in range(nz):
        q=coefficients(x,y,background(h*i,20,False),20)
        coeff=[sum(q[k]*q[m-k] for k in range(m+1)) for m in range(11)]
        for j,xx in enumerate(xs):
            d=xx*h;v=arb(0)
            for c in reversed(coeff):v=v*d+c
            out[i,j]=float(v.mid());err=max(err,upper(abs(v-arb(out[i,j]))))
        X=sum(q[k]*h**k for k in range(21));Y=sum(k*q[k]*h**(k-1) for k in range(1,21))
        x=B(X,major[21]*h**21);y=B(Y,21*major[21]*h**20)
    assert tail<1e-10 and err<1e-12
    return out,err,tail


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    f=next(root.rglob("angular-primitive-single-position-chiral-shoulder.npz"))
    with f.open("rb") as stream:sha=hashlib.file_digest(stream,"sha256").hexdigest()
    a=np.load(f);rows=a["shared_deviation_jet"];nz=len(rows)-1;n=rows.shape[1]
    assert n==12288 and nz==96 and not np.any(a["control_coefficients"])
    xs,L=grid();z0=hermite(xs,Q(141,500)/nz,0);z1=hermite(xs,Q(141,500)/nz,1)
    u0=hermite(xs,2*arb.pi()/n,0);u1=hermite(xs,2*arb.pi()/n,1)
    T,Tround,Ttail=angular_poly(n,xs);J,Jround,Jtail=J2(nz,xs)
    M=np.zeros((3,3))
    for iz in range(nz+1):M=np.maximum(M,np.max(abs(rows[iz]),axis=(0,3)))
    def errors(H,K):
        b,e=H[1:];c,f=K[1:];m=M[np.ix_(np.arange(6)%3,np.arange(6)%3)]
        # Six-term contractions in each direction, both coefficient roundings,
        # the rounded error bound itself and any fused multiply-add are covered.
        return math.nextafter(1.000001*float((e@m@c+b@m@f+e@m@f)+
                    64*np.finfo(float).eps*((b+e)@m@(c+f))),math.inf)
    eu=errors(z0,u1);ez=errors(z1,u0)
    span=cfg["span"];mx=np.zeros(3);du=0.;dl=0.;count=0;worst=[0,0,0]
    for iz in range(nz):
        for i in range(0,n,span):
            ids=np.arange(i,min(n,i+span));right=(ids+1)%n
            coeff=np.empty((len(ids),6,6,3))
            for aa in (0,1):
                for bb,idx in enumerate((ids,right)):
                    coeff[:,3*aa:3*aa+3,3*bb:3*bb+3]=rows[iz+aa,idx]
            def at(H,K):
                q=np.einsum("ai,nijc->najc",H[0],coeff,optimize=False)
                return np.einsum("bj,najc->nabc",K[0],q,optimize=False)
            U=at(z0,u1);V=at(z1,u0)
            du=max(du,float(np.max(abs(U))));dl=max(dl,float(np.max(abs(V))))
            rll=2*V[:,:,:,2]+np.sum(V*V,axis=3)
            rlu=np.sum(V*U,axis=3)+U[:,:,:,2]+np.sum(T[ids,None,:,:]*V[:,:,:,:2],axis=3)
            ruu=(1-J[iz][None,:,None])+np.sum(U*U,axis=3)+2*np.sum(T[ids,None,:,:]*U[:,:,:,:2],axis=3)
            vals=np.array([np.max(abs(rll)),np.max(abs(rlu)),np.max(abs(ruu))])
            if vals.max()>mx.max():worst=[iz,int(i),float(vals.max())]
            mx=np.maximum(mx,vals);count+=len(ids)
    # Each of the three residuals after T -> quadratic and J^2 -> degree ten
    # is polynomial of separate degrees at most ten. Sup tensor operator <= L^2.
    # Entrywise rounding follows from the two computed contraction bounds.
    eps=np.finfo(float).eps;du+=eu;dl+=ez
    ev=np.array([ez*(2+6*dl),3*(ez*du+eu*dl)+eu+2*(Tround*dl+ez),
                 Jround+6*du*eu+4*(Tround*du+eu)])
    ev+=128*eps*(4+10*(1+du+dl)**2)
    bounds=(mx+ev)*L**2
    bounds+=np.array([0.,2*Ttail*dl*L**2,4*Ttail*du*L**2+Jtail])
    # J>=1, so row sums also bound the true normalized two-sided spectrum.
    bound=math.nextafter(1.00001*(max(bounds[0],bounds[2])+bounds[1]),math.inf)
    report=dict(member=sha,rectangles=count,unresolved=int(bound>=1e-6)*count,
                L=L,node_max=mx.tolist(),derivative_max=[dl,du],coeff_round=[ez,eu],
                T_round=Tround,T_tail=Ttail,J_round=Jround,J_tail=Jtail,
                all_gram_component_bounds=bounds.tolist(),relative_spectral_bound=bound,worst_block=worst)
    print(json.dumps(report),flush=True)
    (out/"whole-single-position-gram-interval-receipt.json").write_text(json.dumps(report,indent=2))
    if count!=nz*n:raise ArithmeticError("coverage")


if __name__=="__main__":main()
