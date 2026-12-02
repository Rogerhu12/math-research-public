"""Restore the strict fixed-metric cap refinement at the identical analytic full-cone endpoint."""
import argparse, hashlib, json, os, subprocess, sys
from fractions import Fraction
from pathlib import Path
import numpy as np


def sha(p):
    with p.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def read(p):
    return json.loads(p.read_bytes())


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('prior','field','geometry','port','raw','terminal','seed','core-base','out'):
        p.add_argument('--'+name,type=Path,required=True)
    here=Path(__file__).resolve().parent
    p.add_argument('--scripts',type=Path,default=here.parent)
    p.add_argument('--controls',type=Path,default=here/'parameters/keep-analytic-cap-level/controls.json')
    p.add_argument('--build-only',action='store_true')
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    scripts=a.scripts.resolve()
    dirs=[here,scripts/'resume_980f70e5',scripts/'resume_a1252693/geometry',scripts/'resume_a1252693/twofold',
          scripts/'resume_a1252693/tail',scripts/'resume_605683e0/regular_prefix',scripts/'resume_closed',scripts]
    env={**os.environ,'PYTHONPATH':os.pathsep.join(map(str,dirs))+os.pathsep+os.environ.get('PYTHONPATH',''),
         'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
    def run(name,*words):
        src=next(d/(name+'.py') for d in dirs if (d/(name+'.py')).is_file())
        subprocess.run([sys.executable,str(src),*map(str,words)],env=env,check=True)
    ctl=read(a.controls)
    assert sha(a.prior)==ctl['input'] and sha(a.port)=='39ad94f66a536f81de0d9385b7947690ac304260001d917863f9ac7a6e4bf03c'
    assert sha(a.terminal)=='a36fe1ec095dc73756c913a818b1b62dbb723eabc954fe2bc6726f0bb6b65050'
    assert read(a.terminal)['raw']==sha(a.raw) and read(a.terminal)['port']==sha(a.port)
    cap=a.out/'cap.npz';step=a.out/'step.npz'
    bits=lambda row:np.array(list(map(float.fromhex,row)),dtype='f8')
    np.savez_compressed(step,cap=ctl['input'],coeff=np.stack([bits(r) for r in ctl['coeff']]),knots=bits(ctl['knots']),
                        components=ctl['components'],frequencies=ctl['frequencies'])
    run('install_clamped_cap','--cap',a.prior,'--correction',step,'--out',cap.with_suffix('.json'))
    assert sha(cap)==ctl['output']
    if a.build_only:return
    point=a.out/'prior-point.json';cert=a.out/'cert.json';shape=a.out/'shape.json';lift=a.out/'ideal-lift.json'
    run('cap_point_gram','--cap',a.prior,'--field',a.field,'--geometry',a.geometry,'--radius','.28629046484752085','--angle-pi','.70108','--out',point)
    run('shared_cap_spectrum','--cap',cap,'--field',a.field,'--geometry',a.geometry,'--port',a.port,'--raw',a.raw,
        '--seed',a.seed,'--core-base',a.core_base,'--quarter',768,'--goal','1.45e-8','--depth',4,'--out',cert)
    run('shared_cap_geometry','--cap',cap,'--certificate',cert,'--port',a.port,'--seed',a.seed,'--quarter',384,'--levels',1,'--out',shape)
    run('analytic_port_lift','--cap',cap,'--finite',cert,'--geometry',a.geometry,'--field',a.field,'--port',a.port,
        '--terminal',a.terminal,'--raw',a.raw,'--shape',shape,'--out',lift)
    old=read(point);now=read(lift)
    assert Fraction(old['material_radius'])<Fraction(now['physical_interval'][0])
    assert now['full_cap_metric']<old['spectral_norm'][0]
    print({v.name:sha(v) for v in (cap,point,cert,shape,lift)})


if __name__=='__main__':main()
