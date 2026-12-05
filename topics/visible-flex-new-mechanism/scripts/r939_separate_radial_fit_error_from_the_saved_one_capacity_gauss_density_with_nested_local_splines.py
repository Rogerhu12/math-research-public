"""New nested radial projections of retained physical capacity fields.
No old surface, quadrature, PDE, old polynomial fit or old direction is rebuilt.
All outputs are finite Q1/quadrature diagnostics, not continuum certificates.
"""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import eigh

def info(path):
    raw=path.read_bytes()
    return dict(name=path.name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())

def dump(path,value):
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')

def read_checked(root,row):
    path=root/row['name'];raw=path.read_bytes()
    if len(raw)!=row['bytes'] or hashlib.sha256(raw).hexdigest()!=row['sha256']:
        raise ArithmeticError('Retained field differs: '+row['name'])
    with np.load(path,allow_pickle=False) as z:return {k:z[k] for k in z.files}

def project(v,K,b,mass,T,intervals):
    degree=3
    knots=np.r_[np.zeros(degree+1),np.arange(1,intervals)/intervals,np.ones(degree+1)]
    B=BSpline.design_matrix(v,knots,degree,extrapolate=True).tocsr()
    w=mass*b;y=K/b
    M=(B.T@B.multiply(w[:,None])).toarray()
    rhs=np.asarray(B.T@(mass*K)).ravel()
    diag=np.diag(M).copy();occupied=diag>max(float(np.max(diag)),1e-300)*1e-24
    if not np.any(occupied):raise ArithmeticError('Empty physical radial design')
    indices=np.flatnonzero(occupied);scale=1/np.sqrt(diag[indices])
    Q=M[np.ix_(indices,indices)]*scale[:,None]*scale[None,:]
    eigen,vectors=eigh(Q,check_finite=True)
    threshold=max(1e-13,1e-12*float(eigen[-1]))
    keep=eigen>threshold
    z=vectors[:,keep]@((vectors[:,keep].T@(rhs[indices]*scale))/eigen[keep])
    coeff=np.zeros(B.shape[1]);coeff[indices]=z*scale
    g=np.asarray(B@coeff).ravel()
    gp=BSpline(knots,coeff,degree,extrapolate=True)(v,nu=1)
    delta=y-g
    J=float(np.dot(w,delta*delta));R=J/T**2
    normal=M@coeff-rhs
    read=dict(intervals=intervals,degree=degree,coefficients=len(coeff),occupied_columns=len(indices),
        retained_rank=int(np.count_nonzero(keep)),scaled_eigenvalue_min=float(eigen[0]),
        scaled_eigenvalue_max=float(eigen[-1]),eigenvalue_threshold=threshold,
        normal_equation_relative_error=float(np.linalg.norm(normal)/max(np.linalg.norm(rhs),1e-300)),
        J=J,R=R,sqrt_R=float(np.sqrt(R)),maximum_absolute_density_residual=float(np.max(abs(delta))))
    arrays=dict(knots=knots,radial_coefficients=coeff,projected_radial_density=g,
        projected_radial_derivative=gp,physical_density_residual=delta,
        scaled_normal_eigenvalues=eigen,occupied_columns=indices)
    return read,arrays

