"""Complete fixed-amplitude source tangents at the signed full90 M13 field on its qualified rules."""
import argparse
import gc
import json
from pathlib import Path
import tempfile
import time
from types import SimpleNamespace

import numpy as np
from scipy.linalg import eigh

import amplitude_actual_M11_qualified_deformed_sections_4f20805d as sections
import amplitude_full90_actual_M13_source_angular_4f20805d as angular

physics = angular.physics
radial = angular.radial
operator = sections.operator
baseline = sections.baseline
require = angular.require
save = sections.save


def angular_evidence(a, p, tmp, x, g):
    spec = p['qualified_angular']
    run, attempt, case, _, _ = spec['producer'].split('/')
    files = angular.l4.signed(a, f'results/runs/{run}/extension-{attempt}-{case}/run.json', spec['manifest_sha256'])
    require(str(files['run_id']) == run and str(files['attempt']) == attempt and files['case'] == case and
            files['source_sha'] == spec['source_commit'] and files['solver_step'] == 'success' and
            files['script_sha256'] == radial.sha(Path(angular.__file__)), 'Different source-angular calculation')
    names = ['angular_result.json', 'same_field.npz']
    folder, proof = angular.spectrum.fetch_members(a, spec['producer'], names, tmp)
    doc = json.loads((folder/names[0]).read_bytes())
    require(all(proof['members'][n] == spec['members'][n] for n in names) and
            doc['stored_gradients_sha256'] == proof['members'][names[1]] and doc['contract'] == spec['contract'] and
            doc['x_sha256'] == radial.digest(x) and doc['complete'] and doc['full_and_retained_both_rules_passed'] and
            doc['source_energy_angular_2pct'] and all(row['adjacent_2pct'] for row in doc['response_comparisons'].values()),
            'Unsigned or unqualified same-field material-angle evidence')
    source_hash = files['outputs'][names[1]]['npy_raw_payload_sha256']
    with np.load(folder/names[1], allow_pickle=False) as z:
        arrays = {k: z[k].copy() for k in ('x','g128','odd','g256')}
    require(all(a0.shape == (9087,) and np.isfinite(a0).all() and radial.digest(a0) == source_hash[k+'.npy']
                for k,a0 in arrays.items()) and np.array_equal(arrays['x'], x) and np.array_equal(arrays['g128'], g) and
            np.array_equal(arrays['g256'], .5*(g+arrays['odd'])), 'Material field or qualified full gradient changed')
    return arrays['g256'], doc, proof


def fixed_assess(model, solver, row, x, g):
    require(row['degree'] == 90. and row['target_mm'] == model.natural_C, 'Different fixed full-amplitude section')
    off,A,_,_,_,lift,D,_ = solver.control(90.,True)
    C,S = off+A@x
    p = D.T@g
    reactions = lift.T@g
    error = max(abs(C-row['target_mm']),abs(S))
    pose = float(np.max(abs(model.gauge@x)))
    gi = float(np.max(abs(p)))
    return dict(projected_inf=gi, projected_l2=float(np.linalg.norm(p)), stationarity_gate=radial.GATE,
                stationarity_pass=gi<=radial.GATE, C_mm=float(C), S_mm=float(S), C_over_C0=float(C/model.natural_C),
                active_C_nonnegative=False, boundary_reaction_N=None, constraint_error_mm=float(error), pose_error=pose,
                constraint_pose_pass=max(pose,error)<=1e-8, C_reaction_N=float(reactions[0]),
                torque_Nm=float(2*(C*reactions[1]-S*reactions[0])/1000))


def symmetric_in_place(matrix):
    """Symmetrize in bounded tiles, retaining both original entries before each write."""
    n = matrix.shape[0]
    for first in range(0,n,128):
        ix = slice(first,min(n,first+128))
        for second in range(first,n,128):
            iy = slice(second,min(n,second+128))
            avg = .5*(matrix[ix,iy]+matrix[iy,ix].T)
            matrix[ix,iy] = avg
            if first != second:
                matrix[iy,ix] = avg.T


