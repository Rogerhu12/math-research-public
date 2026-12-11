"""World-coordinate fields on the physical quarter torus with all six spatial jets.

The twelve bounded functions realize every linear and symmetric quadratic jet
at the origin. The output vector of each function is an independent variable.
"""
import numpy as np
from scipy.spatial import cKDTree
from flint import arb
from complete_unmarked_flat_density_thresholds import Distribution
from signed_directed_quaternion_support import quadratic
import affine_harmonic_and_unmarked_quarter_rows as affine

AXES=np.array([[1,0,0],[0,1,0],[0,0,1],[1,1,0],[0,1,1],[1,0,1]])
NF=2*len(AXES)
DIM=3*NF


def features(F):
    z=F@AXES.T
    x=z[...,0,:]
    h=1+x*x
    values=np.concatenate((x/h,x*x/h),axis=-1)
    df=np.concatenate(((1-x*x)/h**2,2*x/h**2),axis=-1)
    dd=np.concatenate((2*x*(x*x-3)/h**3,2*(1-3*x*x)/h**3),axis=-1)
    dz=np.concatenate((z,z),axis=-1)
    B=df[...,None,:]*dz
    B[...,0,:]=values
    if F.shape[-2]==6:
        for j,a,b in [(3,1,1),(4,1,2),(5,2,2)]:
            B[...,j,:]+=dd*dz[...,a,:]*dz[...,b,:]
    elif F.shape[-2]!=3:
        raise ValueError('expected position and either two or five derivatives')
    return B


def spectrum(T):
    g=T@T.swapaxes(-1,-2)
    angle=np.hypot(g[...,0,0]-g[...,1,1],2*g[...,0,1])
    avg=.5*(g[...,0,0]+g[...,1,1])
    return np.array([1-(avg-.5*angle).min(),(avg+.5*angle).max()-1])


def metric_rows(raw,J,scale,count):
    T=scale*(J@raw[:,1:3])
    psi=scale*(J@features(raw)[:,1:3])
    e,v=np.linalg.eigh(T@T.swapaxes(1,2));cuts=[]
    for k,sign in [(0,-1),(1,1)]:
        y=sign*(e[:,k]-1);i=np.argsort(y)[-count:];a=v[i,:,k]
        u=np.einsum('ni,nij->nj',a,T[i])
        g=np.einsum('ni,nik->nk',a,psi[i])
        cuts.append((2*sign*(g[:,:,None]*u[:,None,:]).reshape(len(i),DIM),y[i]))
    return cuts


def laws(F,scale,shape,derivative=False,response=None):
    T=F[:,1:3].reshape(*shape,2,3)
    d=Distribution(T);p=d.p;h=p.H;det=np.sqrt(np.linalg.det(h))
    y=np.array([np.log(h[0,0]/det),h[0,1]/det,d.affinity,np.log(scale**2*p.density.mean())])
    if not derivative:return y
    n,m=shape
    original_features=features(F) if response is None else response
    G=original_features[:,1:3].reshape(n,m,2,NF)
    size=n*m
    c=p.inverse@p.D
    hd=np.empty((2,2,NF,3))
    inv=p.inverse
    # dG is the symmetric product of one scalar differential with one
    # ambient coordinate of T. It need not be stored for each full field.
    trace=np.einsum('...ik,...ij,...ja->...ka',G,inv,T,optimize=True)
    for i in range(2):
        gi=np.einsum('...i,...ia->...a',c[...,i],T)
        pi=np.einsum('...i,...ik->...k',c[...,i],G)
        for j in range(2):
            gj=np.einsum('...i,...ia->...a',c[...,j],T)
            pj=np.einsum('...i,...ik->...k',c[...,j],G)
            term=np.einsum('...i,...i->...',p.D[...,i],c[...,j])
            hd[i,j]=np.einsum('nm,nmka->ka',p.density,term[...,None,None]*trace-pi[...,None]*gj[...,None,:]-pj[...,None]*gi[...,None,:])/size
    dl=.5*np.einsum('ij,jika->ka',np.linalg.inv(h),hd)
    force=d.world_gradient([-1.],[.5])
    b=np.einsum('nmia,nmik->ka',force,G,optimize=True)/size
    a=np.einsum('nm,nmka->ka',p.density,trace,optimize=True)/p.density.sum()
    return y,np.stack((hd[0,0]/h[0,0]-dl,hd[0,1]/det-y[1]*dl,b,a)).reshape(4,DIM)


