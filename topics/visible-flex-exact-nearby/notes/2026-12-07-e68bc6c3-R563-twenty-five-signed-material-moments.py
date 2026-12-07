"""Build the 25-material-mode reference meridional arrow from the signed R565 rules."""
import argparse
import hashlib
import subprocess
from pathlib import Path
from tempfile import NamedTemporaryFile

NOTES=Path(__file__).resolve().parent
COEFF='2026-12-06-e68bc6c3-R487-low-schur-ritz-coefficients.mjs'
MOMENT='2026-12-07-e68bc6c3-R562-signed-schur-moments'

def edit(name,blob,replacements):
    path=NOTES/name; data=path.read_bytes()
    if hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()!=blob:
        raise ValueError(f'changed signed source: {name}')
    text=data.decode()
    for old,new,count in replacements:
        if text.count(old)!=count: raise ValueError(f'changed source fragment in {name}')
        text=text.replace(old,new)
    tmp=NamedTemporaryFile(suffix=('-'+name if name==COEFF else path.suffix),dir=NOTES,mode='w',encoding='utf-8',delete=False)
    with tmp: tmp.write(text)
    return Path(tmp.name)

def run(stage,d):
    d=d.resolve()
    if stage=='coefficients':
        p=edit(COEFF,'fe85d21aa95271a66d40a13633241602f254cbc0',
               [('const O=2,M=14,half=256','const O=2,M=48,half=256',1)])
        command=['node','--max-old-space-size=4550',p,d/'physical-input.v8',
                 '089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb',d]
    elif stage=='moments':
        # q=1/(1449*3.14), P=72q; R562's lower bound is
        # .1004-2*.437*sqrt(.1004)*P-16.4*P^2-39*q^2 > .0919088.
        p=edit(MOMENT+'.py','0109183660554175c6d1d66b26435c963ae3f3ee',
               [('m=15','m=24',1),('8,31,4','8,49,4',1),('.09605485','.0919088',2)])
        command=['python',p,d]
    else:
        shifts='[.00017,.00024,.00031,.00038,.00045,.00054,.00064,.00078,.00012,.00009,.000065,.000045,.000030,.000020,.000014,.000010,.000005,.000003]'
        p=edit(MOMENT+'.mjs','9937084d213230d779891ec61f21492bbc2ba40b',
               [('m!==15','m!==24',1),
                ('[.00044,.00056,.00060,.00038,.00032,.00027,.00019,.00012,.000070,.000040,.000020,.00085,.00158,.00182,.00225,.00320,.00360,.00445,.00470,.0055,.006]',shifts,1),
                ('best>.00048','best>.00030',2)])
        command=['node','--expose-gc','--max-old-space-size=4300',p,d]
        if stage=='grid':command+=['--grid']
    try:
        subprocess.run(command,check=True)
        result={'grid':'directional-head.json','coefficients':'ritz-clock.json','moments':'moment-inertia.json'}.get(stage)
        if result and not (d/result).is_file():raise RuntimeError(f'{stage} did not create {result}')
    finally: p.unlink(missing_ok=True)

if __name__=='__main__':
    arg=argparse.ArgumentParser();arg.add_argument('stage',choices=['grid','coefficients','moments','inertia'])
    arg.add_argument('directory',type=Path);opts=arg.parse_args();run(opts.stage,opts.directory)
