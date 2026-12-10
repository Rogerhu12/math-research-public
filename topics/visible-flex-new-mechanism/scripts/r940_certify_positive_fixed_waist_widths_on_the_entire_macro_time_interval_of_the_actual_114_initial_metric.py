"""Exact dyadic sufficient collar widths for the actual initial cap, every angular point and every macro time."""
from pathlib import Path
from fractions import Fraction as Q
import hashlib
import json
import sys
import numpy as np

ONE=Q(1)
ZERO=Q(0)
def f(x):return Q.from_float(float(x))
def norm1(x):return abs(f(x.real))+abs(f(x.imag))
def normvec(x):return sum((norm1(z) for z in x),ZERO)
def qmax(x):return max(x,default=ZERO)
HERM=np.array([[1,0,0,-10,15,-6],[0,0,0,10,-15,6],[0,1,0,-6,8,-3],[0,0,0,-4,7,-3],[0,0,Q(1,2),Q(-3,2),Q(3,2),Q(-1,2)],[0,0,0,Q(1,2),-1,Q(1,2)]],dtype=object)
def coeff(arr,k):
    n=len(arr)-1
    inputs=[arr[0,0],arr[1,0],arr[0,1],arr[1,1],arr[0,2],arr[1,2]]
    orders=(0,0,1,1,2,2)
    out=[]
    for j in range(6):
        vals=[]
        for column in range(len(k)):
            x=y=ZERO
            for h,p,a in zip(HERM[:,j],orders,inputs):
                d=Q(h)*Q(n)**(j-p)
                x+=d*f(a[column].real);y+=d*f(a[column].imag)
            vals.append(abs(x)+abs(y))
        out.append((sum(vals,ZERO),sum((abs(Q(int(m)))*v for m,v in zip(k,vals)),ZERO)))
    return out

