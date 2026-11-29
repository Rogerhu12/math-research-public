"""R809. Independent world-frame equations and all real columns of their differential."""
import numpy as np


def dot(a, b):
    return np.sum(a*b, axis=-1)


def unit_pair(x, dx):
    length=np.linalg.norm(x,axis=-1)
    if np.any(~np.isfinite(length)) or np.any(length<=0.):
        raise FloatingPointError('Singular real physical direction.')
    u=x/length[...,None]
    return u, tuple((v-u*dot(u,v)[...,None])/length[...,None] for v in dx),length


def donor_frame(scaled_six, r, actual_phi_r, actual_phi_psi):
    """One paid parent batch. Its six true derivatives are at fixed MATERIAL phi.

    scaled_six=(F,Fr,Fphi/r,Frr,Frphi/r,Fphiphi/r**2).
    actual_phi_r and actual_phi_psi refer to the parent's labelled auxiliary
    ring, including its actual finite primitive, registered rate and cap.
    """
    _,vr,et,rr,rt,tt=map(np.asarray,scaled_six)
    radius=np.asarray(r)[:,None,None]
    phir=np.asarray(actual_phi_r)[...,None]
    phip=np.asarray(actual_phi_psi)[...,None]
    if np.any(radius<=0.) or np.any(phip<=0.):
        raise ValueError('The paid donor requires its actual positive material labels.')
    # et=Fphi/r. These derivatives are at fixed donor auxiliary psi.
    et_r=rt-et/radius+radius*tt*phir
    et_p=radius*tt*phip
    v_r=rr+radius*rt*phir
    v_p=radius*rt*phip
    T,(Tr,Tp),ell=unit_pair(et,(et_r,et_p))
    d=dot(T,vr)[...,None]
    raw=vr-d*T
    raw_der=[]
    for ti,wi in ((Tr,v_r),(Tp,v_p)):
        raw_der.append(wi-(dot(ti,vr)+dot(T,wi))[...,None]*T-d*ti)
    P,(Pr,Pp),length=unit_pair(raw,raw_der)
    N=np.cross(P,T)
    def cols(p,t,n):
        return np.stack((p,t,n),axis=-1)
    R=cols(P,T,N)
    Rr=cols(Pr,Tr,np.cross(Pr,T)+np.cross(P,Tr))
    Rp=cols(Pp,Tp,np.cross(Pp,T)+np.cross(P,Tp))
    return dict(R=R,Rr=Rr,Rp=Rp,angular_donor_speed=ell,
                orthogonalized_donor_meridian_speed=length,
                original_mixed=dot(vr,et),original_rr=dot(vr,vr),
                original_angular=dot(et,et),actual_phi_r=phir[...,0],
                actual_phi_psi=phip[...,0])


def shape_cols(R,Ri):
    P,T,N=np.moveaxis(R,-1,0)
    Pi,Ti,_=np.moveaxis(Ri,-1,0)
    return dot(P,Ti),dot(N,Ti),dot(N,Pi)


def structure(r,m,mr,R,Rr,Rp):
    rr=np.asarray(r)[:,None]
    m=np.asarray(m)[:,None];mr=np.asarray(mr)[:,None]
    if not (np.all(rr>0.) and np.all(m>0.)):
        raise ValueError('Invalid true radial material.')
    ar,br,cr=shape_cols(R,Rr);ap,bp,cp=shape_cols(R,Rp)
    j=-m*ap;z=-m*ar
    g=mr*ap+m*(cr*bp-cp*br)
    h=cp-rr*ar*bp+rr*ap*br
    P,T,N=np.moveaxis(R,-1,0)
    v=m[...,None]*P+(rr*z)[...,None]*T
    return dict(r=rr,m=m,mr=mr,R=R,Rr=Rr,Rp=Rp,ar=ar,ap=ap,br=br,bp=bp,
                cr=cr,cp=cp,J=j,z=z,G=g,H=h,V=v,curl=(rr*g)[...,None]*T+(m*h)[...,None]*N)


