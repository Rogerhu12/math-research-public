"""Globally smooth spin-two comparison fields on the physical Hersch sphere and their covariant differentials."""
import numpy as np


def material_quadrupoles():
    matrices=[]
    for entries in ([(0,0,1),(1,1,-1)],[(0,0,1),(1,1,1),(2,2,-2)],
                    [(0,1,1),(1,0,1)],[(0,2,1),(2,0,1)],[(1,2,1),(2,1,1)]):
        C=np.zeros((3,3))
        for i,j,value in entries:C[i,j]=value
        matrices.append(C/np.linalg.norm(C))
    return np.asarray(matrices)


COEFFICIENTS=material_quadrupoles()


def skew(n):
    x,y,z=n.T
    zero=np.zeros(len(n))
    return np.stack([zero,-z,y,z,zero,-x,-y,x,zero],axis=1).reshape(-1,3,3)


def frame(n,coefficients):
    """Q=E_U+J E_V where E_U is the tangent trace-free restriction of U."""
    n=np.asarray(n);v=np.asarray(coefficients)
    P=np.eye(3)-n[:,:,None]*n[:,None,:];J=skew(n)
    U,V=np.einsum('dj,jab->dab',v.reshape(2,5),COEFFICIENTS)
    def restrict(C):
        S=P@C@P
        return S-.5*np.trace(S,axis1=1,axis2=2)[:,None,None]*P
    Q=restrict(U)+J@restrict(V)
    return P,J,U,V,Q


def metric(P,Q):
    r2=.5*np.einsum('nij,nji->n',Q,Q)
    r=np.sqrt(np.maximum(r2,0));small=r<1e-3
    sinc=np.empty_like(r);c=np.empty_like(r)
    sinc[small]=1+r2[small]/6+r2[small]**2/120+r2[small]**3/5040
    c[small]=1/3+r2[small]/30+r2[small]**2/840
    v=r[~small];sinc[~small]=np.sinh(v)/v
    c[~small]=(np.cosh(v)-sinc[~small])/v**2
    return np.cosh(r)[:,None,None]*P+sinc[:,None,None]*Q,sinc,c


def transport_derivative(n,P,J,U,V,direction):
    # Covariant derivative in an arbitrary tangent direction, including all poles.
    def differentiated(C):
        w=np.einsum('nij,jk,nk->ni',P,C,n)
        d=direction
        return (-d[:,:,None]*w[:,None,:]-w[:,:,None]*d[:,None,:]
                +np.sum(d*w,axis=1)[:,None,None]*P)
    return differentiated(U)+J@differentiated(V)


def metric_derivative(P,Q,sinc,c,delta):
    qr=.5*np.einsum('nab,nba->n',Q,delta)
    return (sinc*qr)[:,None,None]*P+(c*qr)[:,None,None]*Q+sinc[:,None,None]*delta


def check(coordinates):
    """Use true spherical parallel transport in central differences, including two poles."""
    rng=np.random.default_rng(3547)
    ns=np.vstack([coordinates[:12],[[0.,0.,1.],[0.,0.,-1.]]])
    ns=ns/np.linalg.norm(ns,axis=1)[:,None]
    v=rng.normal(size=ns.shape);v-=ns*np.sum(v*ns,axis=1)[:,None]
    v/=np.linalg.norm(v,axis=1)[:,None]
    axis=np.cross(ns,v);A=skew(axis);delta=5e-6
    parameters=rng.normal(size=10)*.09
    P,J,U,V,Q=frame(ns,parameters);G,sinc,c=metric(P,Q)
    true=metric_derivative(P,Q,sinc,c,transport_derivative(ns,P,J,U,V,v))
    values=[]
    for h in (-delta,delta):
        R=np.eye(3)+np.sin(h)*A+(1-np.cos(h))*(A@A)
        z=np.einsum('nij,nj->ni',R,ns)
        pp,_,_,_,qq=frame(z,parameters);gg=metric(pp,qq)[0]
        values.append(R.transpose(0,2,1)@gg@R)
    error=np.abs((values[1]-values[0])/(2*delta)-true).max()
    pp,_,_,_,qq=frame(ns+0,parameters)
    B=metric(pp,qq)[0]+ns[:,:,None]*ns[:,None,:]
    assert np.min(np.linalg.eigvalsh(B))>0
    assert np.max(np.abs(np.linalg.det(B)-1))<1e-11
    assert error<2e-7,error
    return error

