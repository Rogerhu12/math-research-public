"""Physical small-curvature threefold Cauchy circle spliced into the complete R9009 shell."""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

from audit_original import derivative_angle


def dot(a, b):
    return np.sum(a*b, axis=-1)


def original(field, y, theta, u):
    from reference_audit import primitive, radial_metric
    jets = field.jets(np.asarray([y]), u)
    (e, g, ey, gy, _, K), _, _ = radial_metric(jets, True)
    x, v, w, yy, mixed, angular, wyy = [row[0] for row in jets]
    speed = np.linalg.norm(w, axis=-1)
    sy = dot(w, mixed)/speed
    syy = (dot(mixed, mixed)+dot(w, wyy)-sy**2)/speed
    rho, ry, ryy = speed.mean(), sy.mean(), syy.mean()
    uu = speed/rho
    uuy = (sy-ry*uu)/rho
    uuu = dot(w, angular)/(speed*rho)
    uy = primitive(uuy[None, :])[0]
    uyy = primitive(((syy-ryy*uu-2*ry*uuy)/rho)[None, :])[0]
    t = uy/uu
    tu = (uuy-t*uuu)/uu
    ty = (uyy-t*uuy)/uu
    def times(a, b):
        return a[:, None]*b
    out = np.stack((x, v-times(t, w), times(1/uu, w),
                    yy-2*times(t,mixed)+times(t*t,angular)+times(t*tu-ty,w),
                    times(1/uu,mixed-times(t,angular)-times(tu,w)),
                    times(1/(uu*uu),angular-times(uuu/uu,w))), axis=1)
    xy = np.exp(1j*u)[:,None]*(out[:,:,0]+1j*out[:,:,1])
    out[:,:,0], out[:,:,1] = xy.real, xy.imag
    U = u+primitive((uu-1)[None,:])[0]
    registered = CubicSpline(np.r_[U,2*np.pi], np.concatenate((out,out[:1])),
                             bc_type="periodic")(theta)
    return registered.transpose(1,0,2), np.array([e.item(),rho,ey.item(),ry,K.item()])


def cauchy(rho, p, theta, c0, eta):
    identity = np.eye(3)
    def integration(amplitude, full):
        def rhs(t, state):
            frame = state[:9].reshape(3,3)
            c = -c0*(1+eta*np.cos(3*t))
            z = np.hypot(p,rho*c)
            x = rho*amplitude*np.sin(3*t)
            omega = np.array([[0,-z,0],[z,0,-x],[0,x,0]])
            return np.r_[(frame@omega).ravel(),rho*frame[:,0]]
        tmax = 2*np.pi if full else 2*np.pi/3
        return solve_ivp(rhs,[0,tmax],np.r_[identity.ravel(),np.zeros(3)],
                         rtol=2e-13,atol=3e-15,method="DOP853",dense_output=full)
    def trace(b):
        return np.trace(integration(b,False).y[:9,-1].reshape(3,3))
    B = brentq(trace,.074,.095,xtol=5e-15)
    sol = integration(B,True).sol
    M = sol(2*np.pi/3)[:9].reshape(3,3)
    axis = np.array([M[2,1]-M[1,2],M[0,2]-M[2,0],M[1,0]-M[0,1]])
    axis /= np.linalg.norm(axis)
    tangent = identity[:,0]
    tangent -= tangent.dot(axis)*axis
    tangent /= np.linalg.norm(tangent)
    radial = np.cross(tangent,axis)
    alignment = np.stack((radial,tangent,axis))
    z = sol(theta).T
    frame = np.einsum("ij,ajk->aik",alignment,z[:,:9].reshape(-1,3,3))
    positions = z[:,9:]@alignment.T
    positions -= positions.mean(0)
    T, N, FrenetB = [frame[:,:,k] for k in range(3)]
    c = -c0*(1+eta*np.cos(3*theta))
    kg = -p/rho
    kappa = np.hypot(kg,c)
    radial = (kg*N+c[:,None]*FrenetB)/kappa[:,None]
    normal = np.cross(radial,T)
    b = -(B-3*c0*eta*p/(p*p+(rho*c)**2))*np.sin(3*theta)
    return positions,radial,normal,b*b/c,B


