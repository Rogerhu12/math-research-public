"""Directed low Fourier moments of a closed, piecewise rational Bernstein torus."""
from fractions import Fraction
from math import factorial
import numpy as np
from flint import arb,acb,ctx,fmpz_mat
ctx.prec=160
S=2**120
T=2**78


def near(x,scale):
    q=0
    for j in range(4):
        q+=int(round(float(x*scale-q)))
    if not abs(x*scale-q)<1:
        raise ArithmeticError('dyadic enclosure width',str(x*scale-q))
    return q


def Ainteger(n,k):
    d=5;rows=[];ims=[];tail=arb(0,arb(2)**-248)
    if not Fraction(2**70,factorial(70))*Fraction(71,69)<Fraction(1,2**248):
        raise ArithmeticError('Taylor upper bound')
    for f in range(-2*k,2*k+1):
        z=acb(0,-2*arb.pi()*f/n)
        if not abs(z)<2:raise ArithmeticError('Taylor frequency range')
        vals=[]
        for j in range(6):
            c=acb(1)/6;s=c
            for m in range(1,70):
                c=c*z*(j+m)/(m*(d+1+m))
                s=s+c
            vals.append(s+acb(tail,tail))
        row=[];im=[]
        for a in range(n):
            h=acb(0,-2*arb.pi()*f*a/n).exp()/n
            for v in vals:
                e=h*v;row.append(near(e.real,S));im.append(near(e.imag,S))
        rows.append(row);ims.append(im)
    return fmpz_mat(rows),fmpz_mat(ims)


def point(z,d,err):
    return acb(arb(int(z[0]))/d+err,arb(int(z[1]))/d+err)


def rigorous_spatial_moments(P,den,k,m):
    nx,ny=P.shape[:2]
    a,ai=Ainteger(nx,k);b,bi=Ainteger(ny,m)
    Bt,Bi=b.transpose(),bi.transpose()
    n1=6*nx;n2=6*ny
    # Absolute sums of every exact complex integral table are at most one
    # by positivity and partition of unity of the real Bernstein basis.
    # Its rounded table has entry modulus error <=2/S.
    bound=arb(int(np.max(abs(P))))/den
    rad=bound*(arb(2)*(n1+n2)/S+arb(4)*n1*n2/(S*S))
    er2=arb(0,rad);erx=arb(0,bound*2*n1/S);ery=arb(0,bound*2*n2/S)
    integrals=[];pi=arb.pi()
    for j in range(3):
        table=fmpz_mat(P[:,:,:,:,j].transpose(0,2,1,3).reshape(n1,n2).tolist())
        v=a*table;w=ai*table
        re=v*Bt-w*Bi;im=v*Bi+w*Bt
        xx=fmpz_mat(P[:,5,:,0,j].reshape(-1,1).tolist())
        yy=fmpz_mat(P[17,:,0,:,j].reshape(-1,1).tolist())
        xa,xb=a*xx,ai*xx;ya,yb=b*yy,bi*yy
        global_f={};x_f={};y_f={}
        for i in range(-2*k,2*k+1):
            ii=i+2*k
            x_f[i]=point((xa[ii,0],xb[ii,0]),S*den,erx)*acb(0,2*pi*i)
            for l in range(-2*m,2*m+1):
                ll=l+2*m
                global_f[i,l]=point((re[ii,ll],im[ii,ll]),S*S*den,er2)
        for l in range(-2*m,2*m+1):
            ll=l+2*m
            y_f[l]=point((ya[ll,0],yb[ll,0]),S*den,ery)*acb(0,2*pi*l)
        integrals.append((global_f,x_f,y_f))
    return integrals


def shape_matrix_integers(P,den,k,m):
    F=rigorous_spatial_moments(P,den,k,m)
    p=arb.pi();root=arb(2).sqrt()/2
    freq=[(i,j) for i in range(k+1) for j in range(-m,m+1) if i or j>0]
    modes=[[(0,0,acb(1))]]
    modes += [[(i,j,acb(root)),(-i,-j,acb(root))] for i,j in freq]
    modes += [[(i,j,acb(0,-root)),(-i,-j,acb(0,root))] for i,j in freq]
    n=len(modes);Sx=np.empty((4,3,n,n),dtype=object)
    fft={}
    for i in range(-2*k,2*k+1):
        for j in range(-2*m,2*m+1):
            a=acb(0,2*p*i);b=acb(0,2*p*j)
            h=(acb(0,2*p*j*5/P.shape[1])).exp()
            g=(acb(0,2*p*i*17/P.shape[0])).exp()
            fft[i,j]=[[F[c][0][-i,-j]*(-a) for c in range(3)],
                [F[c][0][-i,-j]*(-b) for c in range(3)],
                [h*F[c][1][-i] for c in range(3)],[g*F[c][2][-j] for c in range(3)]]
    for i,vi in enumerate(modes):
        for j,vj in enumerate(modes[:i+1]):
            terms=[(a*b,fft[ix+jx,iy+jy]) for ix,iy,a in vi for jx,jy,b in vj]
            for l in range(4):
                for c in range(3):
                    z=sum((h*t[l][c] for h,t in terms),acb(0))
                    if not z.imag.contains(0):raise ArithmeticError('complex moment',i,j,l,c)
                    q=near(z.real,T)
                    Sx[l,c,i,j]=q;Sx[l,c,j,i]=q
    return Sx
