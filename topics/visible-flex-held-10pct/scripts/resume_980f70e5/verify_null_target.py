"""Replay a signed rim-nullspace target as a single physical tangent contraction against all original rows and spectra."""
import argparse
import json
from fractions import Fraction
from pathlib import Path
import numpy as np
from null_defect_step import exact_slope_change
from guarded_secant_mixture import contract,sha
from annulus_angular_spectrum import sample
from fresh_joint_return import center
from spectral_trace_step import samples,collar
from rim_trace_objective import RimObjective
from annulus_lobatto import Annulus,Q,assemble,fl
from radial977_joint_return import actual_shape
from affine_macro_model import install_background

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('center','target','design','parent','out'):p.add_argument('--'+key,type=Path,required=True)
    a=p.parse_args();load=lambda f:json.loads(f.read_bytes())
    parent,design,target=[load(f) for f in (a.parent,a.design,a.target)]
    args,rec,cut,_=center(a.center,a.target)
    assert design['source']==sha(a.parent) and design['target_sha256']==sha(a.target)
    assert set(parent)==set(target) and all(parent[k]==target[k] for k in set(parent)-{'coefficients_hex','target_height_hex'})
    assert design['parent_columns']==rec['guard_and_column_packet'] and design['source_tangents']==rec['nodal_tangent_file']
    tangent=args.columns/'all-node-tangents.npz';packet=args.columns/'macro-columns.npz'
    assert sha(tangent)==rec['nodal_tangent_file'] and sha(packet)==rec['guard_and_column_packet']
    geom=load(args.geometry);fl.RO=Q(1,100000)
    bg=fl.numerical([(Q(l),Q(h),list(map(Q,cc))) for l,h,cc in geom['log_bernstein']])
    with np.load(args.field) as z:
        x=z['x'];y=z['y'].T;v=z['dy'].T;origin=np.r_[z['coefficients'],z['Hphysical']]
    with np.load(cut) as z:U,P,J=z['U'],z['P'],z['J']
    def controls(val):return np.array([float.fromhex(w) for w in val['coefficients_hex']+val['target_height_hex']])
    c=controls(target);d=c-origin;previous=controls(parent);m=32
    with np.load(packet) as z:
        budget=design['chosen']['independent']['independent_original_budget']
        rim=RimObjective(z,True,independent_budget=budget)
        g=np.r_[np.zeros(13),z['support_gap_height_jacobian']];windows=collar(json.loads(z['windows'].item()))
    sides=exact_slope_change(packet,previous,c);assert sides['full_mixed_circle']<1e-15
    source=rim.probe(d);assert source['linear_trace_independent']<budget
    support=float(rec['actual_G']+g@d)
    F=Fraction
    gain=sum(F(der)*(F(new)-F(old)) for der,new,old in zip(g,c,origin,strict=True))
    assert F(rec['actual_G'])+gain >= F(design['Gfloor'])
    assert support>=design['Gfloor']
    coll=min(float(np.min((np.asarray(w,float)+np.asarray(A,float)@c[:13])/np.asarray(w,float))) for _,_,w,A in windows)
    assert coll>=.2
    def measure(final,y0,v0):
        def model(n):
            md=Annulus(bg,final[13:].copy(),np.zeros(m),n);install_background(md,final[:13]);md.U0,md.P0,md.J0=U,P,J
            return md
        md=model(264);rows,D=assemble(md,x,np.c_[y0,v0],1.)
        spectra=np.zeros((2,2))
        for at,Y,V in samples(x,y0,v0):
            for j in range(0,len(at),16):
                part=slice(j,j+16)
                for h,angles in enumerate((264,1024)):
                    S=sample(md,at[part],Y[part],V[part],m,angles)
                    spectra[h]=np.maximum(spectra[h],(np.max(S['root_mean_square_high']),np.max(S['high8_radial_hessian'])))
        return dict(original_max=float(np.max(abs(rows))),original_l2=float(np.linalg.norm(rows)),original_D=float(D),
                    largest_flat_row=int(np.argmax(abs(rows))),spectra_264_and_1024=spectra.tolist(),
                    shape=actual_shape(model(528),x,y0,v0))
    baseline=measure(origin,y,v)
    dx=contract(tangent,'y_tangent',d[:,None])[:,:,0];dv=contract(tangent,'dy_tangent',d[:,None])[:,:,0]
    out=measure(c,y+dx,v+dv)
    ratios=np.asarray(out['spectra_264_and_1024'])/np.asarray(baseline['spectra_264_and_1024'])
    assert ratios.max()<1-1e-5 and out['original_D']>0 and out['shape']['minD']>0
    assert out['shape']['minS']>=design['minimum_sampled_S_guard'] and out['shape']['maxK']<=3.335
    assert abs(out['original_max']-design['chosen']['projected'])<2e-11
    record=dict(target=sha(a.target),design=sha(a.design),parent_target=sha(a.parent),field=rec['field'],metric=rec['metric'],
        source=sha(Path(__file__)),exact_33_slope_change=sides,physical_G_linear=support,exact_linear_G_gain=str(gain),collar_lower=coll,rim=source,
        linear_rim_ratios={nm:float(max(abs(b+col@d))/max(abs(b))) for nm,b,col in rim.groups},
        original_center=baseline,affine_state=out,spectral_ratios_264_and_1024=ratios.tolist(),
        original_projected_ratio=out['original_max']/design['old']['projected'],
        scope='Direct contraction of the emitted binary input into all 977 original nodal states and velocities; corrected nonlinear root and shoulder require their own computations.')
    a.out.write_text(json.dumps(record,indent=2)+'\n')
    print('SIGNED_NULL_TARGET',record['target'],out['original_max'],ratios.max(),support,flush=True)

if __name__=='__main__':main()