def profiles(h, width, delta):
    t = abs(h)
    u = np.clip((t/width-.1)/.9,0,1)
    w = (1-u)**3*(1+3*u+6*u*u)
    wp = -30*u*u*(1-u)**2*np.sign(h)/(.9*width)
    wpp = -60*u*(1-u)*(1-2*u)/(.9*width)**2
    q = min(1,t/delta)
    fp = np.sign(h)*delta*(q-q**3+3*q**5/5-q**7/7)
    f = h*fp-delta**2*(q*q/2-3*q**4/4+q**6/2-q**8/8)
    fpp = (1-q*q)**3
    return np.array([[w,h*w,w*f],[wp,w+h*wp,wp*f+w*fp],
                     [wpp,2*wp+h*wpp,wpp*f+2*wp*fp+w*fpp]])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source",type=Path,default=Path(__file__).resolve().parent.parent/"resonant-torus")
    parser.add_argument("--angles",type=int,default=192)
    parser.add_argument("--radial",type=int,default=513)
    parser.add_argument("--reference-order",type=int,default=768)
    parser.add_argument("--width",type=float,default=.04)
    parser.add_argument("--delta",type=float,default=1e-5)
    args = parser.parse_args()
    sys.path.insert(0,str(args.source))
    from meridian_piecewise_evaluator import activate
    from window_fixed_fit import WindowField
    activate()
    field=WindowField(args.source)
    u=2*np.pi*np.arange(args.reference_order)/args.reference_order
    theta=2*np.pi*np.arange(args.angles)/args.angles
    xi=brentq(lambda y: original(field,y,theta[:1],u)[1][-1],
              .50004154983,.50008154983,xtol=5e-15)
    center,metric=original(field,xi,theta,u)
    e,r,ey,ry,_=metric
    x,radial,normal,a,B=cauchy(r,ry/np.sqrt(e),theta,.0015,.1)
    x[:,2]+=center[0,:,2].mean()
    delta=np.stack((x-center[0],np.sqrt(e)*radial-center[1],
                    (ey/(2*np.sqrt(e)))*radial+e*a[:,None]*normal-center[3]))
    du=derivative_angle(delta,1)
    duu=derivative_angle(delta,2)
    print(json.dumps(dict(xi=xi,rho=r,rho_s=ry/np.sqrt(e),B=B,
                          central_jet_displacements=np.linalg.norm(delta,axis=-1).max(axis=1).tolist())),flush=True)
    bounds={}
    def keep(key,value,y):
        i=int(np.argmax(value))
        entry=[float(value[i]),float(y),i]
        if key not in bounds or entry[0]>bounds[key][0]:
            bounds[key]=entry
    ygrid=np.unique(np.r_[np.linspace(0,1,args.radial),xi+args.width*np.linspace(-1,1,151),
                          xi+args.delta*np.linspace(-1,1,101)])
    for y in ygrid:
        old,(e,r,*_)=original(field,y,theta,u)
        w,wp,wpp=profiles(y-xi,args.width,args.delta)
        combine=lambda f,terms:np.einsum("k,kai->ai",f,terms)
        change=np.stack((combine(w,delta),combine(wp,delta),combine(w,du),
                         combine(wpp,delta),combine(wp,du),combine(w,duu)))
        X,Y,T,YY,YT,TT=old+change
        E,F,G=dot(Y,Y),dot(Y,T),dot(T,T)
        P,Q,R=E/e-1,F/(np.sqrt(e)*r),G/r**2-1
        gram=abs(P+R)/2+np.hypot((P-R)/2,Q)
        n=np.cross(Y,T); area=np.linalg.norm(n,axis=-1); n/=area[:,None]
        A,b,C=dot(YY,n),dot(YT,n),dot(TT,n)
        H=(G*A-2*F*b+E*C)/(2*area**2); K=(A*C-b*b)/area**2
        kap=abs(H)+np.sqrt(np.maximum(0,H*H-K))
        keep("fixed_gram",gram,y);keep("curvature",kap,y)
        keep("diameter_2norm",2*np.linalg.norm(X,axis=-1),y)
        if abs(y-xi)<=args.width+1e-12:
            keep("shoulder_gram",gram,y);keep("shoulder_curvature",kap,y)
        keep("displacement",np.linalg.norm(change[0],axis=-1),y)
        # Frobenius bound on the differential with respect to the physical original metric.
        E0,F0,G0=dot(old[1],old[1]),dot(old[1],old[2]),dot(old[2],old[2])
        v,w=change[1:3]
        norm_sq=(G0*dot(v,v)-2*F0*dot(v,w)+E0*dot(w,w))/(E0*G0-F0*F0)
        keep("derivative_change_upper_sample",np.sqrt(np.maximum(norm_sq,0)),y)
    print(json.dumps(dict(angles=args.angles,radial_rings=len(ygrid),width=args.width,
                          delta=args.delta,reference_order=args.reference_order,audit=bounds)),flush=True)


if __name__ == "__main__":
    main()
