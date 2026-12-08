"""Continue the known whole periodic Cauchy data into the newly chosen outer metric in a common mass coordinate."""
import json
import sys
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from flint import arb,ctx
from joined_material import member
from physical_saddle_shoulder import TrueShoulderMetric,intrinsic_controls
from shoulder_radial_selection import directed_shoulder
from curvature_radial_weight import controls,diff_controls,exact_double
from true_radial_curvature import exact,interval,low,high


def directed(g):
    R=(arb.pi()-arb(31)/1500-arb(3)/25*(1+arb(1)/300)+arb(31)/5+arb(6)/25)/arb.pi()
    V=Fraction(43,100);Jb,Jbp,w,_=directed_shoulder(V)
    sc=(-2*w/R).exp();bb=5*sc;gh=R**2*bb*144/10000
    kn=list(map(exact_double,g.knots));c=list(map(exact_double,g.coeff))
    c[-3:]=intrinsic_controls(kn,R,(Jb,Jbp,-(arb(3)/25*exact(V))**2),bb,lambda x:arb(x).log())
    cp=diff_controls(c,kn,3);cpp=diff_controls(cp,kn[1:-1],2)
    def fields(u,j):
        p=q=h=arb(0)
        if j>=0:
            p=controls(c,kn,3,j,u);q=controls(cp,kn[1:-1],2,j-1,u);h=controls(cpp,kn[2:-2],1,j-2,u)
        aa=bb.log()+2*(1+gh*u).log()+p;ap=2*gh/(1+gh*u)+q
        app=-2*(gh/(1+gh*u))**2+h
        return (aa/2).exp(),ap,-2*(-aa).exp()*(ap+u*app)/R**2
    r=arb(24)/25
    b=r*arb(3)/25*exact(V)**2;tv=arb(0);ell=arb(0)
    mins=[100.,100.];worse=[None,None];witness=None
    xs=[Fraction(float(z)) for z in g.knots];spans=[(Fraction(0),xs[0],-1)]+[(xs[i],xs[i+1],i) for i in range(3,len(c)) if xs[i+1]>xs[i]]
    count=0
    for vl,vh,j in reversed(spans):
        n=max(12,int(np.ceil(32768*float(vh-vl))))
        for k in reversed(range(n)):
            l,h=vl+(vh-vl)*k/n,vl+(vh-vl)*(k+1)/n
            u=interval(l,h);wt,ap,K=fields(u,j);xl=exact(l).sqrt();xh=exact(h).sqrt()
            rt=(xl+xh)/2+arb(0,1)*(xh-xl)/2;dx=exact(h-l)/(xh+xl)
            dd=R*wt*dx;dv=dx*abs(wt*(1+u*ap));db=dd*(1-r*r*K)
            if not db>0:raise ArithmeticError('unverified nonnegative endpoint budget')
            if high(K)>0:
                a=r*r*rt*wt*K-tv
                vals=[low(r/R-a),low(r/300+b/(arb(161)/25)-a)]
                for i,v in enumerate(vals):
                    if v<mins[i]:
                        mins[i]=v;worse[i]=[float(l),float(h),low(K),high(K),low(ell),low(tv),low(b)]
                if witness is None:
                    aa=r/300+(b+db)/(arb(31)/5)+(tv+dv)-r*r*rt*wt*K
                    if K>0 and aa<0:
                        witness=dict(u=[float(l),float(h)],extra_length=[low(ell),high(ell+dd)],weak6p20_upper=high(aa))
            ell+=dd;tv+=dv;b+=db;count+=1
    return dict(boxes=count,min_full_and_fullarc_sufficient=mins,worst=worse,strict_weak_arc_violation=witness)


def radial(g,z):
    u=np.exp(-2*z);a=g.cap_a(u);ap=2*g.g/(1+g.g*u)+g.basis(u,1)@g.coeff
    app=-2*(g.g/(1+g.g*u))**2+g.basis(u,2)@g.coeff
    J=np.sqrt(u)*np.exp(a/2);jp=-(1+u*ap)/g.R
    K=-2*np.exp(-a)*(ap+u*app)/g.R**2
    return J,jp/J,K