def audit(root,out):
    a,=root.rglob('frozen-closed-polynomial-cap-and-mass.npz')
    if hashlib.sha256(a.read_bytes()).hexdigest()!='6294025bcd79e5f60379490a225512f5602a152249345c412e8a860c510470ae':raise ValueError('different finite reference sphere')
    raw=np.load(a)
    H,Z=raw['H'],raw['Z']
    modes=raw['horizontal_modes']
    cm=raw['mass']
    n=len(cm)
    first=cm[0]
    m0=sum((f(v)*(-1)**i for i,v in enumerate(first)),ZERO)
    mp=2*n*sum((i*i*norm1(v) for i,v in enumerate(first)),ZERO)
    k=np.asarray(modes,int)
    h=coeff(H,k);z=coeff(Z,2*np.arange(Z.shape[-1]))
    if h[1][0]!=0 or h[2][0]!=0:raise ValueError('initial horizontal first or second waist coefficient is nonzero')
    edge=[sum((norm1(w)*abs(int(m))**d for w,m in zip(H[0,0],k)),ZERO) for d in range(4)]
    lmin=ONE-edge[1];lmax=ONE+edge[1]
    crossmin=ONE-edge[1]-edge[2]-edge[1]*edge[2]
    if min(lmin,crossmin,m0)<=0:raise ArithmeticError(('need sharper initial Fourier bounds',float(lmin),float(crossmin),float(m0)))
    acc=ONE+edge[2];jerk=ONE+edge[3]
    bmin,bmax=crossmin/lmax**2,acc/lmin
    rp=acc/bmin**2+lmax*(jerk/lmin+2*acc*bmax/lmin)/bmin**3
    rmin,rmax=lmin/bmax,lmax/bmin
    # I_delta >= integral |cos| = 4, pi < 4, and the ellipse amplitudes are positive.
    # P >= 2*pi*lmin and I_delta <= 2*pi give a >= lmin-R-b.
    if lmin<=Q(225,1000)+Q(11,100):raise ArithmeticError('uncertified positive target ellipse')
    d=Q(1,50);R=Q(225,1000)
    ampsum=2*lmax
    tsup=R+ampsum/d
    # |D_theta|<=1, D >= delta^2, and each ellipse curvature radius <= amplitude/delta.
    tsup1=Q(3,2)*ampsum/d**3
    rhomin=min(rmin,R)
    phimax=lmax/rhomin
    big=max(rmax,tsup)/rmin
    invbig=rmax/rhomin
    db=(max(rp,tsup1)*phimax+big*rp*bmax)/rmin
    extra=db+bmax*(big+invbig)
    la=Q(1)/lmin
    low=Q(1)/lmax

    pairfile,=root.rglob('actual-common-rotated-two-cap-updates.npz')
    controls=np.load(pairfile)
    bank=np.asarray(controls['initial']).reshape(-1,2*int(controls['bank_angular'])+1,3)
    nn=int(controls['bank_radial'])
    cu=qmax(normvec(row.reshape(-1)) for row in bank)
    third=8*5*4*3*(nn+1)**3*cu
    maxmode=2*int(controls['bank_angular'])
    localfile,=root.rglob('actual-local-world-fields-on-the-registered-cap-pair.npz')
    local=np.load(localfile)
    supports=[(sum((f(x)**2 for x in c),ZERO),f(w)) for c,w in zip(local['centers'],local['radii'])]
    own,=root.rglob('actual-distributed-global-two-cap-fields.npz')
    state=np.load(own)
    amplitude=qmax(normvec(q) for q in state['coefficients'][0])
    m=int(state['m'])
    eta=min(Q(1,16),Q(1,len(H)-1),Q(1,nn),Q(1,n))
    while any(ONE-eta**4-r<=0 or xy>=(ONE-eta**4-r)**2 for xy,r in supports):eta/=2
    # All bounds below hold together on 0<=y<=eta. The old local radial bumps vanish identically there.
    HA=sum((h[i][0]*eta**(i-3) for i in range(3,6)),ZERO)
    HB=sum((i*h[i][0]*eta**(i-3) for i in range(3,6)),ZERO)
    HC=sum((h[i][1]*eta**(i-3) for i in range(3,6)),ZERO)
    z0=sum((v[0]*eta**i for i,v in enumerate(z)),ZERO)
    zy=sum((i*z[i][0]*eta**(i-1) for i in range(1,6)),ZERO)
    zu=sum((v[1]*eta**i for i,v in enumerate(z)),ZERO)
    # |r-1|<=y^4, |r_y|<=3y^3; r=sqrt(1-y^4).
    X=la*(HA+eta*(1+edge[0]))
    Y=la*(HB+3*eta*(1+edge[0]+eta**3*HA))
    U=la*(HC+eta*(1+edge[1]))
    # Cubic positive cardinal basis: |sum c BB|<=max|c|_1, each axis derivative <=2m max|c|_1.
    switch=Q(23,100)**3
    X+=third/6+10*amplitude/switch
    Y+=third/2+(30+40*m*eta)*amplitude/switch
    U+=maxmode*third/6+40*m*amplitude/switch
    # Include every angular vertical correction in an upper bound on the full tangent perturbation.
    dropY=Y+7*eta**4*z0+eta**5*(zy+4*eta**3*z0)
    dropU=U+eta**4*zu
    sigma0=min(2*m0,low*lmin)

    def test(y):
        sigma=sigma0-2*mp*y-dropY*y*y-dropU*y**3
        if sigma<=0:return None
        # eta_t=b*eta_0+[b_u q+beta_0(b-1/b)p]du.
        # The difference of the two rank-one PSD forms has operator norm bounded by their larger norm.
        e0=(Y*y*y)**2+(U*y**3)**2
        et=(big*Y*y*y)**2+((big*U+extra*X)*y**3)**2
        return max(e0,et)/sigma**2,sigma

    result={}
    for target in (Q(1,10**6),Q(1,10**12),Q(1,10**15)):
        y=ONE
        while y>eta or test(y) is None or test(y)[0]>target:y/=2
        err,sig=test(y)
        result[str(target)]=dict(width=str(y),sigma_lower_display=float(sig),gram_upper_display=float(err),
            upper_certified=str(target),width_fixed_for_all_macro_times=True)
    data=dict(t=[0,1],finite_initial_sha=hashlib.sha256(own.read_bytes()).hexdigest(),H_length=len(H)-1,
        widths=result,initial_tangent_floor_display=float(sigma0),source_lipschitz_display=[float(X),float(Y),float(U)],rho_ratio_display=float(big))
    out.mkdir(exist_ok=True)
    (out/'actual-fixed-positive-collar-widths-for-the-whole-macro-waist.json').write_text(json.dumps(data))
    print('EXACT INITIAL-114 WHOLE-MACRO-TIME WAIST COLLAR',json.dumps(data),flush=True)
if __name__=='__main__':audit(Path(sys.argv[1]),Path(sys.argv[2]))
