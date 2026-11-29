"""Clamped Cartesian fitting to the two measured circles' full harmonic extension on the frozen annulus."""
import numpy as np
from scipy.optimize import minimize_scalar
from r934_fixed_orbit_cartesian_gram_and_closed_phases import (
    ROOT2,world_key,sampling,reference,projection,tolerances,check_arrays)
from r932_released_two_hard_ports_and_whole_geometry import PORTS


def integrals(x,v):
    return np.r_[0.,np.cumsum(np.diff(x)*(v[:-1]+v[1:])*.5)]


def guide(reader,frozen,q,frequency):
    key=[world_key(reader,q,frozen),frequency]
    def work():
        samples=[];at=0.;rot=0.
        for patch,t,p,_ in sampling(reader):
            ref=reference(reader,frozen,patch,t)
            z=integrals(t,ref['m']/ref['D']);b=integrals(t,ref['B']/ref['C'])
            samples.append([patch,t,p,at+z,rot+b]);at+=z[-1];rot+=b[-1]
        if at<=0 or not np.isfinite([at,rot]).all():raise ArithmeticError('degenerate harmonic strip')
        count=4*frequency+13;eq=2*np.pi*np.arange(count)/count
        start=samples[0];finish=samples[-1]
        a,_=reader.physical(q,np.zeros_like(q),np.array([[start[1][0]]]),eq[None,:],start[0])
        b,_=reader.physical(q,np.zeros_like(q),np.array([[finish[1][-1]]]),eq[None,:]-rot,finish[0])
        A=np.fft.rfft(a[0,:,0,:],axis=0)/count
        B=np.fft.rfft(b[0,:,0,:],axis=0)/count
        design=[];desired=[];reference_energy=0.;harmonic_lower=0.
        for patch,t,p,z,shift in samples:
            angle=p[None,:]+shift[:,None]
            u=np.clip(z/at,0,1)
            result=np.broadcast_to(((1-u[:,None])*A[0].real+u[:,None]*B[0].real)[:,None,:],angle.shape+(3,)).copy()
            for k in range(1,frequency+1):
                def ratio(length):
                    return np.exp(k*(length-at))*(-np.expm1(-2*k*length))/(-np.expm1(-2*k*at))
                coeff=ratio(at-z)[:,None]*A[k]+ratio(z)[:,None]*B[k]
                result+=2*np.real(coeff[:,None,:]*np.exp(1j*k*angle)[:,:,None])
            Y,_=reader.physical(q,np.zeros_like(q),t[:,None],p[None,:],patch)
            desired.append((result-Y[...,0,:]).ravel())
            block=[]
            for d in np.eye(len(q))[3:]:
                _,Z=reader.physical(q,d,t[:,None],p[None,:],patch)
                block.append(Z[...,0,:].ravel())
            design.append(np.stack(block,axis=1))
            ref=reference(reader,frozen,patch,t)
            reference_energy+=np.trapezoid(2*ref['m']*ref['D'],t)
        harmonic_lower=float(np.sum(abs(B[0]-A[0])**2)/at)
        for k in range(1,frequency+1):
            th=np.tanh(k*at/2)
            harmonic_lower+=k*(th*np.sum(abs(A[k]+B[k])**2)+np.sum(abs(B[k]-A[k])**2)/th)
        G=np.concatenate(design);y=np.concatenate(desired);check_arrays(G,y,reference_energy,harmonic_lower)
        return dict(G=G,y=y,harmonic_energy=float(harmonic_lower),unstrained_budget=float(reference_energy),
                    numerical_physical_seed_Fourier_cutoff=frequency,common_t_primary_angle_rotation=rot,conformal_height=at)
    return reader.book.unit('R934_full_harmonic_extension_and_clamped_spatial_projection_on_one_metric',key,work)


def harmonic_step(readers,frozen,q,models,width,frequency):
    key=[[world_key(r,q,frozen) for r in readers],width,frequency]
    def work():
        rg=[];ry=[];gg=[];gy=[];hdata=[]
        for r,m in zip(readers,models,strict=True):
            h=guide(r,frozen,q,frequency);G=h['G'];J=m['J']
            sg=max(np.linalg.norm(G),1e-20);sj=max(np.linalg.norm(J),1e-20)
            rg.append(J/sj);ry.append(-m['base'].ravel()/sj);gg.append(G/sg);gy.append(h['y']/sg)
            hdata.append([h['harmonic_energy'],h['unstrained_budget']])
        A=np.concatenate([*rg,*[.1*v for v in gg]]);y=np.concatenate([*ry,*[.1*v for v in gy]])
        U,s,V=np.linalg.svd(A,full_matrices=False)
        d=V.T@((U.T@y)*s/(s*s+max(s[0]*.0005,1e-12)**2))
        d/=max(1.,np.linalg.norm(d,ord=np.inf)/width);check_arrays(d)
        return dict(direction=np.r_[np.zeros(len(PORTS)),d],harmonic_reference=hdata)
    return readers[0].book.unit('R934_full_metric_and_harmonic_boundary_conditioned_direction',key,work)


def polynomial_search(readers,frozen,q,d):
    key=[[world_key(r,q,frozen) for r in readers],d.tolist()]
    def work():
        rows=[projection(r,frozen,q,d) for r in readers]
        def measure(h):
            return [tolerances(v['residual']+h*v['tangent']+h*h*v['quadratic']) for v in rows]
        start=measure(0.)
        def merit(h):
            return max(max(a/(c+1e-16),b/(e+1e-16)) for (a,b),(c,e) in zip(measure(h),start,strict=True))
        # The exact physical three components are quadratic along the chosen displacement.
        # The peak over material points need not be unimodal, so compare actual trial scales as well.
        trials=[1.,.5,.25,.125,.0625,.03125,.015625]
        for l,h in ((0.,.125),(.125,.5),(.5,1.)):
            opt=minimize_scalar(merit,method='bounded',bounds=(l,h),options=dict(xatol=1e-5))
            if opt.success and np.isfinite(opt.fun):trials.append(float(opt.x))
        ranked=sorted(set(trials),key=merit)
        return [dict(step=v,both_grids=measure(v),merit=merit(v)) for v in ranked if merit(v)<1]
    return readers[0].book.unit('R934_exact_three_Gram_line_polynomial_and_two_grid_step_selection',key,work)
