"""Actual first fundamental forms, positive coframe and fixed-material world curl for R819.

The input six are unscaled (F, Fr, Fphi, Frr, Frphi, Fphiphi) from one physical
surface at the same material labels. No solve or old endpoint is launched here.
"""
import numpy as np


def dot(u,v):
    return np.sum(u*v,axis=-1)


def times(s,v):
    return s[...,None]*v


def act(M,v):
    return np.einsum('...ij,...j->...i',M,v)


def gram_jets(six):
    _,r,p,rr,rp,pp=six
    def first(a,b):
        return np.stack((2*dot(r,a),dot(a,p)+dot(r,b),2*dot(p,b)),axis=-1)
    return np.stack((np.stack((dot(r,r),dot(r,p),dot(p,p)),axis=-1),first(rr,rp),first(rp,pp)))


def combine(source,target,collars,level):
    """Three (value,r,phi) by three (E,H,G) rows, with the true cap defect.

    A collar contains chi, chi_r and the six traces of the cap displacement in
    ONE aligned body frame; neither proper pose nor its translation enters dD.
    """
    if not np.isfinite(level) or not 0<=level<=1:
        raise ValueError('The design parameter must be in the closed unit interval.')
    a=np.asarray(source);b=np.asarray(target)
    if a.shape!=b.shape or a.shape[0]!=3 or a.shape[-1]!=3:
        raise ValueError('Expected same-label metric coefficient jets.')
    defect=np.zeros_like(a);used=np.zeros(a.shape[1:-1])
    for w,wr,displacement_six in collars:
        w,wr=np.broadcast_arrays(np.asarray(w),np.asarray(wr))
        if w.ndim==1 and used.ndim==2 and w.shape[0]==used.shape[0]:
            w=w[:,None];wr=wr[:,None]
        w=np.broadcast_to(w,used.shape);wr=np.broadcast_to(wr,used.shape)
        if np.any(w<0) or np.any(w>1) or np.any((w>0)&(used>0)):
            raise ValueError('Use disjoint actual collar supports with weights between zero and one.')
        used=used+w
        h=gram_jets(displacement_six)
        defect+=w[...,None]*h
        defect[1]+=wr[...,None]*h[0]
    values=(1-level)*a+level*b-level*(1-level)*defect
    if not np.isfinite(values).all():raise FloatingPointError('Nonfinite actual material coefficients.')
    return values,b-a-(1-2*level)*defect


def coefficients(g):
    """Return rows (U,V,Lambda) and both material derivatives, including true positivity."""
    (E,H,G),dr,dp=(np.moveaxis(v,-1,0) for v in g)
    if not np.all(G>0):raise FloatingPointError('Collapsed physical latitude.')
    L=np.sqrt(G);V=H/L;u2=E-V*V
    if not np.all(u2>0):raise FloatingPointError('Singular material Cholesky factor.')
    U=np.sqrt(u2)
    def diff(v):
        e,h,j=v;dl=j/(2*L);dv=(h-V*dl)/L
        return np.stack(((e-2*V*dv)/(2*U),dv,dl),axis=-1)
    return np.stack((np.stack((U,V,L),axis=-1),diff(dr),diff(dp)))


def source_frame(six,old):
    _,r,p,rr,rp,pp=six
    U,V,L=np.moveaxis(old[0],-1,0);T=p/L[...,None];P=(r-times(V,T))/U[...,None]
    def derivative(a,b,co):
        ur,vr,lr=np.moveaxis(co,-1,0)
        dt=(b-times(lr,T))/L[...,None]
        dp=(a-times(vr,T)-times(V,dt)-times(ur,P))/U[...,None]
        return dp,dt
    pr,tr=derivative(rr,rp,old[1]);pa,ta=derivative(rp,pp,old[2])
    return (P,pr,pa),(T,tr,ta)


