"""First variation of the local R836/R847 physical rows at fixed material labels.

six and dsix are the *unscaled* (F,Fr,Fp,Frr,Frp,Fpp) of one representation.
All branches in the true physical barrier are taken at the single common center.
The target triple is G, lower Christoffel symbols (rr,rp,pp), Gaussian curvature.
"""
import numpy as np


def trans(a):
    return np.swapaxes(a,-1,-2)


def mv(a,x):
    return (a@x[...,None])[...,0]


def dot(a,b):
    return np.sum(a*b,axis=-1)


def sym3(a):
    x,y,z=np.moveaxis(a,-1,0)
    return np.stack((np.stack((x,y),-1),np.stack((y,z),-1)),-2)


def triple(a):
    return np.stack((a[...,0,0],2*a[...,0,1],a[...,1,1]),-1)


def det2(a):
    return a[...,0,0]*a[...,1,1]-a[...,0,1]*a[...,1,0]


def cof_contract(a,d):
    return (a[...,1,1]*d[...,0,0]+a[...,0,0]*d[...,1,1]
            -a[...,1,0]*d[...,0,1]-a[...,0,1]*d[...,1,0])


def divided_det(a,da,den,dden):
    v=det2(a)/den
    return v,(cof_contract(a,da)-v*dden)/den


def congruence(L,a):
    return trans(np.linalg.solve(L,trans(np.linalg.solve(L,a))))


def positive_barrier(u,du,width):
    """Continuous analytic derivative, including the exactly flat contact."""
    u,du=np.broadcast_arrays(np.asarray(u,float),np.asarray(du,float))
    if width<=0 or not np.isfinite(u).all() or not np.isfinite(du).all():
        raise ValueError("finite real barrier and positive width required")
    value=np.zeros_like(u);dvalue=np.zeros_like(u)
    pos=u>0
    if np.any(pos):
        with np.errstate(over='ignore',under='ignore'):
            a=width/u[pos];w=np.exp(-a)
        value[pos]=u[pos]*w
        # a=+inf is possible for a strictly positive subnormal u. The limit is 0.
        fac=np.zeros_like(w);live=w!=0.
        fac[live]=w[live]*(1.+a[live]);dvalue[pos]=fac*du[pos]
    return value,dvalue