class FullAmplitudeSpectrum:
    def __init__(self):
        self.coeff = None
        self.physical = None

    def spectrum(self,folder,identity,model,solver,x,D,R,H,control,case,audit):
        require(case == 'full90' and D.shape == (9087,9079), 'Unexpected full-amplitude section')
        path = folder/'complete_spectrum.npz'
        receipt_path = folder/'complete_spectrum.json'
        physical_binding = dict(identity=identity, x=radial.digest(x), H= audit['symmetric_H_sha256'],
                                H0=radial.digest(model._reference), rows=radial.digest(control), dimensions=list(D.shape))
        same_chart = radial.digest(D)
        replay = receipt_path.is_file()
        if replay:
            saved = json.loads(receipt_path.read_bytes())
            require(saved['physical_binding']==physical_binding and radial.sha(path)==saved['npz_sha256'],
                    'Saved eigensystem belongs to another source field or operator')
            with np.load(path,allow_pickle=False) as z:
                lam,physical,coordinates = [z[n].copy() for n in ('eigenvalues','lowest_physical_dx','lowest_coordinates')]
            self.coeff = coordinates if saved['coordinate_chart_sha256']==same_chart else None
        else:
            # Fortran layout lets LAPACK overwrite the deformed matrix. R survives for the independent mode tests.
            A = np.asfortranarray(D.T@(H@D))
            symmetric_in_place(A)
            lam,V = eigh(A,R,overwrite_a=True,check_finite=True,driver='gvd')
            self.coeff = V[:,0].copy()
            physical = D@self.coeff
            del V,A
            baseline.atomic_npz(path,eigenvalues=lam,lowest_physical_dx=physical,lowest_coordinates=self.coeff)
            saved = dict(physical_binding=physical_binding,coordinate_chart_sha256=same_chart,npz_sha256=radial.sha(path),
                         eigenvalues_sha256=radial.digest(lam),physical_mode_sha256=radial.digest(physical),
                         all_modes=True,saved_before_optional_mode_test=True)
            save(receipt_path,saved)
        require(lam.shape==(9079,) and np.isfinite(lam).all() and np.all(np.diff(lam)>=0) and
                physical.shape==(9087,) and np.isfinite(physical).all() and
                np.max(abs(model.gauge@physical))<1e-8 and np.max(abs(control@physical))<1e-8,
                'Invalid saved complete spectrum or physical direction')
        self.physical=physical
        empty=np.empty((len(x),0))
        return lam,physical,empty,empty,dict(**saved,reused_completed_diagonalization=replay)

    def coefficients(self,model,D,R,v):
        if self.coeff is not None and v is self.physical:
            error=float(np.linalg.norm(D@self.coeff-v))
            if np.isfinite(error) and error<=1e-9*max(1.,np.linalg.norm(v)):
                return self.coeff,error
        return sections.qr.coefficients(model,D,R,v)


