"""Analytic full-coordinate linearization on the frozen R933 or R935 annulus, with separate physical-area rows."""
import numpy as np
from r885_complete_named_scientific_operands import aid
from r935_tangent_of_both_mass_roots_on_the_r937_core import derivatives,area_diff,direct


def displacement(chart,du,dn,dm,twist,t,p,j,x):
    t,p,x=np.broadcast_arrays(t,p,x)
    U,N=chart.nu,chart.n
    m=N.row(t);mt=N.row(t,1);m1=dm.row(t);m1t=dm.row(t,1)
    B=N.angular_primitive(t,p);Bt=N.angular_primitive(t,p,1)
    bz=dn.angular_primitive(t,p);bzt=dn.angular_primitive(t,p,1)
    _,at,ap,att,atp,app=chart.angle(t,p,True)
    dp=-(twist(t,0)+bz/m-B*m1/m**2)/ap
    dat=twist(t,1)+bzt/m-Bt*m1/m**2-bz*mt/m**2-B*m1t/m**2+2*B*mt*m1/m**3+atp*dp
    dap=dn.value(t,p)/m-N.value(t,p)*m1/m**2+app*dp
    X,P=j[...,0,:],j[...,1,:];T=np.zeros_like(X);T[...,0]=1.
    dP=-(dat[...,None]*T+dap[...,None]*P)/ap[...,None]
    G=N.primitive(t,p,1)-U.primitive(x,p,1)
    nu=U.value(x,p);dx=(dn.primitive(t,p)-du.primitive(x,p)+G*dp)/nu
    dnu=du.value(x,p)+U.value(x,p,1)*dx+U.value(x,p,0,1)*dp
    dnn=dn.value(t,p)+N.value(t,p,0,1)*dp
    dG=dn.primitive(t,p,1)-du.primitive(x,p,1)+(N.primitive(t,p,2)-U.primitive(x,p,2))*dp-U.value(x,p,0,1)*dx
    dX=(dnn[...,None]*T+dG[...,None]*P+G[...,None]*dP-dnu[...,None]*X)/nu[...,None]
    dJ=np.stack((dX,dP),axis=-2)
    edge=(t==0.)|(t==1.);debit=0.
    if np.any(edge):
        debit=float(np.max(abs(np.r_[dx[edge].ravel(),dp[edge].ravel(),dJ[edge].ravel()])))
        dx=np.where(edge,0.,dx);dp=np.where(edge,0.,dp);dJ[edge]=0.
    return dx,dp,dJ,debit


def at_nodes(W,O,P,sp,du,dn,dm,twist):
    t=O.y[:,None];angles=np.unique(np.remainder(np.concatenate([O.p+b for b in P]),2*np.pi))
    a=angles[None,:];z=W.orbit(t,a,0.);x=z['raw_x'];p=z['raw_phi'];J=z['J']
    dx,dp,dJ,hard=displacement(W.prepared(),du,dn,dm,twist,t,p,J,x)
    Y=W.raw(x,p);V=sp.field(x,p)
    Tx=V[...,1,:]+Y[...,3,:]*dx[...,None]+Y[...,4,:]*dp[...,None]
    Tp=V[...,2,:]+Y[...,4,:]*dx[...,None]+Y[...,5,:]*dp[...,None]
    variation=(J.swapaxes(-2,-1)@np.stack((Tx,Tp),axis=-2)+dJ.swapaxes(-2,-1)@Y[...,1:3,:])
    basis=z['six'][...,1:3,:];g=basis@basis.swapaxes(-2,-1)
    half=basis@variation.swapaxes(-2,-1);dg=half+half.swapaxes(-2,-1)
    ref=W.reference(O.y);L=np.linalg.cholesky(ref['M'])[:,None,:,:]
    C=np.linalg.solve(L,dg);C=np.linalg.solve(L,C.swapaxes(-2,-1)).swapaxes(-1,-2)
    cov=np.stack((C[...,0,0],np.sqrt(2.)*(C[...,0,1]+C[...,1,0])/2,C[...,1,1]),axis=-1)
    ds=np.trace(np.linalg.solve(g,dg),axis1=-2,axis2=-1)/2
    dG,dF=dg[...,1,1],dg[...,0,1]
    anis=dG/g[...,1,1]-ds
    cross=(dF-ref['F'][:,None]*dG/ref['G'][:,None])/ref['m'][:,None]
    rows=np.stack((anis,cross,ds),axis=-1)
    rawx=O.y[:,None];rawp=O.p[None,:]
    yy=W.raw(rawx,rawp);vv=sp.field(rawx,rawp)
    dA=np.sum(area_diff(yy,vv)[2]*O.wy[:,None]*O.wp[None,:])/(2*np.pi)
    denom=O.measure_volume(W.frozen)['actual_quadrature_area']
    grad=float(dA/denom)
    out=[cov.ravel()/np.sqrt(cov.size),rows.ravel()/np.sqrt(rows.size),[grad]]
    if sp.projected:
        from r935_signed_physical_area_and_complete_closed_spatial_six import Area
        rule=[O.order+1,len(O.p)+8,.375 if O.independent else .125]
        A=W.independent_area(*rule) if hasattr(W,'independent_area') else Area(W.input,W.zero,*rule)
        xq,pq=A.u[:,None],A.p[None,:]
        val=np.sum(area_diff(W.raw(xq,pq),sp.field(xq,pq))[2]*A.weight)
        grad=float(np.sum(area_diff(W.input.raw(xq,pq),direct(W,sp.d,xq,pq))[2]*A.weight))
        out.append([float(val)])
    vector=np.concatenate(out)
    if not np.isfinite(vector).all() or not np.isfinite(grad):raise ArithmeticError('nonfinite actual differentiated rows')
    return vector,grad,hard


def full_column(W,observations,phases,direction):
    d=np.asarray(direction,float);key=[W.tag(),[O.id for O in observations],list(phases),aid(d)]
    def compute():
        sp,du,dn,dm,twist,dk=derivatives(W,d)
        ans=[at_nodes(W,O,phases,sp,du,dn,dm,twist) for O in observations]
        return dict(column=np.concatenate([a[0] for a in ans]),unprojected_area=ans[0][1],hard=max(a[2] for a in ans),
                    physical_root_change=sp.dlambda,surrogate_root_change=dk)
    return W.book.unit('analytic_complete_cartesian_and_area_coordinate_direction_of_the_fixed_metric',key,compute)
