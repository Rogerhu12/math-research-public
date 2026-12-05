"""Exact active Lorentz cones for the SAME retained finite material problems.

This continuation restores the last solved index set and its pending new cones.
No previously solved reduced system is repeated. All original linear constraints remain. Missing three-row SOCs are inserted
only after their original slack is checked. Raw reduced vectors and row maps
are saved; full duals are zero extensions and omitted slacks equal b-Ax.
The original full 2e-8 numerical gates and Solved status remain mandatory.
"""
import argparse,hashlib,json,time,traceback
from pathlib import Path
import numpy as np
from scipy import sparse
import clarabel
import r939_exact_finite_two_by_two_spectral_epigraph_and_complete_conic_dual_loads as conic
import r939_positive_cylindrical_material_maps_and_exact_spectral_chain_rules_on_any_retained_true_two_jet as material

def native(x):
    if isinstance(x,np.ndarray):return x.tolist()
    if isinstance(x,np.generic):return x.item()
    raise TypeError(type(x).__name__)
def emit(kind,value):
    print('CONTINUED_ACTIVE_MATERIAL_CONES '+kind+' '+json.dumps(value,default=native,sort_keys=True),flush=True)
def record(path):
    return dict(name=path.name,bytes=path.stat().st_size,
                sha256=hashlib.sha256(path.read_bytes()).hexdigest())
