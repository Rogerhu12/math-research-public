"""Certify the true mean-holonomy correction, analytic majorant, and full vertical seam data of the signed M48 physical rim."""
import argparse,math
from fractions import Fraction as Q
from pathlib import Path
from radial_paid_return import sha,read,word,put
import numpy as np

T=Q(3,1000);SIG=Q(1,10);B=Q(1,100);CAP=1<<128
def qr(x):return Q(float(x))
def en(x):
    f=x*10**30;return dict(lower=str(f.numerator//f.denominator),upper=str(ceildiv(f.numerator,f.denominator)),display=float(x))
def out(l,h):return dict(lower=en(l),upper=en(h))
def ex(x):
    n=128
    assert 0<=x<n
    v=(1-x/n)**-n;return Q(ceildiv(v.numerator*CAP,v.denominator),CAP)
def ceildiv(a,b):return -((-a)//b)

class I:
    def __init__(self,l,r):self.l=l;self.r=r
    @classmethod
    def exact(cls,q):
        q=Q(q);v=q*CAP
        return cls(v.numerator//v.denominator,ceildiv(v.numerator,v.denominator))
    def __add__(a,b):return I(a.l+b.l,a.r+b.r)
    def __neg__(a):return I(-a.r,-a.l)
    def __sub__(a,b):return a+-b
    def __mul__(a,b):
        edges=(a.l*b.l,a.l*b.r,a.r*b.l,a.r*b.r);return I(min(edges)//CAP,ceildiv(max(edges),CAP))
    def __truediv__(a,b):
        assert b.l>0
        return a*I(CAP*CAP//b.r,ceildiv(CAP*CAP,b.l))
    def sqrt(a):
        assert a.l>0 or a.l==a.r==0
        return I(math.isqrt(a.l*CAP),math.isqrt(a.r*CAP)+1)
    def ends(a):return Q(a.l,CAP),Q(a.r,CAP)
Z=I.exact(0);ONE=I.exact(1);TWO=I.exact(2)
def roots():
    c=Z
    for _ in range(6):c=((ONE+c)/TWO).sqrt()
    s=(ONE-c*c).sqrt();u=ONE;v=Z;C=[];S=[]
    for _ in range(256):
        C.append(u);S.append(v);u,v=u*c-v*s,v*c+u*s
    assert u.l<=CAP<=u.r and v.l<=0<=v.r;return C,S

def trig(c,x):
    return sum((q*z for q,z in zip(c,x,strict=True)),Z)
def product(c,d,sine=False):
    result=[Q(0)]*(len(c)+len(d)-1)
    for i,a in enumerate(c):
        for j,b in enumerate(d):
            v=a*b/2;result[abs(i-j)]+=v;result[i+j]+=(-v if sine else v)
    return result

def main(a):
    pack=a.shoulder/'dirichlet-001';summary=read(pack/'summary.json');joint=read(a.shoulder/'angular-joint.json')
    rr=read(a.ring/'final.json');field=a.ring/rr['field'];g=a.ring/rr['geometry'];model=read(g)
    assert sha(field)==rr['field_sha256']==joint['field']==summary['angular_source_field']=='9e5971a6b251d4dbbd2b2bbc7fee7189005fe1f375ee7a58294d0bf296a18722'
    assert sha(g)==rr['geometry_file_sha256']==summary['angular_geometry_file'] and rr['metric']==joint['metric']==summary['annular_metric']
    assert sha(a.shoulder/'angular-joint.json')=='207d70fa30ef4d34a7b4848225716d09e1ce115f83fe80749887781fd8bb3bc6'
    assert sha(pack/'summary.json')=='5bd254a14f171588b1d71f07ab21f204ed15413b37a6a66af8679778a29782c0'
    assert sha(pack/'state.npz')==summary['raw_sha256']==joint['raw'] and sha(pack/'physical.npz')==summary['quintic_sha256']==joint['physical']
    with np.load(field) as z:
        R=qr(z['R']);W=qr(z['W']);H=list(map(qr,z['Hphysical']));assert word(z['Hphysical'])==word(summary['imposed_height'])
    assert R==qr(.295) and W==qr(.06395095586840946)
    m=len(H);n=list(range(2,2*m+1,2));assert m==48 and summary['modes']==m and len(summary['physical_slope'])==len(summary['physical_second'])==m+1
    slopes=list(map(qr,summary['physical_slope']));second=list(map(qr,summary['physical_second']))
    E=1+W*W;K=15*W/(8*R);u=[h/(R*W) for h in H];p=[q/W for q in slopes]
    # The regular analytic metric extends over this entire complex disk; every input window has ended.
    assert max(Q(v[2]) for v in model['macro_affine']['windows'])<R*(1-T)
    assert Q(11,10**6)<R*(1-T)
    sx=2*T/(1-2*T);fmin=Q(8,15)-Q(4,15)*sx-sx*sx/5;fmax=Q(8,15)+Q(4,15)*sx+sx*sx/5
    wmax=R*K*fmax/(1-T);Amax=sx*sx/fmin;emax=1+wmax*wmax
    assert fmin>0
    caps=[ex(k*SIG) for k in n];dsmax=Q(1,10**10)
    def weighted(c):return sum(abs(q)*w for q,w in zip(c,caps,strict=True))
    a0=weighted([k*z for k,z in zip(n,u)]);az=weighted([k*k*z for k,z in zip(n,u)])
    p0=abs(p[0])+dsmax/W+weighted(p[1:]);pz=weighted([k*z for k,z in zip(n,p[1:])])
    named=[s-E*k*k*v for s,k,v in zip(p[1:],n,u,strict=True)]
    Smin=1+p[0]-dsmax/W-weighted(named)-(wmax*wmax+W*W)*az-B-emax*B/SIG
    av=a0+B;pv=p0+B;aq=az+B/SIG;pq=pz+B/SIG
    Dmin=1-wmax*wmax*(av*av+(1+pv)**2)
    F1=pq+(1+Amax)*av
    F2=(emax*(pq+av)**2+Amax*(2*pv+pv*pv+(1+pv)*aq+wmax*wmax*av*av))/Smin
    assert Smin>Q(1,2) and Dmin>Q(99,100) and T/B*max(F1,F2)<1
    # |L| on the strip for real candidate delta. All analytic square roots use their positive branch.
    ageo=W*a0;hgeo=W*az;P=W*(1+p0);Cbound=ageo**2+P**2/E
    assert Cbound<Q(1,16) and (1+P*hgeo/(1-ageo**2))/(1-Cbound)<2
    # 512 equal material angles. Fourier alias error <4/(exp(512 SIG)-1).
    term=Q(1);es=term
    for j in range(1,161):term*=512*SIG/j;es+=term
    alias=4/(es-1);assert alias<Q(1,10**20)
    C,S=roots();rad=I.exact(R);ww=I.exact(W);ei=I.exact(E);lift=ei.sqrt()
    ac=[I.exact(-k*h/R) for k,h in zip(n,H,strict=True)];hc=[I.exact(-k*k*h/R) for k,h in zip(n,H,strict=True)]
    sp=[I.exact(q) for q in slopes[1:]];angular=[]
    for j in range(256):
        ix=[k*j%256 for k in range(1,m+1)]
        z=trig(ac,[S[i] for i in ix]);h=trig(hc,[C[i] for i in ix]);Pj=ww+I.exact(slopes[0])+trig(sp,[C[i] for i in ix])
        angular.append((z,h,Pj))
    def turn(delta):
        d=I.exact(delta);total=Z
        for v,h,Pj in angular:
            Pj=Pj+d;U=ONE-v*v
            total=total+(ONE+Pj*h/U)/(lift*(U-Pj*Pj/ei).sqrt())
        left,right=(total/I.exact(256)-ONE).ends()
        return left-alias,right+alias
    lo=Q(29,10**12);hi=Q(31,10**12)
    assert turn(lo)[1]<0<turn(hi)[0]
    for i in range(16):
        mid=(lo+hi)/2;lower,upper=turn(mid)
        if upper<0:lo=mid
        elif lower>0:hi=mid
        else:break
    left=turn(lo);right=turn(hi);assert left[1]<0<right[0]
    # The true b-derivative of the turning density is positive on the bracket.
    Sreal=1+p[0]-dsmax/W-sum(map(abs,named));assert Sreal>Q(7,10)
    Bsin=[Q(0)]+[k*(v-q) for k,v,q in zip(n,u,p[1:],strict=True)]
    Sbase=[1+p[0]]+named;leftcoef=product(Sbase,second)
    rhs=[(W/R)*E*q for q in product(Bsin,Bsin,True)]
    err=sum(abs(l-r) for l,r in zip(leftcoef,rhs,strict=True))+hi/W*sum(map(abs,second))
    second_error=err/Sreal
    xwidth=T/512;strip=SIG/16
    result=dict(source=sha(Path(__file__)),original_shoulder=sha(pack/'state.npz'),original_physical=sha(pack/'physical.npz'),summary=sha(pack/'summary.json'),
        finite_shoulder_joint=sha(a.shoulder/'angular-joint.json'),annulus=sha(field),metric=rr['metric'],geometry=sha(g),modes=m,
        physical_R=en(R),physical_W=en(W),complex_x_radius=en(T),complex_theta_radius=en(SIG),unknown_radius=en(B),
        CK_scaled_rhs_upper=en(T/B*max(F1,F2)),all_complex_S_lower=en(Smin),all_real_D_lower=en(Dmin),w_upper=en(wmax),A_upper=en(Amax),
        slope_holonomy_bracket=out(lo,hi),at_lower_mean_minus_one=out(*left),at_upper_mean_minus_one=out(*right),trapezoid_alias=en(alias),
        real_slope_multiplier_lower=en(Sreal),radial_second_gap_upper=en(second_error),angular_strip=en(strip),fixed_log_width=en(xwidth),
        analytic_angle_a_bound=en(av),analytic_angle_p_bound=en(pv),material_width_lower=en(R*xwidth/(1+xwidth)),
        turning_numerator_lower=en(1/emax-wmax*(1+pv)*wmax*aq/(1-wmax*wmax*av*av)))
    assert 1/emax-wmax*(1+pv)*wmax*aq/(1-wmax*wmax*av*av)>Q(98,100)
    result['endpoint_scale']=str(10**30);put(a.out,result)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('shoulder','ring','out'):p.add_argument('--'+name,type=Path,required=True)
    main(p.parse_args())
