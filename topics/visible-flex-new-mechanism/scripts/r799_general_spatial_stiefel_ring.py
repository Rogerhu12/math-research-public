"""General spatial Fourier ring, exact four mean constraints and one finite-convolution material twist."""
import numpy as np


def adj(a):
    return a.conj().swapaxes(-1,-2)


def mul(a,b,op):
    x,xr,xrr=a;y,yr,yrr=b
    return op(x,y),op(xr,y)+op(x,yr),op(xrr,y)+2*op(xr,yr)+op(x,yrr)


def mp(a,b):return a@b
def el(a,b):return a*b
def ax(a):return tuple(x[...,None] for x in a)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(a,c):return tuple(c*x for x in a)


def cayley(x0,y):
    """x0*,y in the middle formula are matrix adjoints at EACH real design point.
    x0,y each contain value and both genuine radial derivatives. y must be orthogonal to x0.
    """
    if x0[0].shape!=y[0].shape or x0[0].shape[-1]!=2:raise ValueError('Expected two complex columns.')
    A,Ar,Arr=mul(tuple(map(adj,y)),y,mp);D=np.linalg.inv(np.eye(2)+A)
    Dr=-D@Ar@D;Drr=2*D@Ar@D@Ar@D-D@Arr@D
    u=mul(add(x0,y),(D,Dr,Drr),mp);return tuple(2*a-b for a,b in zip(u,x0))


def projected_rows(x0,free):
    return tuple(v-w for v,w in zip(free,mul(x0,mul(tuple(map(adj,x0)),free,mp),mp)))


def rotation_from_right(z):
    """V(row*z)=Q(z)V(row), including the chosen sign for 2 Im(p conj(q))."""
    b=np.array([[[0,1],[1,0]],[[0,1j],[-1j,0]],[[1,0],[0,-1]]],complex)
    return .5*np.einsum('aij,...jk,bkl,...li->...ab',b,z.swapaxes(-1,-2),b,z.conj()).real


def trig(v,order):
    n=v.shape[1];freq=np.fft.fftfreq(n,1/n)
    if order==-1:
        mult=np.zeros(n,complex);mult[1:]=1/(1j*freq[1:])
    else:mult=(1j*freq)**order
    shape=(1,n)+(1,)*(v.ndim-2)
    return np.fft.ifft(np.fft.fft(v,axis=1)*mult.reshape(shape),axis=1).real


def hopf(x,half_frequencies,n):
    nu=np.asarray(half_frequencies);d=len(nu)-1
    if np.any(np.diff(nu)!=1) or np.any(np.mod(2*nu,2)!=1) or n<4*d+1 or n%2==0:
        raise ValueError('All finite product and physical residual modes need an odd unaliased lattice.')
    psi=2*np.pi*np.arange(n)/n;basis=np.exp(1j*psi[:,None]*nu[None,:])/np.sqrt(2.)
    spin=tuple(np.einsum('pk,rkc->rpc',basis,z,optimize=True) for z in x)
    p=tuple(z[...,0] for z in spin);q=tuple(z[...,1] for z in spin)
    a=tuple(z.real for z in mul(p,tuple(np.conj(w) for w in p),el))
    b=tuple(z.real for z in mul(q,tuple(np.conj(w) for w in q),el))
    c=mul(p,tuple(np.conj(w) for w in q),el)
    V=tuple(np.stack((2*z.real,2*z.imag,aa-bb),axis=-1) for aa,bb,z in zip(a,b,c))
    J=add(a,b)
    G=tuple(trig(v,-1) for v in V);mean=tuple(q.mean(axis=1,keepdims=True) for q in mul(G,ax(J),el))
    P=tuple(g-m for g,m in zip(G,mean))
    h=tuple(trig(v,-1) for v in J);phase=tuple(a-a[:,:1] for a in h)
    freq=np.fft.fftfreq(n,1/n);j2=np.sum(abs(np.fft.fft(J[0],axis=1)/n)*freq[None,:]**2,axis=1)
    lower=J[0].min(axis=1)-.5*(np.pi/n)**2*j2
    lower=np.minimum(lower,lower+1.-J[0].mean(axis=1))
    if np.any(lower<=0):raise FloatingPointError('Full-circle angular Jacobian lower estimate is nonpositive.')
    xt=mul(tuple(map(adj,x)),x,mp);og=[float(np.max(abs(z-(np.eye(2) if i==0 else 0)))) for i,z in enumerate(xt)]
    return dict(J=J,V=V,P=P,Phi=(psi+phase[0],phase[1],phase[2]),degree=d,literal_frame_jet_residuals=og,
                means_V=[v.mean(axis=1) for v in V],means_J=[j.mean(axis=1) for j in J],estimated_minimum_J=lower)


