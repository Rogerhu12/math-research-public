"""Test every finite angular phase of a stored registered two-jet model with two independent origins."""
from math import comb,factorial,pi
from fractions import Fraction
import numpy as np
from scipy.interpolate import CubicSpline
from flint import fmpz_poly

TAU=2*pi
def norm(a):return np.linalg.norm(a,axis=-1)
def dot(a,b):return np.sum(a*b,axis=-1)
def spline(u,q):
    return CubicSpline(np.r_[u,u[0]+TAU],np.concatenate((q,q[:1])),bc_type='periodic',extrapolate='periodic')
def load_ring(d):
    u,X,e,T,omega=(d[k] for k in ('u','X','e','T','omega'))
    # l,m here include the circumference factor P. Both are in the dN convention.
    q=np.column_stack((X,T,e,dot(omega,T),-dot(omega,e)))
    if np.min(np.diff(np.r_[u,u[0]+TAU]))<=0:raise ValueError('Noninvertible finite material register')
    return spline(u,q),q


def direct(S,u,j,z,phase):
    z1=S(u+phase);D=z1[:,9:11]-z[:,9:11]
    a=D[:,:1]*z[:,3:6]-D[:,1:]*z[:,6:9];b=D[:,:1]*z1[:,3:6]-D[:,1:]*z1[:,6:9]
    scalar=TAU*np.mean(j*(dot(z1[:,:3],b)-dot(z[:,:3],a)))
    A=TAU*np.mean(j[:,None]*a,axis=0);B=TAU*np.mean(j[:,None]*b,axis=0)
    X=z[:,:3];avg=np.average(X,axis=0,weights=j);i=int(np.argmax(X@A));k=int(np.argmin(X@B))
    return dict(phase=float(phase),origin=float(scalar),center=float(scalar+avg@(A-B)),
                independent_max=float(scalar+X[i]@A-X[k]@B),origin1=X[i].tolist(),origin2=X[k].tolist(),
                u1=float(u[i]),u2=float(u[k]),left_vector=A.tolist(),right_vector=B.tolist())


