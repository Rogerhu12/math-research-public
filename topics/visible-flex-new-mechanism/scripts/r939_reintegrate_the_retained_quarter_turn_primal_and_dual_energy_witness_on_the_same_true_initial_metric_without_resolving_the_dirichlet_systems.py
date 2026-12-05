"""Integrate one saved primal/dual rotational witness without solving any system again."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
import r939_compare_true_initial_annular_dirichlet_energies_under_the_simultaneous_hard_circle_rotations_forced_by_two_spatial_mirrors as core
PER=2*np.pi

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    op=cfg['fixed_energy_witness'];start=time.perf_counter_ns();book={'rows':[]}
    counters=dict(new_actual_initial_first_jet_calls=0,new_actual_initial_points=0,
                  new_primal_systems=0,new_dual_systems=0,new_physical_steps=0,new_area_roots=0)
    def emit(tag,row):
        book['rows'].append(dict(kind=tag,**row));raw=json.dumps(book,default=core.convert,allow_nan=False)
        (out/'summary.tmp').write_text(raw+'\n');(out/'summary.tmp').replace(out/'summary.json')
        print('FIXED_ROTATION_ENERGY',tag,json.dumps(row,default=core.convert,allow_nan=False),flush=True)
    surface,definition=core.restore_initial(cfg,folder)
    if definition['shape_hash']!=op['shape_hash'] or definition['material_hash']!=op['material_hash']:
        raise ArithmeticError('Actual initial geometry changed')
    with np.load(folder/op['witness_name']) as z:
        tri=z['triangles'];grad=z['element_gradients'];area=z['element_area'];oldA=z['quadrature_mean_conductivity']
        potential=z['primal_potential'];stream=z['dual_stream'];c=float(z['dual_constant_flux']);coef=z['coefficient']
        radial=z['radial_nodes'];na=int(z['angular_count']);old_upper=float(z['quadrature_primal_energy'])
        old_lower=float(z['quadrature_dual_energy'])
    with np.load(folder/op['boundary_name']) as z:
        base=z['base_values'];nb=int(z['base_angles'])
    coarse=base@coef
    shift=op['rotation_base_cells'];rot=np.r_[np.roll(coarse[:nb],shift),np.roll(coarse[nb:],shift)]
    original_boundary=core.prolong_boundary(coarse[:,None],nb,na)[:,0]
    rotated_boundary=core.prolong_boundary(rot[:,None],nb,na)[:,0]
    bn=np.r_[np.arange(na),len(potential)-na+np.arange(na)]
    reset_error=float(np.max(abs(potential[bn]-original_boundary)));potential[bn]=original_boundary
    pu=np.einsum('ni,nij->nj',potential[tri],grad)
    sg=np.einsum('ni,nij->nj',stream[tri],grad)
    flux=np.column_stack((sg[:,1]+c,-sg[:,0]))
    boundary=0.;hu=PER/na
    for edge,sign in ((0,-1),(1,1)):
        f=rotated_boundary[edge*na:(edge+1)*na]
        psi=stream[:na] if edge==0 else stream[-na:]
        boundary+=sign*float(np.sum((f+np.roll(f,-1))/2*(np.roll(psi,-1)-psi+c*hu)))
    def energy(A):
        upper=float(np.sum(area*np.einsum('ni,nij,nj->n',pu,A,pu)))
        inverse=np.stack((A[:,1,1],-A[:,0,1],-A[:,1,0],A[:,0,0]),axis=1).reshape(-1,2,2)
        cost=float(np.sum(area*np.einsum('ni,nij,nj->n',flux,inverse,flux)))
        return upper,2*boundary-cost,cost
    replay=energy(oldA)
    if max(abs(replay[0]-old_upper),abs(replay[1]-old_lower))>5e-10:
        raise ArithmeticError('Saved fixed witness does not reconstruct its energies')
    emit('restored',dict(definition=definition,triangles=len(tri),nodes=len(potential),
         reset_boundary_roundoff=reset_error,dual_boundary_pairing=boundary,
         saved_upper=old_upper,saved_lower=old_lower,reconstructed=replay))
    X=radial[tri//na];U=(tri%na)*hu
    seam=U.max(axis=1)-U.min(axis=1)>np.pi
    U[seam]=np.where(U[seam]<np.pi,U[seam]+PER,U[seam])
    previous=replay
    for order in op['duffy_orders']:
        q,w=leggauss(order);q=(q+1)/2;w=w/2
        r,s=np.meshgrid(q,q,indexing='ij');wr,ws=np.meshgrid(w,w,indexing='ij')
        bary=np.column_stack(((1-r).ravel(),(r*(1-s)).ravel(),(r*s).ravel()))
        weights=(2*r*wr*ws).ravel()
        if abs(weights.sum()-1)>2e-14:raise ArithmeticError('Triangle rule mass differs')
        xx=(X@bary.T).ravel();uu=(U@bary.T).ravel();A=np.empty((len(xx),2,2))
        sub=out/f'actual-initial-rule-{order}';sub.mkdir()
        files=[]
        for k in range(0,len(xx),8192):
            sl=slice(k,min(k+8192,len(xx)))
            F=surface.eval(xx[sl],uu[sl],False);T=F['frame'];G=T@T.transpose(0,2,1)
            det=np.linalg.det(G)
            if det.min()<=0:raise ArithmeticError('Actual fixed metric loses positivity')
            A[sl]=np.sqrt(det)[:,None,None]*np.linalg.inv(G)
            p=sub/f'points-{k:08d}.npz'
            np.savez_compressed(p,x=xx[sl],u=uu[sl],X=F['X'],T=T,I=G,conductivity=A[sl])
            files.append(dict(name=str(p.relative_to(out)),bytes=p.stat().st_size,
                              sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
            counters['new_actual_initial_first_jet_calls']+=1;counters['new_actual_initial_points']+=len(xx[sl])
        means=np.einsum('nqij,q->nij',A.reshape(len(tri),len(weights),2,2),weights)
        up,lo,cost=energy(means);ratio=lo/up
        np.savez_compressed(out/f'fixed-integrals-rule-{order}.npz',mean_conductivity=means,primal_gradient=pu,
             dual_flux=flux,element_area=area,quadrature_upper=up,quadrature_lower=lo,
             exact_boundary_coarse_definition=base,witness_coefficient=coef,rotation=shift,
             boundary_pairing=boundary,triangles=tri,radial_nodes=radial,angular_count=na,
             primal_potential=potential,dual_stream=stream,dual_constant_flux=c)
        eps=op['requested_metric_error'];C=(1+eps)/(1-eps)
        row=dict(order=order,points=len(xx),upper=up,lower=lo,dual_bulk=cost,ratio=ratio,
             change_from_previous=[up-previous[0],lo-previous[1]],
             change_from_original=[up-replay[0],lo-replay[1]],
             conditional_fixed_reference_epsilon=(ratio-1)/(ratio+1),
             conditional_free_reference_epsilon=(np.sqrt(ratio)-1)/(np.sqrt(ratio)+1),
             available_total_directed_integral_error_for_fixed_epsilon=lo-C*up,
             available_total_directed_integral_error_for_free_epsilon=lo-C*C*up,
             quadrature_is_directed=False,exact_continuous_exclusion=False,
             retained_source_files=len(files),retained_source_bytes=sum(f['bytes'] for f in files))
        (sub/'manifest.json').write_text(json.dumps(files,indent=2)+'\n')
        emit('integral',row);previous=(up,lo,cost)
    emit('complete',dict(counts=counters,scientific_wall_ns=time.perf_counter_ns()-start,
         physical_and_material_definition_unchanged=True,all_previous_solutions_restored=True,
         pending='Directed integration enclosures of these same fixed primal and dual functions.',
         output_files=[dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
                       for p in sorted(out.glob('*.npz'))]))
if __name__=='__main__':main()
