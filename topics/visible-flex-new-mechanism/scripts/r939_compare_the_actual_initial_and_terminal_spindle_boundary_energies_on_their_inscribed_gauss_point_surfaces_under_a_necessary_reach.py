"""Conditional numerical surface-energy transfer on inscribed physical triangles without a new interior PDE solve."""
import json,sys,time
from pathlib import Path
import numpy as np
import r939_evaluate_the_full_spindle_family_with_all_saved_cap_height_bends_and_an_independent_nine_time_material_registration as physical
import r939_transfer_nine_annular_trial_fields_through_planar_and_exact_rim_ruled_triangles_using_the_required_focal_radius as comparison
from r939_compare_every_continuous_pair_of_rim_phases_by_weighted_ordered_fourier_eigenvalues_and_explicit_polygon_collar_errors import smooth_error

def eigen(L,U,weights):
    d=np.array(weights);s=d[[0,1,1,2,2,3,3,4,4]];i=np.flatnonzero(s)
    vals=lambda M:np.linalg.eigvalsh(s[i,None]*M[np.ix_(i,i)]*s[None,i])
    lo,up=vals(L),vals(U);err=smooth_error(.002,np.sqrt((1+1e-6)/(1-1e-6)),d)
    return (np.maximum(np.sqrt(np.maximum(lo,0))-err,0)**2/up).tolist()

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder,out=map(Path,sys.argv[2:4]);op=cfg['surface_transfer'];world=physical.Movie(cfg,folder);start=time.perf_counter();book=[]
    def emit(kind,**kw):
        v=dict(kind=kind,seconds=time.perf_counter()-start,**kw);book.append(v)
        (out/'summary.json').write_text(json.dumps(book,allow_nan=False))
        print('REGISTERED_TRIANGLE_TRANSFER',kind,json.dumps(v)[:4700],flush=True)
    for level in op['levels']:
        with np.load(folder/f'bounded-reference-{level}-mesh-0.npz') as z:
            raw={k:z[k] for k in ('x','u','triangle','gradient','barycentric','hard_trace','radial_grid')}
            f0={k:z[k] for k in ('X','N','T','G','primal','stream','flux')}
        with np.load(folder/f'eight-atlas-terminal-energy-{level}.npz') as z:
            f1={k:z[k] for k in ('X','N','T','G','primal','stream','flux')}
        cts=[0,0];cached={}
        def exact_at(t,x,u):
            key=(t,x.dtype.str,x.tobytes(),u.dtype.str,u.tobytes())
            if key not in cached:
                a=world.eval(t,x,u,True);cached[key]={k:a[k] for k in ('X','T','N')};cts[0]+=1;cts[1]+=len(u)
            return cached[key]
        for order in op['rim_gauss_orders']:
            test=[]
            for t,f in enumerate((f0,f1)):
                a,b,rep=comparison.run(raw,f,lambda x,u:exact_at(float(t),x,u),op['reach_lower'],order)
                test.append((a,b));emit('mesh',level=level,body=t,edge_order=order,old_bulk_vertices=len(f['X']),**rep)
                dat=dict(comparison_upper=a[0],comparison_lower=a[1])
                if b is not None:dat.update(transfer_upper=b[0],transfer_lower=b[1])
                np.savez_compressed(out/f'inscribed-{level}-{order}-{t}.npz',**dat)
            for label,sel in [('comparison',0),('reach_transfer',1)]:
                if any(k[sel] is None for k in test):continue
                U0,L0=test[0][sel];U1,L1=test[1][sel]
                rates=[dict(weights=d,initial_flux_moving_primal=eigen(L0,U1,d),moving_flux_initial_primal=eigen(L1,U0,d)) for d in op['weights']]
                emit('energies',level=level,edge_order=order,form=label,ordered_factors=rates)
        emit('layout_done',level=level,new_true_rim_calls=cts[0],new_true_rim_points=cts[1],new_interior_points=0,new_primal_or_stream_solves=0)
    emit('complete',reach_used_only_as_necessary=op['reach_lower'],outward_point_boxes=False,full_sphere_degree_certificate=False)
if __name__=='__main__':main()
