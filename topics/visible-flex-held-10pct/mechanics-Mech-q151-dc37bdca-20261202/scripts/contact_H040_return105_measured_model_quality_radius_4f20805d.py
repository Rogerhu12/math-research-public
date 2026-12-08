"""Use measured model quality for future return-105 search radii only.

The existing MaterialSearch still generates and records every direction and
trial. A pending direction without a quality record keeps the legacy update.
A saved quality direction restores its original unshifted quadratic work.
No shell integral, physical constraint or acceptance test is added or replaced.
"""
from hashlib import sha256
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
POLICY = ['parameters/contact_H040_return105_measured_model_quality_radius_policy_4f20805d.json',
          'c2a3ee0e1273e3c7cd4aab89dcc7baf5fede7d1c7e9de994f7327e9ccf460ebd']
DIRECTION = 'quality_direction.json'
SCHEMA = 'q151-H040-return105-direction-model-quality-v1'


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def encoded(value):
    return (json.dumps(value, separators=(',', ':'), sort_keys=True, allow_nan=False) + '\n').encode()


def save(path, value, immutable=False):
    body = encoded(value)
    check(len(body) < 20000, 'Unexpected model-quality record size')
    path.parent.mkdir(parents=True, exist_ok=True)
    if immutable and path.exists():
        check(path.read_bytes() == body, 'Different saved model-quality direction')
        return
    temporary = path.with_suffix('.tmp')
    temporary.write_bytes(body)
    temporary.replace(path)


def policy():
    path = BASE / POLICY[0]
    check(digest(path) == POLICY[1], 'Different model-quality policy')
    p = json.loads(path.read_bytes())
    check(p['schema'] == 'q151-H040-return105-measured-model-quality-radius-policy-v1' and
          (p['poor_model_ratio'], p['good_model_ratio'], p['shrink_factor'],
           p['expand_factor'], p['boundary_fraction'], p['minimum_radius'], p['maximum_radius']) ==
          (.25, .75, .5, 2., .65, 1e-8, 100.) and
          p['scientific_acceptance'] == dict(stationarity=2e-5, adjacent_relative_change=.02, changed=False) and
          p['new_material_integrals_for_radius_decision'] == 0,
          'Different optimizer policy or scientific thresholds')
    return p


def legacy_radius(mode, alpha, norm, radius):
    if mode == 'new diagonally preconditioned projected gradient':
        return max(1e-8, min(radius, 2*alpha*norm))
    if alpha < .5:
        return max(1e-8, min(radius*.5, 2*alpha*norm))
    if alpha == 1 and norm >= .65*radius:
        return min(100., 2*radius)
    return radius


def quality_radius(p, mode, alpha, norm, radius, model):
    # Keep the old short-step protections. Quality only controls the additional
    # contraction or the previously unconditional full-step expansion.
    protected = mode == 'new diagonally preconditioned projected gradient'
    if protected:
        candidate = max(p['minimum_radius'], min(radius, 2*alpha*norm))
    elif alpha < .5:
        candidate = max(p['minimum_radius'], min(radius*p['shrink_factor'], 2*alpha*norm))
    else:
        candidate = radius
    rho = model['ratio']
    if rho is not None and rho < p['poor_model_ratio']:
        return max(p['minimum_radius'], min(candidate, radius*p['shrink_factor'])), 'poor quadratic prediction'
    if (rho is not None and rho > p['good_model_ratio'] and not protected and alpha == 1 and
            norm >= p['boundary_fraction']*radius):
        return min(p['maximum_radius'], p['expand_factor']*radius), 'good quadratic prediction at radius boundary'
    return candidate, ('no expansion from invalid prediction' if rho is None else 'retain protected radius')


def scalar_model(alpha, slope, curvature, parent, trial):
    actual = float(parent - trial)
    predicted = (-alpha*slope - .5*alpha*alpha*curvature) if curvature is not None else None
    usable = predicted is not None and math.isfinite(predicted) and predicted > 0 and math.isfinite(actual)
    ratio = float(actual / predicted) if usable else None
    if ratio is not None and not math.isfinite(ratio):
        ratio = None
    return dict(actual_decrease_Nmm=actual, predicted_decrease_Nmm=(
                float(predicted) if predicted is not None and math.isfinite(predicted) else None),
                positive_finite_prediction=bool(usable), ratio=ratio)


def transformed_body(body):
    old = ("                if search.record['mode']=='new diagonally preconditioned projected gradient':radius=max(1e-8,min(radius,2*alpha*float(np.linalg.norm(delta))))\n"
           "                elif alpha<.5:radius=max(1e-8,min(radius*.5,2*alpha*float(np.linalg.norm(delta))))\n"
           "                elif alpha==1 and np.linalg.norm(delta)>=.65*radius:radius=min(100.,2*radius)")
    new = '                radius=search.updated_radius(it,alpha,delta,radius)'
    check(body.count(old) == 1, 'Different original post-acceptance radius block')
    changed = body.replace(old, new)
    check(changed.replace(new, old) == body, 'Unexpected material-solver source change')
    return changed


