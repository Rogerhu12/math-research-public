"""Six actual donor and successor jets at identical material labels, without interpolating their quotient fields."""
import numpy as np
from r792_registered_closed_curve_jets import angular,polynomial,average,product,register,gauge
from r792_same_material_full_observer import make_phase
from r799_actual_lift_transfer import invert
from r799_general_spatial_stiefel_ring import mul,ax,el,rotate


def old_rate(grid,x,theta):
    # The previous solve did not store this entire radial Hermite polynomial.
    # Reconstruct only the necessary gauge coefficients at its actual work knots.
    from r785_saved_bridge_rows import RHO,B,LEFT
    gamma,pose=grid.inputs(x,theta);st=register(grid.r,gamma,grid.D.columns,grid.order)
    k,dk=gauge(st,pose);quiet=(grid.r<=float(RHO[-1]*(B+LEFT)))|(grid.r>=float(B-LEFT))
    k[quiet]=0.;dk[quiet]=0.
    return {'r':grid.r,'rate':k,'rate_r':dk}


def old_fields(grid,x,theta):
    gamma,pose=grid.inputs(x,theta);r=grid.r[:,None,None]
    g,g1,g2=[angular(v,1) for v in gamma];H=g/r;Hr=(g1-H)/r;Hrr=(g2-2*Hr)/r
    dot=lambda a,b:np.sum(a*b,axis=-1)
    s=dot(H,H)-1;sr=2*dot(H,Hr);srr=2*(dot(Hr,Hr)+dot(H,Hrr))
    q,q1,q2=polynomial(s,grid.order);qjet=(q,q1*sr,q2*sr*sr+q1*srr)
    l=invert(tuple(average(z) for z in qjet))
    return product(gamma,tuple(z[...,None] for z in l)),product(qjet,l),pose[:3],pose[3:]


def evaluate_jet(u,j,Q,C,k,dk,tau,r,phi):
    # Complete trigonometric polynomials U and J. All radial quotients below are
    # evaluated after true inverse phase, at common material angles.
    n=len(j[0]);freq=np.fft.fftfreq(n,1/n);ip=np.zeros(n,complex);ip[1:]=1/(1j*freq[1:])
    u=np.array([np.fft.fft(a,axis=0)/n for a in u]);j=np.array([np.fft.fft(a)/n for a in j])
    def ev(co,x):return (np.exp(1j*x[:,None]*freq[None,:])@co).real
    def prim(co,x):return ev(co*ip,x)-np.sum(co*ip).real
    shift=1.-j[0,0].real
    target=np.mod(phi+tau,2*np.pi);lo=np.zeros_like(target);hi=np.full_like(target,2*np.pi)
    x=target.copy()
    for _ in range(58):
        delta=x+prim(j[0],x)-target
        if np.max(abs(delta))<2e-13:break
        lo=np.where(delta<0,x,lo);hi=np.where(delta>0,x,hi)
        nx=x-delta/(ev(j[0],x)+shift)
        x=np.where(abs(delta)<1e-14,x,np.where((nx>lo)&(nx<hi),nx,.5*(lo+hi)))
    res=np.max(abs(x+prim(j[0],x)-target))
    if res>1e-11:raise ArithmeticError('Original and new material angle inverses cannot be compared accurately.')
    J=ev(j[0],x);Jr=ev(j[1],x);Jp=ev(1j*freq*j[0],x)
    if min(J.min(),(J+shift).min())<=0:raise FloatingPointError('Nonmonotone full material angle in transfer.')
    phir=prim(j[1],x);phirr=prim(j[2],x)
    a,ar,arr=[ev(z,x) for z in u];ap=ev((1j*freq)[:,None]*u[0],x)
    arp=ev((1j*freq)[:,None]*u[1],x);app=ev((-freq**2)[:,None]*u[0],x)
    Q,Qr,Qrr=Q;T,Tr,Trr=C
    X=T+a@Q.T;Xr=Tr+a@Qr.T+ar@Q.T;Xp=ap@Q.T
    Xrr=Trr+a@Qrr.T+2*ar@Qr.T+arr@Q.T;Xrp=ap@Qr.T+arp@Q.T;Xpp=app@Q.T
    def six(jphi,jrphi):
        nu=(k-phir)/jphi;nup=(-jrphi-nu*Jp)/jphi;nur=(dk-phirr-nu*jrphi)/jphi
        n0=nu[:,None];ji=jphi[:,None]
        return np.stack((X,Xr+n0*Xp,Xp/(r*ji),
            Xrr+2*n0*Xrp+n0*n0*Xpp+(nur+nu*nup)[:,None]*Xp,
            (Xrp+nup[:,None]*Xp+n0*Xpp)/(r*ji),(Xpp-(Jp/jphi)[:,None]*Xp)/(r*r*ji**2)))
    actual=six(J+shift,Jr-j[1,0].real)
    difference=np.linalg.norm(actual-six(J,Jr),axis=-1).max(axis=1)
    return actual,res,difference


def debit(old,x,theta,prior_phase,new,y,labels,registered_phase):
    if not np.array_equal(old.r,new.r):raise ValueError('Different actual material radii in a transfer debit.')
    u,j,Q,C=old_fields(old,x,theta)
    o,st,qn,cn=new.physical(y,phase=registered_phase[0]);ps=registered_phase
    p,pr,prr=st['P'];r=new.r[:,None,None]
    un=(r*p,p+r*pr,2*pr+r*prr);jnew=st['J'];phi=2*np.pi*np.arange(labels)/labels
    def sl(q,i):return [v[i] for v in q]
    out=[];orig=[];inverse=[];densities=[]
    for i,rr in enumerate(new.r):
        v0,e0,d0=evaluate_jet(sl(u,i),sl(j,i),sl(Q,i),sl(C,i),prior_phase[0](rr),prior_phase[0](rr,nu=1),prior_phase[1](rr),rr,phi)
        v1,e1,d1=evaluate_jet(sl(un,i),sl(jnew,i),sl(qn,i),sl(cn,i),ps[0](rr),ps[0](rr,nu=1),ps[1](rr),rr,phi)
        orig.append(v0);out.append(v1);inverse.append([e0,e1]);densities.append([d0,d1])
    a=np.stack(orig,axis=1);b=np.stack(out,axis=1)
    return dict(r=new.r,material_phi=phi,donor_six=a,projected_six=b,all_six_peak=np.max(np.linalg.norm(a-b,axis=-1),axis=(1,2)),
                literal_phase_inverse_residuals=np.array(inverse),literal_vs_uncentered_density_six_gaps=np.array(densities))
