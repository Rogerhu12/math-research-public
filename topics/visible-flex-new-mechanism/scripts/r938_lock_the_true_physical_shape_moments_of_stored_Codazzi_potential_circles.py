"""Improve the time representation of two actual stored physical Codazzi fields.

The endpoint cosine values F and their slopes Q never change. Between knots
use the genuine one-sided time derivative of the semidiscrete flux, and
read the two independent archived physical integral fields H,J. All bubble
controls are retained as binary numbers. Their factors z²(1-z)² give exact
C1 gluing even if a material third derivative jumps. This defines new maps
on the same metric, not a different quadrature of the former cubic map.
"""
import io
import zipfile
from pathlib import Path
import numpy as np
from scipy.special import roots_legendre
from numpy.polynomial import Polynomial
import r938_recover_the_six_signed_Cartesian_jets_of_a_frozen_Codazzi_potential as signed

LD=np.longdouble
old=signed.old
solve=signed.solve


def physical_third(profile,t,side):
    # profile may be either the original smooth law or its genuine shutdown.
    if hasattr(profile,"original"):
        if t>profile.A or (t==profile.A and side>0):
            if t>=profile.B:return 0.
            return float(profile.acc*profile.law.deriv()((t-profile.A)/profile.width)/profile.width)
        return physical_third(profile.original,t,side)
    x=np.clip(t/profile.T,0,1)
    j=int(np.clip(np.searchsorted(profile.edges[1:],x,side="left" if side<0 else "right"),0,3))
    dx=profile.dx[j];z=(x-profile.edges[j])/dx
    A=profile.peak*(profile.sums[j]+dx*profile.primitives[j](z))/profile.unit
    Ax=profile.peak*profile.law[j](z)/profile.unit
    Axx=profile.peak*profile.law[j].deriv()(z)/(dx*profile.unit)
    g=profile.gate[j](z);gx=profile.gate[j].deriv()(z)/dx
    gxx=profile.gate[j].deriv(2)(z)/dx**2
    ans=(1+g*(np.cos(A)-1))*Axx-g*np.sin(A)*Ax**2
    ans+=2*gx*(np.cos(A)-1)*Ax+gxx*(np.sin(A)-A)
    return float(old.B*ans/profile.T**2)


def cosine(sample,cut):
    c=np.fft.rfft(sample,axis=-1)[...,0:cut+1:2].real*(2/sample.shape[-1])
    c[...,0]/=2
    return c


def endpoint(a,profile,side,cut):
    p,v,k=np.asarray(a["p"]);F,Q=a["F"],a["Q"];u=a["u"]
    if len(u)!=len(F):raise ValueError("Different physical circle")
    L=p*a["shape"][:,0];M=p*p*a["shape"][:,1]
    if not np.min(L)>0:raise ValueError("Physical L chart unavailable at endpoint")
    Lt=old.second_angular(F)/p**2+v*Q/p
    Mt=old.old.derivative(Q)
    d=physical_third(profile,float(a["t"]),side)
    raw=a["unprojected_Q"]
    raw_t=(2*M*Mt/p**2-2*v*M*M/p**3-v*k-p*d-raw*Lt)/L
    # The force is projected AFTER its physical time derivative, using the
    # actual native angular grid. The serialized F,Q are locked independently.
    return cosine(raw_t,cut)


def weights(profile,t0,t1,order):
    # Split each time integration at every real change of meridian formula.
    if hasattr(profile,"original"):
        joins=[*(q*profile.original.T for q in profile.original.edges if q<.91),profile.A,profile.B]
    else:joins=profile.edges*profile.T
    knots=[t0,*sorted(t for t in joins if t0<t<t1),t1]
    x,w=roots_legendre(order)
    nodes=[];wt=[]
    for a,b in zip(knots[:-1],knots[1:],strict=True):
        nodes.extend((a+b)/2+(b-a)*x/2);wt.extend(w*(b-a)/2)
    ts=np.asarray(nodes)
    pv=np.asarray([profile.at(t) for t in ts],dtype=LD)
    p,v,k=pv.T;z=(ts.astype(LD)-LD(t0))/(LD(t1)-LD(t0));w=np.asarray(wt,dtype=LD)
    return z,w,p,v,v*v-p*k


