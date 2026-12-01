"""State-specific cubic radial corrections of angular orders two and six, reconstructed as whole-sphere fields."""
import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.chebyshev import Chebyshev
from numpy.polynomial.legendre import Legendre,leggauss
from scipy.linalg import solve,solve_triangular
from r935_select_a_new_bernstein_meridian_by_its_twofold_ground_mode_and_cubic_stress import pieces,jets,mul,quo,deriv,spectral
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import jd,unary


def source(model,fs,z,k):
    # Work in the real angular frame. The product identities are exact, including the difference-frequency signs.
    m=2;h=2*m;sigma=1 if k==m else -1;d0=int(k==m)
    b=model['b'];r,s=pieces(Polynomial([b,0.,1-b]),z,3)
    A=jets(Legendre(model['A']),z,3)
    a=mul(mul(mul(s,s),s),A)
    c=-(mul(r,deriv(a))+3*mul(deriv(r),a))/4
    p=[jets(f,z,2) for f in fs]
    s2=mul(s,s);s3=mul(s2,s);s4=mul(s2,s2);s5=mul(s3,s2)
    f0=mul(s,p[0]);f4=mul(s5,p[1])+mul(s3,p[2]);q4=mul(s5,p[1])-mul(s3,p[2])
    h0=p[3];h4=mul(s4,p[4])
    ap,cp=deriv(a),deriv(c);Y=mul(a,h*f4+q4);Z=mul(c,h4)
    ak=-sigma*quo(1.5*Y+m*h*Z,r)/2
    B=-d0*(mul(ap,deriv(f0))+mul(cp,deriv(h0)))-(mul(ap,deriv(f4))+mul(cp,deriv(h4)))/2+sigma*mul(ap,deriv(q4))/(2*m)
    # Mixed row coefficient of -[dV^T dW + dW^T dV].
    v=mul(ap[:2],-h*f4-q4)/2-mul(ap[:2],d0*f0-sigma*(f4+h*q4)/2)/m-h*mul(cp,h4)/2
    w=-1.5*mul(a,d0*deriv(f0)-sigma*deriv(f4)/2)-m*mul(c,d0*deriv(h0)-sigma*deriv(h4)/2)
    D=-(v+w)
    return r,s,ak,D,B


def solve_modes(model,fs,order,quad,check,degree):
    b=model['b'];base=Polynomial([b,0.,1-b]);A=Legendre(model['A']);out=[];report=[]
    for k in (2,6):
        z,w=leggauss(quad);r,s,H,D,B=source(model,fs,z,k)
        ev,_,P,P1,K=spectral(base,k,z,w,order,min(6,order))
        rhs=k/(k-1)*(P1.T*w)@H[1]-k*(P.T*(w*2*r[2]/r[0]))@H[0]
        rhs-=k*((P1/r[0,:,None]-P*r[1,:,None]/r[0,:,None]**2).T*w)@D[0]
        rhs+=k*k*(P.T*(w/r[0]))@B[0]
        _,R=np.linalg.qr(np.sqrt(w)[:,None]*P,mode='reduced')
        T=solve_triangular(R,np.eye(order),lower=False);L=T.T@K@T;L=(L+L.T)/2;rr=T.T@rhs
        lagrange=None
        if k==2:
            aa=(1-z*z)**1.5*A(z);g=T.T@(P.T@(w*aa))
            aug=np.block([[L,g[:,None]],[g[None,:],np.zeros((1,1))]])
            answer=solve(aug,np.r_[rr,0.],assume_a='sym');qq=answer[:-1];lagrange=float(answer[-1])
        else:
            qq=solve(L,rr,assume_a='sym')
        co=np.zeros(2*order-1);co[::2]=T@qq;W=Legendre(co)
        def radial(z):
            r,s,H,D,B=source(model,fs,z,k)
            sj=s[:3];wjet=jets(W,z,2)
            for _ in range(k+1):wjet=mul(wjet,sj)
            f=wjet-H[:3]/(k-1);q=(H[:3]-f)/k
            h=(mul(r[:2],deriv(H[:3]))-mul(deriv(r)[:2],H[:2])-k*D[:2]-mul(r[:2],deriv(f))-(k*k-1)*mul(deriv(r)[:2],f[:2]))/k**2
            # Remove exactly the polar powers belonging to the smooth Cartesian harmonic.
            s0=s[0]
            fn=(k-1)/(2*k)*W(z)
            cn=-H[0]/((k-1)*s0**(k-1))+(k+1)/(2*k)*(1-z*z)*W(z)
            hn=h[0]/s0**k
            er=2*(r[1]*f[1]+h[1]-B[0])/(1+r[1]*r[1])
            return np.stack((fn,cn,hn)),er
        n=degree+1;angles=(np.arange(n)+.5)*np.pi/n
        values,_=radial(np.cos(angles));coeff=2*np.cos(np.arange(n)[:,None]*angles)@values.T/n;coeff[0]*=.5
        polys=[Chebyshev(t.copy()) for t in coeff.T]
        # V,W2 have reflection parity (horizontal even,vertical odd); the third forcing inherits it.
        for j,p in enumerate(polys):p.coef[(0 if j==2 else 1)::2]=0
        zz,ww=leggauss(check);true,er=radial(zz)
        report.append(dict(k=k,eigenvalues=ev.tolist(),lagrange=lagrange,regular_source_solution_coefficients=co.tolist(),
                           noncancelled_relative_radial_row=float(np.max(abs(er))),
                           actual_cartesian_polynomials=[p.coef.tolist() for p in polys],
                           finite_polar_table_debit=[float(np.max(abs(p(zz)-v))) for p,v in zip(polys,true)],
                           weak_rank_condition='orthogonality to stored twofold field' if k==2 else 'full signed sixth-mode equation'))
        out.append(polys)
    return out,report


def install(C,parts):
    n=C.labels;ix=np.argmin(abs(n),axis=1);u=np.eye(3)[ix];u-=n*(n*u).sum(axis=1)[:,None];u/=np.linalg.norm(u,axis=1)[:,None]
    x,y,z=np.stack((n,u,np.cross(n,u),-n,np.zeros_like(n),-n),axis=1).transpose(2,0,1)
    one=np.zeros_like(z);one[:,0]=1;power=[one+0j]
    for j in range(7):power.append(jd(power[-1],x+1j*y))
    zz=z[:,0];dx=np.zeros_like(z)+0j;dz=np.zeros_like(z)
    for k,ps in zip((2,6),parts):
        a,b,c=[unary(z,p(zz),p.deriv()(zz),p.deriv(2)(zz)) for p in ps]
        dx+=jd(a,power[k+1])+jd(b,power[k-1].conj());dz+=jd(c,power[k].real)
    C.P=np.concatenate((C.P,np.stack((dx.real,dx.imag,dz),axis=-1)),axis=2);C.dim+=9
    return C
