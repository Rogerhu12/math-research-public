"""Frozen three-component B material, intrinsic curvature, and a single Cartesian jet fit over both wings."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import frame_target
from r935_whole_core_sparse_cartesian_spline_differential import scaled
from r940b_released_radial_three_component_metric_and_shared_spatial_cones import position,orientation
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import reference
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def radial(mat,c,k,t):
    s,ds,dds=position(k,t);clip=np.clip(s,*mat.edges[[0,-1]])
    f=mat.b(clip)@c;ft=(mat.b(clip,1)@c)*ds[:,None]
    ftt=(mat.b(clip,2)@c)*ds[:,None]**2+(mat.b(clip,1)@c)*dds[:,None]
    outside=(s<=mat.edges[0])|(s>=mat.edges[-1])
    f[outside]=0;ft[outside]=0;ftt[outside]=0
    old=reference(k,t,np.zeros_like(t),False)
    r,rt,rtt=old[:,[0,1,3],0].T;z,zt,ztt=old[:,[0,1,3],2].T
    m0=np.hypot(rt,zt);m0t=(rt*rtt+zt*ztt)/m0
    a,b,d=f.T;a=a+1;d=d+1
    at,bt,dt=ft.T;dtt=ftt[:,2]
    h=a-b*b/d;ht=at-2*b*bt/d+b*b*dt/d**2
    D=r*np.sqrt(d);Dt=rt*np.sqrt(d)+r*dt/(2*np.sqrt(d))
    Dtt=rtt*np.sqrt(d)+rt*dt/np.sqrt(d)+r*(dtt/(2*np.sqrt(d))-.25*dt**2/d**1.5)
    m=m0*np.sqrt(h);mt=m0t*np.sqrt(h)+m0*ht/(2*np.sqrt(h))
    shift=orientation(k)*m0*b/(r*d)
    shift_t=orientation(k)*((m0t*b+m0*bt)/(r*d)-m0*b*(rt*d+r*dt)/(r*d)**2)
    if np.any(D<=0) or np.any(m<=0) or not np.all(np.isfinite([D,Dt,Dtt,m,mt,shift,shift_t])):
        raise ValueError('invalid frozen radial frame')
    K=-(Dtt*m-Dt*mt)/(D*m**3)
    return D,Dt,m,mt,shift,shift_t,K


def frame(jets,raw,geo):
    D,Dt,m,mt,c,ct,K=geo
    def mult(X,q):
        if raw:return scaled(X,q)
        return X*q[:,None]
    t,p,tt,tp,pp=jets
    u=t-mult(p,c);a=mult(u,1/m);b=mult(p,1/D)
    h11=mult(tt-2*mult(tp,c)+mult(pp,c*c)-mult(p,ct)-mult(u,mt/m),1/m**2)
    h12=mult(tp-mult(pp,c)-mult(p,Dt/D),1/(m*D))
    h22=mult(pp,1/D**2)+mult(u,Dt/(D*m*m))
    return (a,b),(h11,h12,h22)


@measured('true_frozen_B_target_radial_curvature_area_and_current_physical_radius_comparison')
def characteristics(mat,c,kinds,diameter):
    # The pole itself need not be sampled. Its polar limit lies on the unchanged flat cap.
    counts=( ('upper-flat',1.13,1.16),('upper',0.,1.),('tube',0.,6.5),
             ('lower',0.,1.),('lower-flat',0.,.32) )
    records=[];area=np.pi*1.13**2;total_area_error=0.
    for k,low,hi in counts:
        if k not in kinds:continue
        if k=='lower-flat':
            # The lowest active radial knot precedes the unchanged disk r=.17.
            flat=.02;area+=np.pi*flat**2;low=flat
        xs=np.unique(np.r_[np.linspace(low,hi,2401),
                (.1,.1+4.65,.1+4.65*.5) if k=='tube' else (low,hi)])
        # Add the actual material-knot preimages. Position is monotone on each of these physical charts.
        start=position(k,np.array([low]))[0][0];finish=position(k,np.array([hi]))[0][0]
        knots=mat.edges[(mat.edges>min(start,finish))&(mat.edges<max(start,finish))]
        if len(knots) and start!=finish:
            a=np.full_like(knots,low);b=np.full_like(knots,hi);sg=1 if finish>start else -1
            for _ in range(54):
                mid=(a+b)/2;delta=sg*(position(k,mid)[0]-knots)
                a=np.where(delta<0,mid,a);b=np.where(delta<0,b,mid)
            xs=np.unique(np.r_[xs,(a+b)/2])
        D,_,m,_,_,_,K=radial(mat,c,k,xs)
        ii=int(np.argmax(abs(K)));f=D*m;val=2*np.pi*np.trapezoid(f,xs)
        sparse_index=np.unique(np.r_[np.arange(0,len(xs),2),len(xs)-1]);comp=2*np.pi*np.trapezoid(f[sparse_index],xs[sparse_index])
        area+=val;total_area_error+=abs(val-comp)
        records.append(dict(patch=k,labels=len(xs),max_abs_K=abs(K[ii]),value=K[ii],t=xs[ii],area=val))
    top=max(records,key=lambda v:v['max_abs_K'])
    return dict(parts=records,sampled_max_abs_curvature=top['max_abs_K'],location=top,
                sampled_area_plus_planar_lower_estimate_for_upper_marked_grip=area,paired_quadrature_difference=total_area_error,
                curvature_times_current_tau_squared=top['max_abs_K']*(diameter/10)**2,
                continuum_certified=False)


@measured('fixed_selected_B_full_material_two_jet_Cartesian_fits_with_unchanged_new_radial_controls')
def fit(world,space,mat,c,groups,diam,iteration):
    stacks=[[],[],[]];rights=[[],[],[]];rho=(.14,.36,.75);geom=[];diag=[]
    for blocks in groups:
        for k,t,p,old_g in blocks:
            Y=world.six(k,t,p);geo=radial(mat,c,k,t)
            T,H=frame(Y[:,1:].transpose(1,0,2),False,geo)
            T=np.stack(T,axis=1);H=np.stack(H,axis=1)
            e=np.max(abs(np.linalg.eigvalsh(T@T.swapaxes(1,2))-1),axis=1)
            sel=np.unique(np.r_[np.argsort(e)[-90:],np.argsort(abs(geo[-1]))[-40:],
                                np.linspace(0,len(t)-1,min(110,len(t)),dtype=int)])
            T,H,e=T[sel],H[sel],e[sel];t,p=t[sel],p[sel];gp=tuple(v[sel] for v in geo)
            raw=space.at(k,t,p)[1:];A,B=frame(raw,True,gp)
            w=(.22+3.2*(e/max(1e-8,np.max(e)))**3)**.5
            w/=np.sqrt(len(w));wv=np.ones(len(e))
            for j,h in enumerate(rho):
                # The local Gauss determinant and both principal bounds are simultaneously feasible only if |K|<=cap^2.
                cap=.995/(diam*.1);ok=abs(gp[-1])<cap**2
                ideal=T.copy();HH=H.copy()
                U,_,V=np.linalg.svd(T,full_matrices=False);ideal=U@V
                if ok.any():
                    R,Z,err,info=frame_target(T[ok],H[ok],gp[-1][ok],cap,h,3)
                    ideal[ok]=R;HH[ok]=Z
                factors=(wv,wv,h*ok,np.sqrt(2.)*h*ok,h*ok)
                diff=np.concatenate((ideal-T,HH-H),axis=1)
                stacks[j].extend(scaled(mm,w*z) for mm,z in zip(A+B,factors,strict=True))
                rights[j].extend((w*z)[:,None]*diff[:,i] for i,z in enumerate(factors))
            diag.append(dict(part=k,sites=len(e),incompatible_at_current_D=int((abs(gp[-1])>=cap**2).sum()),
                             gram_peak=e.max(),target_K_peak=np.max(abs(gp[-1]))))
    vals=[];report=[]
    for j in range(len(rho)):
        A=sparse.vstack(stacks[j],format='csr');b=np.vstack(rights[j]);co=[];first=np.linalg.norm(b)
        for d in range(3):
            z=lsmr(A,b[:,d],damp=.009,atol=2e-8,btol=2e-8,maxiter=400)
            co.append(z[0])
        q=np.column_stack(co);q*=min(1.,(.22+.035*iteration)/max(1.e-12,np.max(np.linalg.norm(q,axis=1))))
        vals.append(q);report.append(dict(rho=rho[j],rows=A.shape[0],columns=A.shape[1],norm=first,fit=np.linalg.norm(A@q-b)))
    return vals,dict(fits=report,sites=diag)


@measured('consistency_of_the_new_meridional_frame_with_its_hashed_full_three_component_target')
def reference_check(world,mat,co,groups):
    from r940b_released_radial_three_component_metric_and_shared_spatial_cones import values,matrix
    worst=0.
    for group in groups:
        for k,t,p,g in group:
            picked=np.unique(np.linspace(0,len(t)-1,min(73,len(t)),dtype=int))
            t,p,g=t[picked],p[picked],g[picked];Y=world.six(k,t,p)
            T,_=frame(Y[:,1:].transpose(1,0,2),False,radial(mat,co,k,t))
            V=np.stack(T,axis=1);ours=np.linalg.eigvalsh(V@V.swapaxes(1,2))
            A=Y[:,1:3]/np.sqrt(g)[:,:,None];A[:,0]*=orientation(k)
            raw=values(A@A.swapaxes(1,2),matrix(mat.at(k,t),co))
            worst=max(worst,float(np.max(abs(raw-ours))))
    return worst
