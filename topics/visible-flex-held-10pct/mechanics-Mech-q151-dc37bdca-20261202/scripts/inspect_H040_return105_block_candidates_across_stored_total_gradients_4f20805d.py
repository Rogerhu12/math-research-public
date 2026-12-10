"""Check a positive symmetric completion on real H040 held-out secants, without a shell solve."""
import argparse
from io import BytesIO
import json
import os
from pathlib import Path
from zipfile import ZipFile

import inspect_H040_return105_measured_total_secants_on_subsequent_saved_steps_4f20805d as history
import propose_from_positive_measured_TOTAL_blocks_in_a_reduced_trust_ball_4f20805d as block
import numpy as np

HERE = Path(__file__).resolve()
CASE = 'read-H040-return105-stored-positive-block-model-on-70-steps'
SCHEMA = 'q151-H040-return105-positive-block-held-out-v1'
OUTPUT = 'H040_positive_block_total_secants_held_out_actual_audit.json'
check, ref, signed, norm = history.check, history.ref, history.signed, history.norm


def accepted_history(a,p):
    prior = signed(p['history_plan'])
    receipt = signed(p['algebra_receipt'])
    check(prior['entry'] == receipt['entry'] == p['history_entry'] == ref(Path(history.__file__))
          and prior['transport'] == ref(Path(history.transport.__file__))
          and prior['rate_wait'] == ref(Path(history.limits.__file__))
          and history.file_digest(Path(history.transport.recover.__file__)) == history.limits.ORIGINAL_SHA256
          and prior['archive'] == receipt['archive'] and receipt['request'] == p['history_plan']
          and receipt['source'] == prior['measured'], 'Different complete prior source chain')
    actual = signed(receipt['source'])
    check(actual['physical_archive'] == prior['archive'] and
          actual['history_documents'] == receipt['documents'], 'Different source history')
    pages = {}
    for k in ('accepted_steps','directions'):
        item, = actual['history_documents'][k]
        name = Path(receipt['source'][0]).with_name(item['file'])
        pages[k] = signed([name.as_posix(),item['sha256']])['rows']
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    archive = a.grid_dir/'verified_return105_directions.zip'
    history.fetch(prior['archive'],archive)
    with ZipFile(archive) as bank:
        S,G,Y,radius,identity = history.read_signed_history(
            bank,actual,pages['accepted_steps'],pages['directions'])
        # Recover the old radii at each actual holdout endpoint. Do not use
        # any later radius when checking an earlier model.
        radii = []
        for row in pages['directions']:
            f = row['source']
            data = history.member(bank,f['member'],f['bytes'],f['sha256'])
            with np.load(BytesIO(data),allow_pickle=False) as z:
                radii.append(float(json.loads(z['metadata'].item())['radius']))
    check([block.digest(x) for x in (S,G,Y)] == [receipt['measured'][k] for k in
            ('accepted_steps_raw','gradient_raw','measured_total_differences_raw')]
          and radius == radii[-1] and len(radii) == len(G), 'Changed signed TOTAL evidence')
    return S,G,Y,radii,pages['accepted_steps']


def rate_summary(x):
    if not x:
        return None
    return history.summary(x)


def audit(S,G,Y,radii,rows):
    models, candidates, output = {}, {}, []
    for width in (6,12,24,40):
        for seed in (1.,4.,16.):
            key = str(width)+'/'+str(int(seed))
            errors, work_errors, angle, symmetry, uncertainties, rejected = [],[],[],[],[],[]
            # A test input is the actual step accepted at i. The matrix and
            # its hypothetical optimum use only the first i measured changes.
            for i in range(56,71):
                try:
                    m = block.BlockSecants(S[i-width:i],Y[i-width:i],seed=seed)
                    step, details = m.trust(G[i],radii[i])
                except (ValueError,np.linalg.LinAlgError,FloatingPointError) as exc:
                    rejected.append(dict(index=i,reason=str(exc)[:140]))
                    continue
                if i == 70:
                    models[key] = m
                    candidates[key] = step
                    continue
                pred = m.apply(S[i])
                measured = rows[i]['measured_decision']['difference_Nmm']
                predicted = float(G[i]@S[i])+.5*m.quadratic(S[i])
                errors.append(norm(pred-Y[i])/norm(Y[i]))
                work_errors.append(abs(predicted-measured))
                angle.append(float(S[i]@step)/(norm(S[i])*norm(step)))
                symmetry.append(m.info['symmetry_correction_relative'])
                uncertainties.append(details['step_unobserved_fraction'])
            item = dict(key=key, width=width, seed=seed, held_out_completed=len(errors),
                rejected_numerical_models=rejected, relative_gradient_change_error=rate_summary(errors),
                prediction_better_than_constant=sum(v<1 for v in errors),
                absolute_work_error_Nmm=rate_summary(work_errors),
                candidate_cosine_with_actual_step=rate_summary(angle),
                symmetry_correction_relative=rate_summary(symmetry),
                candidate_step_outside_observed_fraction=rate_summary(uncertainties))
            if key in models:
                item.update(terminal_model=models[key].info, terminal_candidate=details)
            output.append(item)
    for item in output:
        key = item['key']
        if key not in candidates:
            continue
        step = candidates[key]
        actual_g = G[-1]
        # Sensitivity to alternative, independently assembled history models.
        # No cross-prediction is an actual measurement at this candidate.
        prediction, gain = [], []
        for label,m in models.items():
            if label == key:
                continue
            prediction.append(float(abs(actual_g+m.apply(step)).max()))
            gain.append(-float(actual_g@step)-.5*m.quadratic(step))
        item['other_models'] = dict(count=len(gain), positive_predicted_decrease=sum(v>0 for v in gain),
            predicted_gradient_inf=rate_summary(prediction), predicted_gain_Nmm=rate_summary(gain))
    return output


def run(a):
    request = [a.plan.resolve().relative_to(history.BASE).as_posix(),a.plan_sha256]
    p = signed(request)
    check(p['entry']==ref(HERE) and p['model']==ref(Path(block.__file__)) and p['case']==CASE==os.environ['CASE']
          and p['schema']==SCHEMA, 'Different measured block-secant diagnostic')
    S,G,Y,radii,rows = accepted_history(a,p)
    result = dict(schema=SCHEMA,entry=ref(HERE),request=request,model=p['model'],
        history=p['algebra_receipt'],source_commit=os.environ['GITHUB_SHA'],
        run_id=int(os.environ['GITHUB_RUN_ID']),attempt=int(os.environ['GITHUB_RUN_ATTEMPT']),
        case=CASE,step_range=[56,69],terminal_index=70,terminal_gradient=history.magnitudes(G[-1]),
        terminal_pending_trial_unchanged=True,terminal_candidates_evaluated_physically=False,
        new_integrations=0,new_equilibria=0,new_acceptance_decisions=0,
        results=audit(S,G,Y,radii,rows))
    body = (json.dumps(result,separators=(',',':'),allow_nan=False)+'\n').encode()
    check(len(body) < 98000,'Oversized compact algebraic results')
    a.out.mkdir(exist_ok=True,parents=True)
    (a.out/OUTPUT).write_bytes(body)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for name in ('plan','out','grid-dir'):
        cli.add_argument('--'+name,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    run(cli.parse_args())