def outer(g,raw,space,out):
    with np.load(raw) as z:
        idx=int(np.flatnonzero(abs(z['levels']-.43)<1e-9)[0]);s=z['material_s'];P=float(z['period']);k,m,_=z['inward_orthonormal_shape'][idx].T
        je=z['metric_J_Jp'][idx]
        start_native=z['angular_derivative_errors'][idx]
    j0,h0,k0=radial(g,0)
    if abs(je[0]-j0)>3e-12 or abs(je[1]-j0*h0)>3e-12 or abs(k0+(.12*.43)**2)>1e-11:
        raise ArithmeticError(('different Cauchy seam',je,j0,h0,k0))
    M=float(j0*P*np.mean(k));freq=np.fft.rfftfreq(len(k))*len(k)*2*np.pi/P
    def primitive_fft(v,basis):
        hat=np.fft.rfft(v);hat[0]=0;hat[-1]=0;hat[1:-1]/=1j*basis[1:-1]
        p=np.fft.irfft(hat,n=len(v));return p-p[0]
    y=s*(M/P)+j0*primitive_fft(k-np.mean(k),freq)
    if min(np.diff(np.r_[y,M]))<=0:raise ArithmeticError('turning coordinate not increasing')
    nodes=np.arange(space)/space
    def interp(v):return CubicSpline(np.r_[y,M],np.r_[v,v[0]],bc_type='periodic')(M*nodes)
    p,q=interp(1/k),interp(m/k)
    wave=2*np.pi*np.fft.rfftfreq(space)*space;wave[-1]=0.
    # x=y/M is periodic of unit length, and p*dy/J is the true material arclength.
    def rhs(state,rr):
        p,q,M=state;J,h,K=rr
        val=q*q+K*p*p;rate=h*np.mean(val)
        drift=h*primitive_fft(val-np.mean(val),wave)
        def ds(a):return np.fft.irfft(1j*wave*np.fft.rfft(a),n=space)
        scl=g.R*J
        return np.array([scl*((h-rate)*p-ds(drift*p+q/M)),scl*((-h-rate)*q-ds(drift*q-K*p/M)),
                          scl*M*rate])
    def add(A,B,r):return A+r*B
    def obs(state,z):
        p,q,MM=state;M=MM[0];J,h,K=radial(g,z)
        k=1/p;m=q/p;n=K*p+q*q/p
        ka=(abs(k+n)+np.hypot(k-n,2*m))/2;ii=int(np.argmax(ka))
        return dict(z=z,u=float(np.exp(-2*z)),K=float(K),max_abs_kappa=float(ka[ii]),mass_coordinate=float(nodes[ii]),
                    p_at_contact=float(p[ii]),q_at_contact=float(q[ii]),min_p=float(p.min()),max_p=float(p.max()),
                    material_period_error=float(M*np.mean(p)/J-P),mixed_mean=float(M*np.mean(q)))
    params=np.linspace(0,2.5,2001);kk=np.array([radial(g,x)[2] for x in params]);pos=np.flatnonzero(kk>=0)
    if not len(pos):raise ArithmeticError('first positive interval absent')
    j=pos[0];stop=brentq(lambda s:radial(g,s)[2],params[j-1],params[j],xtol=3e-15)
    state=np.array([p,q,np.full_like(p,M)])
    z=0.;history=[obs(state,0.)];cross=None;next_out=stop/24
    for i in range(40000):
        J,h,K=radial(g,z);p,q,ma=state;val=q*q+K*p*p
        drift=h*primitive_fft(val-np.mean(val),wave)
        cmax=g.R*J*(np.max(abs(drift))+np.sqrt(max(-K,0.))/ma[0])
        dz=min(.24/(space*max(cmax,1e-8)),.00045,stop-z,next_out-z)
        if dz<5e-15:break
        mid=radial(g,z+dz/2);end=radial(g,z+dz)
        k1=rhs(state,(J,h,K));k2=rhs(add(state,k1,dz/2),mid);k3=rhs(add(state,k2,dz/2),mid);k4=rhs(add(state,k3,dz),end)
        state+=dz/6*(k1+2*k2+2*k3+k4);z+=dz
        if not np.isfinite(state).all() or min(state[0])<=.01:raise ArithmeticError(('mass evolution broke',z))
        oo=obs(state,z)
        if cross is None and oo['max_abs_kappa']>1/.935:
            cross=oo
        if z>=next_out-5e-15:
            history.append(oo);next_out=min(stop,next_out+stop/24)
        if z>=stop-5e-15 or oo['max_abs_kappa']>6:break
    p,q,MM=state;M=float(MM[0]);J,h,K=radial(g,z);sm=M/J*(nodes*p.mean()+primitive_fft(p-p.mean(),wave))
    np.savez_compressed(out/f'actual-new-negative-outer-cap-Cauchy-shape-{space}.npz',
                        unit_mass=nodes,material_s=sm,p=p,q=q,M=M,period=P,cap_u=np.exp(-2*z),K=K)
    ans=dict(grid=space,old_seam_angular_jet_residual=start_native.tolist(),new_seam_kappa=history[0]['max_abs_kappa'],
             initial_material_reconstruction_error=history[0]['material_period_error'],K_zero_z=stop,
             endpoint=obs(state,z),first_focal_crossing=cross,steps=i+1,prior_real_data_reused=True)
    (out/f'actual-new-negative-outer-cap-Cauchy-history-{space}.json').write_text(json.dumps(history))
    return ans


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True);ctx.prec=160
    g=TrueShoulderMetric()
    with np.load(member(root/str(cfg['parent_archive']),cfg['parent_member'])) as z:g.coeff[g.free]=z['coeff'][g.free]
    cert=directed(g);print('SIGNED_WHOLE_ARC_BUDGET_AFTER_THE_ACTUAL_FIXED_NEGATIVE_SHOULDER',json.dumps(cert),flush=True)
    (out/'true-end-of-shoulder-angular-Codazzi-bounds.json').write_text(json.dumps(cert))
    data=[]
    for old,n in ((2048,8192),(4096,16384)):
        raw=member(root/str(cfg['shoulder_bank']),f'complete-nonconstant-curvature-saddle-and-cone-{old}.npz')
        rec=outer(g,raw,n,out);data.append(rec)
        (out/'two-endpoint-mass-coordinate-Cauchy-calculations.json').write_text(json.dumps(data))
        print('NEW_WHOLE_PERIODIC_MASS_COORDINATE_NEGATIVE_CAP_RESULT',json.dumps(rec),flush=True)


if __name__=='__main__':main()
