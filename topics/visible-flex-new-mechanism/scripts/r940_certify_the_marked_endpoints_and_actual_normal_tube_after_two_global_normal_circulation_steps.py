"""Price the actual changed terminal marks and cover its own time-dependent physical field."""
from pathlib import Path
import json,sys
import numpy as np
from flint import arb,ctx
import r940_certify_the_complete_normal_tube_of_the_nine_profile_hersch_world_with_exact_degree_eight_time_controls as tube
import r940_certify_the_positive_common_parallel_of_the_changed_full_tensor_sphere_at_all_material_and_physical_times as parent
dy=tube.dy

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True);ctx.prec=192
    def get(pattern):return np.load(next(root.rglob(pattern)))
    original=get('actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz')
    updated=get('actual-physical-sphere-after-material-loop-circulation-and-initial-tensor-steps.npz')
    frozen=get('frozen-full-tensor-parallel-physical-and-material-movie.npz')
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    ep=json.loads((root/'original-six-step-geometry'/'directed-two-ends-and-the-positive-polynomial-material-map.json').read_text())
    P=updated['physical'];axes=original['axes']
    assert np.array_equal(frozen['physical'],updated['original']) and np.array_equal(frozen['axes'],axes)
    assert np.array_equal(P[0],frozen['physical'][0]) and np.any(P[1:]!=frozen['physical'][1:])
    assert len(P)==5 and len(updated['directions'])==2
    S=tube.mass.build_samples(axes,np.vstack((P,old['coeff'][[0]])))
    F=np.moveaxis(S[:,:,:len(P)],2,0);(a0,m0),_,_=tube.initial.price.true_moments(S[:,:,-1])
    ref=m0*m0-4*arb.pi()*a0;off=dy(float(bal['offset']))+dy(float(frozen['offset']))
    ends=[]
    for i in (0,1):
        (a,m),_,_=tube.initial.price.true_moments(F[i])
        scale=(ref/(m*m-4*arb.pi()*a)).sqrt();d=off+(m0-scale*m)/(4*arb.pi());ends.append((scale,d))
    diam=[]
    for index,(scale,d) in enumerate(ends):
        size,_=tube.initial.price.raw_diam(F[index],cfg['diameter_grid'])
        diam.append(scale*size+2*d)
    D0,D1=diam
    R=D0.upper()/10+arb('1e-7')
    assert R>D0.upper()/10 and all(abs(d)<R for scale,d in ends)
    # Identical stored material field, including its literal rounded terminal polynomial.
    cc=frozen['field'][1];bank=parent.angular.polynomials(int(np.sqrt(len(cc)))-1);coef=[[dy(v) for v in row] for row in cc]
    rays=[parent.initial.e.unit([dy(y) for y in x]) for x in frozen['marked']];ax=[[dy(v) for v in x] for x in axes]
    c0,c1=[[dy(y) for y in z] for z in P[:2]]
    XX=[parent.angular.exact_position(x,c0,ax,*ends[0]) for x in rays]
    YY=[parent.angular.exact_position(parent.angular.mapped(x,coef,bank),c1,ax,*ends[1]) for x in rays]
    signed=[tube.initial.price.signed(XX,YY,w,sg) for w,sg in zip(frozen['weights'],(1,-1))]
    gap=(D1.lower()-D0.upper())/2;passes=[bool(g>3*D0.upper()/10) for g in signed]
    print('NEW PHYSICAL NORMAL WORLD ENDPOINTS',str(D0),str(D1),str(gap),[str(g) for g in signed],passes,str(R),flush=True)
    (out/'changed-normal-world-signed-endpoints.json').write_text(json.dumps(dict(diameter=[str(D0),str(D1)],radius=str(R),gap=str(gap),
        diameter_upper=[float(np.nextafter(float(z.upper()),np.inf)) for z in diam],
        radius_lower=float(np.nextafter(float(R.lower()),-np.inf)),radius_upper=float(np.nextafter(float(R.upper()),np.inf)),
        signed=[str(g) for g in signed],passes=passes,unchanged_material_chart=ep['chart'])))
    # Pad only the identically absent degree-eight profiles. All old contact enclosures are discarded.
    fields=np.concatenate((F,np.zeros((4,)+F.shape[1:])))
    tube.cover(fields,R,off+m0/(4*arb.pi()),ref,cfg,out,'physical-normal-world-retained-cells.npz')
if __name__=='__main__':main()