def run(a,p,tmp):
    require(all(radial.sha(a.base/n)==v for n,v in p['sources'].items()), 'A signed implementation changed')
    orig=angular.l4.signed(a,*p['actual_angular_plan'])
    model,old,x,g128,doc,source,rule5,root,files,physical=angular.restore(a,orig,tmp)
    g256,measured,proof=angular_evidence(a,p,tmp,x,g128)
    names=[n for n in files if n.startswith('reference_matrices/'+orig['source_contract']+'/')]
    require(names,'Signed complete M13 natural metric missing')
    angular.spectrum.fetch_members(a,orig['producer'],names,tmp)
    matrices,reference=physics.sweeps.take_metric(root,orig['source_contract'],model.size)
    model._reference=matrices.pop('direct')
    del matrices,old
    gc.collect()
    require(reference['source_blocks']==328 and reference['maximum_native_HVP_relative']<=2e-8 and
            radial.digest(model._reference)==orig['natural_M13_sha256']==source['reference']['maximal']['physical_matrix_sha256'],
            'Restored natural reference differs from the qualified M13 source')
    rule3=physics.polynomial(radial.RadialRule(model._geom,*radial.RULES[0]),model._geom,source['axes'][0]['meta'])[0]
    require(physics.rules_identity((rule3,rule5))==source['axes'],'Signed physical quadrature changed')
    union=operator.union(rule5)
    contract=physics.nested.signature(dict(plan=a.plan_sha,entry=radial.sha(Path(__file__)),x=radial.digest(x),
                  H0=orig['natural_M13_sha256'],rules=[rule3.meta,union.meta],source_angular=measured['contract']))
    sections.coordinates.bind(sections.restore,__file__=__file__)(a,contract,tmp)
    save(a.out/'source.json',dict(contract=contract,actual_field=physical,qualified_angle=proof,reference=reference,
            deformed_H_blocks_reused_from_other_fields=0,new_natural_blocks=0,new_equilibria=0,
            raw_size=9087,fixed_section_size=9079))
    row=dict(degree=90.,target_mm=model.natural_C)
    solver=physics.FixedSectionSolver(model,SimpleNamespace(stationarity=radial.GATE,maxiter=0))
    records=[]
    for g,val in ((g128,measured['G5_same_x_128']),(g256,measured['G5_same_x_256'])):
        native=radial.assess(model,solver,row,x,g)
        compact=fixed_assess(model,solver,row,x,g)
        require(native['stationarity_pass'] and compact['stationarity_pass'] and compact['constraint_pose_pass'] and
                abs(native['projected_inf']-compact['projected_inf'])<1e-13 and
                max(abs(o['C_reaction_N']-compact['C_reaction_N']) for o in (native,val))<=1e-7 and
                max(abs(o['torque_Nm']-compact['torque_Nm']) for o in (native,val))<=1e-9,'Signed fixed-section test failed')
        records.append(dict(original=val,replayed=compact))
    # The single fixed control is cached, and lift.T@g equals the two physical reactions in radial.assess.
    solver.W=None
    gc.collect()
    save(a.out/'fixed_section_replay.json',dict(contract=contract,levels=records,retained_dense_seed_projector=False))
    limited=SimpleNamespace(SplitQuadrature=radial.SplitQuadrature,digest=radial.digest,assess=fixed_assess)
    out={}
    for label,rule,parent,gradient in (('G5_256',union,dict(total_J=measured['combined_256_observables']['energy_J']),g256),
                                        ('G3_128',rule3,doc['G3'],None)):
        scope=a.out/'sections'/label
        sc=FullAmplitudeSpectrum()
        weakest=sections.coordinates.bind(baseline.lowest_specific,physical_coefficients=sc.coefficients,tiles=operator.paired_tiles)
        inspect=sections.coordinates.bind(baseline.inspect,radial=limited,complete_assembly=operator.assemble,
                spectrum_once=sc.spectrum,lowest_specific=weakest,atomic_json=save)
        key=physics.nested.signature(dict(parent=contract,rule=label))
        try:
            sections.qr.begin(scope)
            rec=inspect(a,scope,model,solver,row,x,parent,rule,key,'full90',gradient)
            out[label]={v:rec.get(v) for v in ('complete','status','classification','generalized','source_stationarity',
                'archived_gradient_relative_replay','amplitude_release')}
            out[label].update(path='sections/'+label+'/tangent.json',sha256=radial.sha(scope/'tangent.json'))
        finally:
            complete=len(out)==2 and all(o.get('complete') for o in out.values())
            save(a.out/'summary.json',dict(contract=contract,complete=complete,sections=out,
                 positive_on_both_fixed_sections=complete and all(o['classification']=='positive_on_full_tangent' for o in out.values()),
                 new_equilibria=0,finite_fixed_amplitude_only=True))
            sections.qr._cache=None
            gc.collect()
        if not out[label]['complete'] or time.monotonic()>=a.deadline:
            break


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','plan'):
        parser.add_argument('--'+key,required=True,type=Path)
    parser.add_argument('--plan-sha',required=True)
    parser.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--resume')
    parser.add_argument('--minutes',type=float,default=267.)
    a=parser.parse_args()
    p=angular.l4.signed(a,str(a.plan),a.plan_sha)
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    require(np.isfinite(a.minutes) and a.minutes>0,'Invalid runtime budget')
    a.deadline=time.monotonic()+60*a.minutes
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as tmp:
            run(a,p,Path(tmp))
    except Exception as ex:
        save(a.out/'incomplete.json',dict(complete=False,reason=str(ex),exception=type(ex).__name__))
        raise


if __name__=='__main__':
    main()
