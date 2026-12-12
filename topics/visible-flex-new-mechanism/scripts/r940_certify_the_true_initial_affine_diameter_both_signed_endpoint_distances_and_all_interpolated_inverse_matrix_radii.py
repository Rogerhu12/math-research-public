"""Directed initial diameter, all-time affine radius and both signed witnesses for independently changing endpoint matrices."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import math
import subprocess
import numpy as np
from flint import arb
import spline
import terminal_signed_procrustes as signs
from selected_diameter_physical_scales import sqrt_up
import released_ellipsoid_matrices as physical

def eye():
    return np.asarray([[F(int(i==j)) for j in range(3)] for i in range(3)],dtype=object)

def inverse(A):
    det=signs.determinant(A)
    if A[0,0]<=0 or A[0,0]*A[1,1]<=A[1,0]**2 or det<=0:raise ValueError('nonpositive symmetric spatial matrix')
    adj=np.empty((3,3),dtype=object)
    for i in range(3):
        for j in range(3):
            a,b=[k for k in range(3) if k!=j];c,d=[k for k in range(3) if k!=i]
            adj[i,j]=((-1)**(i+j))*(A[a,c]*A[b,d]-A[a,d]*A[b,c])
    Q=adj/det
    if not np.array_equal(A@Q,eye()):raise ArithmeticError('invalid exact inverse')
    return Q

def spectra(A,den=1<<44):
    """Return a positive lower bound on the least root and upper bound on the greatest."""
    I=eye();cap=max(sum(abs(z) for z in row) for row in A)
    if np.array_equal(A,A[0,0]*I):return A[0,0],A[0,0]
    top=-((-cap.numerator*den)//cap.denominator)
    lo=0;hi=top
    while hi-lo>1:
        m=(hi+lo)//2
        if physical.psd(F(m,den)*I-A):hi=m
        else:lo=m
    upper=F(hi,den)
    lo=0;hi=top+1
    while hi-lo>1:
        m=(hi+lo)//2
        if physical.psd(A-F(m,den)*I):lo=m
        else:hi=m
    lower=F(lo,den)
    if lower<=0 or not physical.psd(A-lower*I) or not physical.psd(upper*I-A):
        raise ArithmeticError('invalid eigenvalue interval')
    return lower,upper

def endpoint_support(cov,Q0,Q1,sign):
    C0,C1,H=cov;M=Q0@H.T@Q1@H
    t=np.trace(M);b=(t*t-np.trace(M@M))/2
    radical=signs.determinant(Q0)*signs.determinant(Q1);u=sign*signs.determinant(H)
    total=np.trace(Q0@C0)+np.trace(Q1@C1)
    def support_below(z):
        if z<=0 or 6*z*z<2*t:return False
        if signs.radical_sign(4*z**3-4*t*z,-8*u,radical)<0:return False
        return signs.radical_sign(z**4-2*t*z*z+t*t-4*b,-8*u*z,radical)>0
    return total,support_below

def endpoint(data,Q0,Q1,diameter):
    signed=[];unit=1<<45
    for C,sign in zip(data[0],(1,-1)):
        total,below=endpoint_support(C,Q0,Q1,sign)
        def passes(u):return below((total-diameter**2*u*u)/2)
        lo,hi=0,unit
        while passes(F(hi,unit)):hi*=2
        while hi-lo>1:
            m=(hi+lo)//2
            if passes(F(m,unit)):lo=m
            else:hi=m
        signed.append(dict(lower=lo,upper=hi,denominator=unit,squared_test=bool(passes(F(3,10)))))
    chord=data[1];length=chord@Q1@chord
    low=F(isqrt(length.numerator*unit**2//length.denominator),unit)
    image=(low-diameter)/2
    return dict(valid=all(a['squared_test'] for a in signed) and image>0,signed=signed,
        image_lower=[image.numerator,image.denominator],terminal_squared_length=str(length))

def directed_factor(Q):
    """Construct M with M^T M=Q using exact LDL^T and individual outward square roots."""
    L=eye();diag=[]
    for j in range(3):
        pivot=Q[j,j]-sum(L[j,k]**2*diag[k] for k in range(j))
        if pivot<=0:raise ArithmeticError('nonpositive factor')
        diag.append(pivot)
        for i in range(j+1,3):
            L[i,j]=(Q[i,j]-sum(L[i,k]*L[j,k]*diag[k] for k in range(j)))/pivot
    if not np.array_equal(L@np.diag(diag)@L.T,Q):raise ArithmeticError('incorrect LDL factors')
    def af(q):return arb(q.numerator)/q.denominator
    out=[]
    for i in range(3):
        for j in range(3):
            z=af(diag[i]).sqrt()*af(L[j,i])
            pair=(math.nextafter(float(z.lower()),-math.inf),math.nextafter(float(z.upper()),math.inf)) if L[j,i] else (0.,0.)
            out.extend(pair)
    return out

def prepare_diameter():
    code=spline.CPP.replace('constexpr int n=81,m=73;','constexpr int n=97,m=101;')
    start='int main(int argc,char**argv){'
    if code.count(start)!=1:raise ValueError('unrecognized initial Bezier program')
    driver=Path('four_foot_diameter.hpp').read_text()
    key='for(const P&p:initial){patches.push_back(p);boxes.push_back(patch_box(p));}'
    if driver.count(key)!=1:raise ValueError('unrecognized true initial material patches')
    affine="""ifstream matrix("physical-diameter-factor.txt");array<array<I,3>,3> A;
    for(int i=0;i<3;i++)for(int j=0;j<3;j++){
        double a,b;if(!(matrix>>a>>b)||a>b||!isfinite(a)||!isfinite(b))return 74;
        A[i][j]=I(a,b);
    }
    string extra;if(matrix>>extra)return 75;
    for(P& p:initial){
        for(auto& row:p)for(auto& q:row){
            V x=q;for(int i=0;i<3;i++){q[i]=I(0);for(int j=0;j<3;j++)q[i]=q[i]+A[i][j]*x[j];}
        }
        patches.push_back(p);boxes.push_back(patch_box(p));
    }"""
    Path('initial-affine-diameter.cpp').write_text(code.replace(start,'int spline_program(int argc,char**argv){')+driver.replace(key,affine))
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','initial-affine-diameter.cpp','-o','initial-affine-diameter'],check=True)

def diameter(K,d,oldcap,Q,points,cert,seconds):
    I=eye()
    if np.array_equal(Q,Q[0,0]*I):
        u=Q[0,0];na=isqrt(u.numerator);nb=isqrt(u.denominator)
        bound=F(na,nb)*oldcap if na*na==u.numerator and nb*nb==u.denominator else sqrt_up(u*oldcap**2)
        return bound,dict(source='exact common scalar and old whole diameter',upper=str(bound))
    cert.DEN=d;v=np.asarray(cert.exact_point(K,points[0]),dtype=object)-np.asarray(cert.exact_point(K,points[1]),dtype=object)
    low=v@Q@v;den=1<<42;lo=F(isqrt(low.numerator*den**2//low.denominator),den)
    _,qmax=spectra(Q);crude=sqrt_up(qmax*oldcap**2)
    if not 0<lo<=crude or max(F(a) for a in (int(K.max()),-int(K.min())))>=2**53 or d&(d-1):
        raise ArithmeticError('unrepresentable exact input controls or incomplete radius')
    Path('physical-diameter-factor.txt').write_text(' '.join(repr(a) for a in directed_factor(Q))+'\n')
    raw=Path('world/world-time-spline-sites.bin');(K.astype('<f8')/d).tofile(raw)
    try:
        proc=subprocess.run(['./initial-affine-diameter',repr(float(crude+1)),repr(float(lo)),str(seconds)],text=True,stdout=subprocess.PIPE,check=True)
    finally:raw.unlink(missing_ok=True)
    lines=[l.split() for l in proc.stdout.splitlines() if l.startswith('diameter-square-interval ')]
    if len(lines)!=1 or len(lines[0])!=8:raise ValueError('missing complete physical chord heap')
    l,h=[F(float.fromhex(v)) for v in lines[0][1:3]]
    if not 0<l<=h or h<low:raise ArithmeticError('invalid transformed initial chord')
    upper=min(crude,sqrt_up(h))
    return upper,dict(initial_chord_square=str(low),complete_square_interval=[str(l),str(h)],upper=str(upper),work=list(map(int,lines[0][3:])))

def correct_nodes(A,cap,oldcap,release_initial=False):
    # Only the initial matrix affects this already certified cap. Interior correction expands
    # the physical forms as little as the conservative bounds here require.
    result=[];corrections=[]
    for j,M in enumerate(A):
        lo,hi=spectra(M);factor=min(F(1),oldcap**2*lo/(cap**2*hi**2))
        if j==0 and factor<1:
            if not release_initial:return None,None
            result.append(M);corrections.append("1");continue
        current=M*factor;result.append(current);corrections.append(str(factor))
        if (factor*hi)**2*cap**2>oldcap**2*(factor*lo):raise ArithmeticError('incorrect corrected physical radius')
    return result,corrections

def check_signed():
    I=eye();zero=I*0
    for Q0,Q1,H,first,second in [(4*I,9*I,I,F(18),F(6)),(4*I,9*I,-I,F(6),F(18)),(I,I,zero,F(0),F(0))]:
        for sg,root in zip((1,-1),(first,second)):
            _,below=endpoint_support((I,I,H),Q0,Q1,sg)
            if below(root) or not below(root+F(1,1<<100)):raise ArithmeticError('failed two-end signed singular spectrum check')
