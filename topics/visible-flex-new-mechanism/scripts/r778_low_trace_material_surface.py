"""One physical correction to the three low Fourier coefficients, retaining both genuine caps.

Each stored knot has three value/derivative triples. Polynomial degrees are six on
the cap pieces and five internally, in each case represented in Bernstein form.
"""
from fractions import Fraction
from math import comb
import numpy as np
from scipy.interpolate import BPoly
from r734_true_dyadic_tail import I,ZERO
from r748_deep_height_sector import f64
from r748_single_height_development import fourier_height
from r773_true_double_valley_height_space import matter,phi_coeff
from r777_completed_nonzero_height_consumer import coefficients
from r778_complete_three_latitude_periods import complete,lattice


def bernstein_piece(width,left,right,cap):
    degree=6 if cap else 5
    b=np.zeros((degree+1,3))
    b[0]=left[0];b[-1]=right[0]
    b[1]=b[0]+width*left[1]/degree
    b[-2]=b[-1]-width*right[1]/degree
    b[2]=2*b[1]-b[0]+width**2*left[2]/(degree*(degree-1))
    b[-3]=2*b[-2]-b[-1]+width**2*right[2]/(degree*(degree-1))
    if cap=='inner':b[3]=0
    if cap=='outer':b[-4]=0
    if cap and np.any(b[:4] if cap=='inner' else b[-4:]):
        raise ArithmeticError('Original true cap should have four zero Bernstein controls.')
    return b


class LowCorrection:
    def __init__(self,r,first,second,weight):
        self.r=np.asarray(r)
        jets=np.stack((np.zeros_like(first),weight*first,weight*second),axis=1)
        jets[[0,-1]]=0
        self.pieces=[]
        for i,h in enumerate(np.diff(self.r)):
            cap='inner' if i==0 else 'outer' if i==len(self.r)-2 else ''
            controls=bernstein_piece(h,jets[i],jets[i+1],cap)
            self.pieces.append(BPoly(controls[:,None,:],self.r[i:i+2]))
        cn=[self.pieces[0].c[:,0]]
        for p in self.pieces[1:-1]:
            old=p.c[:,0]
            new=np.vstack((old[:1],[(i/6)*old[i-1]+(1-i/6)*old[i] for i in range(1,6)],old[-1:]))
            cn.append(new)
        cn.append(self.pieces[-1].c[:,0])
        self.poly=BPoly(np.stack(cn,axis=1),self.r)
    def jets(self,r,phi):
        r=np.asarray(r);co=np.stack([self.poly(r,nu=i) for i in range(3)])
        C,S=phi_coeff(1,co)
        return fourier_height(phi,C,S)
    def deep_fourth(self,side,width):
        """Convex hull of the exact fourth derivative of these literal float controls."""
        order=list(range(len(self.pieces)))
        if side==1:order.reverse()
        from math import factorial
        hull=[ZERO]*3
        rim=f64(float(self.r[0 if side==-1 else -1]))
        for number,i in enumerate(order):
            patch=self.pieces[i];rr=patch.x
            start=f64(float(rr[0 if side==-1 else -1]))
            dist=start-rim if side==-1 else rim-start
            if dist.lo>width.hi:break
            h=f64(float(rr[1]))-f64(float(rr[0]))
            if h.lo<=0:raise ValueError('Coincident deep knots.')
            for j in range(3):
                cf=[f64(float(v)) for v in self.poly.c[:,i,j]]
                for d in range(5):
                    if number==0 and d==4:
                        value=I(max(v.norm() for v in cf))
                    elif number and d<3:
                        if dist.lo<=0:raise ValueError('Unresolved cap-neighbour position.')
                        value=I(max(v.norm() for v in cf))*factorial(4-d)/dist**(4-d)
                    else:value=ZERO
                    if value.hi>hull[j].hi:hull[j]=I(value.hi)
                    cf=[(6-d)*(a-b)/h for a,b in zip(cf[1:],cf)]
        return hull


def material_arrays(p,sp,x,nphi):
    w,wp=matter(p.pack,x[4:6]);r=p.r;m=np.sqrt(1+w*w);mp=w*wp/m
    co,mean=coefficients(sp,vars(p),x)
    cv=np.zeros((3,len(r),2*sp.k+1));cv[:,:,0]=mean;cv[:,:,1:]=co
    C,S=phi_coeff(sp.k,cv)
    _,L=lattice(nphi);phi=np.arange(nphi)*(2*np.pi/nphi)
    v=fourier_height(phi,C,S);tau,tr,trr=np.sin(x[0])*p.chi
    c=np.sqrt(1-tau*tau);cr=-tau*tr/c
    # A periodic physical source tilt has height −r*tau*cosφ. The tilted
    # circle of reference uses only −tau*cosφ in its radial trace.
    h= w*(1-c)
    ar=(v[1,0]+h[:,None]-(r*tr)[:,None]*L[1])/m[:,None]
    arp=(v[2,0]+(wp*(1-c)-w*cr)[:,None]-(tr+r*trr)[:,None]*L[1])/m[:,None]-ar*mp[:,None]/m[:,None]
    b=v[0,1]/r[:,None];bp=v[0,2]/r[:,None]
    br=(v[1,1]-b)/r[:,None];bpr=(v[1,2]-bp)/r[:,None]
    return (w,wp,tau,tr,ar,arp,b,bp,br,bpr,r)


def construct(p,sp,x,nphi,opts,weight):
    arrays=material_arrays(p,sp,x,nphi)
    f,g,yes,why,steps,res=complete(*arrays,opts)
    physical=LowCorrection(p.r,f,g,weight)
    count={str(k):int(np.count_nonzero(why[1:-1]==k)) for k in np.unique(why[1:-1])}
    return physical,dict(selected_interior=int(np.count_nonzero(yes[1:-1])),interior=len(yes)-2,
                         branch_mask=yes,reason_counts=count,iterations=int(steps.sum()),
                         true_root_residual_peak=float(np.max(res[yes])) if yes.any() else None)


def add_correction(ctx,low,r,phi):
    c=dict(ctx);jets=low.jets(r,phi)
    for name in ('u','d'):
        c[name]={ij:v+jets[ij] for ij,v in ctx[name].items()}
    return c
