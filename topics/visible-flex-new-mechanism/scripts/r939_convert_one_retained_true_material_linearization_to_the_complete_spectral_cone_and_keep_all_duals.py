"""One NEW full-spectrum conic pilot on a retained actual material linearization.

No old surface, nonlinear material fit, graph, PDE, or old LP is recomputed.
Every original datum is restored by hash. All new matrices, partial solver
vectors, complete loads, and independent raw residuals remain in artifacts.
"""
import argparse,hashlib,json,time,traceback
from pathlib import Path
import numpy as np
from scipy import sparse
import clarabel
import r939_exact_finite_two_by_two_spectral_epigraph_and_complete_conic_dual_loads as conic
import r939_positive_cylindrical_material_maps_and_exact_spectral_chain_rules_on_any_retained_true_two_jet as material

def native(value):
    if isinstance(value,np.ndarray):return value.tolist()
    if isinstance(value,np.generic):return value.item()
    raise TypeError(type(value).__name__)
def emit(kind,value):
    print('FULL_SPECTRAL_SOC '+kind+' '+json.dumps(value,default=native,sort_keys=True),flush=True)
def rownorm(A):
    return float(np.max(np.asarray(np.abs(A).sum(axis=1)).ravel())) if A.shape[0] else 0.
def record(path):
    return dict(name=path.name,bytes=path.stat().st_size,
                sha256=hashlib.sha256(path.read_bytes()).hexdigest())
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--config',required=True)
    ap.add_argument('--input',required=True);ap.add_argument('--out',required=True)
    a=ap.parse_args();cfg=json.loads(Path(a.config).read_bytes())
    folder=Path(a.input);out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
    tick=time.perf_counter_ns()
    counts=dict(reused_actual_linearizations=1,new_full_spectral_conic_models=0,
        new_conic_solver_attempts=0,repeated_old_linear_programs=0,
        new_actual_geometric_points=0,new_nonlinear_material_trials=0)
    summary=dict(status='started',counts=counts,scope=cfg['scope'])
    try:
        inputs={}
        for item in cfg['restore'][0]['files']:
            f=folder/item['name'];actual=record(f)
            assert actual['bytes']==item['bytes'] and actual['sha256']==item['sha256'],f.name
            inputs[f.name]=actual
        d=dict(np.load(folder/cfg['model_data'],allow_pickle=False))
        ref=dict(np.load(folder/cfg['reference_data'],allow_pickle=False))
        old=sparse.load_npz(folder/cfg['model_matrix']).tocsr()
        x=d['x'];u=d['u'];n=len(x);c=d['objective'];nv=len(c);nu=nv-2;peak=nu
        b=d['rhs'];lo=d['lower'];hi=d['upper'];W=d['base_W'];G0=ref['G']
        assert len(b)==old.shape[0] and old.shape==(12*n+2*nu,nv)
        assert np.array_equal(x,ref['x']) and np.array_equal(u,ref['u'])
        reference=str(np.asarray(ref['reference']).item())
        assert reference==cfg['reference_hash']==str(np.asarray(d['reference']).item())
        assert material.digest((ref['x'],ref['u'],ref['W']))==reference
        assert int(d['frame'])==cfg['frame'] and int(d['stage'])==cfg['stage']
        F=material.unpack(W);I=material.gram(W);Li=np.linalg.inv(np.linalg.cholesky(G0))
        C=Li@I@Li.transpose(0,2,1)
        assert np.max(abs(material.gram(ref['W'])-G0))<2e-12
        ev,V=np.linalg.eigh(C)
        angles=np.arange(4)*np.pi/4
        fixed=np.broadcast_to(np.stack((np.cos(angles),np.sin(angles))),(n,2,4))
        rays=np.concatenate((V,fixed),axis=2)
        # Three actual old ray rows span Sym(2). Preserve their floating angles.
        selected=(2,3,4)
        B=np.array([[np.cos(angles[j-2])**2,
                     2*np.cos(angles[j-2])*np.sin(angles[j-2]),
                     np.sin(angles[j-2])**2] for j in selected])
        inv=np.linalg.inv(B)
        D=[old[2*j*n:(2*j+1)*n,:nu].tocsr() for j in selected]
        values=np.stack([1.-b[2*j*n:(2*j+1)*n] for j in selected])
        entries=inv@values
        E=[sum((D[j]*inv[k,j] for j in range(3)),
               sparse.csr_matrix((n,nu))).tocsr() for k in range(3)]
        H=np.empty_like(C);H[:,0,0]=entries[0]-1;H[:,0,1]=H[:,1,0]=entries[1]
        H[:,1,1]=entries[2]-1
        row_checks=[]
        for j in range(6):
            r=rays[:,:,j];weights=(r[:,0]**2,2*r[:,0]*r[:,1],r[:,1]**2)
            pred=sum((sparse.diags(weights[k])@E[k] for k in range(3)),
                     sparse.csr_matrix((n,nu))).tocsr()
            q=sum(weights[k]*entries[k] for k in range(3))
            pos=old[2*j*n:(2*j+1)*n];neg=old[(2*j+1)*n:(2*j+2)*n]
            row_checks.append(dict(ray=j,
                positive_coefficient_unitbox_error=rownorm(pred-pos[:,:nu]),
                negative_coefficient_unitbox_error=rownorm(-pred-neg[:,:nu]),
                positive_rhs_error=float(np.max(abs((1-q)-b[2*j*n:(2*j+1)*n]))),
                negative_rhs_error=float(np.max(abs((q-1)-b[(2*j+1)*n:(2*j+2)*n]))),
                peak_coefficient_error=float(max(np.max(abs(pos[:,peak].toarray()+1)),
                    np.max(abs(neg[:,peak].toarray()+1)))),
                stabilization_coefficient_error=float(max(rownorm(pos[:,peak+1:]),rownorm(neg[:,peak+1:])))))
        entry_error=float(np.max(abs(H+np.eye(2)-C)))
        rowmax=max([entry_error]+[v for r in row_checks for k,v in r.items() if k!='ray'])
        audit=dict(points=n,variables=nv,old_rows=old.shape[0],old_nnz=old.nnz,
            fixed_reference=reference,frame=int(d['frame']),stage=int(d['stage']),
            base_true_spectral_peak=float(np.max(abs(ev-1))),
            recovered_base_entry_error=entry_error,all_six_ray_audits=row_checks,
            maximum_reconstruction_error=rowmax,reconstruction_gate=cfg['reconstruction_gate'],
            input_files=inputs,source_model_has_already_accepted_material_layers=int(d['stage']))
        summary['reconstruction']=audit;emit('reconstruction',audit)
        if rowmax>cfg['reconstruction_gate']:
            raise ArithmeticError('Original actual six-ray reconstruction gate failed')
        Efull=[sparse.hstack((ek,sparse.csr_matrix((n,2))),format='csr') for ek in E]
        A,bnew,meta=conic.assemble(H,Efull,c,lo,hi,peak,old[12*n:],b[12*n:])
        counts['new_full_spectral_conic_models']+=1
        sparse.save_npz(out/'full-spectrum-conic-matrix.npz',A,compressed=True)
        for key,ek in zip(('00','01','11'),E):
            sparse.save_npz(out/('whitened-gram-derivative-'+key+'.npz'),ek,compressed=True)
        np.savez_compressed(out/'full-spectrum-conic-data.npz',rhs=bnew,objective=c,
            lower=lo,upper=hi,Hbase=H,x=x,u=u,reference=reference,
            old_linear_rows=meta['old_linear_rows'],linear_rows=meta['linear_rows'],
            peak_index=peak,base_W=W,reference_G=G0,
            base_q=d['base_q'],base_angle=d['base_angle'],base_J=d['base_J'],
            base_material_coeff=d['base_material_coeff'])
        summary['model']=dict(rows=A.shape[0],variables=nv,nnz=A.nnz,**meta)
        settings=clarabel.DefaultSettings()
        settings.verbose=False;settings.max_iter=cfg['max_iter']
        settings.time_limit=cfg['solver_seconds'];settings.tol_gap_abs=cfg['solver_tolerance']
        settings.tol_gap_rel=cfg['solver_tolerance'];settings.tol_feas=cfg['solver_tolerance']
        if hasattr(settings,'max_threads'):settings.max_threads=1
        cones=[clarabel.NonnegativeConeT(meta['linear_rows'])]
        cones.extend(clarabel.SecondOrderConeT(3) for _ in range(2*n))
        solver=clarabel.DefaultSolver(sparse.csc_matrix((nv,nv)),c,A,bnew,cones,settings)
        emit('assembled',dict(rows=A.shape[0],variables=nv,nnz=A.nnz,
            linear_rows=meta['linear_rows'],soc_count=2*n,
            solver_version=clarabel.__version__,solver_seconds=cfg['solver_seconds']))
        counts['new_conic_solver_attempts']+=1;solve_tick=time.perf_counter_ns()
        solution=solver.solve();solve_ns=time.perf_counter_ns()-solve_tick
        z=np.asarray(solution.x,float);y=np.asarray(solution.z,float);slack=np.asarray(solution.s,float)
        report=conic.audit(A,bnew,c,z,y,slack,meta)
        report.update(solver_status=str(solution.status),solver_wall_ns=solve_ns,
            solver_reported_seconds=float(solution.solve_time),solver_iterations=int(solution.iterations),
            numeric_gate=cfg['numeric_gate'])
        payload=dict(primal=z,dual=y,slack=slack,actual_slack=bnew-A@z,
            x=x,u=u,reference=reference)
        # Save raw results BEFORE any secondary load audit can fail.
        np.savez_compressed(out/'full-spectrum-conic-raw-solution.npz',**payload)
        if report['available']:
            Hlin=H.copy()
            Hlin[:,0,0]+=E[0]@z[:nu];Hlin[:,0,1]+=E[1]@z[:nu]
            Hlin[:,1,0]=Hlin[:,0,1];Hlin[:,1,1]+=E[2]@z[:nu]
            actual_eigs=np.linalg.eigvalsh(Hlin)
            report.update(predicted_peak=float(z[peak]),
                actual_full_linear_spectral_peak=float(np.max(abs(actual_eigs))),
                full_spectral_epigraph_violation=float(np.max(abs(actual_eigs))-z[peak]),
                maximum_control=float(np.max(abs(z[:nu]))),
                maximum_old_six_ray_inequality_violation=float(np.max(old@z-b)))
            loads=conic.dual_covectors(y,meta,Li,I)
            Q=loads['metric_covector'];Q0=loads['reference_metric_covector'];S=loads['whitened_metric_covector']
            normal=np.cross(F['T'][:,0],F['T'][:,1])
            normal/=np.linalg.norm(normal,axis=1)[:,None]
            II=-np.einsum('nk,nijk->nij',normal,F['acc'])
            pressure=2*np.einsum('nij,nij->n',Q,II)
            pressure0=2*np.einsum('nij,nij->n',Q0,ref['II'])
            op=cfg['material_layer']
            layer=material.Layer(op['knots'],op['angular'],op['entry_bound'])
            assert 2*layer.size==nu
            B0,Bx,Bu,*_=layer.tensor_basis(x,u)
            PT=2*Q@F['T']
            gJ=np.einsum('nrk,nak->nra',PT,F['T'])
            gq=np.einsum('nrk,nrak->na',PT,F['acc'])
            gphysical=np.column_stack([B0.T@gq[:,j]+Bx.T@gJ[:,0,j]+Bu.T@gJ[:,1,j] for j in (0,1)])
            gphysical*=np.array([1.,2*np.pi]);gphysical*=layer.box
            transported=np.r_[gphysical[:,0],gphysical[:,1]]
            from_cones=A[meta['linear_rows']:,:nu].T@y[meta['linear_rows']:]
            from_entries=E[0].T@S[:,0,0]+2*E[1].T@S[:,0,1]+E[2].T@S[:,1,1]
            report.update(
                maximum_geometric_covector_transport_error=float(np.max(abs(transported-from_cones))),
                maximum_entry_covector_transport_error=float(np.max(abs(from_entries-from_cones))),
                minimum_psd_dual_eigenvalue=float(loads['signed_rayleigh_eigenvalues'].min()),
                maximum_absolute_normal_pressure=float(np.max(abs(pressure))),
                maximum_absolute_reference_pressure=float(np.max(abs(pressure0))),
                reference_covector_convention='frozen dual-resolved contravariant Rayleigh directions at the base; not reoptimized coefficient sensitivity')
            payload.update(**loads,current_gram=I,reference_gram=G0,base_W=W,
                current_normal=normal,current_second_form=II,current_pressure=pressure,
                reference_normal=ref['N'],reference_second_form=ref['II'],reference_pressure=pressure0,
                material_control_gradient=transported,predicted_H=Hlin,
                predicted_eigenvalues=actual_eigs)
            np.savez_compressed(out/'full-spectrum-conic-complete-loads.npz',**payload)
            gate=cfg['numeric_gate']
            defects=[report['maximum_stationarity'],report['maximum_primal_equation'],
                abs(report['signed_primal_dual_gap']),report['full_spectral_epigraph_violation'],
                report['maximum_old_six_ray_inequality_violation'],
                report['maximum_geometric_covector_transport_error'],
                report['maximum_entry_covector_transport_error']]
            defects.extend(-report[k] for k in (
                'minimum_actual_linear_margin','minimum_actual_soc_margin',
                'minimum_solver_linear_margin','minimum_solver_soc_margin',
                'minimum_dual_linear_margin','minimum_dual_soc_margin'))
            report['maximum_numeric_defect']=float(max(defects))
            report['finite_linear_numeric_gate_passed']=bool(str(solution.status)=='Solved' and max(defects)<=gate)
        else:report['finite_linear_numeric_gate_passed']=False
        summary['solver']=report;summary['status']='complete'
        summary['claim']='one finite affine full-spectrum conic solve only; no accepted nonlinear field and no continuous certificate'
        emit('solver',report)
    except Exception as exc:
        summary.update(status='failed',error=repr(exc),traceback=traceback.format_exc())
        emit('failure',dict(error=repr(exc),traceback=summary['traceback']))
    finally:
        summary['wall_ns']=time.perf_counter_ns()-tick
        summary['files']=[record(f) for f in sorted(out.iterdir()) if f.is_file() and f.name!='summary.json']
        (out/'summary.json').write_text(json.dumps(summary,default=native,sort_keys=True,indent=2)+'\n')
        emit('complete',summary)
    return 0 if summary['status']=='complete' else 1

if __name__=='__main__':raise SystemExit(main())
