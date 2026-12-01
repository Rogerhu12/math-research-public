"""Final independent surface-envelope and high-order Ritz quadrature checks."""
import argparse
from pathlib import Path
import subprocess
import sys

HERE=Path(__file__).resolve().parent

def run(name,cache,out,*args):
    cmd=[sys.executable,str(HERE/name),'--cache',str(cache),'--out',str(out),*map(str,args)]
    print('RUN',' '.join(cmd),flush=True)
    subprocess.run(cmd,check=True)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache',required=True,type=Path)
    p.add_argument('--out',required=True,type=Path)
    p.add_argument('--case',choices=['surface-envelope','held-high-order'],required=True)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    if a.case=='surface-envelope':
        run('phase_surface_envelope.py',a.cache,a.out,'--checkpoint',a.cache.parent/'q151-envelope')
        return
    shared=['--level','extra','--phase-symmetry','--width','.05','--fix-amplitude','--hessian-angles','']
    run('held_path.py',a.cache,a.out,*shared,'--basis','48,14','--angles','0,45,90')
    template=a.out/'heldPathPositive-extra-s40-u128-k48-m14-w0.05-centralEven-fullLobe-forward-{deg}.npz'
    run('held_path.py',a.cache,a.out,*shared,'--grid','56,160','--basis','64,16',
        '--angles','45,90','--resume-template',template)
    states=[next(a.out.glob(f'*k{k}-m{m}*fullLobe-forward-90.npz')) for k,m in [(48,14),(64,16)]]
    run('held_peak.py',a.cache,a.out/'held_G2.json','--width','.05','--grid','128,64,192',
        '--integrate-order','2','--inputs',*states)
    run('held_peak.py',a.cache,a.out/'held_G4.json','--width','.05','--grid','256,96,256',
        '--source-knots','--integrate-order','4','--inputs',*states)

if __name__=='__main__':
    main()
