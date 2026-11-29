"""Finite complete-ring circulation and its true control derivatives on the two R829 fillet windows."""
import numpy as np

FOOT, LEFT, RIGHT, END = .050069, .052, .759, .765
WINDOWS = ((.604, .609), (.752, .757))


from r821_true_material_closure_and_implicit_columns import ClosureUnavailable


class ChartUnavailable(ClosureUnavailable):
    pass


def step(x):
    u = np.clip(x, 0., 1.)
    return u**3 * (10. + u * (-15. + 6.*u))


def cuts():
    return [FOOT, LEFT, RIGHT, END, *(a+(b-a)*j/8 for a,b in WINDOWS for j in range(9))]


def radial_design(e):
    chi = step((e-FOOT)/(LEFT-FOOT)) * step((END-e)/(END-RIGHT))
    windows = []
    for a,b in WINDOWS:
        u = np.clip((e-a)/(b-a), 0., 1.)
        v = (u*(1.-u))**3
        mass = cumulative(e,v)[-1]
        if not mass>0.:
            raise ChartUnavailable('Missing native quadrature on a correction window.')
        windows.append(v/mass)
    return chi, windows[1]-windows[0]


def cumulative(nodes, value):
    nodes = np.asarray(nodes)
    value = np.asarray(value)
    width = np.diff(nodes)
    if len(value)!=len(nodes) or np.any(width<=0):
        raise ValueError('The original material coordinate must be strictly increasing.')
    increments = .5*(value[:-1]+value[1:])*width.reshape((-1,)+(1,)*(value.ndim-1))
    return np.concatenate((np.zeros_like(value[:1]), np.cumsum(increments,axis=0)),axis=0)


def dot(a,b):
    return np.einsum('sj,sj->s',a,b)


def d_dot(a,D):
    return np.einsum('sj,sjk->sk',a,D)


def cross_x(x,axis):
    z = np.moveaxis(x,axis,-1)
    return np.moveaxis(np.stack((np.zeros_like(z[...,0]),-z[...,2],z[...,1]),axis=-1),-1,axis)


def moments(s,jets,source_cross):
    P,Pl,Ps = jets
    h = np.sqrt(dot(Ps,Ps))
    if np.min(h)<=1.e-12 or not np.isfinite(h).all():
        raise ChartUnavailable('The actual complete parent ring has unresolved positive speed.')
    data = np.column_stack((h, dot(Pl,Ps)-source_cross, dot(cross_x(P,1),Ps)))
    v = cumulative(s,data)
    L,m,A = v[-1]
    return dict(h=h, arclength=v[:,0], L=L, b=m/L**2, w=A/L**2)


def moment_columns(s,jets,old,D):
    P,Pl,Ps = jets
    dP,dPl,dPs = D
    dh = d_dot(Ps,dPs)/old['h'][:,None]
    dl = cumulative(s,dh)
    L = old['L']
    dm = cumulative(s,d_dot(Pl,dPs)+d_dot(Ps,dPl))[-1]
    da = cumulative(s,d_dot(cross_x(P,1),dPs)+d_dot(Ps,cross_x(dP,1)))[-1]
    return dict(h=dh, arclength=dl, L=dl[-1],
                b=dm/L**2-2*old['b']*dl[-1]/L,
                w=da/L**2-2*old['w']*dl[-1]/L)


def compact_primitive(e,density):
    # Two literal compact endpoints even if a trapezoid sum closes only to float error.
    z = cumulative(e,density)
    end = z[-1].copy()
    pol = step((e-LEFT)/(RIGHT-LEFT))
    return z-pol.reshape((-1,)+(1,)*(z.ndim-1))*end,end


def motion(e,b,w):
    chi,p = radial_design(e)
    B = cumulative(e,chi*b)[-1]
    J = cumulative(e,w*p)[-1]
    if not np.isfinite((B,J)).all() or abs(J)<=1.e-10:
        raise ChartUnavailable('The two actual fillet areas have unresolved torque denominator.')
    theta_rate = -(B/J)*p
    tau_rate = -chi*b-w*theta_rate
    theta,closure_theta = compact_primitive(e,theta_rate)
    tau,closure_tau = compact_primitive(e,tau_rate)
    return dict(B=B,J=J,theta=theta,tau=tau,theta_rate=theta_rate,tau_rate=tau_rate,
                chi=chi,p=p,b=b,w=w,unrounded_endpoint_sum=np.array([closure_theta,closure_tau]))


def motion_columns(e,z,db,dw):
    chi,p = z['chi'],z['p']
    dB = cumulative(e,chi[:,None]*db)[-1]
    dJ = cumulative(e,p[:,None]*dw)[-1]
    dr = -p[:,None]*(dB/z['J']-z['B']*dJ/z['J']**2)
    du = -chi[:,None]*db-dw*z['theta_rate'][:,None]-z['w'][:,None]*dr
    theta,ec = compact_primitive(e,dr)
    tau,eu = compact_primitive(e,du)
    return dict(B=dB,J=dJ,theta=theta,tau=tau,raw_total_tangents=np.stack((ec,eu)))


def reindex(s,row,tau):
    """Invert the *integral* of the actual positive piecewise-linear nodal speed."""
    a,h,L = row['arclength'],row['h'],row['L']
    if tau==0.:
        return dict(k=s.copy(),cell=np.minimum(np.arange(len(s)),len(s)-2),
                    q=np.r_[np.zeros(len(s)-1),1.],wrap=np.zeros(len(s)))
    desired = a+L*tau
    wrap = np.floor(desired/L)
    y = desired-wrap*L
    # Make the closed endpoint identical to the seam by construction.
    y[-1]=y[0];wrap[-1]=wrap[0]+1.
    cell=np.clip(np.searchsorted(a,y,side='right')-1,0,len(s)-2)
    width=s[cell+1]-s[cell]
    rest=(y-a[cell])/width
    disc=np.maximum(h[cell]**2+2*(h[cell+1]-h[cell])*rest,0.)
    q=2*rest/(h[cell]+np.sqrt(disc))
    if np.min(q)<-2.e-9 or np.max(q)>1.+2.e-9:
        raise ChartUnavailable('The same positive integral has an inconsistent native cell.')
    q=np.clip(q,0.,1.)
    return dict(k=s[cell]+q*width,cell=cell,q=q,wrap=wrap)


def reindex_columns(s,row,drow,actual,tau,dtau):
    cell,q,wrap = (actual[k] for k in ('cell','q','wrap'))
    w = np.diff(s)[cell]
    h = row['h'];dh = drow['h'];dl = drow['arclength']
    fixed = dl[cell]+(w*q)[:,None]*(dh[cell]+.5*q[:,None]*(dh[cell+1]-dh[cell]))
    rhs = dl+(tau-wrap)[:,None]*drow['L']+row['L']*dtau
    return (rhs-fixed)/(h[cell]+q*(h[cell+1]-h[cell]))[:,None]


def turn(theta,x,axis):
    c,s = np.cos(theta),np.sin(theta)
    y=np.moveaxis(x,axis,-1)
    return np.moveaxis(np.stack((y[...,0],c*y[...,1]-s*y[...,2],s*y[...,1]+c*y[...,2]),axis=-1),-1,axis)