def increments(six,old,new,rotation):
    """Velocity increments and true curl; old,new have rows (0,r,phi).

    rotation=(Q,Q_r,Q_phi) sends the old WORLD triad into the trial world triad.
    The expression has literal zero increments for identical data and Q=I.
    """
    q,qr,qp=rotation;ident=q-np.eye(3)
    pf,tf=source_frame(six,old);P,Pr,Pp=pf;T,Tr,Tp=tf
    dc=np.asarray(new)-np.asarray(old)
    u,v,l=np.moveaxis(dc[0],-1,0)
    a=times(u,P)+times(v,T);b=times(l,T)
    fr,fp,rr,rp,pp=six[1:]
    dx=act(ident,fr)+act(q,a);dy=act(ident,fp)+act(q,b)
    def derivative(mat,da,pd,td,frd,fpd):
        du,dv,dl=np.moveaxis(da,-1,0)
        ar=times(du,P)+times(u,pd)+times(dv,T)+times(v,td)
        br=times(dl,T)+times(l,td)
        return (act(mat,fr+a)+act(ident,frd)+act(q,ar),
                act(mat,fp+b)+act(ident,fpd)+act(q,br))
    dxr,dyr=derivative(qr,dc[1],Pr,Tr,rr,rp)
    dxp,dyp=derivative(qp,dc[2],Pp,Tp,rp,pp)
    return dict(X=fr+dx,Y=fp+dy,delta_X=dx,delta_Y=dy,delta_X_r=dxr,delta_X_phi=dxp,
                delta_Y_r=dyr,delta_Y_phi=dyp,curl=dyr-dxp,
                P=act(q,P),T=act(q,T),P_phi=act(qp,P)+act(q,Pp),
                T_r=act(qr,T)+act(q,Tr),T_phi=act(qp,T)+act(q,Tp))


def curl_variation(data,xi,delta_coefficients):
    """All actual frame and metric terms; delta_coefficients are (0,r,phi) rows."""
    y,yr,yp=xi;v,vr,vp=delta_coefficients
    du,dv,dl=np.moveaxis(v,-1,0)
    du_phi,dv_phi,_=np.moveaxis(vp,-1,0);dl_r=vr[...,2]
    return (np.cross(y,data['curl'])+np.cross(yr,data['Y'])-np.cross(yp,data['X'])
            +times(dl_r,data['T'])+times(dl,data['T_r'])
            -times(du_phi,data['P'])-times(du,data['P_phi'])
            -times(dv_phi,data['T'])-times(dv,data['T_phi']))


def coefficient_direction(co,dg):
    """Frechet derivative of the three scalar factors and their true material gradients."""
    u,v,l=np.moveaxis(co[0],-1,0)
    e,h,j=np.moveaxis(dg[0],-1,0)
    dl=j/(2*l);dv=(h-v*dl)/l;du=(e-2*v*dv)/(2*u)
    out=[np.stack((du,dv,dl),axis=-1)]
    for axis in (1,2):
        ui,vi,li=np.moveaxis(co[axis],-1,0);ei,hi,ji=np.moveaxis(dg[axis],-1,0)
        dli=(ji-2*li*dl)/(2*l)
        dvi=(hi-vi*dl-v*dli-li*dv)/l
        dui=(ei-2*vi*dv-2*v*dvi-2*ui*du)/(2*u)
        out.append(np.stack((dui,dvi,dli),axis=-1))
    return np.stack(out)


def gram_direction(six,dsix):
    """Full derivative of the metric value and both gradients for a true cap amplitude."""
    _,r,p,rr,rp,pp=six
    _,dr,dp,drr,drp,dpp=dsix
    value=np.stack((2*dot(r,dr),dot(dr,p)+dot(r,dp),2*dot(p,dp)),axis=-1)
    def differentiated(a,b,da,db):
        return np.stack((2*(dot(dr,a)+dot(r,da)),
                         dot(da,p)+dot(a,dp)+dot(dr,b)+dot(r,db),
                         2*(dot(dp,b)+dot(p,db))),axis=-1)
    return np.stack((value,differentiated(rr,rp,drr,drp),differentiated(rp,pp,drp,dpp)))
