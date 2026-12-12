"""Continue only unresolved space-time addresses of the two-step normal-field sphere."""
from pathlib import Path
import json,sys
import numpy as np
from flint import arb,ctx
import r940_close_retained_nine_profile_spherical_contact_cells_with_the_exact_temporal_bernstein_field as residual

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    ctx.prec=192
    get=lambda f:np.load(next(root.rglob(f)))
    state=get('actual-physical-sphere-after-material-loop-circulation-and-initial-tensor-steps.npz')
    frozen=get('frozen-full-tensor-parallel-physical-and-material-movie.npz')
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    ep=json.loads(next(root.rglob('changed-normal-world-signed-endpoints.json')).read_text())
    data=get(cfg['start_member']);dy=residual.dy
    # A directed binary lower endpoint can safely be reused with all cells cleared at the original (larger) radius.
    R=dy(float(ep['radius_lower']));assert R>dy(float(ep['diameter_upper'][0]))/10
    P=state['physical'];assert np.array_equal(P[0],frozen['physical'][0]) and np.array_equal(state['original'],frozen['physical'])
    S=residual.mass.build_samples(frozen['axes'],np.vstack((P,old['coeff'][[0]])));F=np.moveaxis(S[:,:,:len(P)],2,0)
    F=np.concatenate((F,np.zeros((4,)+F.shape[1:])))
    (A0,M0),_,_=residual.nine.initial.price.true_moments(S[:,:,-1]);ref=M0*M0-4*arb.pi()*A0
    base=dy(float(bal['offset']))+dy(float(frozen['offset']))+M0/(4*arb.pi())
    residual.refine(F,R,base,ref,data,cfg,out,'actual-normal-world-refined-contact-addresses.npz','actual-normal-world-refined-radii.json')
if __name__=='__main__':main()