def one_direction(st,xi,xir,xip):
    """Spatial infinitesimal rotation and its genuine fixed-psi partials; one full column."""
    P,T,N=np.moveaxis(st['R'],-1,0)
    rr,m,mr=st['r'],st['m'],st['mr']
    ar,ap,br,bp,cr,cp=(st[k] for k in ('ar','ap','br','bp','cr','cp'))
    dar,dap=-dot(xir,N),-dot(xip,N)
    dbr,dbp=dot(xir,P),dot(xip,P)
    dcr,dcp=-dot(xir,T),-dot(xip,T)
    dg=mr*dap+m*(dcr*bp+cr*dbp-dcp*br-cp*dbr)
    dh=dcp-rr*(dar*bp+ar*dbp)+rr*(dap*br+ap*dbr)
    dj,dz=-m*dap,-m*dar
    dv=m[...,None]*np.cross(xi,P)+rr[...,None]*(dz[...,None]*T+st['z'][...,None]*np.cross(xi,T))
    dc=(rr*dg)[...,None]*T+(m*dh)[...,None]*N+np.cross(xi,st['curl'])
    return dict(G=dg,H=dh,J=dj,z=dz,V=dv,curl=dc)


def principal(st,s,t):
    """Return both 3-column physical symbols, without dividing by normal curvature."""
    rr,m,mr=st['r'],st['m'],st['mr']
    ar,ap,br,bp,cr,cp=(st[k] for k in ('ar','ap','br','bp','cr','cp'))
    v=bp*s-br*t
    g=np.stack((m*(cr*t-cp*s),-m*v,np.broadcast_to(-mr*t,v.shape)),axis=-1)
    h=np.stack((rr*(ap*s-ar*t),np.broadcast_to(-t,v.shape),rr*v),axis=-1)
    return g,h,np.cross(g,h)


def hat(v):
    a,b,c=np.moveaxis(np.asarray(v),-1,0)
    z=np.zeros_like(a)
    return np.stack((z,-c,b,c,z,-a,-b,a,z),axis=-1).reshape(a.shape+(3,3))


def frame_chart(base,yr,yp,coordinate):
    """A full 3-parameter rotation chart at every material point.

    base=(R0,R0_r,R0_psi), coordinate=y. yr,yp are derivatives of that same y.
    C=(I+[y])(I-[y])^{-1}. Returns the matrix and its two true derivatives.
    """
    R0,R0r,R0p=base
    D=np.linalg.inv(np.eye(3)-hat(coordinate))
    C=2*D-np.eye(3)
    Cr=2*D@hat(yr)@D
    Cp=2*D@hat(yp)@D
    return C@R0,Cr@R0+C@R0r,Cp@R0+C@R0p


def chart_direction(y,yr,yp,b,br,bp):
    """Full generator delta C C^T and its derivatives for an affine input column b."""
    D=np.linalg.inv(np.eye(3)-hat(y))
    Dr=D@hat(yr)@D;Dp=D@hat(yp)@D
    C=2*D-np.eye(3);C0=C.swapaxes(-1,-2)
    v=2*D@hat(b)@D
    def vee(u):
        skew=(u-u.swapaxes(-1,-2))/2
        return np.stack((skew[...,2,1],skew[...,0,2],skew[...,1,0]),axis=-1)
    def deriv(di,bi):
        dv=2*(di@hat(b)@D+D@hat(bi)@D+D@hat(b)@di)
        return vee(dv@C0+v@(2*di).swapaxes(-1,-2))
    return vee(v@C0),deriv(Dr,br),deriv(Dp,bp)


def radial_velocity_jet(st,Rrr):
    """Endpoint derivatives for a literal C1 radial interpolant of (z,V)."""
    P,T,N=np.moveaxis(st['R'],-1,0)
    Pr,Tr,_=np.moveaxis(st['Rr'],-1,0)
    Trr=Rrr[...,1]
    rr,m,mr=st['r'],st['m'],st['mr']
    ar_r=dot(Pr,Tr)+dot(P,Trr)
    zr=-mr*st['ar']-m*ar_r
    vr=mr[...,None]*P+m[...,None]*Pr+(st['z']+rr*zr)[...,None]*T+(rr*st['z'])[...,None]*Tr
    return zr,vr


def chart_rr(base0,base_r,base_rr,y,yr,yrr):
    D=np.linalg.inv(np.eye(3)-hat(y))
    Dr=D@hat(yr)@D
    Drr=2*D@hat(yr)@D@hat(yr)@D+D@hat(yrr)@D
    return 2*Drr@base0+4*Dr@base_r+(2*D-np.eye(3))@base_rr
