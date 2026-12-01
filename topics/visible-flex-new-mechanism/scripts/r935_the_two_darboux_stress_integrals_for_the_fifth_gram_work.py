"""The two lower-order Darboux integrals for an actual aligned or oblique meridian reconstruction."""
from fractions import Fraction
from math import pi
import numpy as np
from numpy.polynomial.legendre import Legendre, leggauss
from r935_both_meridian_quadratures_and_the_signed_fifth_work_at_every_first_phase import Phases
from r935_threefold_ground_and_fifth_meridian_equations_on_a_new_even_sextic import meridian


def scalar_radial(f, power, z):
    """The radial value, first and second ordinary z derivatives of (1-z^2)^(power/2) f."""
    S=1-z*z;n=power
    u=S**(n/2)
    du=-n*z*S**(n/2-1) if n else 0.
    ddu=(-n*S**(n/2-1)+n*(n-2)*z*z*S**(n/2-2)) if n else 0.
    y=f(z);dy=f.deriv()(z)
    return u*y,du*y+u*dy,ddu*y+2*du*dy+u*f.deriv(2)(z)


def monomial(rad,k,p):
    a,b,c=rad;e=np.exp(1j*k*p)[None,:]
    a=a[:,None]*e;b=b[:,None]*e;c=c[:,None]*e
    return np.stack((a,b,1j*k*a,c,1j*k*b,-k*k*a),axis=-1)


def field_jets(field,z,p):
    main,quad,sw=field
    h=1j*monomial(scalar_radial(sw,1,z),1,p)
    v=np.zeros_like(h.real)
    for side,group in enumerate((main,quad)):
        for k,f in group.items():
            if not k:
                h+=monomial(scalar_radial(f[0],1,z),1,p)
                v+=monomial(scalar_radial(f[1],0,z),0,p).real
                continue
            h+=(-1j if side else 1.)*monomial(scalar_radial(f[0],k+1,z),k+1,p)
            h+=(1j if side else 1.)*monomial(scalar_radial(f[1],k-1,z),1-k,p)
            q=monomial(scalar_radial(f[2],k,z),k,p)
            v+=q.imag if side else q.real
    return np.stack((h.real,h.imag,v),axis=-1)


def primary(model,z,p):
    s,S,R,Rp,rho,rp,pot,A,Ap,B,C,Cp=meridian(model,z)
    b,a=model['b'],model['a'];U1=2*z*((1-b)+a*(1-2*z*z));U2=2*(1-b+a)-12*a*z*z;U3=-24*a*z
    Rpp=(U2-2*Rp**2)/(2*R);Rppp=(U3-6*Rp*Rpp)/(2*R)
    A0=Legendre(model['A']);App=A0.deriv(2)(z);Appp=A0.deriv(3)(z)
    H=R*Ap+8*Rp*A;Hp=R*App+9*Rp*Ap+8*Rpp*A
    Hpp=R*Appp+10*Rp*App+17*Rpp*Ap+8*Rppp*A
    Cpp=(12*(2*(Rp*A+R*Ap)+z*(Rpp*A+2*Rp*Ap+R*App))+2*H+4*z*Hp-S*Hpp)/9
    h=monomial(scalar_radial(A0,4,z),4,p)/3+2*monomial(scalar_radial(A0,4,z),-2,p)/3
    cv,cd,cdd=s**3*C,-3*z*s*C+s**3*Cp,(-3*s+3*z*z/s)*C-6*z*s*Cp+s**3*Cpp
    v=monomial((cv,cd,cdd),3,p).real
    X=monomial((rho,rp,pot*rho),1,p)
    nz=monomial((z,np.ones_like(z),np.zeros_like(z)),0,p).real
    return np.stack((X.real,X.imag,nz),axis=-1),np.stack((h.real,h.imag,v),axis=-1)


def rows(j):
    return j[:,1:3],np.stack((j[:,[3,4]],j[:,[4,5]]),axis=1)