def geometry_rows(F,scale,r,count=8,support=None):
    X=F[:,0];T=F[:,1:3];P=features(F);dP=P[:,1:3]
    H=F[:,[3,4,4,5]].reshape(-1,2,2,3)
    Hf=P[:,[3,4,4,5]].reshape(-1,2,2,NF)
    G=T@T.swapaxes(1,2);inv=np.linalg.inv(G);W=np.linalg.inv(np.linalg.cholesky(G))
    n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    b=np.einsum('nijc,nc->nij',H,n)
    cur,U=np.linalg.eigh(W@b@W.swapaxes(1,2));cut=[];ratio=r/scale
    for k in range(2):
        direction=np.einsum('ni,nij->nj',U[:,:,k],W)
        for sg in (-1,1):
            val=sg*ratio*cur[:,k];ii=np.argsort(val)[-count:];v=direction[ii]
            u=np.einsum('ni,nij->nj',v,T[ii]);f=np.einsum('ni,nik->nk',v,dP[ii])
            a=np.einsum('ni,nijc,nj->nc',v,H[ii],v)
            af=np.einsum('ni,nijk,nj->nk',v,Hf[ii],v)
            c=np.einsum('nij,njc,nc->ni',inv[ii],T[ii],a)
            z=af-np.einsum('ni,nik->nk',c,dP[ii])
            J=z[:,:,None]*n[ii,None,:]-2*cur[ii,k,None,None]*f[:,:,None]*u[:,None,:]
            cut.append((sg*ratio*J.reshape(len(ii),DIM),val[ii]-1))
            if support is not None:support.append((sg,ii,v,None))
    tree=cKDTree(X)
    for sg in (-1,1):
        near=tree.query(X+sg*ratio*n,k=2)[1];D=X[near]-X[:,None,:]
        ds=np.einsum('nsa,nsa->ns',D,D);other=near!=np.arange(len(X))[:,None]
        if np.any(other&(ds<=0)):raise ArithmeticError('distinct source sites coincide')
        val=np.divide(np.einsum('nsa,na->ns',D,n),ds,out=np.zeros_like(ds),where=other)
        val=np.where(other,2*sg*ratio*val,-np.inf)
        hit=val.argmax(axis=1);v=val[np.arange(len(X)),hit];i=np.argsort(v)[-count:];j=near[i,hit[i]]
        d=X[j]-X[i];ds=ds[i,hit[i]];dp=P[j,0]-P[i,0]
        c=np.einsum('nij,njc,nc->ni',inv[i],T[i],d)
        f=dp-np.einsum('ni,nik->nk',c,dP[i])
        J=(2*sg*ratio*f[:,:,None]*n[i,None,:]-2*v[i,None,None]*dp[:,:,None]*d[:,None,:])/ds[:,None,None]
        cut.append((J.reshape(len(i),DIM),v[i]-1))
        if support is not None:support.append((sg,i,None,j))
    return cut


def frozen_contact_values(F,scale,r,support):
    X=F[:,0];T=F[:,1:3];N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    ans=[]
    for sg,i,v,j in support:
        if j is None:
            df=np.einsum('ni,nij->nj',v,T[i])
            z=v[:,0,None]**2*F[i,3]+2*(v[:,0]*v[:,1])[:,None]*F[i,4]+v[:,1,None]**2*F[i,5]
            raw=(N[i]*z).sum(axis=1)/(df*df).sum(axis=1)
        else:
            delta=X[j]-X[i]
            raw=2*(N[i]*delta).sum(axis=1)/(delta*delta).sum(axis=1)
        ans.extend(sg*r/scale*raw)
    return np.asarray(ans)


def physical_matrices(world):
    aff=world.marks_module
    eye=np.array([[arb(int(i==j)) for j in range(3)] for i in range(3)],object)
    out=[]
    for k in (0,-1):
        u=np.einsum('k,kij->ij',world.base[k],world.atoms)
        a=np.einsum('k,kij->ij',world.old[k,world.nm:],affine.E.astype(np.int64))
        p=eye+np.array([arb(int(x))/(16*world.bd) for x in u.flat],object).reshape(3,3)
        q=eye+np.array([arb(int(x))/world.control_denominator for x in a.flat],object).reshape(3,3)
        out.append(aff.directed_cholesky(p)@aff.directed_cholesky(q))
    return out