def rotate(m,v):return np.einsum('rij,rpj->rpi',m,v)
def dot(u,v):return (u*v).sum(axis=-1)


def material(r,state,Q,C,E,rate_field=None):
    """True r,phi velocities and all six jets; r in precisely the same physical coordinate as Q, C."""
    R=np.asarray(r)[:,None,None];r1=R[...,0];M,Mr,Mrr=Q;T=adj(M)
    Om=T@Mr;Omr=adj(Mr)@Mr+T@Mrr
    J,Jr,Jrr=state['J'];V,Vr,Vrr=state['V'];P,Pr,Prr=state['P'];Phi,phir,phirr=state['Phi']
    v=np.einsum('rij,rj->ri',T,C[1])[:,None,:];vr=np.einsum('rij,rj->ri',T,C[2])[:,None,:]-rotate(Om,v)
    W=v+P+R*(rotate(Om,P)+Pr)
    Wr=vr+2*Pr+rotate(Om,P)+R*(rotate(Omr,P)+rotate(Om,Pr)+Prr)
    rate=(phir*J).mean(axis=1,keepdims=True)-(dot(W,V)).mean(axis=1,keepdims=True)/r1
    rate_r=(phirr*J+phir*Jr).mean(axis=1,keepdims=True)-(dot(Wr,V)+dot(W,Vr)).mean(axis=1,keepdims=True)/r1+dot(W,V).mean(axis=1,keepdims=True)/r1**2
    optimal=(rate[:,0],rate_r[:,0])
    if rate_field is not None:
        rate,rate_r=(np.asarray(u)[:,None] for u in rate_field)
    z=phir-rate;RB=dot(W,V)-r1*z*J;RA=dot(W,W)-r1**2*z*z-np.asarray(E)[:,None]
    g1=RA-2*r1*z*RB/J;g2=RB/J
    # Auxiliary physical three-jet with every radial derivative at fixed psi.
    X=C[0][:,None]+R*rotate(M,P)
    Xr=C[1][:,None]+rotate(M,P)+R*(rotate(Mr,P)+rotate(M,Pr))
    Xrr=C[2][:,None]+2*(rotate(Mr,P)+rotate(M,Pr))+R*(rotate(Mrr,P)+2*rotate(Mr,Pr)+rotate(M,Prr))
    # Differentiate the declared position P and anchored primitive Phi themselves.
    # The algebraic RA/RB above continue to use the actual spinor J,V.
    Pp=trig(P,1);Prp=trig(Pr,1);Ppp=trig(P,2)
    Xp=R*rotate(M,Pp);Xrp=rotate(M,Pp)+R*(rotate(Mr,Pp)+rotate(M,Prp));Xpp=R*rotate(M,Ppp)
    jphi=J+(1.-J.mean(axis=1,keepdims=True));jrphi=Jr-Jr.mean(axis=1,keepdims=True)
    if np.any(jphi<=0):raise FloatingPointError('Actual material primitive has a nonpositive angular derivative.')
    Jp=trig(J,1);nu=-z/jphi;nup=(-jrphi-nu*Jp)/jphi;nur=(rate_r-phirr-nu*jrphi)/jphi
    n0=nu[...,None];ji=jphi[...,None];Xp0=Xp/ji
    frr=Xrr+2*n0*Xrp+n0*n0*Xpp+(nur+nu*nup)[...,None]*Xp
    frp=(Xrp+nup[...,None]*Xp+n0*Xpp)/ji;fpp=(Xpp-(Jp/jphi)[...,None]*Xp)/ji**2
    six=(X,Xr+n0*Xp,Xp0/R,frr,frp/R,fpp/R**2)
    return dict(RB=RB,RA=RA,all_RB=np.fft.rfft(RB,axis=1)/RB.shape[1],all_RA=np.fft.rfft(RA,axis=1)/RA.shape[1],
                true_rate=rate[:,0],true_rate_r=rate_r[:,0],optimal_rate=optimal[0],optimal_rate_r=optimal[1],actual_six=six,metric_radial=g1,metric_mixed=g2,
                actual_phi_psi=jphi,literal_material_phase_derivative_defect=np.max(abs(J.mean(axis=1)-1)),
                physical_primitive_jet_differences=[float(abs(t).max()) for t in (Pp-V,Prp-Vr,Ppp-trig(V,1),jphi-J,jrphi-Jr)],
                radial_metric_identity_check=dot(six[1],six[1])-np.asarray(E)[:,None]-g1,
                mixed_identity_check=dot(six[1],six[2])-g2)
