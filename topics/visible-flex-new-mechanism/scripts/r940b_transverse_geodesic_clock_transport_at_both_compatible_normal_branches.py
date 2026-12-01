"""A regular scalar transverse equation at a geodesic meridian and a finite correction of one shared spatial clock."""
from math import comb
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def second_profile(profile,u):
    z=np.clip((u-profile.left)/profile.width,0.,1.);v=[]
    for j in range(profile.radial):
        a=j+3;b=5-j;n=a+b
        val=(a*(a-1)*z**(a-2)*(1.-z)**b-2*a*b*z**(a-1)*(1.-z)**(b-1)
             +b*(b-1)*z**a*(1.-z)**(b-2))
        v.append(4.*comb(n,a)*val/profile.width**2)
    v=np.stack(v,axis=-1)
    return (v[:,:,:,None]*profile.ang[None,:,None,:]).reshape(*u.shape,profile.n)


def tangent_second(k,coef,u):
    t=k.tangent;j=np.clip(np.searchsorted(t.s,u,side='right')-1,0,len(t.s)-2)
    h=(u-t.s[j])[...,None];c=t.c[:,j,np.arange(t.count)[None,:]]
    z=((c[0]*h+c[1])*h+c[2])*h+c[3];z1=(3*c[0]*h+2*c[1])*h+c[2];z2=6*c[0]*h+2*c[1]
    length=np.linalg.norm(z,axis=-1,keepdims=True)
    if np.min(length)<=1.e-9:raise ArithmeticError('zero speed in the tangent interpolant')
    T=z/length;dl=np.sum(z1*T,axis=-1,keepdims=True);T1=(z1-dl*T)/length
    T2=(z2-T*np.sum(T*z2,axis=-1,keepdims=True)-2.*dl*T1)/length-T*np.sum(T1*T1,axis=-1,keepdims=True)
    if not k.allow_tangent:return T2
    F,Fu,Fp=k.profile.fields(u);m=coef[k.n:].reshape(k.n,3)
    V=F@m;V1=Fu@m;V2=second_profile(k.profile,u)@m
    dot=lambda a,b:np.sum(a*b,axis=-1,keepdims=True)
    f=dot(V,V);f1=2.*dot(V,V1);f2=2.*(dot(V1,V1)+dot(V,V2))
    w=dot(V,T);w1=dot(V1,T)+dot(V,T1);w2=dot(V2,T)+2.*dot(V1,T1)+dot(V,T2)
    den=1.+f;Y=((1.-f)*T+2.*V*w+2.*np.cross(V,T))/den
    num1=(1.-f)*T1-f1*T+2.*(V1*w+V*w1+np.cross(V1,T)+np.cross(V,T1))
    Y1=(num1-f1*Y)/den
    num2=(1.-f)*T2-2.*f1*T1-f2*T+2.*(V2*w+2.*V1*w1+V*w2+np.cross(V2,T)+2.*np.cross(V1,T1)+np.cross(V,T2))
    return (num2-f2*Y-2.*f1*Y1)/den


@measured('B1_geodesic_and_crossing_meridian_transverse_transport_for_both_normal_branches')
def improve_geodesic_clock(k,coef,jets):
    a,c,b,ap,A,bs=k.target;n=k.n
    As=CubicSpline(k.s,A,axis=0)(k.s,1)
    def frame(x):
        q=.88*x[:n]/(1.+k.profile.rate_bounds@np.sqrt(1.e-14+x[:n]**2))
        u=k.ss+k.F@q;v=1.+k.Fs@q;up=k.Fp@q
        T,Tu,Tp=k.directions_at(x,u);Tuu=tangent_second(k,x,u);h=np.linalg.norm(Tu,axis=-1)
        L=Tu/np.maximum(1.e-12,h)[...,None];K=np.cross(T,L)
        omega=np.sum(Tuu*K,axis=-1)/np.maximum(1.e-12,h)
        return v,up,h,T,L,K,omega,np.sum(Tp*L,axis=-1),np.sum(Tp*K,axis=-1)
    v,up,h,T,L,K,omega,pL,pK=frame(coef)
    P=jets[2];U=P-T*np.sum(T*P,axis=2,keepdims=True)
    U/=np.maximum(1.e-12,np.linalg.norm(U,axis=2))[...,None]
    d=np.sum(U*K,axis=2);mask=(h>.05)&(k.free[:,None]>.45)&(abs(A)<.11*h*v)&(abs(d)>.84)
    report=dict(usable_transverse_nodes=int(mask.sum()),total_nodes=int(mask.size),exact_geodesic_region_proved=False)
    if not np.any(mask):return coef,report
    # Fit both signs against the actual transverse tangent and the second compatibility equation.
    scale=np.maximum(.15*np.median(a),a)
    lower=(bs+a*pK)**2/(scale**2)+.04*(d+1.)**2
    upper=(bs-a*pK)**2/(scale**2)+.04*(d-1.)**2
    eps=np.where(upper<=lower,1.,-1.)
    report.update(positive_branch=int(np.sum(mask&(eps>0))),negative_branch=int(np.sum(mask&(eps<0))))
    weights=np.broadcast_to(k.weights,k.ss.shape)[mask]
    def residual(ctrl):
        x=coef.copy();x[:n]=ctrl
        v,up,h,T,L,K,om,pL,pK=frame(x)
        # Multiplied equation remains bounded on low-turning rays. Only the selected nonzero h rows enter.
        F=(a*h*h*up+a*h*pL)*v-(c*h*h-eps*b*h*om)*v*v-b*As
        denom=np.maximum(1.e-8,(a+b+abs(c))*np.maximum(h*h,1.))
        return np.r_[weights*F[mask]/denom[mask],weights*(bs-eps*a*pK)[mask]/scale[mask],.035*(ctrl-coef[:n])]
    solved=least_squares(residual,coef[:n],bounds=(-1.15,1.15),max_nfev=12,x_scale='jac',gtol=4.e-6,ftol=4.e-6,xtol=4.e-6)
    before=float(np.linalg.norm(k.evaluate(coef)[0]));best=coef;loss=before;gain=0.
    costs=[]
    for s in (1.,.5,.18,.05):
        x=coef.copy();x[:n]+=s*(solved.x-coef[:n]);val=float(np.linalg.norm(k.evaluate(x)[0]))
        costs.append((s,val))
        if val<loss:best=x;loss=val;gain=s
    report.update(reduced_before=float(np.linalg.norm(residual(coef[:n]))),reduced_after=float(np.linalg.norm(residual(solved.x))),
        complete_nodal_clock_objective_before=before,complete_nodal_clock_objective_after=loss,gain=gain,trials=costs,
        initial_coefficients=coef[:n],fitted_coefficients=solved.x,nfev=int(solved.nfev))
    return best,report