def matrix(A,B):
    return A@B.swapaxes(-1,-2)


def integrand(X,V,W,U,trace):
    # Six jets use z,p and the coordinate orientation dz wedge dp used by the meridian stress.
    T,H=zip(*(rows(x) for x in (X,V,W,U)))
    # The identity of the lower coefficients is used only for the reduced trial functional.
    # Its difference from the independent direct work remains a measured residual.
    inv=np.linalg.inv(matrix(T[0],T[0]))
    dg=np.stack([matrix(H[0][:,i],T[0])+matrix(T[0],H[0][:,i]) for i in (0,1)],axis=1)
    di=-inv[:,None]@dg@inv[:,None]
    def curl(i,M,dm):
        LC=inv@T[i]
        Lp=di[:,1]@T[i]+inv@H[i][:,1]
        Lz=di[:,0]@T[i]+inv@H[i][:,0]
        return (np.einsum('nj,njd->nd',M[:,1],Lz)-np.einsum('nj,njd->nd',M[:,0],Lp)
                +np.einsum('nj,njd->nd',dm[:,0,1]-dm[:,1,0],LC))
    weight=1/np.sum(T[0]*T[0],axis=-1)
    mats=[];Y=[]
    for order in range(3):
        B=np.zeros((len(X),3,3));r=np.zeros((len(X),3))
        for j in range(order+1):
            l=order-j
            outer=np.einsum('ni,nia,nib->nab',weight,T[j],T[l]);B+=np.trace(outer,axis1=1,axis2=2)[:,None,None]*np.eye(3)-outer
            r+=np.einsum('ni,nia->na',weight,np.cross(T[j],(l+1)*T[l+1]))
        mats.append(B)
        for j in range(1,order+1):r-=np.einsum('nij,nj->ni',mats[j],Y[order-j])
        Y.append(np.linalg.solve(mats[0],r[...,None])[...,0])
    def pair(a,b):
        M=matrix(T[a],T[b]);dm=np.stack([matrix(H[a][:,i],T[b])+matrix(T[a],H[b][:,i]) for i in (0,1)],axis=1)
        return M,dm
    ww=pair(2,2);ab=pair(1,2);ba=pair(2,1);vw=(ab[0]+ba[0],ab[1]+ba[1])
    dot=lambda a,b:np.einsum('ij,ij->i',a,b)
    a=sum(dot(Y[j],curl(1-j,*ww)) for j in range(2))
    b=sum(dot(Y[j],curl(2-j,*vw)) for j in range(3))
    if trace:
        # Recompute the zero-order stress action at this finite geometry for direct sign/scale comparison.
        w1=pair(1,1)
        return np.column_stack((a,b,dot(Y[0],curl(0,*w1))))
    return np.column_stack((a,b))


def reduced(model,axis,azimuth,fields,nz,nphi,block=5):
    c,t=azimuth;r=np.array([[c,-t,0.],[t,c,0.],[0.,0.,1.]])
    physical=np.diag(axis)@r;dual=np.diag(1/np.asarray(axis))@r
    z,w=leggauss(nz);p=2*pi*np.arange(nphi)/nphi;total=np.zeros(3)
    for i in range(0,nz,block):
        v=z[i:i+block];X,V=primary(model,v,p);W=field_jets(fields[0],v,p);U=field_jets(fields[1],v,p)
        ar=[(j@a.T).reshape(-1,6,3) for j,a in ((X,physical),(V,dual),(W,dual),(U,dual))]
        f=integrand(*ar,True).reshape(len(v),len(p),3)
        total+=w[i:i+block]@np.mean(f,axis=1)
    # The canonical real k=3 cosine projection weights each angular mean by two.
    terms=(-9*np.prod(axis)/8)*total
    return dict(fifth=float(terms[0]+terms[1]),degree_one_stress=float(terms[0]),
                degree_two_stress=float(terms[1]),quadratic_test=float(terms[2]),grid=[nz,nphi])
