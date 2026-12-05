"""Replay the serialized 512-rule operator used to restore the H080 2048-rule terminal spectrum."""
from hashlib import sha256
import json
import math
from pathlib import Path
from subprocess import check_output

BASE = Path(__file__).resolve().parents[1]
ROOT = Path(check_output(['git', 'rev-parse', '--show-toplevel'], cwd=BASE, text=True).strip())
OLD = '75f010e4ce3e5fdaf44f3a8cdf0782006c31e76d'
FAILED = 'b3cab63637325def728e3ebcc5f661ee34c23dcd'
ORIGINAL = 'results/runs/47455070554/extension-1-contact-H080-sync-return310-actual3584-current-Newton-after-pressure-screen/output'
RECENT = 'results/runs/47536379766/extension-1-contact-H080-sync-return310-2048-spectrum-from-original-pressure-patches/output'
NEW = 'parameters/contact_H080_sync_return310_terminal_spectrum_with_original_typed_patch_contract_4f20805d.json'


def read(commit, name, expected):
    member = (BASE.relative_to(ROOT) / name).as_posix()
    data = check_output(['git', 'show', f'{commit}:{member}'], cwd=ROOT)
    if sha256(data).hexdigest() != expected:
        raise ValueError(f'Different historical input {member}')
    return json.loads(data)


def operator(contract):
    material = sha256(json.dumps(contract, sort_keys=True).encode()).hexdigest()
    key = dict(signed_model=material, theta_radians=math.radians(310.).hex(),
               W=contract['W'], A=contract['A'], gap='fixed', end='sync',
               penalty=256., finger_stiffness=None)
    return material, sha256(json.dumps(key, separators=(',', ':'), sort_keys=True).encode()).hexdigest()


def main():
    screen = read(OLD, ORIGINAL + '/screen/identity.json', '86ae5e47ede5258f67725453ea8cd31c53b75b8add2573728e3a4c234b2031cd')
    reference = read(OLD, ORIGINAL + '/reference/identity.json', '803b00cc115fcf333dcb3a3b5e8770468fd0b4ffe3ec570ae264d8bc9ad55d9b')
    pointer = read(OLD, ORIGINAL + '/field/progress.json', '90edf05ff0e7ec6dea37662ba1fd4465433cb810125fb7f3ef931214723357a2')
    terminal = read(OLD, ORIGINAL + '/field/terminal.json', 'b4b13c85ed875a0b8edee20f7fb4d9d5ea81cbaf824d05618734fcb22f5275d9')
    observed = read(FAILED, RECENT + '/pressure_patch_replay.json',
                    'd1596b247b25d24a76b3b6ac9a83d45a337954491ffff85d48be76ea8604b8d0')
    failure = read(FAILED, RECENT + '/failure_terminal_spectrum.json',
                   '6d787369834f9472d4ab806ece9cfb2a12d08fa54fa5a5e2d8ad2346de67a3d4')
    case = read(FAILED, 'results/runs/47536379766/extension-1-contact-H080-sync-return310-2048-spectrum-from-original-pressure-patches/run.json',
                'b2a695fae14431491093f02646205f36c4f38e2a0110c39c3ed34ae442dd9881')
    accepted2048 = read(FAILED, RECENT + '/field/progress.json', '1241f3a73ec4d6198190998a257b956d160180782a29d49fc2499ecb91b8d8b4')
    new_bytes = (BASE / NEW).read_bytes()
    if sha256(new_bytes).hexdigest() != '440477f0b3c40292e1c1cafe94ef1b099070c2a0691a61a2e5bcdd89b32a028b':
        raise ValueError('Different patch registration')
    new = json.loads(new_bytes)
    source = pointer['model_contract']
    rows = [screen['owner']['patches'], reference['owner']['patches'], source['patches'],
            accepted2048['model_contract']['physical_parent']['patches'],
            new['original_frame']['old_owner']['patches'], new['terminal']['physical_contract']['patches']]
    if len({json.dumps(row, sort_keys=True) for row in rows}) != 1 or not all(
            type(p['radius_to_equivalent_active_disk']) is float and p['radius_to_equivalent_active_disk'] == 5.
            for row in rows for p in row):
        raise ValueError('Different original serialized patch owner')
    failed_patches = observed['expected_owner']['patches']
    if failed_patches != rows[0] or not all(type(p['radius_to_equivalent_active_disk']) is int for p in failed_patches):
        raise ValueError('Different earlier patch representation')
    accepted_model, accepted_key = operator(source)
    counter_model, counter_key = operator(dict(source, patches=failed_patches))
    if (case['solver_step'] != 'failure' or failure['message'] != 'Changed fixture or original seven-control 3584-coordinate frame'
            or observed['owner_checks'] != {'screen': [], 'reference': []} or len(observed['six_jet_checks']) != 4
            or accepted_key != terminal['operator'] or accepted_key == counter_key
            or operator(dict(source, patches=new['original_frame']['old_owner']['patches'])) != (accepted_model, accepted_key)):
        raise ValueError('Different historical control-operator replay')
    print(json.dumps(dict(accepted_model=accepted_model, accepted_operator=accepted_key,
                          model_from_recorded_integer_patches=counter_model,
                          operator_from_recorded_integer_patches=counter_key,
                          source_of_failed_patches='pressure_patch_replay.json: expected_owner',
                          original_failure_published_live_operator=False), indent=2))


if __name__ == '__main__':
    main()