def main():
    started=time.perf_counter_ns()
    config=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    c=json.loads(config.read_bytes());root=Path(c['restore_directory'])
    report=dict(scope=c['scope'],finite_trial_and_quadrature_only=True,
        old_geometry_evaluations_repeated=0,old_pde_solves_repeated=0,old_polynomial_fits_repeated=0,
        layouts=[],elapsed_ns=0)
    def checkpoint():
        report['elapsed_ns']=time.perf_counter_ns()-started;dump(out/'summary.json',report)
    checkpoint()
    for index,source in enumerate(c['layouts']):
        a=read_checked(root,source['measure']);form=read_checked(root,source['form'])
        for key in ('q','u','quadrature_q','quadrature_u','physical_measure','capacity_trial'):
            if not np.array_equal(a[key],form[key]):raise ArithmeticError('Saved physical fields disagree: '+key)
        v=a['capacity_trial'];K=a['physical_gauss_curvature'];b=a['squared_capacity_speed'];mass=a['physical_measure']
        T=float(a['conformal_length']);C=float(a['capacity']);oldR=float(a['signed_square_residual'])
        if not all(np.all(np.isfinite(x)) for x in (v,K,b,mass)) or np.min(b)<=0 or np.min(mass)<=0:
            raise ArithmeticError('Nonpositive or nonfinite physical measure/speed')
        row=dict(layout=index,source=source,points=len(v),capacity=C,conformal_length=T,
            capacity_min=float(np.min(v)),capacity_max=float(np.max(v)),
            capacity_speed_min=float(np.min(b)),capacity_speed_max=float(np.max(b)),
            imported_degree14_R=oldR,imported_degree14_sqrt_R=float(np.sqrt(oldR)),projections=[])
        report['layouts'].append(row);checkpoint()
        previous=None
        for intervals in c['new_radial_intervals']:
            read,arrays=project(v,K,b,mass,T,intervals)
            if previous is not None and read['R']>previous+c['nested_tolerance']*max(1.,previous):
                read['nested_residual_increased']=True
            else:read['nested_residual_increased']=False
            previous=read['R']
            read['fraction_of_imported_polynomial_R']=read['R']/oldR
            path=out/('layout-'+str(index)+'-radial-'+str(intervals)+'.npz')
            np.savez_compressed(path,**arrays,normal_coefficients=a['normal_coefficients'],
                capacity_coefficients=a['capacity_coefficients'],source_definition=json.dumps(source),
                physical_measure=mass,capacity_trial=v,squared_capacity_speed=b,
                physical_gauss_curvature=K,conformal_length=T,capacity=C,
                quadrature_q=a['quadrature_q'],quadrature_u=a['quadrature_u'])
            read['definition']=info(path);row['projections'].append(read);checkpoint()
            print('NEW_RADIAL_PROJECTION',json.dumps(dict(layout=index,**read)),flush=True)
        omega=T*T*b;canonical_weight=mass*omega/(2*np.pi*T)
        weight_sum=float(np.sum(canonical_weight));h2=-np.log(omega)
        center=float(np.dot(canonical_weight,h2)/weight_sum)
        H4=float(np.dot(canonical_weight,(h2-center)**4)**.25)
        angle=form['angle_trial'];profile=np.sin(np.pi*v)**2
        moments=[]
        for m in c['new_signed_angular_modes']:
            value=np.dot(mass*K*profile,np.exp(1j*m*angle))/(2*np.pi)
            moments.append(dict(mode=m,real=float(value.real),imag=float(value.imag),absolute=float(abs(value))))
        path=out/('layout-'+str(index)+'-new-signed-moment-and-conformal-fields.npz')
        np.savez_compressed(path,omega=omega,canonical_weight=canonical_weight,
            twice_conformal_factor=h2,conformal_center=center,angle_trial=angle,
            capacity_trial=v,physical_gauss_curvature=K,physical_measure=mass,
            moments=np.array([x['real']+1j*x['imag'] for x in moments]),
            moment_modes=np.array(c['new_signed_angular_modes']),quadrature_q=a['quadrature_q'],
            quadrature_u=a['quadrature_u'])
        row['new_intrinsic_diagnostics']=dict(canonical_weight_sum=weight_sum,
            weight_mass_defect=abs(weight_sum-1),twice_conformal_center=center,H4=H4,
            physical_K_squared_integral=float(np.dot(mass,K*K)),signed_moments=moments,
            definition=info(path),
            limitation='Approximate saved capacity and degree-one angle fields; no true-chart error bound or continuum exclusion.')
        checkpoint();print('NEW_INTRINSIC_DIAGNOSTICS',json.dumps(dict(layout=index,**row['new_intrinsic_diagnostics'])),flush=True)
    report['status']='complete';checkpoint()
    print('NEW_RADIAL_PROJECTION_RESULT',json.dumps(report),flush=True)

if __name__=='__main__':main()
