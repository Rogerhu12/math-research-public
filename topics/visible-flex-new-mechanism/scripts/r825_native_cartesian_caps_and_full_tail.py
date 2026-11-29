"""Cartesian cap from actual physical R734 lines; all three linear strains vanish (R825)."""
from fractions import Fraction
from math import comb
import numpy as np
from r734_true_dyadic_tail import I,ONE,ZERO,B,L0,monotone_trans
from r772_paid_true_ray import RATIOS,into_interval


def endpoint(value):
    if isinstance(value,I):return value
    if isinstance(value,(tuple,list)):return I(*value)
    if isinstance(value,Fraction):return into_interval(value)
    if isinstance(value,np.floating):return I(float(value))
    return I(value)


def upper(value):return I(endpoint(value).norm())


def maximum(*values):return I(max(endpoint(x).hi for x in values))


def trigs(j,a,b,phi,k):
    # Derivatives use discrete quarter turns of the same actual sine and cosine.
    c=np.cos(j*phi);s=np.sin(j*phi)
    values=(a*c+b*s,-a*s+b*c,-a*c-b*s,a*s-b*c)
    return j**k*values[k%4]


def frame(phi,n):
    c,s=np.cos(phi),np.sin(phi)
    v=(np.stack((c,s,0*c),axis=-1),np.stack((-s,c,0*c),axis=-1))
    return (1 if n%4<2 else -1)*v[n%2]


def cap_jets(r,W,Wp,Z,physical_lines,weights,phi,angular_order=3):
    """Actual one radial location in its hard-cap frame, unscaled ordinary jets.

    f, f_r, f_rr here are real numbers in PHYSICAL r with normalization f at
    the R734 cell-zero cut equal to one. Enclosing source intervals must be
    retained externally when selecting numeric point values. No root is inferred.
    Returns derivatives indexed by radial order 0..2 and angular order 0..K.
    """
    phi=np.atleast_1d(np.asarray(phi,float))
    if (set(physical_lines)!=set(weights) or set(physical_lines)!={2,3} or angular_order<2
            or r<=0 or W<0 or not np.isfinite(np.r_[r,W,Wp,Z,phi]).all()):
        raise ValueError('Need both original signed true cap modes and their real material frame.')
    out=np.zeros((3,angular_order+1,len(phi),3))
    for d,(rc,zc) in enumerate(((r,Z),(1.,W),(0.,Wp))):
        for q in range(angular_order+1):
            out[d,q]=rc*frame(phi,q)
            if q==0:out[d,q,:,2]+=zc
    base=out.copy();source_defect={}
    for j in (2,3):
        f,fp,fpp=map(float,physical_lines[j]);a,b=map(float,weights[j]);k=j*j
        if not np.isfinite([f,fp,fpp,a,b]).all():raise ValueError('Nonfinite physical cap mode.')
        p=(r*W*fp-k*W*f)/(k-1)
        ar=(p,-W*fp,-Wp*fp-W*fpp)
        source_defect[str(j)]=float(W*fpp+Wp*(fp-k*f/r))
        for rd,(u,v) in enumerate(zip(ar,(f,fp,fpp),strict=True)):
            for q in range(angular_order+1):
                for t in range(q+1):
                    out[rd,q]+=comb(q,t)*u*(trigs(j,a,b,phi,q-t)[:,None]*frame(phi,t)
                        +trigs(j,a,b,phi,q-t+1)[:,None]*frame(phi,t+1)/k)
                out[rd,q,:,2]+=v*trigs(j,a,b,phi,q)
    actual=np.stack((out[0,0],out[1,0],out[0,1],out[2,0],out[1,1],out[0,2]))
    return dict(actual=out,axis=base,six=actual,ordinary_pointwise_Jacobi_residual=source_defect)