def base_values(f0,f1,q0,q1,h,qt0,qt1,z):
    # Surface moments accumulate in longdouble. The endpoint data themselves
    # are the exact same persisted doubles as used by the prior signed map.
    c0=f0;c1=h*q0
    jump=f1-f0;c2=3*jump-2*c1-h*q1;c3=-2*jump+c1+h*q1
    u0=(h*h*qt0-2*c2)/2
    u1=(h*h*qt1-2*c2-6*c3)/2
    A=z[:,None];br=A*(1-A);value=u0+A*(u1-u0)
    F=c0+A*(c1+A*(c2+A*c3))+br**2*value
    Ft=(c1+A*(2*c2+3*A*c3)+2*br*(1-2*A)*value+br**2*(u1-u0))/h
    return u0,u1,F,Ft


def maximum(x):return float(np.max(np.abs(x)))


def make(parent,rec,definition,profile,quadrature=40,validation=72):
    n=rec["settings"]["angular"];cut=rec["settings"]["cosine_cutoff"];m=definition["mode"].astype(LD)
    f=definition["F"].astype(LD);q=definition["Q"].astype(LD);times=definition["t"]
    if n!=int(definition["native_angles"]) or not np.array_equal(m,np.arange(0,cut+1,2)):
        raise ValueError("Different actual fixed waist field")
    # Degree four inside z²(1-z)² is enough to represent z(1-z) times
    # an independent quadratic clock test. A third test is also included.
    zpoly=Polynomial([LD(0),LD(1)]);one=Polynomial([LD(1)])
    tests=[zpoly, zpoly**2,zpoly**3]
    force=[];traces=[];mismatch=[];identity=rec["checkpoint"]
    archive=Path(parent)/identity["name"]
    if signed.bal.metadata(archive)!=identity:raise ValueError("Different restored physical circle archive")
    with zipfile.ZipFile(archive) as z:
        for i,t in enumerate(times):
            with np.load(io.BytesIO(z.read(f"ring-{i:04d}.npz")),allow_pickle=False) as a:
                if float(a["t"])!=t:raise ValueError("Frozen F and native times differ")
                mismatch.append(max(maximum(cosine(a["F"],cut)-f[i]),maximum(cosine(a["Q"],cut)-q[i])))
                traces.append(cosine(np.stack((a["H"],a["J"])),cut).astype(LD))
                force.append(np.stack((endpoint(a,profile,-1,cut),endpoint(a,profile,1,cut))).astype(LD))
    if max(mismatch)>2e-14:raise ValueError("Native F/Q do not match the official first definition")
    traces=np.asarray(traces);force=np.asarray(force)
    sets={k:[] for k in ("strong_Qt","physical_shape_moment","resolved_two_moments")}
    rows=[]
    for j,(a,b) in enumerate(zip(times[:-1],times[1:],strict=True)):
        h=LD(b)-LD(a);dH,dJ=traces[j+1]-traces[j]
        def data(order):
            x,ww,p,v,D=weights(profile,a,b,order)
            u0,u1,F,Ft=base_values(f[j],f[j+1],q[j],q[j+1],h,force[j,1],force[j+1,0],x)
            dh=dH-(ww/p**2)@F;dj=dJ-(ww*v/p)@Ft
            psi=(x*(1-x))**3
            W=ww*psi/p**2;area=np.sum(W);W=W/area
            Dbar=np.dot(W,D);Dshift=D-Dbar
            means=np.asarray([np.dot(W,r(x)) for r in tests])
            cov=np.asarray([np.dot(W,Dshift*(r(x)-mu)) for r,mu in zip(tests,means,strict=True)])
            norms=np.asarray([np.sqrt(np.dot(W,(r(x)-mu)**2)) for r,mu in zip(tests,means,strict=True)])
            return u0,u1,dh,dj,area,Dbar,means,cov,norms,maximum(Dshift),x,ww,p,v,D
        v0=data(quadrature);v1=data(validation)
        u0,u1,dh,dj,area,Dbar,means,cov,norms,spread,_,_,_,_,_=v0
        ah=dh/area;az=(dj-m*m*dh)/area
        capacity=Dbar-m*m
        # Covariance functions have zero H moment. Choose the best-resolved
        # independent clock polynomial; all measured defects and denominators
        # are retained, including the mathematical rank-one flat case.
        ix=int(np.argmax(abs(cov)/norms));comp=LD(cov[ix]);r=tests[ix]-means[ix]
        tcurved=(spread>64*np.finfo(float).eps*max(1,abs(Dbar)))
        resolved=(tcurved and abs(comp)>8*abs(comp-v1[7][ix])+32*np.finfo(float).eps*max(1,abs(Dbar)))
        zcoef=np.zeros((6,len(m)),dtype=LD);zcoef[0]=u0;zcoef[1]=u1-u0
        # Enforce the physical Z=J-k²H, including the mean. If its constant
        # bubble has zero capacity, use the independent weighted clock moment.
        cshape=np.zeros_like(zcoef);cmom=np.zeros_like(zcoef);P=zpoly*(one-zpoly)
        p0=P.coef;p1=(P*r).coef
        good=abs(capacity)>64*np.finfo(float).eps*np.maximum(1,abs(Dbar)+m*m)
        aa=np.zeros_like(m);aa[good]=az[good]/capacity[good]
        bb=np.zeros_like(m)
        if resolved:bb[~good]=az[~good]/comp
        for k,val in enumerate(p0):cshape[k]+=val*aa
        for k,val in enumerate(p1):cshape[k]+=val*bb
        target=(dj-Dbar*dh)/area
        if resolved:
            for k,val in enumerate(p0):cmom[k]+=val*ah
            for k,val in enumerate(p1):cmom[k]+=val*(target/comp)
        else:
            cmom=cshape.copy()
        held={}
        for tag,c in (("strong_Qt",0*zcoef),("physical_shape_moment",cshape),("resolved_two_moments",cmom)):
            cof=np.asarray(zcoef+c,dtype=float)
            if not np.isfinite(cof).all():raise ValueError("Nonfinite proposed time curvature")
            sets[tag].append(cof)
            # Recompute both physical integrals from the actual rounded
            # controls on the independent 72-node clock. No endpoint force
            # or shape read is substituted for either integral below.
            zz,ww,pp,vv,DD=v1[10:]
            X=zz[:,None];br=X*(1-X)
            V=cof[-1].astype(LD).copy();dV=np.zeros_like(V)
            for ck in cof[-2::-1]:
                dV=X*dV+V;V=X*V+ck
            cc1=h*q[j];cc2=3*(f[j+1]-f[j])-2*cc1-h*q[j+1];cc3=-2*(f[j+1]-f[j])+cc1+h*q[j+1]
            field=f[j]+X*(cc1+X*(cc2+X*cc3))+br**2*V
            field_t=(cc1+X*(2*cc2+3*X*cc3)+2*br*(1-2*X)*V+br**2*dV)/h
            hdiff=(ww/pp**2)@field-dH;jdiff=(ww*vv/pp)@field_t-dJ
            held[tag]=dict(H=maximum(hdiff),J=maximum(jdiff),physical_Z=maximum(jdiff-m*m*hdiff),
                           added_bubble_coefficient_max=maximum(c))
        rows.append(dict(index=j+1,t=float(b),two_clock_moments_resolved=bool(resolved),
                clock_spread=float(spread),independent_clock_polynomial_degree=ix+1,
                clock_covariance=float(comp),quadrature_covariance_difference=float(comp-v1[7][ix]),
                independent_clock_rank1_compatibility=max(maximum(dj-Dbar*dh),maximum(v1[3]-v1[5]*v1[2])),
                mean_shape_constant_capacity=float(capacity[0]),uncontrolled_shape_modes=int(np.sum(~good)) if not resolved else 0,
                independent_moments=held))
    out={name:dict(definition,bubble_coefficients=np.asarray(c),time_representation=np.array(name))
        for name,c in sets.items()}
    return out,rows
