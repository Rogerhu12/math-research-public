"""Full finite material spectrum models using the independently reviewed joint derivative.

No six-ray LP is assembled. The physical field is held fixed. Every fresh
linearization, raw conic vector and complete finite metric load is retained.
"""
import time
from types import SimpleNamespace
from pathlib import Path
import numpy as np
from scipy import sparse
import clarabel
import r939_positive_cylindrical_material_maps_and_exact_spectral_chain_rules_on_any_retained_true_two_jet as material
import r939_exact_finite_two_by_two_spectral_epigraph_and_complete_conic_dual_loads as conic
import r939_form_the_full_two_by_two_material_spectrum_cones_for_a_cap_fixing_spatial_displacement_and_a_positive_angular_and_radial_map as reviewed

def fundamental(F):
    N=np.cross(F['T'][:,0],F['T'][:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    return N,-np.einsum('nk,nijk->nij',N,F['acc'])

def model(F,G0,x,u,layer,reference_W,reference,base_controls,out,prefix,options):
    out=Path(out);tick=time.perf_counter_ns()
    if np.any(layer.c):raise ValueError('A fresh zero material layer is required')
    empty=SimpleNamespace(size=0,data=[],axes=[])
    H,E,L=reviewed.derivatives(F,G0,x,u,layer,empty,np.empty(0))
    n=len(x);nu=2*layer.size;nv=nu+2
    assert all(d.shape==(n,nv) for d in E)
    # Last auxiliary variable is the exact L-infinity coefficient epigraph.
    U=sparse.hstack((sparse.eye(nu),sparse.csr_matrix((nu,1)),-np.ones((nu,1))),format='csr')
    V=sparse.hstack((-sparse.eye(nu),sparse.csr_matrix((nu,1)),-np.ones((nu,1))),format='csr')
    linear=sparse.vstack((U,V),format='csr')
    c=np.r_[np.zeros(nu),1.,options['stabilization']]
    lo=np.r_[-np.ones(nu),0.,0.];hi=np.r_[np.ones(nu),np.inf,1.]
    A,b,meta=conic.assemble(H,E,c,lo,hi,nu,linear,np.zeros(2*nu))
    N,II=fundamental(F);N0,II0=fundamental(material.unpack(reference_W))
    sparse.save_npz(out/(prefix+'-matrix.npz'),A,compressed=True)
    np.savez_compressed(out/(prefix+'-data.npz'),rhs=b,objective=c,lower=lo,upper=hi,
        Hbase=H,x=x,u=u,base_W=material.pack(F),reference_G=G0,reference=reference,
        base_material_coeff=base_controls,base_q=F.get('q',x),base_angle=F.get('a',u),
        base_J=F.get('J',np.broadcast_to(np.eye(2),(n,2,2))),
        linear_rows=meta['linear_rows'],peak_index=nu,reference_normal=N0,reference_second_form=II0)
    settings=clarabel.DefaultSettings();settings.verbose=False
    settings.max_iter=options['max_iter'];settings.time_limit=options['seconds']
    settings.tol_gap_abs=options['tolerance'];settings.tol_gap_rel=options['tolerance']
    settings.tol_feas=options['tolerance'];settings.max_threads=1
    cones=[clarabel.NonnegativeConeT(meta['linear_rows'])]
    cones.extend(clarabel.SecondOrderConeT(3) for _ in range(2*n))
    solver=clarabel.DefaultSolver(sparse.csc_matrix((nv,nv)),c,A,b,cones,settings)
    st=time.perf_counter_ns();answer=solver.solve();solve_ns=time.perf_counter_ns()-st
    z=np.asarray(answer.x,float);dual=np.asarray(answer.z,float);slack=np.asarray(answer.s,float)
    report=conic.audit(A,b,c,z,dual,slack,meta)
    report.update(status=str(answer.status),iterations=int(answer.iterations),
        solver_reported_seconds=float(answer.solve_time),solver_wall_ns=solve_ns,
        rows=A.shape[0],variables=nv,nnz=A.nnz,points=n,
        base_true_peak=float(np.max(abs(np.linalg.eigvalsh(H)))),
        numeric_gate=options['gate'],claim='finite affine material model only')
    payload=dict(primal=z,dual=dual,slack=slack,actual_slack=b-A@z,
        reference=reference,x=x,u=u)
    np.savez_compressed(out/(prefix+'-solution.npz'),**payload)
    accepted=False
    if report['available']:
        Hlin=H.copy()
        Hlin[:,0,0]+=E[0]@z;Hlin[:,0,1]+=E[1]@z
        Hlin[:,1,0]=Hlin[:,0,1];Hlin[:,1,1]+=E[2]@z
        eig=np.linalg.eigvalsh(Hlin)
        loads=conic.dual_covectors(dual,meta,L,material.tensor(F))
        Q=loads['metric_covector'];Q0=loads['reference_metric_covector']
        B,Bx,Bu,*_=layer.tensor_basis(x,u)
        P=2*Q@F['T'];gJ=np.einsum('nrk,nak->nra',P,F['T'])
        gq=np.einsum('nrk,nrak->na',P,F['acc'])
        grad=np.column_stack([B.T@gq[:,j]+Bx.T@gJ[:,0,j]+Bu.T@gJ[:,1,j] for j in (0,1)])
        grad*=np.array([1.,2*np.pi]);grad*=layer.box
        transported=np.r_[grad[:,0],grad[:,1]]
        raw_gradient=A[meta['linear_rows']:,:nu].T@dual[meta['linear_rows']:]
        pressure=2*np.einsum('nij,nij->n',Q,II)
        reference_pressure=2*np.einsum('nij,nij->n',Q0,II0)
        report.update(predicted_peak=float(z[nu]),actual_linear_spectral_peak=float(np.max(abs(eig))),
            full_spectral_violation=float(np.max(abs(eig))-z[nu]),
            maximum_material_transport_error=float(np.max(abs(transported-raw_gradient))),
            minimum_psd_dual_eigenvalue=float(loads['signed_rayleigh_eigenvalues'].min()),
            maximum_absolute_pressure=float(np.max(abs(pressure))),
            maximum_absolute_reference_pressure=float(np.max(abs(reference_pressure))),
            maximum_normalized_control=float(np.max(abs(z[:nu]))))
        payload.update(**loads,current_normal=N,current_second_form=II,current_pressure=pressure,
            reference_normal=N0,reference_second_form=II0,reference_pressure=reference_pressure,
            material_gradient=transported,predicted_H=Hlin,predicted_eigenvalues=eig)
        np.savez_compressed(out/(prefix+'-solution.npz'),**payload)
        defects=[report['maximum_stationarity'],report['maximum_primal_equation'],
            abs(report['signed_primal_dual_gap']),report['full_spectral_violation'],
            report['maximum_material_transport_error']]
        defects.extend(-report[k] for k in ('minimum_actual_linear_margin','minimum_actual_soc_margin',
            'minimum_solver_linear_margin','minimum_solver_soc_margin',
            'minimum_dual_linear_margin','minimum_dual_soc_margin'))
        report['maximum_numeric_defect']=float(max(defects))
        accepted=str(answer.status)=='Solved' and max(defects)<=options['gate']
    report['finite_numeric_gate_passed']=bool(accepted)
    report['total_model_wall_ns']=time.perf_counter_ns()-tick
    if not accepted:return None,report
    return np.stack((z[:layer.size],z[layer.size:nu]),axis=1),report
