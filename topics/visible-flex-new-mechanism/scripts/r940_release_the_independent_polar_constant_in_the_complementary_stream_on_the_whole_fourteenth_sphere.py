"""Release the independent polar stream constant in the already solved whole-sphere flux comparison."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from joined_material import member
from saved_disk_fluxes import assemble, solve


def gradient(B,F,x):
    return np.einsum('nki,nk->ni',B,x[F]-x[F][:,:1])


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    for grid in range(2):
        with np.load(member(root,cfg['physical_member'].format(grid=grid))) as f:
            z={k:f[k] for k in ('V','F','u','s')}
        with np.load(member(root,f'whole-sphere-degree-one-and-waist-constant-streams-{grid}.npz')) as f:
            chi=f['stream_function'];theta=f['theta_correction']
        parent=json.loads(member(root,f'whole-sphere-complementary-fluxes-{grid}.json').read_text())
        c,v,angle,m=assemble(z,cfg['rows'][grid],cfg['extent'],cfg['aliases'][grid])
        B,F,A,unit=c['B'],c['F'],c['A'],c['unit']
        n=len(v);assert len(theta)==len(chi)==n
        q=gradient(B,F,chi);mid=.5*(c['hi']+c['lo'])
        def diagnostics(G):
            lo,hi=(np.sum((a[:,None]*unit-G)**2,axis=1) for a in (c['lo'],c['hi']))
            return (np.sqrt(A@np.maximum(lo,hi)+m['tail_l2']**2),
                    np.sqrt(A@np.sum((mid[:,None]*unit-G)**2,axis=1)+m['tail_l2']**2))
        checked=diagnostics(q)
        if abs(checked[0]-parent['stream_norm_endpoint_majorant'])>5e-13:
            raise ArithmeticError('the restored stream is registered to a different base')
        locked=np.r_[m['waist']['outer'],m['pole']['outer']]
        values=np.zeros(n);values[m['pole']['outer']]=1.
        values_r=v[m['pole']['outer']]
        if np.max(values_r)-np.min(values_r)>1e-14:
            raise ArithmeticError('end levels are not uniform')
        # The difference of the zero/zero and zero/free minimizers is harmonic with
        # constant Dirichlet data at the tail. Only that one independent bridge is new.
        local=A[:,None,None]*np.einsum('nki,nji->nkj',B,B)
        K=coo_matrix((local.ravel(),(np.repeat(F,3,axis=1).ravel(),np.tile(F,(1,3)).ravel())),shape=(n,n)).tocsc()
        del local
        correction,lin=solve(K,-K@values,locked)
        h=values+correction
        dh=gradient(B,F,h);before=mid[:,None]*unit-q
        energy=A@np.sum(dh*dh,axis=1)
        best=(A@np.sum(before*dh,axis=1))/energy
        improved=q+best*dh
        upper,midnorm=diagnostics(improved)
        if midnorm>checked[1]+1e-12:
            raise ArithmeticError('released stream constant failed variational monotonicity')
        # Keep the old source-dual error. Its magnitude is independent of the stream gauge.
        b=parent['optimal_near_critical_cut']
        report=dict(grid=grid,points=n,original_stream_upper=checked[0],original_stream_mid=checked[1],
                    boundary_bridge_energy=energy,canonical_tail_stream_constant=best,
                    new_stream_upper=upper,new_stream_mid=midnorm,intercept=upper+b[-1],
                    dirichlet_poincare_coefficient=parent['coefficient_of_dirichlet_Poincare_constant'],
                    green_gradient_error_upper=parent['same_model_green_gradient_error_upper'],
                    bridge_equation_residual=lin,
                    scope='same floating mixed-surface estimates with one admissible new tail constant',
                    repeated_flux_solves=0,new_harmonic_scalar_bridges=1)
        print('ACTUAL_FREE_POLAR_CONSTANT',json.dumps(report),flush=True)
        (out/f'whole-stream-with-free-polar-constant-{grid}.json').write_text(json.dumps(report,indent=2))
        np.savez_compressed(out/f'whole-stream-with-free-polar-constant-{grid}.npz',
                            complete_stream=chi+best*h,unit_boundary_bridge=h,free_constant=best)


if __name__=='__main__':
    main()
