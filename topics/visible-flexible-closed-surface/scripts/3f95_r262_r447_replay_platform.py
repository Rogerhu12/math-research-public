"""Select the short R452 native fit before replaying a longer exact R453 child."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import numpy as np


EXPECTED='ad723dcf526ca963ad34e5c0d4090e916e42d93f0922e2bdd4dc40d4446d13e0'


def profiles():
    flags=set()
    for line in Path('/proc/cpuinfo').read_text().splitlines():
        if line.startswith('flags') and ':' in line:
            flags=set(line.split(':',1)[1].split());break
    simd=np._core._multiarray_umath.__cpu_dispatch__
    avx512=','.join(f for f in simd if f.startswith('AVX512'))
    ans=[('native',{})]
    if {'avx2','fma'}<=flags:
        ans.append(('haswell',{'OPENBLAS_CORETYPE':'Haswell'}))
        if avx512:
            ans.append(('haswell-without-avx512',{'OPENBLAS_CORETYPE':'Haswell','NPY_DISABLE_CPU_FEATURES':avx512}))
    if {'avx512f','avx512dq','avx512cd','avx512bw','avx512vl'}<=flags:
        ans.append(('skylakex',{'OPENBLAS_CORETYPE':'SkylakeX'}))
    if 'sse4_2' in flags:
        ans.append(('nehalem',{'OPENBLAS_CORETYPE':'Nehalem'}))
        if avx512:
            ans.append(('nehalem-without-avx512',{'OPENBLAS_CORETYPE':'Nehalem','NPY_DISABLE_CPU_FEATURES':avx512}))
    return ans


def choose(source,directory):
    directory.mkdir(parents=True,exist_ok=True)
    first=None
    for label,values in profiles():
        output=directory/(label+'.npz')
        env=dict(os.environ)
        for k in ('MR_TOKEN','PUBLIC_WRITE_TOKEN','OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES'):
            env.pop(k,None)
        env.update(values)
        argv=[sys.executable,str(source/'3f95_short_waist_cooriented_full_xyz.py'),'--spans','16',
            '--degree','13','--steps','8','--rad','33','--angles','74','--out',str(output)]
        with (directory/(label+'.log')).open('w') as log:
            result=subprocess.run(argv,env=env,stdout=log,stderr=subprocess.STDOUT,check=False)
        signature=hashlib.sha256(output.read_bytes()).hexdigest() if not result.returncode and output.is_file() else None
        if first is None:first=signature
        print(json.dumps(dict(stage='actual-native-replay-profile',label=label,settings=values,
            returncode=result.returncode,archive=signature,expected=EXPECTED)),flush=True)
        if signature==EXPECTED:return dict(settings=values,label=label,archive=signature)
    raise RuntimeError(('none of the supported, bounded native profiles reproduced the R452 exterior',first))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--source',required=True,type=Path);p.add_argument('--directory',required=True,type=Path)
    p.add_argument('--github-env',type=Path);opt=p.parse_args()
    for k in ('OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES'):
        if k in os.environ:raise ValueError('expected default hosted replay environment before selection')
    selected=choose(opt.source,opt.directory)
    if opt.github_env:
        with opt.github_env.open('a') as output:
            for k,v in selected['settings'].items():
                if k not in ('OPENBLAS_CORETYPE','NPY_DISABLE_CPU_FEATURES') or '\n' in v:
                    raise ValueError('unrecognized numerical environment setting')
                print(k+'='+v,file=output)