def whole_cap(side,depth,weights,majorants):
    """Outward all-angle and all-deeper-cell estimates for the exact new Cartesian cap.

    majorants is original_cell_majorants from the verified original R792
    true port, not a new reproduction of the R735 amplitudes. All individual
    modes use the R734 cell-zero physical f=1 normalization. The literal IEEE
    samples/original interval midpoint errors are separate from this true field.
    """
    if side not in RATIOS or not isinstance(depth,int) or depth<0 or set(weights)!={2,3}:
        raise ValueError('Wrong handed physical cap, cutoff or original stable amplitudes.')
    rho=into_interval(RATIOS[side]);rmin=rho*(B-L0);rmax=rho*(B+L0)
    end=max(depth,*[int(majorants[str(j)]['N']) for j in weights])
    for j in weights:
        info=majorants[str(j)]
        if len(info['cell'])!=int(info['N']) or len(weights[j])!=2:
            raise ValueError('Incomplete actual finite cells or signed cosine/sine coordinates.')
    worst=[ZERO]*6;k_worst=eta_worst=normal_loss_worst=maxw=maxwp=ZERO;rows=[]
    for n in range(depth,end+1):
        L=L0/2**n
        w=8*L**3
        lograte=(10/L+15*B*monotone_trans(1024/L**2,'ln')/(4*L**2))/rho
        wp=w*lograte
        dev=[ZERO]*6
        for j in (2,3):
            info=majorants[str(j)];k=j*j
            q=(upper(info['cell'][n]) if n<int(info['N']) else upper(info['tail'])/32**(n-int(info['N'])))
            a,b=weights[j]
            amp=monotone_trans(upper(a)**2+upper(b)**2,'sqrt')
            gauge=(1-L0/B)**(-k)
            f=gauge*q;difference=32*gauge*q/(rho*L)
            fp=k*f/rmin+difference;fpp=lograte*difference
            # p = r W (f'-k f/r)/(k-1); this uses the same signed f' and f.
            p=rmax*w*difference/(k-1);pr=w*fp;prr=wp*fp+w*fpp
            jminus=I(j)-ONE/j
            den=1+ONE/j
            cap=(den*p+f,den*pr+fp,(jminus*p+j*f)/rmin,
                 den*prr+fpp,(jminus*pr+j*fp)/rmin,
                 ((k-1+jminus)*p+k*f)/rmin**2)
            dev=[old+amp*v for old,v in zip(dev,cap,strict=True)]
        pos,dr,dt,drr,drt,dtt=dev
        # dr bounds the unnormalized radial column, hence also its target-unit version.
        eta=dr**2+dt**2
        n_cross=dr+(ONE+w*w/2)*dt+dr*dt
        # Positive semidefinite metric excess gives |cross|>=m>=1.
        normal=2*n_cross
        k11=drr+w*wp*dr
        k12=drt+dt/rmin
        k22=dtt+dr/rmin
        kappa=maximum(wp,w/rmin)+maximum(k11,k22)+k12
        rows.append(dict(cell=n,full_deeper_tail=n==end,eta=eta.bounds(),curvature=kappa.bounds(),
                         normal_drift=normal.bounds(),deviation=[v.bounds() for v in dev]))
        worst=[maximum(old,v) for old,v in zip(worst,dev,strict=True)]
        k_worst=maximum(k_worst,kappa);eta_worst=maximum(eta_worst,eta)
        normal_loss_worst=maximum(normal_loss_worst,normal)
        maxw=maximum(maxw,w);maxwp=maximum(maxwp,wp)
    return dict(side=side,depth=depth,cap_normalization='R734 complete physical f=1 at mother L0; material r',
                physical_distance=(rho*L0/2**depth).bounds(),metric_excess_semidefinite=True,
                true_all_angular_metric_upper=str(eta_worst.hi),true_principal_curvature_upper=str(k_worst.hi),
                normal_drift_upper=str(normal_loss_worst.hi),all_six_deviation=[v.bounds() for v in worst],
                W_upper=str(maxw.hi),Wprime_upper=str(maxwp.hi),cells=rows,
                last_cell_includes_all_deeper_actual_cells=True)


def homotopy_bounds(side,level,original_eta,original_deviation,new_cap):
    """Bounds for one actual cap on the registered R819 design; previous pose removed first."""
    t=endpoint(level)
    if t.lo<0 or t.hi>1 or side!=new_cap['side'] or len(original_deviation)!=6:
        raise ValueError('Different actual cap or invalid design interval.')
    old=list(map(upper,original_deviation));new=list(map(upper,new_cap['all_six_deviation']))
    eta=upper(new_cap['true_all_angular_metric_upper'])
    # ||dD||<=Frobenius using both full old and new relative-to-axis deviations.
    dd2=(old[1]+new[1])**2+(old[2]+new[2])**2
    lower=1-(1-t)*upper(original_eta)-t*(1-t)*dd2
    if lower.lo<=0:return dict(available=False,side=side,reason='New design cap metric lower not separated.',lower=lower.bounds())
    dev=[(1-t)*x+t*y for x,y in zip(old,new,strict=True)]
    w=upper(new_cap['W_upper']);wp=upper(new_cap['Wprime_upper'])
    rlo=into_interval(RATIOS[side])*(B-L0)
    # Actual induced metric exceeds its design metric. Hessian is paired with
    # the actual unit normal. Target Christoffel components remove actual tangents.
    _,dr,dt,drr,drt,dtt=dev
    k=(maximum(wp,w/rlo)+maximum(drr+w*wp*dr,dtt+dr/rlo)+drt+dt/rlo)/I(lower.lo)
    nu=2*(dr+(ONE+w*w/2)*dt+dr*dt)
    # When the base cross length is at least one, this Lipschitz inequality
    # for normalization uses the base length in its denominator.
    return dict(available=True,side=side,level=t.bounds(),target_metric_lower=lower.bounds(),
                relative_design_metric_upper=str((t*eta/I(lower.lo)).hi),
                true_curvature_upper=str(k.hi),normal_drift_upper=str(nu.hi),
                complete_six_deviation=[z.bounds() for z in dev],independent_target_metric_upper=str(eta.hi))
