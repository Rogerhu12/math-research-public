"""Generate an original 73-state q20-independent, pure-mode-three forced prefix seed."""
import argparse
import inspect
import sys

import numpy as np

from frequency_fixed import HERE,REPO,SCRIPTS,digest,load,write

PROFILE=HERE/'detuned-pure3-profile.json'
PROFILE_SHA='ceb9fc0f128afc53ace0569a5837c905a7116bf6019a9cb0ea6d0ee2b4d7c987'
SEED_SHA='00b6d08b395c176d19e3ea7d41cc550eb9872cff65b65be0f21aa9232852279a'


def seed_function():
    sys.path[:0]=[str(SCRIPTS),str(SCRIPTS/'resume_m3')]
    import geometry_f9f458c8_third_resonant_seed as original
    if digest(PROFILE)!=PROFILE_SHA or digest(original.__file__)!=SEED_SHA:
        raise ValueError('Different rational metric or original full third-order initializer')
    code=inspect.getsource(original.third_resonant_seed)
    first=code.index('    expected_stages = ')
    last=code.index('    flow = model.flow',first)
    code=code[:first]+"""    if model.cfg!=configured_profile:raise ValueError('Different frozen new profile')
"""+code[last:]
    code=code.replace('linear_delta = .0749125953185946','linear_delta = .06614339005387').replace(
        'second_delta = .013722317822239278','second_delta = .06604343201')
    env=dict(vars(original),configured_profile=load(PROFILE))
    exec(compile(code,str(original.__file__)+':new-physical-profile','exec'),env)
    return env['third_resonant_seed']


def main():
    arg=argparse.ArgumentParser(description=__doc__)
    from pathlib import Path
    for n in ('archive','work','outdir'):arg.add_argument('--'+n,type=Path,required=True)
    a=arg.parse_args();archive,work,out=[getattr(a,n).resolve() for n in ('archive','work','outdir')]
    if out.is_relative_to(REPO) or out.exists():raise ValueError('Choose an unused separate output')
    actual={'command.json':'29f49d304aae044fb5af85779a65deb853fff0dcff872b2cf032923e5cd4719a',
            'm24-linear-port.json':'55d3f070e91c0a4e3f61969a105c77f3a76b2c2941cde3f9671ce0b0090e4fa2',
            'resonant-reference-chart.json':'dc85dda524e03896b4afa552bd1f859b73cf96f88033565ff910e227034f2f93'}
    if any(digest(archive/n)!=v for n,v in actual.items()):raise ValueError('Expected original G005 port and chart')
    make=seed_function()
    from resume_f9f458c8_newton import make_model
    out.mkdir(parents=True)
    core=out/'core.json';write(core,dict(homotopy=0.,gauge_design=.0004,q_scale=.012))
    options=load(archive/'command.json')['command']
    for k,p in {'source-topic':work/'multistage-source','short-bridge':work/'runtime-source/bundle/topics/visible-flex-larger-amplitude/computations/root_short_bridge.py',
                'profile':PROFILE,'core-config':core,'chart':archive/'resonant-reference-chart.json','port':archive/'m24-linear-port.json',
                'core-module':SCRIPTS/'resume_f9f458c8_gauge/material_support_factory.py'}.items():
        options[options.index('--'+k)+1]=str(p)
    model=make_model(options)
    x,y,p,pscale,report=make(model,nodes=401,radial_rms_target=1.85e-7)
    report['label']='detuned_pure3_full_73_state_seed'
    if (y.shape!=(73,len(x)) or len(p)!=24 or report['physical_G']!=.0004 or
            report['accepted_original_bvp'] is not False or not np.all(np.isfinite(y)) or
            len(report['original_weighted_boundary_97'])!=97 or len(report['physical_terminal_rows'])!=24):
        raise ValueError('Incomplete original small-amplitude field')
    raw=out/'initial.npz';np.savez_compressed(raw,x=x,y=y,p=p,pscale=pscale)
    report.update(raw_sha256=digest(raw),rational_profile_sha256=PROFILE_SHA,physical_inputs=actual,
                  initializer_within_original_RMS_BC=bool(report['radial_refinement']['final_max_rms']<=2e-7 and
                      max(map(abs,report['physical_terminal_rows']))<=2e-9 and max(map(abs,report['original_weighted_boundary_97']))<=1e-7))
    write(out/'seed-report.json',report)
    print(report['raw_sha256'],len(x),report['radial_refinement']['final_max_rms'],report['initializer_within_original_RMS_BC'],flush=True)


if __name__=='__main__':main()
