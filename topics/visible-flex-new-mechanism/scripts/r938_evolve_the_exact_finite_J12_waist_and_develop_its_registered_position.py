"""A new marked waist on the previously fixed negative metric.

All Fourier coefficients of the physical inlet radius of curvature are
rational and supported through actual angular frequency 44. Evolve the C,Y
field and integrate one SE(3) frame on the real inlet. Angular derivatives of
the resulting sampled XYZ are measured independently of the prescribed II.
"""
import argparse
import hashlib
import json
import math
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
import r938_evolve_two_regular_mass_fields_from_the_true_marked_wide_waist as mass


def meta(path):
    return {'name':path.name,'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}


def exact_waist():
    a={i:12-abs(i) for i in range(-11,12)}
    c={j:(Q(9,25) if j==0 else Q(0))+Q(16*(-1 if j%2 else 1),25*1156)*sum(x*a.get(j-i,0) for i,x in a.items())
       for j in range(-22,23)}
    if c[0]!=1 or any(c[-j]!=c[j] for j in c):raise ValueError('Wrong physical J12 winding')
    return c


def true_inlet(x):
    """Fixed reflected physical XYZ(theta), turning density and label lift."""
    c=exact_waist();rho=np.ones_like(x);u=x.copy();z=np.zeros(x.shape,complex)
    for j in range(1,23):
        cj=float(c[j]);rho+=2*cj*np.cos(2*j*x);u+=(cj/j)*np.sin(2*j*x)
    for j in range(-22,23):
        k=1+2*j;z+=float(c[j]/k)*np.exp(1j*k*x)
    pos=np.stack((z.real,z.imag,np.full_like(x,.01)),axis=-1)
    return pos,rho,u


def inlet(model):
    c=exact_waist();state=np.zeros((2,model.k+1),complex)
    for j in range(23):state[0,j]=float(c[j])
    quantum=2*sum(abs(c[j]-Q.from_float(float(state[0,j].real))) for j in range(1,23))
    udiff=sum(abs(c[j]-Q.from_float(float(state[0,j].real)))/j for j in range(1,23))
    x=np.arange(model.n)*np.pi/model.n
    target=x+model.primitive(model.values(state[0])-1)
    # Restore the actual physical point at the label of the dyadic inlet.
    # The exact inverse is well-defined since rho>=9/25. Newton here is
    # numerical evaluation of that fixed inverse. The rational errors above
    # bound the density and primitive from coefficient rounding separately.
    theta=x.copy()
    for _ in range(4):
        pos,rho,ut=true_inlet(theta)
        theta+=(target-ut)/rho
    pos,rho,ut=true_inlet(theta)
    if abs(ut-target).max()>5e-14:raise ArithmeticError('J12 label inversion')
    e=np.stack((-np.sin(theta),np.cos(theta),0*theta),axis=-1)
    T=np.zeros_like(e);T[:,2]=1
    R=np.stack((e,T,np.cross(T,e)),axis=-1)
    q=np.zeros((model.n,4));q[:,0]=1
    axis_x=sum(c[j]/(1+2*j) for j in c)
    axis_y=sum((-1 if j%2 else 1)*c[j]/(1+2*j) for j in c)
    return state,R,(q,pos),dict(true_waist_long_half_chord=str(axis_x),
        true_waist_short_half_chord=str(axis_y),true_quarter_phase_full_O3_lower=str(abs(axis_x-axis_y)),
        physical_radius_density_coefficients={str(j):str(c[j]) for j in range(23)},
        exact_waist_density_error_upper=str(quantum),exact_initial_U_bound=str(2*quantum),
        exact_initial_V_bound=str(quantum),exact_logmass=0,exact_label_error_upper=str(udiff),
        numerical_label_inversion_max=float(abs(ut-target).max()),body_inlet_height=.01)


def rotate(q,v):
    # q is a unit quaternion relative to the actual (negative determinant)
    # physical initial frame. This function uses the positive relative SO(3).
    s=q[:,:1];w=q[:,1:];cross=np.cross(w,v)
    return v+2*(s*cross+np.cross(w,cross))


def qtimes(q,w):
    return .5*np.column_stack((-np.sum(q[:,1:]*w,axis=1),q[:,:1]*w+np.cross(q[:,1:],w)))


def world(R,q,a):
    return np.einsum('nij,nj->ni',R,rotate(q,a))


def fields(model,t,state,slope=None):
    C,Y=model.values(state);p,v,pp,_=model.metric(t);J=state[0,0].real
    Z=v*pp*C*C-v*Y*Y/p**3;h=-model.primitive(Z)
    k=-h*C/J-Y/p**2
    beta=np.column_stack((Y/(p*J),np.full_like(Y,-1/J),-v*C/J))
    alpha=np.column_stack((-pp*C,np.zeros_like(Y),v*Y/p**2))-h[:,None]*beta
    a=np.column_stack((p*k,np.ones_like(C),np.zeros_like(C)))
    if slope is None:return alpha,a
    Ct,Yt=model.values(slope);Jt=slope[0,0].real;dpp=model.metric(t)[3]
    dZ=(pp*pp+v*dpp)*C*C+2*v*pp*C*Ct-(pp/p**3-3*v*v/p**4)*Y*Y-2*v*Y*Yt/p**3
    ht=-model.primitive(dZ)
    kt=-(ht*C+h*Ct)/J+h*C*Jt/J**2-Yt/p**2+2*v*Y/p**3
    at=np.column_stack((v*k+p*kt,np.zeros_like(C),np.zeros_like(C)))
    return alpha,a,at


def step_body(model,R,initial,poly,tl,tr,nstep):
    dt=tr-tl;H=dt/nstep;q,P=initial
    def vector(z):
        f,_=mass.evaluate(poly,z,dt)
        return fields(model,tl+dt*z,f)
    def rhs(q,ab):
        alpha,a=ab
        return qtimes(q,alpha),world(R,q,a)
    ab=vector(0.)
    for j in range(nstep):
        half=vector((j+.5)/nstep);end=vector((j+1)/nstep)
        k1,d1=rhs(q,ab);k2,d2=rhs(q+.5*H*k1,half)
        k3,d3=rhs(q+.5*H*k2,half);k4,d4=rhs(q+H*k3,end)
        q=q+(H/6)*(k1+2*k2+2*k3+k4)
        P=P+(H/6)*(d1+2*d2+2*d3+d4)
        q=q/np.linalg.norm(q,axis=1)[:,None];ab=end
    return q,P


def periodic_derivative(v,order):
    n=len(v);k=np.arange(n//2+1);w=(1j*k)**order
    if n%2==0 and order%2:w[-1]=0
    return np.fft.irfft(np.fft.rfft(v,axis=0)*w[:,None],n=n,axis=0)


def orbit(a):
    return np.concatenate((a,a*np.array([-1.,-1.,1.])),axis=0)


def physical(model,R,body,t,jet):
    state,slope,acc=jet;alpha,a,at=fields(model,t,state,slope)
    q,pos=body;n=model.n
    C,Y=model.values(state);Ct,Yt=model.values(slope);Ctt,Ytt=model.values(acc)
    p,v,pp,_=model.metric(t);J=state[0,0].real;Jt=slope[0,0].real;Jtt=acc[0,0].real
    ux=C/J;utx=Ct/J-C*Jt/J**2
    if np.min(ux)<=0:raise ArithmeticError('Finite turning chart lost positive density')
    # primitive() retains to 2K and these scalar fields have only degree K.
    ux_x=model.values(1j*model.wave*state[0])/J
    ut=model.primitive(utx)
    utt=model.primitive(Ctt/J-2*Ct*Jt/J**2-C*Jtt/J**2+2*C*Jt**2/J**3)
    X=orbit(pos);Xt0=orbit(world(R,q,a));Xtt0=orbit(world(R,q,np.cross(alpha,a)+at))
    Xx=periodic_derivative(X,1)[:n];Xxx=periodic_derivative(X,2)[:n]
    Xtx=periodic_derivative(Xt0,1)[:n];T0=Xt0[:n]
    P=Xx/ux[:,None];T=T0-ut[:,None]*P
    PP=(Xxx-ux_x[:,None]*P)/ux[:,None]**2
    TP=(Xtx-(ut*ux)[:,None]*PP-utx[:,None]*P)/ux[:,None]
    TT=Xtt0[:n]-2*ut[:,None]*TP-ut[:,None]**2*PP-utt[:,None]*P
    N=np.cross(T,P);area=np.linalg.norm(N,axis=1)
    if np.min(area)<=0:raise ArithmeticError('Singular sampled registered position')
    N/=area[:,None];dot=lambda a,b:np.einsum('ij,ij->i',a,b)
    A=dot(T,T);B=dot(T,P)/p;D=dot(P,P)/p**2
    tr=(A+D)/2;disc=np.hypot((A-D)/2,B)
    gram=np.maximum(abs(tr+disc-1),abs(tr-disc-1))
    N2=dot(TT,N);M=dot(TP,N);L2=dot(PP,N);det=area**2
    trace=(p*p*D*N2-2*p*B*M+A*L2)/det
    gauss=(N2*L2-M*M)/det
    kmax=.5*(abs(trace)+np.sqrt(np.maximum(0.,trace*trace-4*gauss)))
    radial=np.linalg.norm(pos,axis=1)
    phi=np.arange(n)*np.pi/n;u=phi+model.primitive(ux-1)
    report=dict(t=float(t),minimum_C=float(C.min()),maximum_C=float(C.max()),
        maximum_true_relative_Gram=float(gram.max()),worst_Gram_mass_angle=float(phi[np.argmax(gram)]),
        normalized_Gram_entries=[float(abs(v).max()) for v in (A-1,B,D-1)],minimum_normalized_area=float((area/p).min()),
        maximum_true_position_principal_curvature=float(kmax.max()),worst_curvature_mass_angle=float(phi[np.argmax(kmax)]),
        largest_radius_mass_angle=float(phi[np.argmax(radial)]),largest_radius_original_label=float(u[np.argmax(radial)]),
        two_reflected_shoulders_sampled_diameter_lower=float(2*radial.max()),
        worst_Gram_material_label=float(u[np.argmax(gram)]),minimum_chosen_upper_height=float(pos[:,2].min()))
    return report,np.stack((pos,T,P,TT,TP,PP)),u


def run_level(model,settings,native,controls,ref,out,rec,save):
    state,R,body,ini=inlet(model);rec['initial']=ini
    body_fine=(body[0].copy(),body[1].copy())
    knots=[0.];jets=[model.timejet(0.,state)];rings=[];six=[];mat=[]
    initial_row,g,u=physical(model,R,body_fine,0.,jets[0])
    rec['initial_position']=initial_row;six.append(g);mat.append(u);rings.append(0.)
    total=reject=0;kmax=settings['harmonic_max']
    err=np.array([float(Q(ini['exact_initial_U_bound'])),float(Q(ini['exact_initial_V_bound'])),0.])
    first=mass.measure(model,0.,state,jets[0][1]);failure=None
    def archive():
        p=out/f'J12-physical-{kmax}.npz'
        np.savez_compressed(p,t=rings,marked_u=np.array(mat),world_sixjets=np.array(six),
            mass_angle=np.arange(model.n)*np.pi/model.n,
            convention=np.array('upper half period, other half by rigid z half-turn; X,T,U,TT,TU,UU; derivatives at fixed original u'))
        rec['registered_position_definition_reading']=meta(p)
        p=out/f'J12-turning-mass-{kmax}.npz'
        np.savez_compressed(p,t=knots,mode=model.wave,field_time_jet=np.stack(jets),
             waist_coefficients=np.array([str(z) for z in exact_waist().values()]),signed_indices=np.arange(-22,23),
             metric_controls=controls,physical_input_reference_sha256=ref,body_inlet_height=.01)
        rec['mass_definition']=meta(p);save()
    archive()
    try:
        for i,(tl,tr) in enumerate(zip(native[:-1],native[1:],strict=True)):
            cuts=model.profile.T*model.profile.edges
            grid=np.unique(np.r_[np.linspace(tl,tr,settings['time_parts']+1),cuts[(cuts>tl)&(cuts<tr)]])
            rows=[]
            for l,r in zip(grid[:-1],grid[1:],strict=True):
                st,count,no,sp=model.step(float(l),state,float(r),settings['maximum_step'],settings['cfl'])
                jet=model.timejet(float(r),st);poly=mass.polynomial(jets[-1],jet,r-l)
                body=step_body(model,R,body,poly,float(l),float(r),1)
                body_fine=step_body(model,R,body_fine,poly,float(l),float(r),2)
                held=[first]
                for z in (.25,.5,.75):
                    f,d=mass.evaluate(poly,z,r-l);held.append(mass.measure(model,float(l+z*(r-l)),f,d))
                last=mass.measure(model,float(r),st,jet[1]);held.append(last);rows.extend(held)
                for left,right in zip(held[:-1],held[1:],strict=True):
                    if failure is None:
                        ne,bad=mass.compare(err,[left,right],right['t']-left['t'])
                        if bad is None:err=ne
                        else:failure=dict(left=left['t'],right=right['t'],detail=bad)
                first=last;state=st;jets.append(jet);knots.append(float(r));total+=count;reject+=no
            ra,g,u=physical(model,R,body_fine,float(tr),jet)
            rb,gg,_=physical(model,R,body,float(tr),jet)
            rec['rings'].append(dict(index=i+1,physical=ra,
               double_frame_sixjet_difference=np.max(np.linalg.norm(g-gg,axis=-1),axis=-1).tolist(),
               coarser_frame_Gram=rb['maximum_true_relative_Gram'],min_C=min(s['minimum_C'] for s in rows),
               max_residual=max(s['sup_E'] for s in rows),max_mean_residual=max(s['mean_E'] for s in rows),
               sampled_U_V_logmass=err.tolist(),sampled_comparison_still_active=failure is None,
               steps_total=total,reject_total=reject))
            rec['first_inconclusive_comparison']=failure;rings.append(float(tr));six.append(g);mat.append(u)
            if i+1 in (10,30,55,68,72,74):archive()
            else:save()
    except Exception:
        # A field can advance beyond its last positively registered ring.
        # Preserve each distinct valid prefix with its own final time.
        rec['last_stored_field_time']=float(knots[-1]);rec['last_stored_position_time']=float(rings[-1])
        archive();raise
    archive()
    return np.array(mat),np.array(six)


def common_labels(old,new):
    read=[]
    for i in (0,30,55,68,72,74):
        target=np.arange(256)*np.pi/256
        def values(data):
            u,s=data
            if not np.all(np.diff(u[i])>0):raise ArithmeticError('Nonmonotone actual labels')
            # Interpolate like-for-like material labels. Radial jets rotate by
            # the z-half-turn at the end of the half period.
            x=np.r_[u[i],np.pi];a=np.concatenate((s[i],s[i,:,:1,:]*[-1,-1,1]),axis=1)
            return np.array([[np.interp(target,x,component) for component in jet.T] for jet in a]).transpose(0,2,1)
        a=values(old);b=values(new)
        read.append(dict(index=i,labels=len(target),actual_position_sixjet_differences=np.max(np.linalg.norm(a-b,axis=-1),axis=-1).tolist()))
    return read


def main():
    ap=argparse.ArgumentParser()
    for s in ('config','parents','out'):ap.add_argument('--'+s,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True,parents=True)
    tic=time.perf_counter_ns();doc=dict(status='entered',readings=[],old_PDE=0,old_waist_fields=0,old_Gram=0,
         strict_continuous_Gauss_or_Gram=False,embedding_reach_or_closing_proved=False)
    def save():
        doc['science_ns']=time.perf_counter_ns()-tic
        p=out/'summary.tmp';p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    save()
    try:
        controls,native,_=mass.original_parent(args.parents/'0',cfg);ref=cfg['parents'][0]['files'][0]['sha256']
        outputs=[]
        for opt in cfg['readings']:
            rec=dict(settings=opt,rings=[]);doc['readings'].append(rec);save()
            profile=mass.old.base.NegativeMaterial(controls,opt['meridian_order'])
            model=mass.Mass(opt['harmonic_max']//2,profile)
            try:
                outputs.append(run_level(model,opt,native,controls,ref,out,rec,save))
                rec['status']='all native rings developed'
            except Exception as exc:
                rec.update(status='partial',error=repr(exc),traceback=traceback.format_exc());outputs.append(None)
            save()
            if rec['rings']:
                valid=[rec['initial_position'],*[r['physical'] for r in rec['rings']]]
                kap=max(valid,key=lambda r:r['maximum_true_position_principal_curvature'])
                dia=max(valid,key=lambda r:r['two_reflected_shoulders_sampled_diameter_lower'])
                rec['sampled_thickness_necessary_product']=dict(
                    curvature_t=kap['t'],curvature_mass_angle=kap['worst_curvature_mass_angle'],
                    diameter_t=dia['t'],diameter_mass_angle=dia['largest_radius_mass_angle'],
                    product=kap['maximum_true_position_principal_curvature']*dia['two_reflected_shoulders_sampled_diameter_lower'])
                save();print('J12_REGISTERED_POSITION',opt,rec['rings'][-1],rec.get('error'),flush=True)
        if all(z is not None for z in outputs):
            doc['same_material_sixjet_refinement']=common_labels(*outputs)
        doc['status']='two new J12-Cauchy readings attempted';save()
        if any(z is None for z in outputs):raise ArithmeticError('At least one new field was incomplete')
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
