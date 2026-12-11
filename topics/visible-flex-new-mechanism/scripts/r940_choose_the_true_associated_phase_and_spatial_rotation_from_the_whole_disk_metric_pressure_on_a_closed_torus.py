"""Actual joint associated phase and spatial rotation for contact pressure on a material disk."""
import numpy as np


def rotation(q):
    a,b,c,d=np.moveaxis(np.asarray(q),-1,0)
    entries=(a*a+b*b-c*c-d*d,2*(b*c-a*d),2*(b*d+a*c),
             2*(b*c+a*d),a*a-b*b+c*c-d*d,2*(c*d-a*b),
             2*(b*d-a*c),2*(c*d+a*b),a*a-b*b-c*c+d*d)
    return np.stack(entries,axis=-1).reshape(*a.shape,3,3)


def stress_atom(C,count=96):
    basis=np.eye(4)
    H=np.diag(np.sum(rotation(basis)*C,axis=(1,2))).astype(complex)
    for i in range(4):
        for j in range(i):
            v=np.sum(rotation(basis[i]+basis[j])*C)
            H[i,j]=H[j,i]=(v-H[i,i]-H[j,j])/2
    angles=(2*np.pi/count)*np.arange(count)
    matrices=-np.real(np.exp(1j*angles[:,None,None])*H)
    eigen,Q=np.linalg.eigh(matrices)
    i=int(np.argmax(eigen[:,-1]))
    q=Q[i,:,-1]
    low=np.real(-np.exp(1j*angles[i])*np.sum(rotation(q)*C))
    if abs(low-eigen[i,-1])>5e-12*max(1.,abs(low)):raise ArithmeticError('phase-rotation trace audit')
    return q,angles[i],float(low),float(max(0.,low)/np.cos(np.pi/count))


def decompose(Q,Z,tolerance=5e-10):
    Q=np.asarray(Q,float)
    Z=np.asarray(Z,complex)
    eig,V=np.linalg.eigh(Q)
    if eig.min() < -tolerance or abs(np.trace(Q)-1)>tolerance or np.max(abs(Z-Z.T))>tolerance:
        raise ValueError('invalid real marginal or complex symmetry')
    keep=eig>1e-12
    root=V[:,keep]*np.sqrt(eig[keep])
    left=V[:,keep].T/np.sqrt(eig[keep])[:,None]
    K=left@Z@left.T
    if np.linalg.norm(root@K@root.T-Z)>tolerance:raise ValueError('complex moment outside the real support')
    U,s,Vh=np.linalg.svd(K)
    if s.max()>1+tolerance:raise ValueError('the joint moment is outside the contraction ball')
    a=np.sqrt(np.maximum(0.,1-s*s))
    A=(U*a)@U.conj().T
    B=(Vh.conj().T*a)@Vh
    unit=np.block([[K,A],[B,-K.conj().T]])
    from scipy.linalg import schur
    T,E=schur(unit,output='complex')
    if np.linalg.norm(T-np.diag(np.diag(T)))>10*tolerance:raise ArithmeticError('unitary dilation unresolved')
    atoms=[]
    n=K.shape[0]
    for j,w in enumerate(np.diag(T)):
        v=E[:n,j]
        # Re(vv*) is a sum of two real outer products.
        for real in (v.real,v.imag):
            b=root@real
            weight=b@b
            if weight>1e-18:atoms.append((float(weight),float(np.angle(w)),b/np.sqrt(weight)))
    Znew=sum(w*np.exp(1j*h)*np.outer(q,q) for w,h,q in atoms)
    Qnew=sum(w*np.outer(q,q) for w,h,q in atoms)
    if max(np.linalg.norm(Znew-Z),np.linalg.norm(Qnew-Q))>12*tolerance:raise ArithmeticError('joint moment atom residual')
    return atoms