def search_class(legacy, epoch):
    p = policy()
    check(digest(Path(legacy.__file__)) == p['legacy_worker'][1] and
          digest(Path(legacy.physical.__file__)) == p['legacy_solver'][1],
          'Different original material-search implementation')
    check(epoch['policy'] == POLICY and epoch['helper'] == [str(HERE.relative_to(BASE)), digest(HERE)],
          'Different explicit model-quality epoch')
    np = legacy.np

    class QualitySearch(legacy.MaterialSearch):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self.quality = None
            self.accepted_quality = None

        def choose(self, ctrl, x, d, v, h, radius, i, direction):
            self.quality = None
            self.accepted_quality = None
            work = self.folder / str(i)
            vector_file, quality_file = work / 'direction.npz', work / DIRECTION
            retained = vector_file.exists()
            has_quality = quality_file.exists()
            check(not has_quality or retained, 'Saved quality has no original direction')
            # Only newly generated directions need a model evaluation. For an
            # existing quality direction, reuse its saved Bq instead of passing
            # a reconstructed matrix off as the historical model.
            before = h.copy() if not retained else None
            step, shift = super().choose(ctrl, x, d, v, h, radius, i, direction)
            current = self.record
            owner = {key: current[key] for key in
                     ('i','x','d','gradient','energy_Nmm','radius','operator','W','A','H0','delta','mode')}
            vector = dict(member=str(vector_file.relative_to(self.out)),
                          bytes=vector_file.stat().st_size, sha256=digest(vector_file))
            if has_quality:
                record = json.loads(quality_file.read_bytes())
                check(record['schema'] == SCHEMA and record['epoch'] == epoch and record['owner'] == owner and
                      record['direction_member'] == vector and record['new_direction_in_epoch'] is True and
                      record['new_material_integrations'] == 0,
                      'Different resumed quality direction or original checkpoint')
                check(record['curvature_Nmm'] is None or math.isfinite(record['curvature_Nmm']),
                      'Nonfinite saved quadratic work')
                self.quality = record
            elif not retained:
                value = float(step @ (before @ step))
                record = dict(schema=SCHEMA, epoch=epoch, owner=owner, direction_member=vector,
                              unshifted_matrix_sha256=legacy.raw(before),
                              unshifted_matrix_shape=list(before.shape),
                              curvature_Nmm=value if math.isfinite(value) else None,
                              selected_norm=float(np.linalg.norm(step)), generated_shift=float(shift),
                              new_direction_in_epoch=True, new_material_integrations=0)
                save(quality_file, record, immutable=True)
                self.quality = record
            return step, shift

        def decision(self, i, alpha, nx, nd, trial, other, v, slope, ok):
            # This remains the producer of the original Armijo decision.
            super().decision(i, alpha, nx, nd, trial, other, v, slope, ok)
            if self.quality is None:
                return
            check(self.quality['owner']['i'] == i and self.quality['owner']['delta'] == self.record['delta'],
                  'Different current model-quality direction')
            model = scalar_model(alpha, float(slope), self.quality['curvature_Nmm'], float(v[0]), float(other[0]))
            record = dict(schema=SCHEMA+'/trial', epoch=epoch, i=i, alpha=float(alpha),
                          parent_x=self.record['x'], parent_d=self.record['d'],
                          trial_x=legacy.raw(nx), trial_d=legacy.raw(nd), delta=self.record['delta'],
                          actual_slope_Nmm=float(slope), parent_energy_Nmm=float(v[0]), trial_energy_Nmm=float(other[0]),
                          quality_direction_sha256=digest(self.folder/str(i)/DIRECTION),
                          curvature_Nmm=self.quality['curvature_Nmm'], model=model,
                          original_accepted=bool(ok), radius_before=self.record['radius'], radius_after=None,
                          radius_update_norm=None, radius_update_mode=None,
                          radius_reason='original trial rejected' if not ok else 'accepted; radius update pending',
                          new_material_integrations=0)
            name=self.folder/str(i)/('quality_trial_'+float(alpha).hex()+'.json')
            save(name, record)
            if ok:
                self.accepted_quality = (name, record)

        def updated_radius(self, i, alpha, delta, radius):
            norm = float(np.linalg.norm(delta))
            mode = self.record['mode']
            if self.quality is None:
                return legacy_radius(mode, alpha, norm, radius)
            check(self.accepted_quality is not None and self.record['i'] == i and
                  self.record['delta'] == legacy.raw(delta) and self.record['radius'] == radius,
                  'No matching accepted original trial for the radius update')
            name, record = self.accepted_quality
            check(record['original_accepted'] is True and record['alpha'] == alpha,
                  'Different accepted model-quality step')
            result, reason = quality_radius(p, mode, alpha, norm, radius, record['model'])
            record.update(radius_after=float(result), radius_reason=reason,
                          radius_update_norm=norm, radius_update_mode=mode)
            save(name, record)
            return result

    return QualitySearch