def spectrum(n,dphi,raw_metric,beta,parameters):
    """At each raw site, dphi maps its two coordinates to the ambient tangent of the chart sphere."""
    P,J,U,V,Q=frame(n,parameters);G,sinc,c=metric(P,Q)
    Lt=np.linalg.inv(np.linalg.cholesky(raw_metric)).transpose(0,2,1)
    rays=dphi@Lt
    K=rays.transpose(0,2,1)@G@rays
    values,vectors=np.linalg.eigh(K)
    assert np.all(values>0)
    z=Lt@vectors;y=dphi@z
    return np.log(values)+beta[:,None],(P,J,U,V,Q,G,sinc,c,y,z,values)


def shape_response(pack,n,velocity,gradient_y_velocity,raw_change,beta_gradient):
    """gradient_y_velocity is the covariant derivative of the chart velocity along the two actual eigenvectors."""
    P,J,U,V,Q,G,sinc,c,y,z,values=pack
    dQ=transport_derivative(n,P,J,U,V,velocity)
    dG=metric_derivative(P,Q,sinc,c,dQ)
    area=np.einsum('ni,ni->n',beta_gradient,velocity)
    spatial=np.einsum('nki,nkl,nli->ni',y,dG,y)
    advected=2*np.einsum('nki,nkl,nli->ni',y,G,gradient_y_velocity)
    physical=np.einsum('nki,nkl,nli->ni',z,raw_change,z)
    return area[:,None]+(spatial+advected)/values-physical


def comparison_response(pack,n):
    P,J,U,V,Q,G,sinc,c,y,z,values=pack
    columns=[]
    for i in range(10):
        unit=np.zeros(10);unit[i]=1
        delta=frame(n,unit)[-1];dG=metric_derivative(P,Q,sinc,c,delta)
        columns.append(np.einsum('nki,nkl,nli->ni',y,dG,y)/values)
    return np.stack(columns,axis=-1)



def section_data(world,chart,rays,density):
    import r940_fit_one_positive_conformal_metric_to_independently_parameterized_spheres_on_the_actual_direct_movie as base
    n,dphi=chart.jets(rays)
    tangent=base.core.frames(rays)
    raw=tangent.transpose(0,2,1)@base.core.physical(world,rays)[0]@tangent
    return n,dphi,raw,base.smooth.basis(n,density)[0]


def section_prices(data,scalar,anisotropy,derivative=False):
    n,dphi,raw,Y=data
    E,pack=spectrum(n,dphi,raw,Y@scalar,anisotropy)
    if not derivative:return E
    s=np.broadcast_to(Y[:,None,:],(len(Y),2,len(scalar)))
    return E,np.concatenate((s,comparison_response(pack,n)),axis=2)


def fit(data,scalar,anisotropy=None,iterations=9):
    """One common smooth positive comparison; every finite trial is repriced on all work sites."""
    from scipy.optimize import linprog
    from scipy.sparse import csr_matrix
    scalar=scalar.copy()
    anisotropy=np.zeros(10) if anisotropy is None else anisotropy.copy()
    current=lambda a,b:max(np.abs(section_prices(row,a,b)).max() for row in data)
    history=[current(scalar,anisotropy)]
    for k in range(iterations):
        A=[];B=[]
        for row in data:
            E,J=section_prices(row,scalar,anisotropy,True)
            for sign in (-1,1):
                for j in (0,1):
                    ids=np.argsort(sign*E[:,j])[-min(32,len(E)):]
                    A.append(sign*J[ids,j]);B.append(-sign*E[ids,j])
        J=np.concatenate(A);B=np.concatenate(B);nd=J.shape[1]
        res=linprog(np.r_[np.zeros(nd),1],A_ub=csr_matrix(np.c_[J,-np.ones(len(J))]),b_ub=B,
                    bounds=[(-.18,.18)]*len(scalar)+[(-.14,.14)]*10+[(0,None)],method='highs')
        if not res.success:break
        for scale in .5**np.arange(12):
            aa=scalar+scale*res.x[:len(scalar)];bb=anisotropy+scale*res.x[len(scalar):-1]
            val=current(aa,bb)
            if val<history[-1]-2e-7:
                scalar,anisotropy=aa,bb;history.append(val);break
        else:break
    return scalar,anisotropy,history
