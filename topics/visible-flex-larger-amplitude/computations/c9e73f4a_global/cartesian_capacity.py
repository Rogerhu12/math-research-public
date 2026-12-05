"""Measure intrinsic capacitance, free angular phase and signed Gauss moments on one recorded Cartesian annulus."""
import json
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve

def capacity(s, data, target_modulus=None, modes=(1,2,4,6,8), bins=48, cell_table=None):
    """data[s,q,:] contains E,F,G,K sqrt(EG-F²) from the physical world."""
    ns,nq,cols=data.shape
    if cols!=4 or ns!=len(s) or np.any(np.diff(s)<=0) or nq<4:
        raise ValueError("invalid Cartesian jet grid")
    ds=np.diff(s)[:,None]; du=2*np.pi/nq
    w=(ds*du/4).ravel()[:,None]
    idx=np.arange(ns*nq).reshape(ns,nq)
    def corners(x):
        r=np.roll(x,-1,axis=1)
        return np.stack((x[:-1],x[1:],r[:-1],r[1:]),axis=2)
    nodes=corners(idx)
    # Native affine angular lift (only differences modulo the period enter).
    phi=np.tile(np.arange(nq)*du,(ns,1))
    C=corners(data)
    gauss=(.5-.5/np.sqrt(3),.5+.5/np.sqrt(3))
    def tables():
        for x in gauss:
            for y in gauss:
                N=np.array([(1-x)*(1-y),x*(1-y),(1-x)*y,x*y])
                gx=np.array([y-1,1-y,-y,y]); gy=np.array([x-1,-x,1-x,x])/du
                b=np.einsum('ijkd,k->ijd',C,N) if cell_table is None else cell_table[(x,y)]
                E,F,G,Karea=b.transpose(2,0,1);det=E*G-F*F
                if not np.all(np.isfinite(b)) or not np.all(det>0):raise ValueError("singular physical Gram")
                ar=np.sqrt(det)
                yield N,gx,gy,G/ar,-F/ar,E/ar,ar,Karea
    I=np.broadcast_to(nodes[:,:,:,None],nodes.shape+(4,))
    J=np.broadcast_to(nodes[:,:,None,:],nodes.shape[:2]+(4,4))
    M=np.zeros(nodes.shape+(4,)); rhs=np.zeros(nodes.shape)
    for N,gx,gy,A,B,D,ar,Ka in tables():
        M+=np.einsum('ij,k,l->ijkl',w*A/ds**2,gx,gx)
        M+=np.einsum('ij,k,l->ijkl',w*B/ds,gx,gy)+np.einsum('ij,k,l->ijkl',w*B/ds,gy,gx)
        M+=np.einsum('ij,k,l->ijkl',w*D,gy,gy)
        rhs-=np.einsum('ij,k->ijk',w*B/ds,gx)+np.einsum('ij,k->ijk',w*D,gy)
    K=sparse.coo_matrix((M.ravel(),(I.ravel(),J.ravel())),shape=(ns*nq,ns*nq)).tocsr()
    angle_rhs=np.bincount(nodes.ravel(),weights=rhs.ravel(),minlength=ns*nq)
    v=np.zeros(ns*nq);v[-nq:]=1;ix=slice(nq,-nq)
    v[ix]=spsolve(K[ix,ix],-(K@v)[ix]);p=np.zeros(ns*nq)
    p[1:]=spsolve(K[1:,1:],angle_rhs[1:]);p-=p[0]
    weak=[float(np.linalg.norm((K@v)[ix],np.inf)),float(np.linalg.norm(K@p-angle_rhs,np.inf))]
    v=v.reshape(ns,nq);p=p.reshape(ns,nq)
    cv,cp=corners(v),corners(p)
    Ev=Ea=Ikk=0.;torque=np.zeros(len(modes),complex);gauss_total=0.;rates=[]
    for N,gx,gy,A,B,D,ar,Ka in tables():
        vs=(cv@gx)/ds;vu=cv@gy;ps=(cp@gx)/ds;pu=1+cp@gy
        Ev+=np.sum(w*(A*vs*vs+2*B*vs*vu+D*vu*vu));Ea+=np.sum(w*(A*ps*ps+2*B*ps*pu+D*pu*pu))
        vv=cv@N;aa=phi[:-1]+du*(N[2]+N[3])+cp@N
        gm=Ka*np.sin(np.pi*vv)**2*w/(2*np.pi)
        torque+=[np.sum(gm*np.exp(1j*m*aa)) for m in modes]
        gauss_total+=np.sum(w*Ka);Ikk+=np.sum(w*Ka**2/ar)
        rates.append((vv,A*vs**2+2*B*vs*vu+D*vu**2,Ka,w))
    T=2*np.pi/Ev;Tu=Ea/(2*np.pi)
    weight=np.zeros(bins);mass=np.zeros(bins);sqnorm=0.
    for vv,Z,Ka,w in rates:
        i=np.clip(np.floor(vv*bins).astype(int),0,bins-1).ravel()
        Z=Z*T**2
        if np.min(Z)<=0:raise ArithmeticError("sampled zero capacity gradient")
        weight+=np.bincount(i,weights=(w*Z).ravel(),minlength=bins)
        mass+=np.bincount(i,weights=(w*Ka).ravel(),minlength=bins)
        sqnorm+=np.sum(w*Ka**2/Z)
    R2=sqnorm-np.sum(mass[weight>0]**2/weight[weight>0])
    du_cap=1+(np.roll(p,-1,axis=1)-p)/du
    ans=dict(samples=[ns,nq],trial_Ev=float(Ev),trial_Ea=float(Ea),
            sampled_modulus_bracket=[float(T),float(Tu)],product_relative_gap=float(Tu/T-1),
            modulus_delta=None if target_modulus is None else [float(T/target_modulus-1),float(Tu/target_modulus-1)],
            weak_Linf=weak,gauss_area=float(gauss_total),integral_K2=float(Ikk),angular_origin='a=q+single-valued harmonic correction, zero at first waist point',
            modes={str(m):[float(z.real),float(z.imag),float(abs(z))] for m,z in zip(modes,torque)},
            capacity_radial_curvature_binned_L2=float(np.sqrt(max(0,R2))),bins=bins,
            actual_rim_angle_minmax=[[float(z.min()),float(z.max())] for z in (du_cap[0],du_cap[-1])])
    return ans

def reductions(X,T,U,P,Y,Z):
    dot=lambda x,y:np.einsum('...i,...i->...',x,y)
    nn=np.cross(T,U);ar=np.linalg.norm(nn,axis=-1)
    if not np.all(ar>0):raise ValueError("singular physical surface")
    n=nn/ar[...,None]
    return np.stack((dot(T,T),dot(T,U),dot(U,U),(dot(P,n)*dot(Z,n)-dot(Y,n)**2)/ar),axis=-1)
