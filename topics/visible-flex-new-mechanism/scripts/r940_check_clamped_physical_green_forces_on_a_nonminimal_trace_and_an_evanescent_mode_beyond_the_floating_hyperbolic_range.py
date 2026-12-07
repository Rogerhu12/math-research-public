"""Audit only two manufactured clamped fields, including an evanescent mode with nT > 1000."""
import importlib,json,sys,time
from pathlib import Path
import numpy as np
mod=importlib.import_module('r940_clamp_arbitrary_nonminimal_periodic_physical_receiver_two_jets_by_two_stable_harmonic_green_moments_per_mode')

def cylinder(s):
    return np.ones_like(s),np.zeros_like(s)

def data(s,u):
    # A true nonzero endpoint force in z plus independent harmonic modes.
    s=np.asarray(s)[:,None];u=np.asarray(u)[None,:];n=128;L=8.
    e=np.exp(1j*u);P=np.exp(1j*n*u)*np.exp(-n*s);Q=np.exp(-1j*n*u)*np.exp(-n*(L-s))
    def xyz(h,z):return np.stack((h.real,h.imag,np.broadcast_to(z,h.shape)),axis=-1)
    C=np.exp(-s)*e;D=.07*np.exp(s-L)*np.conj(e)
    P=.00001*P;Q=.000015*Q
    X=C+D+P+Q;v=-C+D+n*(-P+Q);a=C+D+n*n*(P+Q)
    w=1j*(C-D+n*(P-Q));b=1j*(-C-D-n*n*(P+Q));h=-C-D-n*n*(P+Q)
    return np.stack((xyz(X,s*s+.03*s),xyz(v,2*s+.03),xyz(w,0*s),xyz(a,2.+0*s),xyz(b,0*s),xyz(h,0*s)))

def main(path):
    t=time.perf_counter();u=2*np.pi*np.arange(512)/512
    s=np.array([0.,.0003,.013,.57,2.33,6.99,7.981,8.])
    out=data(np.array([0.,8.]),u)
    X,a=mod.solve(cylinder,8.,out[:,0],out[:,1],s,u[::7]+.013,
                  max_mode=128,order=12)
    ref=data(s,u[::7]+.013)
    errors=np.max(np.linalg.norm(X-ref,axis=-1),axis=(1,2))
    assert np.all(np.isfinite(X)) and np.max(errors)<3.e-9,errors
    j=dict(peak_by_trace=errors.tolist(),nT=128*8,highest_mode=128,native=512,
           interpolation_points=len(s)*len(u[::7]),absolute_endpoint_mode_error=float(a['six_trace_errors_by_mode'].max()),
           maximum_force_matrix_condition=float(a['mode_gram_conditions'].max()),radial_stations=len(a['arclength_grid']),
           seconds=time.perf_counter()-t,scope='Manufactured closed-form compatibility test only; no physical receiving cap is being priced.')
    path.mkdir(exist_ok=True);(path/'summary.json').write_text(json.dumps(j,indent=2)+'\n')
    np.savez_compressed(path/'nonminimal-and-evanescent-audit.npz',s=s,u=u[::7]+.013,actual=X,reference=ref)
    print('ARBITRARY_TWO_JET_AUDIT',json.dumps(j),flush=True)
if __name__=='__main__':main(Path(sys.argv[3]))
