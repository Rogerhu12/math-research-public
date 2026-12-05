"""Determine all terminal angular registrations under a given shear budget on one material foliation."""
import numpy as np
from scipy.integrate import solve_ivp


def integrate(coordinates, endpoints, initial, control, epsilon, radii=None, order=1,
              rtol=2e-10, atol=2e-12, max_step=np.inf):
    """Integrate lift U and its derivatives with respect to the initial label and the constant control.

    coordinates(w,u) supplies c=-F/G, d0=sqrt(det I)/G and their u derivatives;
    order two also requires their second u derivatives. Return axes are radius, jet, label.
    """
    if not 0 <= epsilon < 1 or order not in (0,1,2):
        raise ValueError('Expected a shear tolerance in [0,1) and order zero through two')
    initial=np.atleast_1d(np.asarray(initial,dtype=float))
    control=np.broadcast_to(control,initial.shape)
    k=epsilon/np.sqrt((1-epsilon)*(1+epsilon))
    nj=(1,3,6)[order]
    y=np.zeros((nj,len(initial)));y[0]=initial
    if order:y[1]=1.
    def rhs(w,state):
        Z=state.reshape(nj,-1);fields=coordinates(w,Z[0])
        c,d=fields[:2];d=k*np.asarray(d)
        if np.any(np.asarray(fields[1])<=0):raise ArithmeticError('The shear width must stay positive')
        V=c+control*d
        out=[V]
        if order:
            cu,du=fields[2:4];du=k*np.asarray(du);Vu=cu+control*du
            A,B=Z[1:3];out.extend((Vu*A,Vu*B+d))
        if order==2:
            cuu,duu=fields[4:6];Vuu=cuu+k*control*duu;C,D,E=Z[3:6]
            out.extend((Vu*C+Vuu*A*A,Vu*D+Vuu*A*B+du*A,Vu*E+Vuu*B*B+2*du*B))
        return np.asarray(out).ravel()
    t_eval=[endpoints[1]] if radii is None else np.asarray(radii)
    iv=solve_ivp(rhs,endpoints,y.ravel(),t_eval=t_eval,method='DOP853',
                 atol=atol,rtol=rtol,max_step=max_step)
    if not iv.success:raise ArithmeticError(iv.message)
    return iv.y.T.reshape(-1,nj,len(initial))


def reachable(coordinates,endpoints,initial,lower_label,upper_label,epsilon,**options):
    """Compute the common terminal phase interval on one *specified real lift* of the sampled labels."""
    initial=np.asarray(initial)
    lo=integrate(coordinates,endpoints,initial,-1.,epsilon,order=0,**options)[-1,0]
    hi=integrate(coordinates,endpoints,initial,1.,epsilon,order=0,**options)[-1,0]
    p=upper_label(lo)-lower_label(initial)
    q=upper_label(hi)-lower_label(initial)
    return dict(lower=lo,upper=hi,phase_interval=np.array([p.max(),q.min()]),
                fixed_phase_violation=float(max(p.max(),-q.min())),phase_free_gap=float(p.max()-q.min()),
                lower_active=int(p.argmax()),upper_active=int(q.argmin()))


def selected_controls(coordinates,endpoints,initial,target,epsilon,tol=1e-9,**options):
    """Recover one continuous-control family when the requested terminal lift lies in its reachable interval."""
    initial=np.asarray(initial);goal,fp,fpp=target(initial)
    if np.min(fp)<=0:raise ValueError('The terminal lift must be a diffeomorphism')
    lo=-np.ones_like(initial);hi=-lo
    ends=[integrate(coordinates,endpoints,initial,s,epsilon,order=0,**options)[-1,0] for s in (lo,hi)]
    violation=max(float((ends[0]-goal).max()),float((goal-ends[1]).max()))
    if violation>tol:raise ValueError('Specified terminal phase exceeds the shear reachability interval')
    if epsilon==0:
        return np.zeros_like(initial),np.zeros_like(initial),np.zeros_like(initial),max(violation,0.)
    s=np.clip(2*(goal-ends[0])/np.maximum(ends[1]-ends[0],1e-300)-1,-1,1)
    for _ in range(34):
        uv,A,B=integrate(coordinates,endpoints,initial,s,epsilon,order=1,**options)[-1]
        if np.min(B)<=0:raise ArithmeticError('The terminal control derivative must be positive')
        err=uv-goal
        if abs(err).max()<=tol:break
        hi=np.where(err>0,np.minimum(s,hi),hi);lo=np.where(err<0,np.maximum(s,lo),lo)
        proposal=s-err/B
        midpoint=.5*(lo+hi)
        s=np.where((proposal>=lo)&(proposal<=hi),proposal,midpoint)
    uv,A,B,C,D,E=integrate(coordinates,endpoints,initial,s,epsilon,order=2,**options)[-1]
    error=float(abs(uv-goal).max())
    if error>5*tol or B.min()<=0:raise ArithmeticError('The complete terminal registration did not close')
    sp=(fp-A)/B
    spp=(fpp-C-2*D*sp-E*sp**2)/B
    return s,sp,spp,error


def inverse_jets(coordinates,radial_derivatives,endpoints,radii,initial,controls,epsilon,**options):
    """Return inverse label jets at (w,U(w,u0)), in value,w,u,ww,wu,uu order.

    radial_derivatives supplies the two partial w derivatives at fixed physical u.
    Lower labels equal the initial variable. Compose a different lower trace with these six jets.
    """
    s,sp,spp=controls[:3];k=epsilon/np.sqrt((1-epsilon)*(1+epsilon))
    data=integrate(coordinates,endpoints,initial,s,epsilon,radii=radii,order=2,**options)
    ret=[]
    for w,Z in zip(radii,data):
        U,A,B,C,D,E=Z
        Tu=A+B*sp;Tuu=C+2*D*sp+E*sp**2+B*spp
        if Tu.min()<=0:raise ArithmeticError('The selected circle map lost orientation')
        c,d,cu,du=coordinates(w,U)[:4];cw,dw=radial_derivatives(w,U)
        Tw=c+s*k*d;v=cu+s*k*du
        Twu=v*Tu+k*d*sp;Tww=cw+s*k*dw+v*Tw
        iu=1/Tu;iw=-Tw/Tu
        ret.append(np.stack((initial,iw,iu,-(Tww+2*Twu*iw+Tuu*iw**2)/Tu,
                             -(Twu+Tuu*iw)*iu/Tu,-Tuu*iu**2/Tu)))
    return data[:,0],np.asarray(ret)
