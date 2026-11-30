"""Run the new low-curvature threefold input through the original M24 prefix."""
import argparse
import inspect
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

from frequency_fixed import HERE, REPO, SCRIPTS, digest, load, write
import detuned_pure3_run as original
from detuned_pure3_seed import SEED_SHA

PROFILE = HERE / 'reach10-m3-profile.json'
PROFILE_SHA = '7f54c415fd4ef49004d437fb5e9431f32794764f811b3cddd1d6ac1877e94720'
TARGET = .145


def replace_once(source, before, after):
    if source.count(before) != 1:
        raise ValueError(f'Unexpected original program around {before}')
    return source.replace(before, after)


def generate_seed(model, level, port):
    sys.path.insert(0, str(SCRIPTS))
    import geometry_f9f458c8_third_resonant_seed as native
    if digest(native.__file__) != SEED_SHA or digest(PROFILE) != PROFILE_SHA:
        raise ValueError('Different original initializer or physical shoulder')
    source = inspect.getsource(native.third_resonant_seed)
    source = replace_once(source, 'linear_delta = .0749125953185946',
                          'linear_delta = new_delta')
    source = replace_once(source, 'second_delta = .013722317822239278',
                          'second_delta = new_delta2')
    source = replace_once(source, '"55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2"',
                          'new_port_sha')
    a = source.index('    expected_stages = ')
    b = source.index('    flow = model.flow', a)
    source = source[:a] + ("    if model.cfg != new_profile:\n"
             "        raise ValueError('Different complete physical profile')\n") + source[b:]
    env = dict(vars(native), new_delta=level['delta'], new_delta2=level['delta2'],
               new_profile=load(PROFILE), new_port_sha=digest(port))
    exec(compile(source, str(native.__file__) + ':reach10-m3', 'exec'), env)
    return env['third_resonant_seed'](model, nodes=401, radial_rms_target=1.85e-7)