def joint_contacts(costs,previous_q,previous_angle):
    from scipy.optimize import linprog
    costs=np.asarray(costs)
    n=len(costs)
    atoms=[(previous_q,previous_angle)]
    initial=stress_atom(costs.mean(0))
    atoms.extend([(initial[0],initial[1]),(initial[0],initial[1]+np.pi)])
    def values(q,phase):
        return -np.real(np.exp(1j*phase)*np.einsum('kab,ab->k',costs,rotation(q)))
    upper=np.inf
    for k in range(10):
        bank=np.stack([values(q,theta) for q,theta in atoms])
        M=np.column_stack((bank,-np.ones(len(atoms))))
        ls=linprog(np.r_[np.zeros(n),1.],A_ub=M,b_ub=np.zeros(len(atoms)),
                   A_eq=np.r_[np.ones(n),0.][None],b_eq=[1.],
                   bounds=[(0.,1.)]*n+[(None,None)],method='highs')
        if not ls.success:raise ArithmeticError('directional phase and rotation exchange failed')
        C=np.einsum('k,kab->ab',ls.x[:-1],costs)
        q,theta,low,u=stress_atom(C)
        upper=min(upper,u)
        if k==9 or low<=ls.fun+1e-8*max(1.,abs(ls.fun)):break
        atoms.append((q,theta))
    w=np.maximum(0.,-ls.ineqlin.marginals)
    w/=w.sum()
    Q=sum(a*np.outer(q,q) for a,(q,theta) in zip(w,atoms))
    Z=sum(a*np.exp(1j*theta)*np.outer(q,q) for a,(q,theta) in zip(w,atoms))
    mix=float((w@bank).min())
    decomposed=True
    try:
        for a,theta,q in decompose(Q,Z):atoms.append((q,theta))
    except (ArithmeticError,ValueError,np.linalg.LinAlgError):
        # All original unit quaternions remain genuine physical candidates.
        decomposed=False
    actual=[float(values(q,theta).min()) for q,theta in atoms]
    i=int(np.argmax(actual))
    return atoms[i][0],atoms[i][1],dict(mixture_lower=mix,mixture_upper=float(upper),actual=actual[i],rows=n,atoms=len(atoms),decomposition_checked=decomposed)


def build(W,clock,q,multi=False):
    from all_time_null_curve_cones import invroot
    T0=W.A.frame(0.,q,True)[1]
    I=invroot(T0@T0.swapaxes(1,2))
    groups,_,_=W.prepare(q,2**-14)
    quats=np.zeros((len(clock),len(groups),4))
    quats[0,:,0]=1.
    theta=np.zeros(quats.shape[:-1])
    evidence=[]
    for it,t in enumerate(clock[1:],1):
        T=W.raw(t,q)[1]
        val,E=np.linalg.eigh(I@(T@T.swapaxes(1,2))@I)
        v=(I@E).swapaxes(1,2)
        for j,g in enumerate(groups):
            if g is None:
                quats[it,j]=quats[it-1,j]
                theta[it,j]=theta[it-1,j]
                continue
            ix,dz,_,parts=g
            e=np.column_stack((1-val[ix,0],val[ix,1]-1))
            weights=np.exp(27*(e-e.max()))
            weights/=weights.sum()
            signs=np.array([-1.,1.])
            S=np.einsum('nk,nki,nkj->nij',weights*signs,v[ix],v[ix])
            D=dz[:,:,None]*parts[0][1][:,None,:]
            C=2*np.einsum('nia,nij,njb->ab',D,S,T[ix])
            if not multi and np.linalg.norm(C)<1e-13:
                quats[it,j]=quats[it-1,j]
                theta[it,j]=theta[it-1,j]
                continue
            if multi:
                ordered=np.argsort(e.ravel())[::-1]
                rows=[]
                for index in ordered:
                    local,side=np.unravel_index(index,e.shape)
                    if e[local,side]<e.max()-.035 or len(rows)==6:break
                    tangent=v[ix[local],side]
                    Srow=signs[side]*np.outer(tangent,tangent)
                    rows.append(2*D[local].T@Srow@T[ix[local]])
                atom,angle,rec=joint_contacts(rows,quats[it-1,j],theta[it-1,j])
                evidence.append(dict(t=float(t),disk=j,**rec))
            else:
                atom,angle,low,high=stress_atom(C)
                evidence.append([float(t),j,low,high])
            if atom@quats[it-1,j]<0:atom=-atom
            old=theta[it-1,j]
            quats[it,j]=atom
            theta[it,j]=old+(angle-old+np.pi)%(2*np.pi)-np.pi
    return np.asarray(clock),quats,theta,evidence


def at(clock,q,angle,t):
    k=int(np.clip(np.searchsorted(clock,t,side='right')-1,0,len(clock)-2))
    h=(t-clock[k])/(clock[k+1]-clock[k])
    h=h*h*(3-2*h)
    p=(1-h)*q[k]+h*q[k+1]
    p/=np.linalg.norm(p,axis=1)[:,None]
    return rotation(p),np.exp(1j*((1-h)*angle[k]+h*angle[k+1]))