def area_window(L,eta=0):
    u,l,h=affine.extreme_stretches(L@L.T)
    p=L@L.T
    tr=(p[0,0]*p[1,1]-p[0,1]**2+p[1,1]*p[2,2]-p[1,2]**2+p[0,0]*p[2,2]-p[0,2]**2)/3
    low=(1-eta)*l+eta*(tr+l*h)/(l+h)
    high=(1-eta)*h+eta*tr.sqrt()
    return u,low.lower(),high.upper()


def endpoint_data(world,folder):
    from fractions import Fraction
    ep=world.ep;L=physical_matrices(world);A=world.marks_module
    # The stored upper integral is the unscaled initial Cholesky-134
    # area. Undo only its own initial tangent-area lower bound.
    N=np.einsum('k,kij->ij',world.base[0],world.atoms)
    P=np.array([[arb(int(i==j))+arb(int(N[i,j]))/(16*world.bd) for j in range(3)] for i in range(3)],object)
    upper_word=(folder/'previous_physical_134_affinity_cells_0.txt').read_text().split()[1]
    a=Fraction(float.fromhex(upper_word));area=(arb(a.numerator)/a.denominator/affine.extreme_stretches(P)[1]).upper()
    tr=ep['diameter_tree'];D=(arb(int(tr['sq'])).sqrt()/2**24-2*arb(float(tr['rounding']))).lower()
    eta=(8*arb.pi()*D**2/(100*area)).lower()
    if not 0<eta<1 or not D>0:raise ArithmeticError('original uniform Gauss area')
    u,l0,h0=area_window(L[0],eta);_,l1,h1=area_window(L[1],eta)
    sl,su=map(arb,ep['relative_scales']);s0=arb(ep['physical_s0'][0])*arb(world.beta).sqrt()
    b=[arb(int(v))/int(world.M.g['maps']['denominator']) for v in world.M.g['maps']['centers'][-1]]
    V=np.asarray([A.epcheck.transformed(A.epcheck.at(world.M.K[-1],key,A.reg.DEN),b) for key in ep['terminal_chord_labels']],object)@L[-1]
    labs,X,_=world.marks
    return dict(labels=labs,marks=[X[i]@L[i] for i in range(2)],chord=V,eta=eta,
        low=(sl*(l0/h1).sqrt()).lower(),high=(su*(h0/l1).sqrt()).upper(),
        s0=s0,s0_hi=arb(ep['physical_s0'][1])*arb(world.beta).sqrt(),area_lo=l0,area_hi=h1,rel=sl,raw_cap=(arb(ep['raw_diameter'])*u).upper())


def directed_price(field,den,ep,base):
    def normalize(row):
        return np.asarray([arb(int(x))/den for x in row.ravel()],object).reshape(NF,3)
    def apply(X,c):
        z=X@AXES.T;d=1+z*z
        return X+np.concatenate((z/d,z*z/d),axis=1)@c
    c0,c1=map(normalize,field[[0,-1]])
    # Each scalar basis function has total oscillation one on the real line.
    osc=sum(((row@row).sqrt() for row in c0),arb(0))
    cap=(base['raw_cap']+osc).upper()
    X,Y=[apply(x,c) for x,c in zip(base['marks'],[c0,c1])]
    low,hi=base['low'],base['high'];out=[]
    for sg,z in zip((1,-1),ep['signed']):
        i=[base['labels'].index(int(j)) for j in z['labels']]
        a,b,t=quadratic(X[i].tolist(),Y[i].tolist(),dict(labels=list(range(len(i))),weights=z['weights'],sign=sg))
        if not b>0:return dict(valid=False)
        if t/b<low:f=a+b*low**2-2*t*low
        elif t/b>hi:f=a+b*hi**2-2*t*hi
        else:f=a-t*t/b
        out.append((f.sqrt()/cap).lower() if f>0 else arb(0))
    V=apply(base['chord'],c1);d=V[0]-V[1]
    image=(base['s0']*(base['rel']*(d@d).sqrt()/base['area_hi'].sqrt()-cap/base['area_lo'].sqrt())/2).lower()
    D=(base['s0_hi']*cap/base['area_lo'].sqrt()).upper()
    # A global l1 operator bound gives a diffeomorphism on every clock interval.
    num=int((abs(field).sum(axis=-1)*np.tile(abs(AXES).sum(axis=1),2)).sum(axis=-1).max())
    return dict(valid=bool(num<den and min(out)>arb(3)/10 and image>0),D=str(D),signed=list(map(str,out)),
                image=str(image),global_derivative_l1=[num,den])