def first_predictor(prior, previous, g, raw, delta2):
    if previous:
        original.prepare_init(prior, previous, g, raw)
        return
    last, z = prior
    ratio = g / last
    p = z['p'].copy()
    p[0] += delta2 * (g*g - last*last)
    p[1:] *= ratio ** np.arange(2, 25)
    np.savez_compressed(raw, x=z['x'], y=z['y']*ratio, p=p, pscale=z['pscale'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('archive', 'physics', 'work', 'save'):
        parser.add_argument('--' + key, type=Path, required=True)
    parser.add_argument('--resume-first', type=Path)
    parser.add_argument('--saved-terminal', type=Path)
    args = parser.parse_args()
    if bool(args.resume_first) != bool(args.saved_terminal):
        raise ValueError('Need both archived physical inputs and the last full pre-J field')
    def unique(folder, pattern):
        matches=list(folder.rglob(pattern))
        if len(matches)!=1: raise ValueError('Ambiguous archived '+pattern)
        return matches[0]
    archive, source, work, out = [getattr(args, k).resolve() for k in ('archive','physics','work','save')]
    if any(p.is_relative_to(REPO) or p.exists() for p in (work, out)):
        raise ValueError('Choose two unused destinations outside the checkout')
    work.mkdir()
    out.mkdir()
    tail = work / 'low-curvature-tail'
    design = work/'physical-branches.json'
    if args.resume_first:
        saved=unique(args.saved_terminal, 'linear-port.json').parent
        shutil.copytree(saved,tail)
        shutil.copyfile(unique(args.saved_terminal, 'physical-branches.json'),design)
        if digest(tail/'solver-port.json')!='4066bda18fd7e33a996cc7d722f75279ec272f208d45e3b8a03a7310a7ddb0b7':
            raise ValueError('Different native Linux physical 24-mode port')
    else:
        subprocess.run(['node', HERE/'reach10_m3_port.mjs', source/'recovered-source', tail], check=True)
        subprocess.run(['node', HERE/'reach10_m3_design.mjs', tail, design], check=True)
    level = load(design)['levels'][-1]
    if (level['N'] != 15360 or abs(level['rays'][0]) > 1e-10
            or min(abs(k) for k in level['rays'][1:]) < .004
            or abs(level['alpha'] + .029650617120/.145**2) > .001
            or abs(level['beta'] - .015130842093/.145**3) > .001):
        raise ValueError('The new physical 3/6/9 transfer differs')
    port = tail/'solver-port.json'
    ref = load(port)
    cfg = load(tail/'config.json')
    if (cfg['wCut'] != .04 or cfg['curvatureBound'] != 3.2 or cfg['pulseCaps'] != [[.2,.02]]
            or ref['source']['config_sha256'] != digest(tail/'config.json')
            or ref['source']['graph_sha256'] != digest(tail/'linear-graph.json')
            or ref['parameters']['curvatureBound'] != 3.2 or ref['modes'] != list(range(3,73,3))
            or ref['linearSlope'] != load(tail/'linear-port.json')['linearSlope']):
        raise ValueError('The complete new physical port differs')
    chart, old_command = archive/'resonant-reference-chart.json', archive/'command.json'
    if (digest(chart) != 'dc85dda524e03896b4afa552bd1f859b73cf96f88033565ff910e227034f2f93'
            or digest(old_command) != '29f49d304aae044fb5af85779a65deb853fff0dcff872b2cf032923e5cd4719a'):
        raise ValueError('Different numerical angular chart or archived solver arguments')
    seed = work/'seed'
    seed.mkdir()
    core = seed/'core.json'
    write(core, dict(homotopy=0., gauge_design=.0004, q_scale=.012))
    options = load(old_command)['command']
    for key, value in {
        'source-topic': source/'multistage-source',
        'short-bridge': source/'runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py',
        'profile': PROFILE, 'chart': chart, 'port': port, 'core-config': core,
        'core-module': SCRIPTS/'resume_f9f458c8_gauge/material_support_factory.py',
    }.items():
        options[options.index('--'+key)+1] = str(value)
    sys.path.insert(0, str(SCRIPTS))
    from resume_f9f458c8_newton import make_model
    initial, report = seed/'initial.npz', seed/'seed-report.json'
    if args.resume_first:
        saved=unique(args.resume_first,'*.npz')
        evidence=load(unique(args.resume_first,'return.json'))
        if (evidence['kind']!='pre-j-0001' or evidence['G']!=.0004
                or evidence['sha256'][saved.name]!=digest(saved)
                or evidence['details']['sha256']!=digest(saved)):
            raise ValueError('Different complete original first pre-J field')
        shutil.copyfile(saved,initial)
        with np.load(initial,allow_pickle=False) as data:
            x,y,p,ps=(data[k].copy() for k in ('x','y','p','pscale'))
        r=load(unique(args.saved_terminal,'seed-report.json'))
        if r['initial_sha256']!='ed959ff1ad3daebb88b198336672b3455eabcdb1abf47b327064e4aa46f29517':
            raise ValueError('Different archived original seed')
        r['resumed_raw_sha256']=digest(initial)
        r['resumed_from_run']=46401039531
    else:
        model = make_model(options)
        x,y,p,ps,r = generate_seed(model, level, port)
        np.savez_compressed(initial, x=x, y=y, p=p, pscale=ps)
    if y.shape != (73,len(x)) or p.shape != (24,) or ps.shape != (23,):
        raise ValueError('Incomplete original small-amplitude field')
    rms = r['radial_refinement']['final_max_rms']
    bc, phys = r['original_weighted_boundary_97'], r['physical_terminal_rows']
    r.update(scope='Original low-curvature M24 initial field', active_raw_sha256=digest(initial),
             profile_sha256=digest(PROFILE), port_sha256=digest(port))
    r.setdefault('initial_sha256',digest(initial))
    write(report, r)
    print('Original 73-state seed', len(x), rms, max(map(abs,bc)), max(map(abs,phys)), flush=True)
    common = [chart, port, PROFILE, design, report, tail/'config.json', tail/'summary.json']
    if (not all(np.isfinite(a).all() for a in (x,y,p,ps)) or not np.isfinite(rms)
            or len(bc)!=97 or len(phys)!=24 or r['physical_G']!=.0004
            or rms>2e-7 or max(map(abs,bc))>1e-7 or max(map(abs,phys))>2e-9):
        raise ValueError('Original small-amplitude RMS or boundary gate failed')
    original.PROFILE, original.PROFILE_SHA = PROFILE, PROFILE_SHA
    previous = prior = None
    g, step = .0004, .0002
    for ordinal in range(96):
        stage=work/f'stage-{ordinal:03d}'
        stage.mkdir()
        raw=stage/'initial.npz'
        if prior is None:
            shutil.copyfile(initial, raw)
        else:
            first_predictor(prior, previous, g, raw, level['delta2'])
        z=original.original_stage(stage, out, common, options, raw, g, runner=HERE/'reach10_m3_native_stage.py')
        for folder in (stage/'solve').glob('linear-[0-9][0-9][0-9]'):
            (folder/'all-arrays.bin').unlink(missing_ok=True)
            for factor in (folder/'qr').glob('pair-*.npz'):
                factor.unlink()
        if z is None:
            if prior is None or step/2<.000025:
                raise RuntimeError('Original finite prefix not accepted')
            step/=2
        else:
            previous,prior=prior,(g,z)
            if g==TARGET:
                return
            if previous:
                step=min(.012,1.35*step)
        g=min(TARGET,prior[0]+step)
    raise RuntimeError('Original stage resource limit reached')


if __name__ == '__main__':
    main()