def correlated(q,oversample):
    # The finite arrays at uniform original u define this quadrature. Angular offsets are real physical rotations.
    n=len(q);size=n*oversample
    X,T,e,l,m=q[:,:3],q[:,3:6],q[:,6:9],q[:,9],q[:,10]
    f=lambda a:np.fft.rfft(a,axis=0)/n
    z=(f(l)[:,None]*f(np.column_stack((dot(X,T),T))).conj()
       -f(m)[:,None]*f(np.column_stack((dot(X,e),e))).conj())
    z[-1]*=.5
    A=np.fft.irfft(z,n=size,axis=0)*size
    rev=(-np.arange(size))%size
    H=TAU*(2*A[0,0]-A[:,0]-A[rev,0]);V=TAU*(A[:,1:]-A[:1,1:]);Vn=V[rev]
    XR=X[np.argmax(X[:,2])];XL=X[np.argmin(X[:,2])]
    def support(v):
        low=np.maximum(v@XR,v@XL)
        hi=np.maximum(v[:,2]*XR[2],v[:,2]*XL[2])+norm(v[:,:2])*np.max(norm(X[:,:2]))
        return low,hi
    L,R=support(V);l1,r1=support(Vn)
    center=np.mean(X,axis=0);signed=H+(V+Vn)@center;lower=H+L+l1;upper=H+R+r1
    ids=np.arange(size);frac=TAU*ids/size
    # Keep the two trivial rotations separate from extrema on the remaining phase arc.
    good=(frac>pi/64)&(frac<pi-pi/64);local=int(np.argmax(np.where(good,lower,-np.inf)))
    maxid=int(np.argmax(lower));k=size//4
    return dict(original_u_nodes=n,phase_nodes=size,uniform_maximum_bracket=[float(lower.max()),float(upper.max())],
        maximum_center_flux=float(signed.max()),max_support_bracket_width=float(np.max(upper-lower)),
        maximum_horizontal_support_vector=float(np.max(norm(V[:,:2]))),maximizing_sample=float(frac[maxid]),
        quarter_phase=float(frac[k]),quarter_bracket=[float(lower[k]),float(upper[k])],
        separated_phase_maximum_bracket=[float(np.max(lower[good])),float(np.max(upper[good]))],separated_maximizing_phase=float(frac[local]),
        mean_phase_center_flux=float(signed.mean()),half_turn=float(lower[size//2])),[frac[local],frac[maxid]]


def dyadic_model(q,bits):
    # A single explicit finite two-jet surrogate. Exact products X.T and X.e are formed *after* Fourier quantization.
    # Axis parity uses u=0 as the original material mirror and the physical half-turn about the pole axis.
    Q=1<<bits;n=len(q);K=n//2-1;k=np.arange(K+1);spectrum=(np.fft.rfft(q,axis=0)/n)[:K+1]
    odd=np.array([False,True,False,False,True,False,True,False,True,False,True])
    half=np.array([1,1,0,1,1,0,1,1,0,0,0])
    real=np.where(odd[None,:],spectrum.imag,spectrum.real)
    use=(k[:,None]%2)==half[None,:];integers=np.rint(Q*np.where(use,real,0.)).astype(np.int64)
    if not np.isfinite(real).all() or np.max(abs(real))*Q>2**61:raise ValueError('Coefficient outside exact integer table')
    ideal=integers/Q*np.where(odd,1j,1.)
    reconstructed=np.fft.irfft(ideal,n=n,axis=0)*n
    error=np.max(abs(reconstructed-q),axis=0)
    polys=[]
    for j in range(q.shape[1]):
        a=integers[:,j];both=np.r_[(-1 if odd[j] else 1)*a[1:][::-1],a]
        polys.append(fmpz_poly(both.tolist()))
    XT=polys[0]*polys[3]-polys[1]*polys[4]+polys[2]*polys[5]
    Xe=polys[0]*polys[6]+polys[1]*polys[7]+polys[2]*polys[8]
    z0=int(integers[0,2]);zrad=2*sum(abs(int(x)) for x in integers[1:,2])
    supports=[z0-zrad,z0+zrad];coeff=[[],[]]
    for k0 in range(2,K+1,2):
        l,m=map(int,integers[k0,9:11]);b=l*int(XT[2*K+k0])-m*int(Xe[2*K+k0])
        c=l*int(integers[k0,5])-m*int(integers[k0,8])
        for arr,oz in zip(coeff,supports,strict=True):arr.append(b-oz*c)
    return integers,coeff,dict(quantization_bits=bits,max_mode=K,uniform_input_parity_projection_error=error.tolist(),
        entire_center_height_interval=[x/Q for x in supports],integer_correlations=len(coeff[0]),common_denominator=str(Q**3))


def polynomial_box(c,den,degree,depth):
    # H/(4*TAU*(1-cos(2h))) is sum_j c_j/den times (sin(jh)/sin(h))^2.
    # The real variable on [-1,1] is cos(2h). The discarded terms use |sin(jh)/sin(h)| <= j.
    used=min(degree,len(c));tails=sum((j+1)**2*max(v,0) for j,v in enumerate(c[used:],start=used))
    lows=sum((j+1)**2*min(v,0) for j,v in enumerate(c[used:],start=used))
    n=used-1;cheb=[sum((j+1)*c[j] for j in range(used))]
    cheb.extend(2*sum((j+1-h)*c[j] for j in range(h,used)) for h in range(1,used))
    # T_k(2z-1) in monomials, z in [0,1]. All intermediate coefficients are arbitrary integers.
    prev=[1];cur=[-1,2];poly=[0]*(n+1);poly[0]=cheb[0]
    for i in range(1,n+1):
        for j,v in enumerate(cur):poly[j]+=v*cheb[i]
        nxt=[0]*(i+2)
        for j,v in enumerate(cur):nxt[j]-=2*v;nxt[j+1]+=4*v
        for j,v in enumerate(prev):nxt[j]-=v
        prev,cur=cur,nxt
    scale=factorial(n)
    ctrl=[sum(poly[j]*comb(i,j)*(scale//comb(n,j)) for j in range(i+1)) for i in range(n+1)]
    def children(a):
        l=[a[0]];r=[a[-1]]
        while len(a)>1:
            a=[(v+w+1)//2 for v,w in zip(a[:-1],a[1:],strict=True)]
            l.append(a[0]);r.append(a[-1])
        return l,r[::-1]
    cells=[ctrl]
    for _ in range(depth):
        cells=[x for row in cells for x in children(row)]
    upper=max(map(max,cells))+tails*scale;S=scale*den
    # Exact sampled value at cos(2h)= -1 (the quarter turn). All odd j have squared quotient one.
    qtr=sum(c[::2]);edge=sum((j+1)**2*v for j,v in enumerate(c))
    return dict(degree=n,cells=len(cells),normalized_upper_numerator=str(upper),normalized_upper_denominator=str(S),
        rigorous_sign_for_stored_polynomial=int(np.sign(upper)) if abs(upper)<2**62 else (1 if upper>0 else -1),
        upper_over_4tau=float(Fraction(upper,S)),positive_tail_over_4tau=float(Fraction(tails,den)),
        negative_tail_over_4tau=float(Fraction(lows,den)),quarter_exact_numerator=str(qtr),
        quarter_over_4tau=float(Fraction(qtr,den)),limit_over_4tau=float(Fraction(edge,den)))

def reference(q,j,P,v):
    X,T,e,l,m=q[:,:3],q[:,3:6],q[:,6:9],q[:,9],q[:,10]
    b=np.sqrt(1-v*v);j=np.broadcast_to(j,len(q))
    coeff=TAU*np.mean(j[:,None]*((b-l)[:,None]*T+m[:,None]*e),axis=0)
    scalar=TAU*float(np.mean(j*((b-l)*(P*v-dot(X,T))-m*dot(X,e))))
    i=int(np.argmax(X@coeff));center=np.average(X,axis=0,weights=j)
    return dict(origin=scalar,center=scalar+float(center@coeff),maximum_over_sampled_hull=scalar+float(X[i]@coeff),
                support_origin=X[i].tolist(),support_index=i,origin_coefficient=coeff.tolist(),
                horizontal_support_norm=float(norm(coeff[:2])),round_latitude_factor=float(b))