def raw(six,dsix,G,dG,lower,dlower,K,dK,theta,M):
    if M<=0:raise ValueError("positive curvature scale required")
    U,V,UU,UV,VV=np.asarray(six)[1:];u,v,uu,uv,vv=np.asarray(dsix)[1:]
    T=np.stack((U,V),axis=-2);dT=np.stack((u,v),axis=-2)
    B=np.stack((UU,UV,VV),axis=-2);dB=np.stack((uu,uv,vv),axis=-2)
    g=T@trans(T);dg=dT@trans(T)+T@trans(dT)
    area=np.cross(U,V);darea=np.cross(u,V)+np.cross(U,v)
    norm=np.linalg.norm(area,axis=-1)
    if np.any(norm<=0):raise ValueError("nonregular material position")
    N=area/norm[...,None]
    dN=(darea-N*dot(N,darea)[...,None])/norm[...,None]
    A=sym3(mv(B,N));dA=sym3(mv(dB,N)+mv(B,dN))
    den=norm**2;dden=2*dot(area,darea)
    trace=cof_contract(g,A)/den
    dtrace=(cof_contract(dg,A)+cof_contract(g,dA)-trace*dden)/den
    cone=[];dcone=[]
    for c in (-.03,.03):
        cone.append(1+c*trace/2);dcone.append(c*dtrace/2)
        val,dval=divided_det(g+c*A,dg+c*dA,den,dden)
        cone.append(val);dcone.append(dval)
    cone.extend((N[...,2],np.cos(theta)*N[...,2]+np.sin(theta)*N[...,0]))
    dcone.extend((dN[...,2],np.cos(theta)*dN[...,2]+np.sin(theta)*dN[...,0]))
    curvature=[];dcurvature=[]
    for c in (-1/M,1/M):
        val,dval=divided_det(g+c*A,dg+c*dA,den,dden)
        curvature.append(val);dcurvature.append(dval)

    # Lower triangular factor with fixed material component order (r,phi).
    L=np.linalg.cholesky(G)
    normalized=congruence(L,g-G)
    p=congruence(L,dG)
    p=np.tril(p);p[...,0,0]*=.5;p[...,1,1]*=.5
    dnormalized=congruence(L,dg-dG)-p@normalized-normalized@trans(p)
    inv=np.linalg.inv(G);dinv=-inv@dG@inv
    gd=det2(G);dgd=cof_contract(G,dG)
    z=T[...,2];dz=dT[...,2];zz=B[...,2];dzz=dB[...,2]
    h=G-z[...,None]*z[...,None,:]
    dh=dG-dz[...,None]*z[...,None,:]-z[...,None]*dz[...,None,:]
    if np.any(h[...,0,0]<=0) or np.any(det2(h)<=0):raise ValueError("nonpositive physical height graph")
    hi=np.linalg.inv(h);dhi=-hi@dh@hi
    upper=lower@inv;dupper=dlower@inv+lower@dinv
    H=sym3(zz-mv(upper,z))
    dH=sym3(dzz-mv(dupper,z)-mv(upper,dz))
    kd,dkd=divided_det(H,dH,gd,dgd);s2,ds2=divided_det(h,dh,gd,dgd)
    dar=kd-K*s2;ddar=dkd-dK*s2-K*ds2
    hlo=lower-zz[...,None]*z[...,None,:]
    dhlo=dlower-dzz[...,None]*z[...,None,:]-zz[...,None]*dz[...,None,:]
    hup=hlo@hi;dhup=dhlo@hi+hlo@dhi
    th=B[...,:2]-hup@T[...,:2]
    dth=dB[...,:2]-dhup@T[...,:2]-hup@dT[...,:2]
    lap=(triple(hi)[...,None,:]@th)[...,0,:]
    dlap=(triple(dhi)[...,None,:]@th+triple(hi)[...,None,:]@dth)[...,0,:]
    return dict(gram=normalized,dgram=dnormalized,darboux=dar,ddarboux=ddar,
                lap=lap,dlap=dlap,cone=cone,dcone=dcone,curvature=curvature,dcurvature=dcurvature)


def row_blocks(measure,G,dG,jet,cfg,conjugate=None):
    """Same local ordering as the original. All radial and angular weights included.
    Optional conjugate=(two already normalized fields, two variations including dE).
    Outputs aligned one-dimensional baseline/directional rows and block audit.
    """
    mass=np.broadcast_to(measure,G.shape[:-2]).copy()
    if np.any(mass<=0) or not np.isfinite(mass).all():raise ValueError("positive full material measure required")
    dm=.5*cof_contract(G,dG)/det2(G)
    wt=np.sqrt(mass/np.sum(mass));dwt=.5*wt*(dm-np.sum(mass*dm)/np.sum(mass))
    rows=[];columns=[];labels=[]
    def put(name,val,dval,weight=1.):
        w=wt[...,None] if val.ndim==3 else wt
        dw=dwt[...,None] if val.ndim==3 else dwt
        rows.append((weight*w*val).ravel())
        columns.append((weight*(w*dval+dw*val)).ravel())
        labels.append((name,rows[-1].size))
    gr=jet['gram'];dgr=jet['dgram']
    for i,j in ((0,0),(0,1),(1,1)):
        put('gram_'+str(i)+str(j),gr[...,i,j],dgr[...,i,j],np.sqrt(2.) if i!=j else 1.)
    s=cfg['physical_length_scale'];p=cfg['pde_weight']
    put('darboux',jet['darboux'],jet['ddarboux'],p*s*s)
    put('horizontal_laplacian',jet['lap'],jet['dlap'],p*s)
    if conjugate is not None:
        q,dq=conjugate
        for j in (0,1):put('conjugate_'+str(j),q[j],dq[j])
    for i,(q,dq) in enumerate(zip(jet['cone'],jet['dcone'],strict=True)):
        val,dval=positive_barrier((.13 if i<4 else .23)-q,-dq,.003)
        put('cone_'+str(i),val,dval,cfg['shape_weight'])
    for i,(q,dq) in enumerate(zip(jet['curvature'],jet['dcurvature'],strict=True)):
        val,dval=positive_barrier(-q,-dq,.003)
        put('curvature_'+str(i),val,dval,cfg['shape_weight'])
    return np.concatenate(rows),np.concatenate(columns),labels