def fundamental(F):
    N=np.cross(F['T'][:,0],F['T'][:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    return N,-np.einsum('nk,nijk->nij',N,F['acc'])


def raw_defect(report):
    if not report['available']:return float('inf')
    keys=('minimum_actual_linear_margin','minimum_actual_soc_margin',
          'minimum_solver_linear_margin','minimum_solver_soc_margin',
          'minimum_dual_linear_margin','minimum_dual_soc_margin')
    return max(report['maximum_stationarity'],report['maximum_primal_equation'],
               abs(report['signed_primal_dual_gap']),*(-report[k] for k in keys))

def exchange(A,b,c,meta,seed,cfg,out,prefix,counts):
    """Exact SOC subsets; zero dual extension; every original row is checked."""
    ml=int(meta['linear_rows']);nc=2*int(meta['points']);nv=len(c)
    z0=np.asarray(seed['primal'],float);y0=np.asarray(seed['dual'],float)
    assert z0.shape==(nv,) and y0.shape==(A.shape[0],)
    margin0=conic.cone_margins(b-A@z0,ml)[1]
    weight=np.linalg.norm(y0[ml:].reshape(nc,3),axis=1)
    opt=cfg['active_cones'];mask=(margin0<=opt['initial_margin'])|(weight>=opt['dual_norm'])
    mask[np.argsort(weight)[-min(nc,opt['minimum_cones']):]]=True
    if cfg.get('_current_resume_mask'):
        r=dict(np.load(cfg['_current_resume_mask'],allow_pickle=False))
        previous=np.asarray(r['selected_soc_indices'],int)
        pending=np.asarray(r['added_soc_indices'],int)
        assert len(pending)>0 and not np.intersect1d(previous,pending).size
        mask[:]=False;mask[np.r_[previous,pending]]=True
        counts['previous_selected_cones_restored']+=len(previous)
        counts['previous_pending_cones_added']+=len(pending)
    records=[];wall=0;reported=0.
    for iteration in range(opt['maximum_rounds']):
        ids=np.flatnonzero(mask)
        rows=np.r_[np.arange(ml),ml+(3*ids[:,None]+np.arange(3)).ravel()]
        Ar=A[rows,:].tocsc();br=b[rows]
        cones=[clarabel.NonnegativeConeT(ml)]
        cones.extend(clarabel.SecondOrderConeT(3) for _ in ids)
        settings=clarabel.DefaultSettings()
        for name,value in cfg['solver_settings'].items():setattr(settings,name,value)
        counts['reduced_conic_matrices_formed']+=1
        solver=clarabel.DefaultSolver(sparse.csc_matrix((nv,nv)),c,Ar,br,cones,settings)
        counts['new_reduced_conic_solves']+=1
        st=time.perf_counter_ns();ans=solver.solve();dt=time.perf_counter_ns()-st
        wall+=dt;reported+=float(ans.solve_time)
        z=np.asarray(ans.x,float);yr=np.asarray(ans.z,float);sr=np.asarray(ans.s,float)
        dual=np.zeros(A.shape[0]);dual[rows]=yr
        actual=b-A@z
        # This is the mathematically defined primal extension, never clipping.
        slack=actual.copy();slack[rows]=sr
        audit=conic.audit(A,b,c,z,dual,slack,meta)
        counts['full_original_kkt_checks']+=1
        margin=conic.cone_margins(actual,ml)[1]
        missing=np.flatnonzero((~mask)&(margin<-opt['cut_violation']))
        if len(missing):
            added=missing[np.argsort(margin[missing])[:opt['batch_size']]]
        else:added=np.empty(0,dtype=int)
        passed=str(ans.status)=='Solved' and raw_defect(audit)<=cfg['numeric_gate']
        row=dict(round=iteration,status=str(ans.status),iterations=int(ans.iterations),
            retained_soc_count=int(len(ids)),original_soc_count=nc,reduced_rows=len(rows),
            original_rows=A.shape[0],maximum_full_numeric_defect=raw_defect(audit),
            minimum_full_actual_soc_margin=float(margin.min()),
            missing_violated_cones=int(len(missing)),added_cones=int(len(added)),
            original_raw_gate_passed=bool(passed),solver_wall_ns=dt,
            solver_reported_seconds=float(ans.solve_time))
        rawfile=out/(prefix+'-continued-active-round-'+str(iteration)+'.npz')
        np.savez_compressed(rawfile,primal=z,reduced_dual=yr,reduced_slack=sr,
            original_row_indices=rows,selected_soc_indices=ids,added_soc_indices=added,
            original_actual_slack=actual)
        records.append(row);emit('ACTIVE_ROUND',dict(prefix=prefix,**row))
        if passed:break
        if not len(added):
            row['stopped_without_retry']='No omitted cone violates the fixed cut threshold; numerical gate still fails.'
            break
        if iteration+1<opt['maximum_rounds']:
            mask[added]=True;counts['new_cuts_added']+=int(len(added))
    return ans,z,dual,slack,wall,reported,records


def refine(item,cfg,folder,out,counts):
    tick=time.perf_counter_ns();prefix=item['prefix']
    A=sparse.load_npz(folder/(prefix+'-matrix.npz')).tocsc()
    d=dict(np.load(folder/(prefix+'-data.npz'),allow_pickle=False))
    x=d['x'];u=d['u'];n=len(x);b=d['rhs'];c=d['objective'];nv=len(c)
    ml=int(d['linear_rows']);peak=int(d['peak_index']);nu=nv-2
    assert peak==nu and A.shape==(ml+6*n,nv)
    assert str(np.asarray(d['reference']).item())==cfg['reference_hash']
    H=d['Hbase'];F=material.unpack(d['base_W'])
    G0=d['reference_G'];I=material.tensor(F)
    L=np.linalg.inv(np.linalg.cholesky(G0))
    base_defect=float(np.max(abs(H-(L@I@L.transpose(0,2,1)-np.eye(2)))))
    assert base_defect<=cfg['reconstruction_gate']
    # Recover entries from retained affine cone rows, without new derivatives.
    R=A[ml:].tocsr();j=np.arange(n)*6
    Et=(R[j+3]-R[j])*.5;Ed=-R[j+1];E01=-R[j+2]
    E=(Et+Ed,E01,Et-Ed)
    repeated_rows=max(float(abs(R[j+1]-R[j+4]).max()),
                      float(abs(R[j+2]-R[j+5]).max()))
    assert repeated_rows<=cfg['reconstruction_gate']
    meta=dict(points=n,variables=nv,linear_rows=ml,peak_index=peak,soc_count=2*n)
    seed=dict(np.load(folder/item['seed_file'],allow_pickle=False))
    counts['retained_seed_vectors_read']+=1
    cfg['_current_resume_mask']=str(folder/item['resume_mask_file'])
    ans,z,dual,slack,solve_ns,solver_reported,rounds=exchange(
        A,b,c,meta,seed,cfg,out,prefix,counts)
    payload=dict(primal=z,dual=dual,slack=slack,actual_slack=b-A@z,
        x=x,u=u,reference=d['reference'],base_material_coeff=d['base_material_coeff'])
    result=out/(prefix+'-continued-active-cone-solution.npz')
    np.savez_compressed(result,**payload)
    report=conic.audit(A,b,c,z,dual,slack,meta)
    report.update(time_index=item['time_index'],time=item['time'],stage=item['stage'],
        prefix=prefix,status=str(ans.status),iterations=int(ans.iterations),
        solver_wall_ns=solve_ns,solver_reported_seconds=solver_reported,active_rounds=rounds,
        rows=A.shape[0],variables=nv,nnz=A.nnz,points=n,
        old_status=item['old_report']['status'],
        old_maximum_numeric_defect=item['old_report']['maximum_numeric_defect'],
        unchanged_numeric_gate=cfg['numeric_gate'],base_reconstruction_defect=base_defect,
        repeated_row_defect=repeated_rows,claim='same complete finite affine problem via exact Lorentz subsets and full zero-extended KKT')
    accepted=False
    if report['available']:
        Hlin=H.copy()
        Hlin[:,0,0]+=E[0]@z;Hlin[:,0,1]+=E[1]@z
        Hlin[:,1,0]=Hlin[:,0,1];Hlin[:,1,1]+=E[2]@z
        eig=np.linalg.eigvalsh(Hlin)
        loads=conic.dual_covectors(dual,meta,L,I)
        Q=loads['metric_covector'];Q0=loads['reference_metric_covector']
        op=cfg['material_layer'];layer=material.Layer(op['knots'],op['angular'],op['entry_bound'])
        assert nu==2*layer.size and np.count_nonzero(layer.c)==0
        B,Bx,Bu,*_=layer.tensor_basis(x,u)
        P=2*Q@F['T'];gJ=np.einsum('nrk,nak->nra',P,F['T'])
        gq=np.einsum('nrk,nrak->na',P,F['acc'])
        grad=np.column_stack([B.T@gq[:,k]+Bx.T@gJ[:,0,k]+Bu.T@gJ[:,1,k] for k in (0,1)])
        grad*=np.array([1.,2*np.pi]);grad*=layer.box
        transported=np.r_[grad[:,0],grad[:,1]]
        direct=A[ml:,:nu].T@dual[ml:]
        N,II=fundamental(F);N0=d['reference_normal'];II0=d['reference_second_form']
        pressure=2*np.einsum('nij,nij->n',Q,II)
        pressure0=2*np.einsum('nij,nij->n',Q0,II0)
        Rp=loads['lower_psd_covector'];Rm=loads['upper_psd_covector']
        Q0psd=-(1+z[peak])*(L.transpose(0,2,1)@Rm@L)+(1-z[peak])*(L.transpose(0,2,1)@Rp@L)
        report.update(base_true_peak=float(np.max(abs(np.linalg.eigvalsh(H)))),
            predicted_peak=float(z[peak]),actual_linear_spectral_peak=float(np.max(abs(eig))),
            full_spectral_violation=float(np.max(abs(eig))-z[peak]),
            maximum_material_transport_error=float(np.max(abs(transported-direct))),
            minimum_psd_dual_eigenvalue=float(loads['signed_rayleigh_eigenvalues'].min()),
            maximum_absolute_pressure=float(np.max(abs(pressure))),
            maximum_absolute_reference_pressure=float(np.max(abs(pressure0))),
            maximum_normalized_control=float(np.max(abs(z[:nu]))))
        payload.update(**loads,current_normal=N,current_second_form=II,current_pressure=pressure,
            reference_normal=N0,reference_second_form=II0,reference_pressure=pressure0,
            psd_parameter_reference_covector=Q0psd,material_gradient=transported,
            predicted_H=Hlin,predicted_eigenvalues=eig,
            direction=np.stack((z[:layer.size],z[layer.size:nu]),axis=1))
        np.savez_compressed(result,**payload)
        defects=[report['maximum_stationarity'],report['maximum_primal_equation'],
            abs(report['signed_primal_dual_gap']),report['full_spectral_violation'],
            report['maximum_material_transport_error']]
        defects.extend(-report[k] for k in ('minimum_actual_linear_margin','minimum_actual_soc_margin',
            'minimum_solver_linear_margin','minimum_solver_soc_margin',
            'minimum_dual_linear_margin','minimum_dual_soc_margin'))
        report['maximum_numeric_defect']=float(max(defects))
        accepted=str(ans.status)=='Solved' and max(defects)<=cfg['numeric_gate']
    report['finite_numeric_gate_passed']=bool(accepted)
    report['total_wall_ns']=time.perf_counter_ns()-tick
    counts['retained_linearizations_read']+=1
    counts['directions_passing_original_gate']+=int(accepted)
    emit('MODEL',report)
    return report

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--config',required=True)
    ap.add_argument('--input',required=True);ap.add_argument('--out',required=True)
    a=ap.parse_args();cfg=json.loads(Path(a.config).read_bytes())
    folder=Path(a.input);out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
    tick=time.perf_counter_ns()
    counts=dict(retained_linearizations_read=0,new_reduced_conic_solves=0,reduced_conic_matrices_formed=0,
        full_original_kkt_checks=0,new_cuts_added=0,retained_seed_vectors_read=0,
        previous_selected_cones_restored=0,previous_pending_cones_added=0,
        directions_passing_original_gate=0,new_model_assemblies=0,
        new_actual_geometric_points=0,new_nonlinear_material_trials=0,
        original_gate_relaxations=0)
    summary=dict(status='started',scope=cfg['scope'],counts=counts,models=[],
        solver_settings=cfg['solver_settings'],unchanged_numeric_gate=cfg['numeric_gate'])
    try:
        for archive in cfg['restore']:
            for row in archive['files']:
                got=record(folder/row['name'])
                assert got['bytes']==row['bytes'] and got['sha256']==row['sha256'],row['name']
        for item in cfg['models']:
            assert not item['old_report']['finite_numeric_gate_passed']
            summary['models'].append(refine(item,cfg,folder,out,counts))
        summary['status']='completed-original-full-model-active-cone-solve-only'
    except Exception as exc:
        summary.update(status='exception',error=repr(exc),traceback=traceback.format_exc())
        emit('EXCEPTION',dict(error=repr(exc),traceback=summary['traceback']))
    finally:
        summary['scientific_wall_ns']=time.perf_counter_ns()-tick
        summary['files']=[record(p) for p in sorted(out.glob('*.npz'))]
        raw=json.dumps(summary,default=native,sort_keys=True,indent=2)+'\n'
        (out/'summary.json').write_text(raw)
        emit('COMPLETE',summary)
    if summary['status']=='exception':raise SystemExit(1)
if __name__=='__main__':main()
